"""AI provider layer: interactive calls fail fast with the provider's real reason and fall back
to other Gemini models when the configured one is busy, out of quota or not served.

    cd backend && python -m pytest -n 0 -p no:cacheprovider tests/test_ai_provider.py
"""
import asyncio
import json
import os
import sys

import httpx
import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import ai_chat  # noqa: E402


def _ok(text="ok"):
    return httpx.Response(200, json={"candidates": [{"content": {"parts": [{"text": text}]}}]})


def _err(code, message, status="X"):
    return httpx.Response(code, json={"error": {"code": code, "message": message, "status": status}})


@pytest.fixture()
def gemini(monkeypatch):
    calls = []
    plan = {}

    def handler(request: httpx.Request):
        model = request.url.path.split("/models/")[1].split(":")[0]
        body = json.loads(request.content)
        calls.append((model, "thinkingConfig" in body["generationConfig"]))
        fn = plan.get(model) or plan.get("*")
        return fn(body) if fn else _ok()

    real = httpx.AsyncClient

    def client(*a, **kw):
        kw["transport"] = httpx.MockTransport(handler)
        return real(*a, **kw)

    monkeypatch.setattr(ai_chat.httpx, "AsyncClient", client)
    monkeypatch.setattr(ai_chat, "resolve_full",
                        lambda: {"key": "AQ.test", "provider": "gemini", "model": "gemini-3.8-flash", "emergent": False})
    monkeypatch.setattr(ai_chat, "_BACKOFF", [0, 0])

    async def no_sleep(_):
        return None
    monkeypatch.setattr(ai_chat.asyncio, "sleep", no_sleep)
    return plan, calls


def test_falls_back_when_model_is_out_of_quota(gemini):
    plan, calls = gemini
    plan["gemini-3.8-flash"] = lambda b: _err(429, "Quota exceeded for metric ... limit: 0", "RESOURCE_EXHAUSTED")
    out = asyncio.run(ai_chat.ai_complete("sys", "hi", fast=True))
    assert out == "ok"
    assert [m for m, _ in calls] == ["gemini-3.8-flash", "gemini-3.8-flash", "gemini-3.6-flash"]


def test_reports_the_first_real_error_when_every_model_fails(gemini):
    plan, calls = gemini
    plan["*"] = lambda b: _err(429, "Quota exceeded for metric generate_content_free_tier_requests, limit: 0")
    with pytest.raises(ai_chat.ProviderBusy) as e:
        asyncio.run(ai_chat.ai_complete("sys", "hi", fast=True))
    assert "429" in str(e.value) and "limit: 0" in str(e.value) and "billing" in str(e.value)


def test_unknown_model_falls_back_and_bad_key_is_clear(gemini):
    plan, calls = gemini
    plan["gemini-3.8-flash"] = lambda b: _err(404, "models/gemini-3.8-flash is not found for API version v1beta")
    assert asyncio.run(ai_chat.ai_complete("sys", "hi", fast=True)) == "ok"
    plan.clear()
    plan["*"] = lambda b: _err(401, "API keys are not supported", "UNAUTHENTICATED")
    with pytest.raises(RuntimeError) as e:
        asyncio.run(ai_chat.ai_complete("sys", "hi", fast=True))
    assert "invalid or expired" in str(e.value)


def test_model_without_thinking_levels_is_retried_without_them(gemini):
    plan, calls = gemini
    plan["*"] = lambda b: (_err(400, "Thinking level is not supported for this model", "INVALID_ARGUMENT")
                           if "thinkingConfig" in b["generationConfig"] else _ok("plain"))
    assert asyncio.run(ai_chat.ai_complete("sys", "hi", fast=True)) == "plain"
    assert calls == [("gemini-3.8-flash", True), ("gemini-3.8-flash", False)]


def test_short_probe_still_has_room_after_thinking(gemini):
    plan, calls = gemini
    seen = {}

    def grab(b):
        seen.update(b["generationConfig"])
        return _ok()
    plan["*"] = grab
    asyncio.run(ai_chat.ai_complete("probe", "Reply with exactly: ok", max_tokens=64, fast=True))
    assert seen["maxOutputTokens"] >= 1024


def test_interactive_call_respects_deadline(gemini, monkeypatch):
    plan, calls = gemini
    monkeypatch.setattr(ai_chat, "_FAST_DEADLINE", 0.2)
    real_wait = asyncio.wait_for

    async def slow_complete(*a, **k):
        await asyncio.Event().wait()
    monkeypatch.setattr(ai_chat, "_ai_complete", slow_complete)
    with pytest.raises(ai_chat.ProviderBusy):
        asyncio.run(ai_chat.ai_complete("sys", "hi", fast=True))
    assert real_wait is asyncio.wait_for

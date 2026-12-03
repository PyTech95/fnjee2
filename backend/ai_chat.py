"""Provider-direct AI completion layer.

Routing rule (decided by which key is configured in admin AI Settings / env):
- Emergent universal key (admin provider 'emergent' or EMERGENT_LLM_KEY env)
  -> emergentintegrations LlmChat (works on the Emergent platform).
- Admin's OWN OpenAI / Gemini / Claude key -> direct HTTPS call to the
  provider's official API. No Emergent dependency, works on any VPS.
"""
import base64
import logging
import os
import asyncio

import httpx

from ai_key import resolve, resolve_full

log = logging.getLogger("aichat")

# Real provider-side model names for own keys. Emergent catalog names
# (gpt-5.4-mini, gemini-3-flash-preview) do not exist on the public APIs.
OWN_DEFAULT_MODEL = {
    "openai": "gpt-4.1-mini",
    "gemini": "gemini-3.8-flash",
    "anthropic": "claude-haiku-4-5-20251001",
}

_TIMEOUT = httpx.Timeout(2400.0, connect=20.0)  # long read: big files can take tens of minutes
# Interactive calls (AI tutor, explain, coach, key test) must answer before nginx's 60 s limit.
_FAST_TIMEOUT = httpx.Timeout(25.0, connect=8.0)
_FAST_DEADLINE = 50.0

# If the chosen Gemini model is busy / out of quota / not available for the key, try these next.
GEMINI_FALLBACKS = ["gemini-3.6-flash", "gemini-3.5-flash-lite"]


class ProviderBusy(RuntimeError):
    """429 quota / 5xx overload that did not clear after retries."""


class ModelUnavailable(RuntimeError):
    """The model name is not served for this key (404 / not found)."""


def _pdf_b64(path: str) -> str:
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()


def _provider_message(resp: httpx.Response) -> str:
    try:
        err = resp.json().get("error") or {}
        if isinstance(err, dict):
            return str(err.get("message") or err.get("status") or "")[:300]
        return str(err)[:300]
    except Exception:
        return (resp.text or "")[:300]


def _fail(provider: str, resp: httpx.Response):
    body = resp.text or ""
    low = body.lower()
    msg = _provider_message(resp)
    if resp.status_code == 429:
        raise ProviderBusy(
            f"{provider} quota/rate limit reached for this key (429). If it keeps happening, enable billing "
            f"for the key's project in Google AI Studio or use another key. Provider said: {msg}")
    if resp.status_code in (500, 502, 503, 504, 529):
        raise ProviderBusy(f"{provider} is overloaded right now ({resp.status_code}). Provider said: {msg}")
    if resp.status_code == 404 or "is not found for api version" in low or "not supported for generatecontent" in low:
        raise ModelUnavailable(f"{provider} model not available for this key ({resp.status_code}): {msg}")
    # Turn provider auth failures into one clear, actionable message for admins.
    if resp.status_code in (400, 401, 403) and any(
        s in low for s in ("api_key_invalid", "api key not valid", "unauthenticated",
                            "invalid api key", "invalid_api_key", "unauthorized",
                            "permission_denied", "access_token_type_unsupported")):
        raise RuntimeError(
            f"Your {provider} API key is invalid or expired. Open Admin → AI Settings and paste a "
            f"valid key. A Google Gemini key from https://aistudio.google.com/apikey starts with "
            f"'AIza' or 'AQ.'. (Provider said: {resp.status_code} {msg})")
    raise RuntimeError(f"{provider} API error {resp.status_code}: {msg or body[:300]}")


_RETRY_STATUS = {429, 500, 502, 503, 529}
_BACKOFF = [3, 8, 18, 35, 60]  # seconds; big files/imports run in the background so we can wait


async def _post_retry(url: str, headers: dict, body: dict, provider: str, fast: bool = False) -> httpx.Response:
    """POST with exponential backoff on transient overload (503 'high demand', 429 rate-limit).
    Auth/other 4xx fail fast via _fail(). fast=True: one short retry (interactive screens)."""
    backoff = [2] if fast else _BACKOFF
    last = None
    for attempt in range(len(backoff) + 1):
        try:
            async with httpx.AsyncClient(timeout=_FAST_TIMEOUT if fast else _TIMEOUT) as c:
                r = await c.post(url, headers=headers, json=body)
        except httpx.TimeoutException:
            if fast:
                raise ProviderBusy(f"{provider} did not answer within {int(_FAST_TIMEOUT.read)} seconds.")
            raise
        if r.status_code == 200:
            return r
        last = r
        if r.status_code in _RETRY_STATUS and attempt < len(backoff):
            delay = backoff[attempt]
            log.warning(f"{provider} {r.status_code} (attempt {attempt+1}) — retrying in {delay}s")
            await asyncio.sleep(delay)
            continue
        _fail(provider, r)  # non-transient → clear error
    # exhausted retries on a transient error
    _fail(provider, last)


async def _openai(key, model, system, text, files, max_tokens, fast=False):
    content = [{"type": "text", "text": text}]
    for p in files or []:
        content.append({"type": "input_file",
                        "file_data": f"data:application/pdf;base64,{_pdf_b64(p)}"})
    body = {"model": model, "max_completion_tokens": max_tokens,
            "messages": [{"role": "system", "content": system},
                         {"role": "user", "content": content}]}
    r = await _post_retry("https://api.openai.com/v1/chat/completions",
                          {"Authorization": f"Bearer {key}"}, body, "OpenAI", fast)
    return r.json()["choices"][0]["message"]["content"]


async def _gemini(key, model, system, text, files, max_tokens, fast=False):
    """Calls the configured model; if it is busy, out of quota or not served for this key,
    tries GEMINI_FALLBACKS. The first model's real error is reported if every model fails."""
    models = [model] + [m for m in GEMINI_FALLBACKS if m != model]
    first_err = None
    for m in models:
        try:
            out = await _gemini_one(key, m, system, text, files, max_tokens, fast)
            if m != model:
                log.warning("Gemini answered with fallback model %s (configured %s: %s)", m, model, first_err)
            return out
        except (ProviderBusy, ModelUnavailable) as e:
            first_err = first_err or e
            log.warning("Gemini model %s failed: %s", m, e)
            continue
    raise first_err


async def _gemini_one(key, model, system, text, files, max_tokens, fast=False):
    parts = [{"text": text}]
    for p in files or []:
        parts.append({"inline_data": {"mime_type": "application/pdf", "data": _pdf_b64(p)}})
    gen = {"maxOutputTokens": max(max_tokens, 1024), "thinkingConfig": {"thinkingLevel": "low"}}
    body = {"system_instruction": {"parts": [{"text": system}]},
            "contents": [{"role": "user", "parts": parts}],
            "generationConfig": gen}
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    try:
        r = await _post_retry(url, {"x-goog-api-key": key}, body, "Gemini", fast)
    except RuntimeError as e:
        if "thinking" not in str(e).lower():
            raise
        gen.pop("thinkingConfig", None)          # model without thinking levels
        r = await _post_retry(url, {"x-goog-api-key": key}, body, "Gemini", fast)
    d = r.json()
    cands = d.get("candidates") or []
    if not cands:
        raise RuntimeError(f"Gemini returned no candidates (finishReason={d.get('promptFeedback')})")
    parts = (cands[0].get("content") or {}).get("parts") or []
    text_out = "".join(pt.get("text", "") for pt in parts)
    if not text_out and cands[0].get("finishReason") == "MAX_TOKENS":
        raise RuntimeError("Gemini hit MAX_TOKENS before emitting text; increase max_tokens.")
    return text_out


async def _anthropic(key, model, system, text, files, max_tokens, fast=False):
    blocks = [{"type": "document",
               "source": {"type": "base64", "media_type": "application/pdf", "data": _pdf_b64(p)}}
              for p in files or []]
    blocks.append({"type": "text", "text": text})
    body = {"model": model, "max_tokens": max_tokens, "system": system,
            "messages": [{"role": "user", "content": blocks}]}
    async with httpx.AsyncClient(timeout=_FAST_TIMEOUT if fast else _TIMEOUT) as c:
        r = await c.post("https://api.anthropic.com/v1/messages",
                         headers={"x-api-key": key, "anthropic-version": "2023-06-01"},
                         json=body)
    if r.status_code != 200:
        _fail("Claude", r)
    return "".join(b.get("text", "") for b in r.json()["content"] if b.get("type") == "text")


async def _emergent(key, prov, model, system, text, files, max_tokens):
    from emergentintegrations.llm.chat import LlmChat, UserMessage
    chat = LlmChat(api_key=key, session_id=f"ai-{os.urandom(4).hex()}",
                   system_message=system).with_model(prov, model)
    if files:
        from emergentintegrations.llm.chat import FileContentWithMimeType, TextDelta
        msg = UserMessage(text=text, file_contents=[
            FileContentWithMimeType(file_path=p, mime_type="application/pdf") for p in files])
        parts = []
        async for ev in chat.with_params(max_tokens=max_tokens).stream_message(msg):
            if isinstance(ev, TextDelta):
                parts.append(ev.content)
        return "".join(parts)
    resp = await chat.send_message(UserMessage(text=text))
    return resp if isinstance(resp, str) else str(resp)


async def ai_complete(system: str, text: str, file_paths=None, max_tokens: int = 8192, fast: bool = False) -> str:
    """One call that works everywhere. Raises RuntimeError on failure.
    fast=True for screens a person is waiting on: short retries and a hard deadline under nginx's 60 s."""
    if fast:
        try:
            return await asyncio.wait_for(_ai_complete(system, text, file_paths, max_tokens, True), _FAST_DEADLINE)
        except asyncio.TimeoutError:
            raise ProviderBusy(f"The AI provider did not answer within {int(_FAST_DEADLINE)} seconds.")
    return await _ai_complete(system, text, file_paths, max_tokens, False)


async def _ai_complete(system, text, file_paths, max_tokens, fast):
    cfg = resolve_full()
    key = cfg["key"]
    if not key:
        raise RuntimeError("No AI key configured (admin AI Settings or EMERGENT_LLM_KEY)")
    prov, model = cfg["provider"], cfg["model"]
    if cfg["emergent"]:
        return await _emergent(key, prov, model, system, text, file_paths, max_tokens)
    # own key: fall back to the provider's real default model if the admin left
    # an Emergent-catalog name in place
    if model in ("gpt-5.4-mini", "gemini-3-flash-preview"):
        model = OWN_DEFAULT_MODEL.get(prov, model)
    if prov == "openai":
        return await _openai(key, model, system, text, file_paths, max_tokens, fast)
    if prov == "gemini":
        return await _gemini(key, model, system, text, file_paths, max_tokens, fast)
    if prov == "anthropic":
        return await _anthropic(key, model, system, text, file_paths, max_tokens, fast)
    raise RuntimeError(f"Unknown AI provider: {prov}")

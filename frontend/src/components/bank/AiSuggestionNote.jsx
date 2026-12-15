import { useState } from "react";
import { api } from "@/lib/api";
import { Button } from "@/components/ui/button";
import MathText from "@/components/MathText";
import { toast } from "sonner";
import { Sparkles } from "lucide-react";

// What the AI "Find mistakes" check thinks is wrong with a question (meeting 15 Dec: fix the
// question bank errors). The admin keeps the question as it is, or takes the AI's answer / text.
export default function AiSuggestionNote({ q, onChanged }) {
  const [busy, setBusy] = useState("");
  const s = q.ai_suggestion;
  if (!s) return null;
  const act = async (action) => {
    setBusy(action);
    try {
      const r = await api.post(`/questions/${q.id}/ai-suggestion`, { action });
      toast.success(action === "apply" ? "AI's correction applied and question approved" : "Kept as it is and approved");
      onChanged?.(r.data);
    } catch (e) { toast.error(e?.response?.data?.detail || "Couldn't update the question"); }
    finally { setBusy(""); }
  };
  const wrongKey = s.verdict === "wrong_answer";
  const canApply = !!((s.correct && s.correct.length) || s.fixed_text);
  return (
    <div className="mt-2 rounded-lg border border-amber-300 bg-amber-50 p-2.5 text-[13px] text-amber-900" data-testid={`ai-suggestion-${q.id}`}>
      <div className="flex items-start gap-1.5">
        <Sparkles className="h-3.5 w-3.5 mt-0.5 shrink-0" />
        <div className="min-w-0">
          <b>{wrongKey ? "Answer key may be wrong." : "Question may be broken."}</b>{" "}
          {wrongKey && s.correct?.length > 0 && <>Key says <b>{(q.correct || []).join(", ") || "—"}</b>, AI says <b>{s.correct.join(", ")}</b>. </>}
          {s.issue && <span>{s.issue}</span>}
          {s.fixed_text && <div className="mt-1.5 rounded bg-white/70 p-1.5"><span className="text-amber-700">Corrected text: </span><MathText>{s.fixed_text}</MathText></div>}
        </div>
      </div>
      <div className="mt-2 flex flex-wrap gap-2">
        {canApply && <Button size="sm" className="h-7 rounded-full" disabled={!!busy} onClick={() => act("apply")} data-testid={`ai-apply-${q.id}`}>
          {busy === "apply" ? "Applying…" : wrongKey ? "Use AI answer" : "Use corrected text"}</Button>}
        <Button size="sm" variant="outline" className="h-7 rounded-full bg-white" disabled={!!busy} onClick={() => act("dismiss")} data-testid={`ai-dismiss-${q.id}`}>
          {busy === "dismiss" ? "Saving…" : wrongKey ? "Key is right" : "It's fine"}</Button>
      </div>
    </div>
  );
}

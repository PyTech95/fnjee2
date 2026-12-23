import { useEffect, useState } from "react";
import { api } from "@/lib/api";
import { Card } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { toast } from "sonner";
import { ChevronDown, Loader2, RefreshCw } from "lucide-react";

const n = (x) => (x || 0).toLocaleString("en-IN");
const pct = (x) => (x == null ? "—" : `${Math.round(x * 100)}%`);

/** Makes the ready papers again from the questions already in the bank. Nothing else is touched. */
export default function RebuildPapersPanel({ onFinished }) {
  const [open, setOpen] = useState(false);
  const [info, setInfo] = useState(null);
  const [busy, setBusy] = useState(false);

  const load = async () => {
    try { setInfo((await api.get("/admin/bank/papers")).data); } catch { /* ignore */ }
  };
  // eslint-disable-next-line react-hooks/exhaustive-deps
  useEffect(() => { if (open && !info) load(); }, [open]);

  const start = async () => {
    setBusy(true);
    try {
      const r = await api.post("/admin/bank/papers/rebuild", {}, { timeout: 300000 });
      setInfo(r.data);
      toast.success(`${n(r.data.result?.papers)} papers dobara ban gaye`);
      onFinished?.();
    } catch (e) { toast.error(e.response?.data?.detail || "Papers nahi ban paye — dobara chalaiye"); }
    finally { setBusy(false); }
  };

  const last = info?.last;
  return (
    <Card className="en-card" data-testid="rebuild-papers-panel">
      <button type="button" onClick={() => setOpen((v) => !v)} aria-expanded={open} data-testid="rebuild-papers-toggle"
        className="w-full flex items-center justify-between gap-3 p-4 text-left">
        <span className="flex items-center gap-2 font-semibold">
          <RefreshCw className="h-4 w-4" /> Taiyaar papers dobara banao (questions aur results wahi rahenge)
        </span>
        <ChevronDown className={`h-4 w-4 transition-transform ${open ? "rotate-180" : ""}`} />
      </button>
      {open && (
        <div className="px-4 pb-4 space-y-3 text-sm">
          <p className="text-muted-foreground max-w-3xl">
            Papers bank ke questions se dobara bante hain: pehle seedhe (normal) questions, aur “Given below are two
            statements…”, “Consider the following statements…”, Assertion–Reason, Match List jaise ek-se dhaanche wale
            questions kam se kam. Koi question, student ya result delete nahi hota. Jo paper kisi student ne de diya hai
            wo list se hat jaata hai par uska result khulta rahega.
          </p>
          {!info ? <div className="flex items-center gap-2 text-muted-foreground"><Loader2 className="h-4 w-4 animate-spin" /> Dekh rahe hain…</div> : (
            <>
              <ul className="space-y-1" data-testid="rebuild-papers-now">
                <li><b>{n(info.papers)}</b> taiyaar papers abhi · {n(info.taken)} kisi student ne diye hain</li>
                <li>In papers mein ek-se dhaanche wale questions: <b>{pct(info.template_share)}</b></li>
                {last && <li className="text-muted-foreground">Pichhli baar: {new Date(last.at).toLocaleString("en-IN")} · {n(last.papers)} papers · {n(last.sent_to_review)} questions jaanch ke liye roke gaye</li>}
              </ul>
              <Button onClick={start} disabled={busy} data-testid="rebuild-papers-start">
                {busy ? <><Loader2 className="h-4 w-4 mr-2 animate-spin" /> Ban rahe hain — 1 minute tak lag sakta hai…</> : <><RefreshCw className="h-4 w-4 mr-2" /> Papers dobara banao</>}
              </Button>
            </>
          )}
        </div>
      )}
    </Card>
  );
}

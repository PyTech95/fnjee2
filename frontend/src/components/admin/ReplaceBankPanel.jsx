import { useEffect, useRef, useState } from "react";
import { api } from "@/lib/api";
import { Card } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { toast } from "sonner";
import { AlertTriangle, ChevronDown, Loader2, Trash2 } from "lucide-react";

const n = (x) => (x || 0).toLocaleString("en-IN");
const EXAM_LABEL = { NEET: "NEET", "JEE Main": "JEE Main", "JEE Advanced": "JEE Advanced", Foundation: "Class 9–10", Board: "Board (written)", Olympiad: "Olympiad", CUET: "CUET (UG)" };

/** Deletes the whole shared question bank (with its papers and results) and loads the clean FNJEE bank. */
export default function ReplaceBankPanel({ onFinished }) {
  const [open, setOpen] = useState(false);
  const [info, setInfo] = useState(null);
  const [word, setWord] = useState("");
  const [busy, setBusy] = useState(false);
  const wasRunning = useRef(false);

  // keep the latest answer; when a running job has just ended, tell the admin and refresh the list
  const settle = (data) => {
    setInfo(data);
    if (wasRunning.current && !data.running) {
      if (data.status?.state === "done") { toast.success("Naya question bank load ho gaya"); onFinished?.(); }
      else toast.error(data.status?.error || "Kaam poora nahi hua — dobara chalaiye");
    }
    wasRunning.current = data.running;
  };
  const load = async () => {
    try { settle((await api.get("/admin/bank/replace")).data); } catch { /* ignore */ }
  };
  // eslint-disable-next-line react-hooks/exhaustive-deps
  useEffect(() => { if (open && !info) load(); }, [open]);
  useEffect(() => {
    if (!info?.running) return;
    const t = setInterval(load, 3000);
    return () => clearInterval(t);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [info?.running]);

  const p = info?.preview;
  const st = info?.status;
  const confirmWord = p?.confirm_word || "DELETE";
  const start = async () => {
    setBusy(true);
    try {
      const r = await api.post("/admin/bank/replace", { confirm: word.trim() });
      wasRunning.current = true; setWord("");
      settle(r.data);          // a small bank can be finished before this answer arrives
    } catch (e) { toast.error(e.response?.data?.detail || "Start nahi ho paya"); }
    finally { setBusy(false); }
  };

  return (
    <Card className="en-card border-red-300/70" data-testid="replace-bank-panel">
      <button type="button" onClick={() => setOpen((v) => !v)} aria-expanded={open} data-testid="replace-bank-toggle"
        className="w-full flex items-center justify-between gap-3 p-4 text-left">
        <span className="flex items-center gap-2 font-semibold text-red-700">
          <AlertTriangle className="h-4 w-4" /> Poora question bank badlo (purana delete, naya load)
        </span>
        <ChevronDown className={`h-4 w-4 transition-transform ${open ? "rotate-180" : ""}`} />
      </button>
      {open && (
        <div className="px-4 pb-4 space-y-4 text-sm">
          {!p ? <div className="flex items-center gap-2 text-muted-foreground"><Loader2 className="h-4 w-4 animate-spin" /> Ginti ho rahi hai…</div> : (
            <>
              <p className="text-muted-foreground">
                Purane bank mein kai questions ki picture nahi aa rahi thi aur kuch answer galat the. Ye button purana bank
                hamesha ke liye hata deta hai aur uski jagah FNJEE ka naya, jaancha hua bank daalta hai — 7 exam, har question
                ke saath answer aur solution, kuch ke saath tasveer aur solution mein chalti hui animation.
              </p>
              <div className="grid gap-3 md:grid-cols-3">
                <div className="rounded-xl border border-red-300/70 p-3" data-testid="replace-bank-delete">
                  <div className="font-semibold text-red-700 mb-1">Delete hoga</div>
                  <ul className="space-y-0.5">
                    <li><b>{n(p.delete.questions)}</b> questions</li>
                    <li><b>{n(p.delete.tests)}</b> papers / tests (DPP, practice bhi)</li>
                    <li><b>{n(p.delete.attempts)}</b> attempts aur unke results</li>
                    <li><b>{n(p.delete.revision_cards)}</b> revision cards</li>
                    <li>Bina kaam ki picture files</li>
                  </ul>
                </div>
                <div className="rounded-xl border border-border p-3">
                  <div className="font-semibold mb-1">Rahega</div>
                  <ul className="space-y-0.5">
                    <li><b>{n(p.keep.users)}</b> users (students, teachers, parents)</li>
                    <li>Courses, teachers, formula charts, settings</li>
                    <li>Students ke apne banaye questions: <b>{n(p.keep.personal_questions)}</b></li>
                  </ul>
                </div>
                <div className="rounded-xl border border-emerald-300/70 p-3" data-testid="replace-bank-load">
                  <div className="font-semibold text-emerald-700 mb-1">Naya aayega</div>
                  <ul className="space-y-0.5">
                    <li><b>{n(p.load.questions)}</b> questions</li>
                    {Object.entries(p.load.by_exam).map(([k, v]) => <li key={k}>{EXAM_LABEL[k] || k}: {n(v)}</li>)}
                    {p.load.animations > 0 && <li>{n(p.load.figures)} tasveer + {n(p.load.animations)} animated solutions</li>}
                    <li><b>{n(p.load.papers)}</b> taiyaar papers + 2 demo tests</li>
                  </ul>
                </div>
              </div>

              {info.running ? (
                <div className="flex items-center gap-2" data-testid="replace-bank-progress">
                  <Loader2 className="h-4 w-4 animate-spin" /> {st?.step || "Chal raha hai…"} — isme 3–5 minute lagte hain. Page band kar sakte hain, kaam server pe chalta rahega.
                </div>
              ) : (
                <div className="space-y-2">
                  <p className="font-medium text-red-700">
                    Ye wapas nahi ho sakta. Pehle database ka backup (mongodump) le lijiye. Students ke purane results bhi hat jayenge.
                  </p>
                  <div className="flex flex-wrap items-center gap-3">
                    <label htmlFor="replace-bank-word" className="text-sm">Pakka karne ke liye <b>{confirmWord}</b> likhiye:</label>
                    <Input id="replace-bank-word" value={word} onChange={(e) => setWord(e.target.value)} autoComplete="off"
                      className="w-40 h-9" data-testid="replace-bank-word" />
                    <Button variant="destructive" className="rounded-full" disabled={busy || word.trim() !== confirmWord}
                      onClick={start} data-testid="replace-bank-start">
                      {busy ? <Loader2 className="h-4 w-4 mr-2 animate-spin" /> : <Trash2 className="h-4 w-4 mr-2" />}
                      Purana bank delete karo, naya load karo
                    </Button>
                  </div>
                </div>
              )}

              {st && !info.running && st.state === "done" && (
                <div className="text-xs text-muted-foreground" data-testid="replace-bank-last">
                  Pichhli baar ({new Date(st.finished_at).toLocaleString()}): {n(st.deleted?.questions)} questions, {n(st.deleted?.tests)} papers,{" "}
                  {n(st.deleted?.attempts)} attempts aur {n(st.deleted?.picture_files)} picture files ({st.deleted?.picture_mb || 0} MB) delete hue;{" "}
                  {n(st.loaded?.questions)} naye questions aur {n(st.loaded?.papers)} papers load hue.
                </div>
              )}
              {st && !info.running && st.state === "failed" && (
                <div className="text-xs text-red-700" data-testid="replace-bank-error">Pichhli baar kaam poora nahi hua: {st.error} Dobara chalaiye.</div>
              )}
            </>
          )}
        </div>
      )}
    </Card>
  );
}

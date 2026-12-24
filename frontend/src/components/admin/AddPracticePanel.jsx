import { useEffect, useRef, useState } from "react";
import { api } from "@/lib/api";
import { Card } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { toast } from "sonner";
import { ChevronDown, Loader2, PlusCircle } from "lucide-react";

const n = (x) => (x || 0).toLocaleString("en-IN");

/** Adds the practice pack (worked numericals and geometry with figures) to the bank. Nothing is deleted. */
export default function AddPracticePanel({ onFinished }) {
  const [open, setOpen] = useState(false);
  const [info, setInfo] = useState(null);
  const [busy, setBusy] = useState(false);
  const timer = useRef(null);

  const load = async () => {
    try {
      const d = (await api.get("/admin/bank/add")).data;
      setInfo(d);
      return d;
    } catch { return null; }
  };
  const watch = () => {
    clearInterval(timer.current);
    timer.current = setInterval(async () => {
      const d = await load();
      if (d && !d.running) {
        clearInterval(timer.current);
        setBusy(false);
        if (d.status?.state === "done") { toast.success(`${n(d.status.added)} naye questions jud gaye`); onFinished?.(); }
        else if (d.status?.state === "failed") toast.error(d.status.error || "Questions nahi jud paye — dobara chalaiye");
      }
    }, 3000);
  };
  // eslint-disable-next-line react-hooks/exhaustive-deps
  useEffect(() => { if (open && !info) load().then((d) => { if (d?.running) { setBusy(true); watch(); } }); }, [open]);
  useEffect(() => () => clearInterval(timer.current), []);

  const start = async () => {
    setBusy(true);
    try {
      setInfo((await api.post("/admin/bank/add", {})).data);
      watch();
    } catch (e) {
      setBusy(false);
      toast.error(e.response?.data?.detail || "Shuru nahi ho paya — dobara chalaiye");
    }
  };

  const pack = info?.pack || {};
  const st = info?.status;
  const allIn = info && pack.total > 0 && info.in_bank >= pack.total;
  return (
    <Card className="en-card" data-testid="add-practice-panel">
      <button type="button" onClick={() => setOpen((v) => !v)} aria-expanded={open} data-testid="add-practice-toggle"
        className="w-full flex items-center justify-between gap-3 p-4 text-left">
        <span className="flex items-center gap-2 font-semibold">
          <PlusCircle className="h-4 w-4" /> Naye practice questions jodo (kuch delete nahi hota)
        </span>
        <ChevronDown className={`h-4 w-4 transition-transform ${open ? "rotate-180" : ""}`} />
      </button>
      {open && (
        <div className="px-4 pb-4 space-y-3 text-sm">
          <p className="text-muted-foreground max-w-3xl">
            Ye seedhe, kitaab jaise numerical aur geometry ke questions hain — figure ke saath, har ek ka poora hal.
            Purana koi question, student ya result delete nahi hota. Jo questions pehle se bank mein hain wo dobara
            nahi judte, isliye ise dobara chalana surakshit hai. Ant mein taiyaar papers naye questions ke saath dobara
            bante hain — wahi kaam jo neeche "Taiyaar papers dobara banao" karta hai: jo paper kisi student ne de diya
            hai wo uske result ke liye rakha jaata hai, baaki naye ban jaate hain. Ek paper mein ek hi tarah ke do se
            zyada questions nahi aate. Ise raat mein chalaiye, jab koi exam na de raha ho.
          </p>
          {!info ? <div className="flex items-center gap-2 text-muted-foreground"><Loader2 className="h-4 w-4 animate-spin" /> Dekh rahe hain…</div>
            : !info.available ? <p data-testid="add-practice-none">App ke is version mein practice pack nahi hai.</p> : (
              <>
                <ul className="space-y-1" data-testid="add-practice-now">
                  <li>Pack mein <b>{n(pack.total)}</b> questions · {n(pack.families)} tarah ke sawaal · {n(pack.question_figures)} figure wale</li>
                  <li>{Object.entries(pack.by_exam || {}).map(([k, v]) => `${k} ${n(v)}`).join(" · ")}</li>
                  <li>Inmein se bank mein abhi: <b>{n(info.in_bank)}</b> · bank mein kul questions: {n(info.bank_total)}</li>
                  {st?.state === "running" && <li className="text-primary" data-testid="add-practice-step">{st.step || "Chal raha hai…"}</li>}
                  {st?.state === "done" && <li className="text-muted-foreground">Pichhli baar: {new Date(st.finished_at).toLocaleString("en-IN")} · {n(st.added)} jude{st.already_there ? ` · ${n(st.already_there)} pehle se the` : ""} · {n(st.papers)} papers dobara bane</li>}
                  {st?.state === "failed" && <li className="text-destructive">Pichhli baar ruk gaya: {st.error}</li>}
                </ul>
                <Button onClick={start} disabled={busy || info.running || allIn} data-testid="add-practice-start">
                  {busy || info.running ? <><Loader2 className="h-4 w-4 mr-2 animate-spin" /> Jud rahe hain — kuch minute lagenge, page khula rakhiye ya baad mein dekhiye…</>
                    : allIn ? "Saare practice questions bank mein hain" : <><PlusCircle className="h-4 w-4 mr-2" /> Practice questions jodo</>}
                </Button>
              </>
            )}
        </div>
      )}
    </Card>
  );
}

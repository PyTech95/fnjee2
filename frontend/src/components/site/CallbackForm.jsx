import { useState } from "react";
import { Link } from "react-router-dom";
import { api } from "@/lib/api";
import { whatsappLink } from "@/lib/site";
import { Send, MessageCircle, CheckCircle2, Loader2 } from "lucide-react";

const CLASSES = ["Class 9", "Class 10", "Class 11", "Class 12", "Dropper"];
const EXAMS = ["NEET", "JEE Main", "JEE Advanced", "Board exams", "Not sure yet"];

// "Request a call back" (like the reference site's enquiry card). The request is saved for the
// admin (Admin → Enquiries); the student can also message on WhatsApp.
export default function CallbackForm() {
  const [f, setF] = useState({ name: "", phone: "", student_class: "", exam: "" });
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState("");
  const [done, setDone] = useState(false);
  const upd = (k) => (e) => setF((x) => ({ ...x, [k]: e.target.value }));
  const field = "w-full rounded-xl border border-[#CBD6E6] bg-white px-4 py-3 text-[16px] text-[var(--ink)] placeholder:text-[#8A97AD] focus:outline-none focus:border-[var(--blue)] focus:ring-2 focus:ring-[#00B3FE55]";

  const submit = async (e) => {
    e.preventDefault();
    setErr("");
    if (f.name.trim().length < 2) return setErr("Enter your name.");
    if (!/^[6-9]\d{9}$/.test(f.phone.replace(/\D/g, "").replace(/^91(?=\d{10}$)/, ""))) return setErr("Enter a 10-digit mobile number.");
    setBusy(true);
    try {
      await api.post("/public/callback", f);
      setDone(true);
    } catch (e2) {
      setErr(e2?.response?.data?.detail || "Couldn't send your request. Call or WhatsApp us instead.");
    } finally { setBusy(false); }
  };
  const waText = `Hello FNJEE, I am ${f.name || "a student"}${f.student_class ? ` (${f.student_class})` : ""}${f.exam ? `, preparing for ${f.exam}` : ""}. Please call me back.`;

  if (done) {
    return (
      <div className="rounded-3xl bg-white p-6 sm:p-7 mkt-shadow text-center" data-testid="callback-done" role="status">
        <CheckCircle2 className="h-12 w-12 mx-auto text-[var(--q-ans)]" aria-hidden="true" />
        <h3 className="mt-3 font-bold text-2xl">Request sent</h3>
        <p className="mt-2">Thank you, {f.name.trim()}. We will call you on {f.phone}.</p>
        <a href={whatsappLink(waText)} target="_blank" rel="noopener noreferrer"
          className="mt-5 inline-flex items-center gap-2 rounded-xl bg-[#22C35E] px-5 py-3 font-semibold text-white">
          <MessageCircle className="h-5 w-5" aria-hidden="true" />Message us on WhatsApp too
        </a>
      </div>
    );
  }
  return (
    <form onSubmit={submit} noValidate className="rounded-3xl bg-white p-6 sm:p-7 mkt-shadow" data-testid="callback-form">
      <h3 className="font-bold text-xl">Request a call back</h3>
      <div className="mt-4 space-y-3">
        <div>
          <label htmlFor="cb-name" className="sr-only">Your name</label>
          <input id="cb-name" data-testid="callback-name" className={field} placeholder="Your name" autoComplete="name" value={f.name} onChange={upd("name")} />
        </div>
        <div className="flex gap-2">
          <span className="shrink-0 rounded-xl border border-[#CBD6E6] bg-[#F5F8FD] px-3 py-3 text-[16px] text-[var(--ink)]" aria-hidden="true">+91</span>
          <label htmlFor="cb-phone" className="sr-only">Mobile number</label>
          <input id="cb-phone" data-testid="callback-phone" className={field} placeholder="Mobile number" inputMode="numeric" autoComplete="tel-national" maxLength={14} value={f.phone} onChange={upd("phone")} />
        </div>
        <div className="grid grid-cols-1 min-[420px]:grid-cols-2 gap-3 min-[420px]:gap-2">
          <div>
            <label htmlFor="cb-class" className="sr-only">Class</label>
            <select id="cb-class" className={field} value={f.student_class} onChange={upd("student_class")}>
              <option value="">Which class?</option>
              {CLASSES.map((c) => <option key={c} value={c}>{c}</option>)}
            </select>
          </div>
          <div>
            <label htmlFor="cb-exam" className="sr-only">Exam</label>
            <select id="cb-exam" className={field} value={f.exam} onChange={upd("exam")}>
              <option value="">Which exam?</option>
              {EXAMS.map((c) => <option key={c} value={c}>{c}</option>)}
            </select>
          </div>
        </div>
      </div>
      {err && <p className="mt-3 text-[15px] font-medium text-[#C2371B]" role="alert">{err}</p>}
      <button type="submit" disabled={busy} data-testid="callback-submit"
        className="mt-4 w-full mkt-btn-primary py-3.5 text-[17px] font-semibold inline-flex items-center justify-center gap-2 disabled:opacity-70">
        {busy ? <Loader2 className="h-5 w-5 animate-spin" aria-hidden="true" /> : <Send className="h-5 w-5" aria-hidden="true" />}Request a call back
      </button>
      <p className="mt-2 text-center text-[13px] text-[var(--muted)]">Free. We use your number only to call you about FNJEE. <Link to="/privacy" className="underline">Privacy policy</Link></p>
      <a href={whatsappLink(waText)} target="_blank" rel="noopener noreferrer"
        className="mt-4 w-full inline-flex items-center justify-center gap-2 rounded-xl border border-[#BFE8CD] bg-[#E9F9EF] py-3 font-semibold text-[#0F5132] hover:bg-[#dcf5e5]">
        <MessageCircle className="h-5 w-5" aria-hidden="true" />Prefer WhatsApp? Ask us
      </a>
    </form>
  );
}

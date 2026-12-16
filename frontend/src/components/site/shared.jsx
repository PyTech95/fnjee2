import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { CalendarClock, Clock, Phone, MessageCircle, ArrowUp, X } from "lucide-react";
import { resolveMediaUrl } from "@/components/QuestionContent";
import { CONTACT, PAPER_TYPES, fmtTime, dayNum, monShort, whatsappLink } from "@/lib/site";
import { AtomArt, BenzeneArt } from "./Illustrations";

export const SUBJECT_TONE = {
  Physics: { ink: "#0054CE", bg: "#E8F0FF", grad: "linear-gradient(135deg,#0B5BE0,#073C9E)" },
  Chemistry: { ink: "#C26A00", bg: "#FFF1DC", grad: "linear-gradient(135deg,#F59A23,#C25A00)" },
  Biology: { ink: "#1F8A55", bg: "#E4F7EC", grad: "linear-gradient(135deg,#25B36C,#13794A)" },
  Mathematics: { ink: "#6B3FC4", bg: "#F0EAFE", grad: "linear-gradient(135deg,#8B5CF6,#5B2FB5)" },
};
export const toneOf = (t) => SUBJECT_TONE[(t?.subjects || [])[0]] || { ink: "#0A2250", bg: "#EEF4FC", grad: "linear-gradient(135deg,#0A2250,#16408F)" };

const HONORIFIC = /^(sir|madam|mam|ma'am|dr\.?|mr\.?|mrs\.?|ms\.?|prof\.?)$/i;
// "SR Sir (S. Ranjan)" → SR, "Satyakam Sir" → S, "Anita Sharma" → AS
function initialsOf(name = "") {
  const words = name.replace(/\(.*?\)/g, "").split(/\s+/).filter((w) => w && !HONORIFIC.test(w));
  if (!words.length) return "T";
  if (words[0].length <= 3 && words[0] === words[0].toUpperCase()) return words[0];
  return words.slice(0, 2).map((w) => w[0]).join("").toUpperCase();
}

// Teacher picture; falls back to initials on the teacher's subject colour when there is no photo
// (or the photo link stops working).
export function Avatar({ t, size = "h-12 w-12", text = "text-base", rounded = "rounded-full" }) {
  const [broken, setBroken] = useState(false);
  if (t.photo && !broken) {
    return <img src={resolveMediaUrl(t.photo)} alt="" loading="lazy" referrerPolicy="no-referrer" onError={() => setBroken(true)}
      className={`${size} ${rounded} object-cover shrink-0 bg-[var(--mist)]`} />;
  }
  return (
    <span className={`${size} ${rounded} ${text} shrink-0 grid place-items-center text-white font-bold font-display`} style={{ background: toneOf(t).grad }} aria-hidden="true">
      {initialsOf(t.name)}
    </span>
  );
}

export function Eyebrow({ icon: Icon, children, className = "" }) {
  return <span className={`mkt-eyebrow ${className}`}>{Icon && <Icon className="h-4 w-4" aria-hidden="true" />}{children}</span>;
}

// Blue banner at the top of the inner public pages (matches the home page hero).
export function PageHero({ title, children, actions }) {
  return (
    <section className="mkt-hero mkt-dark relative overflow-hidden text-white">
      <div className="absolute inset-0 mkt-dots" aria-hidden="true" />
      <AtomArt className="hidden md:block absolute -right-6 -top-10 h-56 w-56 opacity-40" />
      <BenzeneArt className="hidden md:block absolute right-[22%] bottom-[-34px] h-28 w-28 opacity-30" />
      <div className="relative max-w-6xl mx-auto px-4 sm:px-6 py-12 lg:py-16">
        <h1 className="font-extrabold text-4xl sm:text-5xl">{title}</h1>
        {children && <p className="mt-3 text-lg text-white/85 max-w-2xl">{children}</p>}
        {actions && <div className="mt-6 flex flex-wrap gap-3">{actions}</div>}
      </div>
    </section>
  );
}

export function ScheduleRow({ p, startHref }) {
  const when = p.starts_at;
  return (
    <li className="flex flex-wrap sm:flex-nowrap items-center gap-4 sm:gap-6 px-4 sm:px-6 py-4 hover:bg-[#F7FAFE] transition-colors" data-testid={`paper-row-${p.id}`}>
      <div className="w-14 shrink-0 text-center" aria-hidden={!when}>
        {when ? (
          <div className="rounded-xl bg-[var(--mist)] py-1.5">
            <div className="font-display font-bold text-2xl leading-none text-[var(--ink)]">{dayNum(when)}</div>
            <div className="text-[12px] font-semibold text-[var(--blue)]">{monShort(when)}</div>
          </div>
        ) : (
          <div className="mx-auto h-10 w-10 rounded-full bg-[#e9f7ef] grid place-items-center"><span className="h-2.5 w-2.5 rounded-full bg-[var(--q-ans)] mkt-blink" /></div>
        )}
      </div>
      <div className="flex-1 min-w-[200px]">
        <div className="font-semibold text-[17px] text-[var(--ink)]">{p.title}</div>
        <div className="mt-0.5 flex flex-wrap items-center gap-x-3 gap-y-1 text-[14px] text-[var(--muted)]">
          {p.exam && <span>{p.exam}</span>}
          <span>{PAPER_TYPES[p.paper_type] || "Paper"}</span>
          {p.duration_minutes > 0 && <span className="inline-flex items-center gap-1"><Clock className="h-3.5 w-3.5" aria-hidden="true" />{p.duration_minutes} min</span>}
          {p.questions > 0 && <span>{p.questions} questions</span>}
          {p.free && <span className="mkt-free">Free</span>}
        </div>
      </div>
      <div className="w-full sm:w-auto sm:text-right">
        {p.status === "upcoming" ? (
          <div className="inline-flex items-center gap-1.5 text-[15px] font-semibold text-[var(--ink)]"><CalendarClock className="h-4 w-4" aria-hidden="true" />Opens {fmtTime(when)}</div>
        ) : p.status === "closed" ? (
          <div className="text-[15px] text-[var(--muted)]">Closed</div>
        ) : (
          <Link to={startHref ? startHref(p) : `/login?next=${encodeURIComponent(`/student/cbt/${p.id}`)}`}
            className="mkt-btn-primary inline-flex px-4 py-2 text-[15px] font-semibold" data-testid={`paper-start-${p.id}`}>Start</Link>
        )}
      </div>
    </li>
  );
}

// Call and WhatsApp buttons that stay at the bottom-right of every public page, and "back to top".
export function FloatingContact() {
  const [far, setFar] = useState(false);
  useEffect(() => {
    const on = () => setFar(window.scrollY > 700);
    on();
    window.addEventListener("scroll", on, { passive: true });
    return () => window.removeEventListener("scroll", on);
  }, []);
  return (
    <>
      <div className="fixed z-40 right-4 bottom-4 sm:right-6 sm:bottom-6 flex flex-col gap-3" data-testid="floating-contact">
        <a href={CONTACT.phoneHref} aria-label={`Call ${CONTACT.phone}`}
          className="h-12 w-12 rounded-full bg-[var(--blue)] text-white grid place-items-center shadow-lg hover:bg-[var(--blue-dark)]">
          <Phone className="h-5 w-5" aria-hidden="true" />
        </a>
        <a href={whatsappLink("Hello FNJEE, I have a question.")} target="_blank" rel="noopener noreferrer" aria-label="WhatsApp us"
          className="relative isolate h-12 w-12 rounded-full bg-[#22C35E] text-white grid place-items-center shadow-lg mkt-ping">
          <MessageCircle className="h-5 w-5" aria-hidden="true" />
        </a>
      </div>
      {far && (
        <button type="button" aria-label="Back to top" onClick={() => window.scrollTo({ top: 0, behavior: "smooth" })}
          className="fixed z-40 left-4 bottom-4 sm:left-6 sm:bottom-6 h-11 w-11 rounded-full bg-[var(--ink)] text-white grid place-items-center shadow-lg">
          <ArrowUp className="h-5 w-5" aria-hidden="true" />
        </button>
      )}
    </>
  );
}

// Thin strip above the header (like the reference site): the free demo, one tap away.
export function AnnouncementBar() {
  const [hidden, setHidden] = useState(() => {
    try { return sessionStorage.getItem("fnjee_bar_closed") === "1"; } catch { return false; }
  });
  if (hidden) return null;
  const close = () => { setHidden(true); try { sessionStorage.setItem("fnjee_bar_closed", "1"); } catch { /* private mode */ } };
  return (
    <div className="bg-[#E9F9EF] border-b border-[#BFE8CD] text-[#0F5132]" data-testid="announcement-bar">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 py-2 flex items-center gap-3 text-[14px] sm:text-[15px]">
        <span className="relative flex h-2.5 w-2.5 shrink-0"><span className="absolute inset-0 rounded-full bg-[#22C35E] mkt-blink" /></span>
        <p className="flex-1 min-w-0">
          <b>Free demo test</b> for NEET and JEE on the real exam screen.{" "}
          <Link to="/demo" className="font-semibold underline underline-offset-2">Take it now</Link>
        </p>
        <a href={whatsappLink("Hello FNJEE, I want to know about the test papers.")} target="_blank" rel="noopener noreferrer"
          className="hidden sm:inline-flex items-center gap-1.5 rounded-lg bg-[#22C35E] px-3 py-1.5 text-white font-semibold text-[14px]">
          <MessageCircle className="h-4 w-4" aria-hidden="true" />WhatsApp
        </a>
        <button type="button" onClick={close} aria-label="Close this message" className="p-1 rounded hover:bg-black/5"><X className="h-4 w-4" /></button>
      </div>
    </div>
  );
}

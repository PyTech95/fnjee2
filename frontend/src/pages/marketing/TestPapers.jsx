import { useEffect, useMemo, useState } from "react";
import { Link, useSearchParams } from "react-router-dom";
import { useSEO } from "@/lib/useSEO";
import { api } from "@/lib/api";
import { useAuth } from "@/contexts/AuthContext";
import { EXAMS, PAPER_TYPES, examSlug, examFromSlug } from "@/lib/site";
import { ScheduleRow } from "./MarketingHome";
import { X } from "lucide-react";

const ORIGIN = "https://fnjee.com";

// Public "Test papers" page (meeting 15 Dec): NEET / JEE Main / JEE Advanced (and Class 9–10, Boards),
// full-length and part-wise, each on its date and time; free papers marked Free.
export default function TestPapers() {
  const [params, setParams] = useSearchParams();
  const exam = examFromSlug(params.get("exam"));
  const type = PAPER_TYPES[params.get("type")] ? params.get("type") : "";
  const subject = params.get("subject") || "";
  const freeOnly = params.get("free") === "1";
  const { user } = useAuth();
  const [papers, setPapers] = useState(null);

  const examLabel = EXAMS.find((e) => e.id === exam)?.label;
  useSEO({
    title: `${examLabel ? `${examLabel} ` : ""}${type ? `${PAPER_TYPES[type]} ` : ""}Test Papers & Schedule — FNJEE.com`,
    description: "NEET, JEE Main and JEE Advanced test papers on the computer-based-test screen: full-length and part-wise papers with dates and times, plus free sample and subjective papers.",
    canonical: `${ORIGIN}/test-papers`,
  });

  useEffect(() => { api.get("/public/papers").then((r) => setPapers(r.data)).catch(() => setPapers([])); }, []);

  const set = (k, v) => {
    const next = new URLSearchParams(params);
    if (v) next.set(k, v); else next.delete(k);
    setParams(next, { replace: true });
  };

  const list = useMemo(() => (papers || []).filter((p) =>
    (!exam || p.exam === exam) &&
    (!type || p.paper_type === type) &&
    (!subject || (p.subjects.length === 1 && p.subjects[0] === subject)) &&
    (!freeOnly || p.free)
  ), [papers, exam, type, subject, freeOnly]);
  const groups = [
    ["Coming up", list.filter((p) => p.status === "upcoming")],
    ["Open now", list.filter((p) => p.status === "open")],
    ["Closed", list.filter((p) => p.status === "closed")],
  ].filter(([, l]) => l.length);

  const startHref = (p) => (user?.role === "student" ? `/student/cbt/${p.id}` : `/login?next=${encodeURIComponent(`/student/cbt/${p.id}`)}`);
  const chip = (on) => `rounded-xl px-4 py-2 text-[15px] font-semibold border transition-colors ${on ? "bg-[var(--ink)] border-[var(--ink)] text-white" : "bg-white border-[var(--line)] text-[var(--ink)] hover:border-[var(--blue)]"}`;

  return (
    <div data-testid="test-papers-page" className="max-w-6xl mx-auto px-4 sm:px-6 py-12 lg:py-16">
      <h1 className="font-extrabold text-4xl sm:text-5xl">Test papers</h1>
      <p className="mt-3 text-lg max-w-2xl">Every paper opens on its date and time (Indian time) and runs on the computer-based-test screen. Results and solutions come straight after you submit.</p>

      <div className="mt-8 space-y-3" data-testid="paper-filters">
        <div className="flex flex-wrap gap-2" role="group" aria-label="Exam">
          <button type="button" className={chip(!exam)} onClick={() => set("exam", "")}>All exams</button>
          {EXAMS.map((e) => (
            <button key={e.id} type="button" className={chip(exam === e.id)} aria-pressed={exam === e.id}
              data-testid={`filter-exam-${examSlug(e.id)}`} onClick={() => set("exam", examSlug(e.id))}>{e.label}</button>
          ))}
        </div>
        <div className="flex flex-wrap items-center gap-2" role="group" aria-label="Paper type">
          <button type="button" className={chip(!type)} onClick={() => set("type", "")}>All types</button>
          {Object.entries(PAPER_TYPES).map(([k, v]) => (
            <button key={k} type="button" className={chip(type === k)} aria-pressed={type === k}
              data-testid={`filter-type-${k}`} onClick={() => set("type", k)}>{v}</button>
          ))}
          <label className="ml-1 inline-flex items-center gap-2 text-[15px] font-semibold text-[var(--ink)] cursor-pointer">
            <input type="checkbox" checked={freeOnly} onChange={(e) => set("free", e.target.checked ? "1" : "")} className="h-4 w-4 accent-[var(--blue)]" />
            Free only
          </label>
          {subject && (
            <button type="button" onClick={() => set("subject", "")} className="inline-flex items-center gap-1 rounded-xl bg-[var(--mist)] px-3 py-2 text-[15px] font-semibold text-[var(--ink)]">
              {subject} CBT <X className="h-4 w-4" aria-label="Remove subject filter" />
            </button>
          )}
        </div>
      </div>

      <div className="mt-10 space-y-10" data-testid="paper-groups">
        {papers === null ? (
          <div className="h-40" />
        ) : groups.length === 0 ? (
          <div className="rounded-2xl border border-[var(--line)] p-6 sm:p-8" data-testid="papers-empty">
            <div className="font-display font-bold text-xl text-[var(--ink)]">No {examLabel ? `${examLabel} ` : ""}{type ? `${PAPER_TYPES[type].toLowerCase()} ` : ""}papers yet</div>
            <p className="mt-2">They will appear here with their date and time as soon as our teachers schedule them. Meanwhile:</p>
            <div className="mt-4 flex flex-wrap gap-3">
              <Link to={`/demo${exam === "NEET" ? "?exam=NEET" : exam?.startsWith("JEE") ? "?exam=JEE" : ""}`} className="mkt-btn-primary px-5 py-3 font-semibold">Take the free demo test</Link>
              {(exam || type || subject || freeOnly) && <button type="button" onClick={() => setParams({}, { replace: true })} className="mkt-btn-quiet px-5 py-3 font-semibold">Show all papers</button>}
            </div>
          </div>
        ) : groups.map(([title, l]) => (
          <section key={title} aria-labelledby={`g-${title}`}>
            <h2 id={`g-${title}`} className="font-bold text-2xl">{title} <span className="text-[var(--muted)] font-normal text-lg">({l.length})</span></h2>
            <ul className="mt-4 divide-y divide-[var(--line)] rounded-2xl border border-[var(--line)] bg-white overflow-hidden">
              {l.map((p) => <ScheduleRow key={p.id} p={p} startHref={startHref} />)}
            </ul>
          </section>
        ))}
      </div>
    </div>
  );
}

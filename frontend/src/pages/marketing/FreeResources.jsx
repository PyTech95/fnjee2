import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { useSEO } from "@/lib/useSEO";
import { api } from "@/lib/api";
import DppGrid from "@/components/site/DppGrid";
import FormulaChartList from "@/components/site/FormulaChartList";
import { ScheduleRow } from "./MarketingHome";

const ORIGIN = "https://fnjee.com";

// Everything free (meeting 15 Dec): one demo test for NEET or JEE, today's DPP, sample papers,
// Board subjective papers and formula charts.
export default function FreeResources() {
  useSEO({
    title: "Free NEET & JEE Demo Tests, DPPs, Sample Papers and Formula Charts — FNJEE.com",
    description: "Free for every student: NEET and JEE demo tests on the CBT screen, today's DPP, sample papers, Board subjective papers and chapter-wise formula charts.",
    canonical: `${ORIGIN}/free`,
  });
  const [papers, setPapers] = useState(null);
  useEffect(() => { api.get("/public/papers", { params: { free: true } }).then((r) => setPapers(r.data)).catch(() => setPapers([])); }, []);
  useEffect(() => {
    if (!window.location.hash) return;
    const t = setTimeout(() => document.getElementById(window.location.hash.slice(1))?.scrollIntoView({ block: "start" }), 300);
    return () => clearTimeout(t);
  }, []);
  const freePapers = (papers || []).filter((p) => !p.demo && p.status !== "closed");
  const startHref = (p) => `/login?next=${encodeURIComponent(`/student/cbt/${p.id}`)}`;

  return (
    <div data-testid="free-page" className="max-w-6xl mx-auto px-4 sm:px-6 py-12 lg:py-16">
      <h1 className="font-extrabold text-4xl sm:text-5xl">Free for every student</h1>
      <p className="mt-3 text-lg max-w-2xl">No payment, no card. Make a free account once and use all of this as often as you like.</p>

      <section className="mt-12 grid md:grid-cols-2 gap-5" aria-labelledby="demo-h">
        <h2 id="demo-h" className="sr-only">Demo tests</h2>
        {[
          { exam: "NEET", line: "Physics, Chemistry and Biology. Single-correct questions, +4 / −1 marking." },
          { exam: "JEE", line: "Physics, Chemistry and Maths, including numerical-answer questions." },
        ].map((d) => (
          <div key={d.exam} className="rounded-3xl bg-[var(--ink)] text-white p-7">
            <span className="mkt-free">Free</span>
            <h3 className="mt-3 font-bold text-2xl !text-white">{d.exam} demo test</h3>
            <p className="mt-2 text-white/75">{d.line}</p>
            <Link to={`/demo?exam=${d.exam}`} data-testid={`free-demo-${d.exam.toLowerCase()}`} className="mt-6 inline-flex rounded-xl bg-white text-[var(--ink)] px-5 py-3 font-semibold hover:bg-[var(--mist)]">Start the {d.exam} demo</Link>
          </div>
        ))}
      </section>

      <section id="dpp" className="mt-16 scroll-mt-24" aria-labelledby="dpp-h">
        <h2 id="dpp-h" className="font-bold text-3xl">Today's DPP</h2>
        <p className="mt-2 mb-5 max-w-2xl">Daily practice problems: a short set for one subject and class, new every day. Your streak and scores are saved in your account.</p>
        <DppGrid hrefFor={(s, c) => `/signup?next=${encodeURIComponent(`/student/dpp?subject=${s}&class=${c}`)}`} testId="free-dpp-grid" />
      </section>

      <section className="mt-16" aria-labelledby="papers-h">
        <div className="flex flex-wrap items-end justify-between gap-3">
          <h2 id="papers-h" className="font-bold text-3xl">Sample and subjective papers</h2>
          <Link to="/test-papers?free=1" className="font-semibold text-[var(--blue)] mkt-link">All free papers</Link>
        </div>
        {papers === null ? <div className="h-24" /> : freePapers.length === 0 ? (
          <p className="mt-5 rounded-2xl border border-[var(--line)] p-5">Sample papers and Board subjective papers will appear here as our teachers publish them.</p>
        ) : (
          <ul className="mt-5 divide-y divide-[var(--line)] rounded-2xl border border-[var(--line)] overflow-hidden">
            {freePapers.slice(0, 8).map((p) => <ScheduleRow key={p.id} p={p} startHref={startHref} />)}
          </ul>
        )}
      </section>

      <section id="formula-charts" className="mt-16 scroll-mt-24" aria-labelledby="fc-h">
        <h2 id="fc-h" className="font-bold text-3xl">Formula charts</h2>
        <p className="mt-2 mb-5 max-w-2xl">One sheet per chapter with every formula you need. Open, download or print.</p>
        <FormulaChartList />
      </section>
    </div>
  );
}

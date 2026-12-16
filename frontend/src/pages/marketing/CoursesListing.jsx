import { useEffect, useMemo, useState } from "react";
import { Link, useSearchParams } from "react-router-dom";
import { api } from "@/lib/api";
import { useSEO } from "@/lib/useSEO";
import { examYear } from "@/lib/site";
import { PageHero } from "@/components/site/shared";
import { CheckCircle2 } from "lucide-react";

const CLASSES = [
  ["Class 9", "Class 9–10"], ["Class 11", "Class 11"], ["Class 12", "Class 12"], ["Dropper", "Droppers"], ["Board", "Boards"],
];

export default function CoursesListing() {
  const y1 = examYear(1), y2 = examYear(2);
  useSEO({
    title: `NEET & JEE ${y1}–${y2} Courses, Pre-Foundation and Board Papers · FNJEE.com`,
    description: `One-year and two-year NEET and JEE courses (NEET ${y1}, NEET ${y2}, JEE ${y1}, JEE ${y2}), the Class 9–10 Pre-Foundation batch and free Board subjective papers.`,
    canonical: "https://fnjee.com/courses",
  });
  const [params, setParams] = useSearchParams();
  const cls = params.get("c") || "";
  const target = params.get("t") || "";
  const [courses, setCourses] = useState(null);
  useEffect(() => { api.get("/courses").then((r) => setCourses(r.data)).catch(() => setCourses([])); }, []);

  const targets = useMemo(() => [...new Set((courses || []).filter((c) => /^(NEET|JEE) \d{4}$/.test(c.target)).map((c) => c.target))].sort(), [courses]);
  const set = (k, v) => {
    const next = new URLSearchParams();
    if (v) next.set(k, v);
    setParams(next, { replace: true });
  };
  const shown = (courses || []).filter((c) => {
    if (target) return c.target === target;
    if (cls === "Board") return c.exam === "Board";
    if (cls) return (c.for_classes || []).includes(cls) || (cls === "Class 9" && (c.for_classes || []).includes("Class 10"));
    return true;
  });
  const chip = (on) => `rounded-xl px-4 py-2 text-[15px] font-semibold border transition-colors ${on ? "bg-[var(--ink)] border-[var(--ink)] text-white" : "bg-white border-[var(--line)] text-[var(--ink)] hover:border-[var(--blue)]"}`;

  return (
    <div data-testid="courses-listing-page">
      <PageHero title="Courses">Every course runs on the computer-based-test screen and includes the scheduled test papers, DPPs and solutions for its exam.</PageHero>
      <div className="max-w-7xl mx-auto px-4 sm:px-6 py-10 lg:py-12">
      <div className="space-y-3" data-testid="courses-tabs">
        <div className="flex flex-wrap gap-2" role="group" aria-label="Class">
          <button type="button" className={chip(!cls && !target)} onClick={() => setParams({}, { replace: true })}>All courses</button>
          {CLASSES.map(([v, l]) => (
            <button key={v} type="button" className={chip(cls === v)} aria-pressed={cls === v} onClick={() => set("c", v)}>{l}</button>
          ))}
        </div>
        {targets.length > 0 && (
          <div className="flex flex-wrap gap-2" role="group" aria-label="Exam year">
            {targets.map((t) => (
              <button key={t} type="button" className={chip(target === t)} aria-pressed={target === t} onClick={() => set("t", t)}>{t}</button>
            ))}
          </div>
        )}
      </div>

      {courses === null ? <div className="h-60" /> : (
        <ul className="mt-10 grid md:grid-cols-2 lg:grid-cols-3 gap-5">
          {shown.map((c) => (
            <li key={c.slug} data-testid={`course-card-${c.slug}`} className="rounded-2xl border border-[var(--line)] bg-white p-6 flex flex-col mkt-lift">
              <div className="flex flex-wrap items-center gap-2 text-[14px] font-semibold">
                <span className="rounded-lg bg-[var(--mist)] px-2.5 py-1 text-[var(--ink)]">{c.target}</span>
                <span className="text-[var(--muted)]">{c.kind}</span>
                {c.price === 0 && <span className="mkt-free">Free</span>}
              </div>
              <h2 className="mt-3 font-bold text-2xl">{c.title}</h2>
              <div className="mt-1 text-[15px] text-[var(--muted)]">{c.subjects.join(", ")} · {c.duration_months} months</div>
              <ul className="mt-4 space-y-1.5 text-[15px] flex-1">
                {c.highlights.slice(0, 5).map((h) => (
                  <li key={h} className="flex items-start gap-2"><CheckCircle2 className="h-4 w-4 mt-1 text-[var(--blue)] shrink-0" aria-hidden="true" />{h}</li>
                ))}
              </ul>
              <div className="mt-6 pt-5 border-t border-[var(--line)] flex items-center gap-3">
                {c.price > 0 ? (
                  <div>
                    <span className="font-display font-bold text-3xl text-[var(--ink)]" data-testid={`course-price-${c.slug}`}>₹{c.price.toLocaleString("en-IN")}</span>
                    {c.mrp > c.price && <span className="ml-2 text-[var(--muted)] line-through">₹{c.mrp.toLocaleString("en-IN")}</span>}
                  </div>
                ) : <span className="font-display font-bold text-3xl text-[var(--ink)]" data-testid={`course-price-${c.slug}`}>Free</span>}
                <Link to={`/courses/${c.slug}`} data-testid={`enroll-${c.slug}`} className="ml-auto mkt-btn-primary px-4 py-2.5 font-semibold">See details</Link>
              </div>
            </li>
          ))}
          {shown.length === 0 && <li className="text-[var(--muted)]">No courses here yet.</li>}
        </ul>
      )}
      </div>
    </div>
  );
}

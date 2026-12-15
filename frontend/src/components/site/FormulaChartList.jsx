import { useEffect, useState } from "react";
import { api } from "@/lib/api";
import { FileText, ExternalLink } from "lucide-react";
import { resolveMediaUrl } from "@/components/QuestionContent";

const SUBJECTS = ["Physics", "Chemistry", "Mathematics", "Biology"];

// Formula charts uploaded by the admin / teachers — free for everyone (meeting 15 Dec).
export default function FormulaChartList({ defaultSubject = "", compact = false }) {
  const [subject, setSubject] = useState(defaultSubject);
  const [cls, setCls] = useState("");
  const [list, setList] = useState(null);
  useEffect(() => { api.get("/public/formula-charts").then((r) => setList(r.data)).catch(() => setList([])); }, []);
  const shown = (list || []).filter((c) => (!subject || c.subject === subject) && (!cls || c.student_class === cls));
  const chip = (on) => `rounded-xl px-3.5 py-1.5 text-[15px] font-semibold border ${on ? "bg-[#0A2250] border-[#0A2250] text-white" : "bg-white border-[#D9E2EF] text-[#0A2250] hover:border-[#0054CE]"}`;

  return (
    <div data-testid="formula-charts">
      <div className="flex flex-wrap gap-2" role="group" aria-label="Subject">
        {["", ...SUBJECTS].map((s) => (
          <button key={s || "all"} type="button" className={chip(subject === s)} aria-pressed={subject === s} onClick={() => setSubject(s)}>{s || "All subjects"}</button>
        ))}
        <span className="w-px bg-[#D9E2EF] mx-1" aria-hidden="true" />
        {[["", "All classes"], ["11", "Class XI"], ["12", "Class XII"]].map(([v, l]) => (
          <button key={v || "allc"} type="button" className={chip(cls === v)} aria-pressed={cls === v} onClick={() => setCls(v)}>{l}</button>
        ))}
      </div>
      {list === null ? <div className="h-24" /> : shown.length === 0 ? (
        <p className="mt-5 rounded-2xl border border-[#D9E2EF] p-5">No formula charts {subject ? `for ${subject} ` : ""}yet. Our teachers are adding them chapter by chapter.</p>
      ) : (
        <ul className={`mt-5 grid gap-3 ${compact ? "sm:grid-cols-2" : "sm:grid-cols-2 lg:grid-cols-3"}`}>
          {shown.map((c) => (
            <li key={c.id}>
              <a href={resolveMediaUrl(c.file_url)} target="_blank" rel="noopener noreferrer" data-testid={`formula-chart-${c.id}`}
                className="flex items-center gap-3 rounded-2xl border border-[#D9E2EF] bg-white p-3 hover:border-[#0054CE]">
                {c.kind === "image"
                  ? <img src={resolveMediaUrl(c.file_url)} alt="" loading="lazy" className="h-16 w-16 rounded-lg object-cover bg-[#EEF4FC] shrink-0" />
                  : <span className="h-16 w-16 rounded-lg bg-[#EEF4FC] grid place-items-center shrink-0"><FileText className="h-7 w-7 text-[#0054CE]" aria-hidden="true" /></span>}
                <span className="min-w-0 flex-1">
                  <span className="block font-semibold text-[#0A2250] truncate">{c.title}</span>
                  <span className="block text-[14px] text-[#64718A] truncate">{[c.subject, c.student_class ? `Class ${c.student_class === "11" ? "XI" : c.student_class === "12" ? "XII" : c.student_class}` : "", c.chapter].filter(Boolean).join(" · ")}</span>
                </span>
                <ExternalLink className="h-4 w-4 text-[#64718A] shrink-0" aria-label="Opens in a new tab" />
              </a>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}

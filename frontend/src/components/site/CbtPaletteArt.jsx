import { useEffect, useMemo, useRef, useState } from "react";
import { useReducedMotion } from "framer-motion";

// The home page's one picture: the NTA computer-based-test screen every NEET / JEE student learns —
// a question on the left, the question palette on the right. On load the palette fills in once, the way
// a paper fills in during an exam (answered, not answered, marked for review). Shapes follow the NTA legend.

const SEQ = ["ans", "ans", "ans", "mark", "ans", "not", "ans", "ans", "ans", "markans", "ans", "ans", "not", "ans",
  "ans", "mark", "ans", "ans", "ans", "ans", "not", "ans", "ans", "markans", "ans", "ans"];
const N = 40;

const SUBJECTS = {
  NEET: ["Physics", "Chemistry", "Biology"],
  "JEE Main": ["Physics", "Chemistry", "Mathematics"],
  "JEE Advanced": ["Physics", "Chemistry", "Mathematics"],
  Foundation: ["Science", "Mathematics"],
  Board: ["Physics", "Chemistry", "Biology", "Maths"],
};
const TITLE = {
  NEET: "NEET (UG) · Full-length paper",
  "JEE Main": "JEE Main · Full-length paper",
  "JEE Advanced": "JEE Advanced · Paper 1",
  Foundation: "Class 10 · Pre-Foundation test",
  Board: "Class 12 Boards · Sample paper",
};

function Cell({ n, state, current }) {
  const base = "relative grid place-items-center text-[11px] sm:text-xs font-semibold h-7 sm:h-8 transition-colors duration-300";
  const shape = {
    new: "rounded-[5px] bg-[var(--q-new)] text-[#5b6576]",
    ans: "rounded-t-[5px] rounded-b-[13px] bg-[var(--q-ans)] text-white",
    not: "rounded-t-[13px] rounded-b-[5px] bg-[var(--q-not)] text-white",
    mark: "rounded-full bg-[var(--q-mark)] text-white",
    markans: "rounded-full bg-[var(--q-mark)] text-white",
  }[state];
  return (
    <div className={`${base} ${shape} ${current ? "ring-2 ring-offset-2 ring-[var(--blue)]" : ""}`}>
      {n}
      {state === "markans" && <span className="absolute -bottom-0.5 -right-0.5 h-2.5 w-2.5 rounded-full bg-[var(--q-ans)] ring-2 ring-white" aria-hidden="true" />}
    </div>
  );
}

export default function CbtPaletteArt({ exam = "NEET" }) {
  const reduce = useReducedMotion();
  const [filled, setFilled] = useState(reduce ? SEQ.length : 0);
  const [secs, setSecs] = useState(3 * 3600 - 1);
  const started = useRef(false);

  useEffect(() => {
    if (reduce) { setFilled(SEQ.length); return; }
    if (started.current) return;
    started.current = true;
    let i = 0;
    const t = setInterval(() => {
      i += 1;
      setFilled(i);
      if (i >= SEQ.length) clearInterval(t);
    }, 260);
    return () => clearInterval(t);
  }, [reduce]);

  useEffect(() => {
    if (reduce) return;
    const t = setInterval(() => setSecs((s) => (s > 0 ? s - 1 : 0)), 1000);
    return () => clearInterval(t);
  }, [reduce]);

  const states = useMemo(() => Array.from({ length: N }, (_, i) => (i < filled ? SEQ[i] : "new")), [filled]);
  const counts = useMemo(() => states.reduce((m, s) => { m[s] = (m[s] || 0) + 1; return m; }, {}), [states]);
  const cur = Math.min(filled, N - 1);
  const subjects = SUBJECTS[exam] || SUBJECTS.NEET;
  const hh = String(Math.floor(secs / 3600)).padStart(2, "0");
  const mm = String(Math.floor((secs % 3600) / 60)).padStart(2, "0");
  const ss = String(secs % 60).padStart(2, "0");

  return (
    <figure className="m-0" aria-label="The computer-based-test screen: a question with four options and the question palette">
      <div className="rounded-2xl overflow-hidden border border-[var(--line)] bg-white shadow-[0_40px_80px_-48px_rgba(10,34,80,.55)]">
        <div className="flex items-center justify-between gap-3 bg-[var(--ink)] px-4 py-2.5 text-white">
          <div className="text-[13px] sm:text-sm font-semibold truncate">{TITLE[exam] || TITLE.NEET}</div>
          <div className="shrink-0 rounded-md bg-white/10 px-2 py-0.5 text-[13px] sm:text-sm tabular-nums" aria-hidden="true">Time left {hh}:{mm}:{ss}</div>
        </div>
        <div className="bg-[var(--amber)] px-4 py-1.5 text-[12px] sm:text-[13px] text-[var(--ink)] flex flex-wrap gap-x-5">
          <span><b>Candidate</b> You</span><span><b>Mode</b> Computer-based test</span>
        </div>

        <div className="grid sm:grid-cols-[1.25fr_1fr]">
          {/* question pane */}
          <div className="p-4 sm:p-5 border-b sm:border-b-0 sm:border-r border-[var(--line)]">
            <div className="flex gap-1.5 flex-wrap" aria-hidden="true">
              {subjects.map((s, i) => (
                <span key={s} className={`rounded-md px-2.5 py-1 text-[12px] font-semibold ${i === 0 ? "bg-[var(--blue)] text-white" : "bg-[var(--mist)] text-[var(--ink)]"}`}>{s}</span>
              ))}
            </div>
            <div className="mt-4 text-[13px] font-semibold text-[var(--ink)]">Question {cur + 1}</div>
            <div className="mt-2 space-y-1.5" aria-hidden="true">
              <div className="h-2.5 rounded bg-[#dfe6f1] w-[95%]" />
              <div className="h-2.5 rounded bg-[#dfe6f1] w-[88%]" />
              <div className="h-2.5 rounded bg-[#dfe6f1] w-[60%]" />
            </div>
            <div className="mt-4 space-y-2" aria-hidden="true">
              {["A", "B", "C", "D"].map((o, i) => {
                const picked = filled > 0 && i === (cur % 4);
                return (
                  <div key={o} className={`flex items-center gap-2.5 rounded-lg border px-2.5 py-2 transition-colors duration-300 ${picked ? "border-[var(--q-ans)] bg-[#e9f7ef]" : "border-[var(--line)]"}`}>
                    <span className={`h-4 w-4 rounded-full border-2 grid place-items-center ${picked ? "border-[var(--q-ans)]" : "border-[#b7c3d6]"}`}>
                      {picked && <span className="h-2 w-2 rounded-full bg-[var(--q-ans)]" />}
                    </span>
                    <span className="text-[12px] font-semibold text-[var(--ink)]">{o}</span>
                    <span className="h-2 rounded bg-[#e5ebf4]" style={{ width: `${40 + ((i * 17) % 35)}%` }} />
                  </div>
                );
              })}
            </div>
            <div className="mt-4 flex flex-wrap gap-2" aria-hidden="true">
              <span className="rounded-md bg-[var(--q-ans)] px-2.5 py-1 text-[12px] font-semibold text-white">Save &amp; next</span>
              <span className="rounded-md bg-[var(--q-mark)] px-2.5 py-1 text-[12px] font-semibold text-white">Mark for review</span>
              <span className="rounded-md border border-[var(--line)] px-2.5 py-1 text-[12px] font-semibold text-[var(--ink)]">Clear</span>
            </div>
          </div>

          {/* palette */}
          <div className="p-4 sm:p-5 bg-[#fafcff]">
            <div className="grid grid-cols-8 sm:grid-cols-5 gap-1.5 sm:gap-2" aria-hidden="true">
              {states.map((s, i) => <Cell key={i} n={i + 1} state={s} current={i === cur && filled < SEQ.length} />)}
            </div>
            <ul className="mt-4 grid grid-cols-2 gap-x-3 gap-y-1.5 text-[12px] text-[var(--text)]">
              <li className="flex items-center gap-1.5"><span className="h-3.5 w-3.5 rounded-t-[3px] rounded-b-[7px] bg-[var(--q-ans)]" aria-hidden="true" />Answered <b className="ml-auto tabular-nums">{(counts.ans || 0)}</b></li>
              <li className="flex items-center gap-1.5"><span className="h-3.5 w-3.5 rounded-t-[7px] rounded-b-[3px] bg-[var(--q-not)]" aria-hidden="true" />Not answered <b className="ml-auto tabular-nums">{counts.not || 0}</b></li>
              <li className="flex items-center gap-1.5"><span className="h-3.5 w-3.5 rounded-full bg-[var(--q-mark)]" aria-hidden="true" />Marked <b className="ml-auto tabular-nums">{(counts.mark || 0) + (counts.markans || 0)}</b></li>
              <li className="flex items-center gap-1.5"><span className="h-3.5 w-3.5 rounded-[3px] bg-[var(--q-new)]" aria-hidden="true" />Not visited <b className="ml-auto tabular-nums">{counts.new || 0}</b></li>
            </ul>
          </div>
        </div>
      </div>
    </figure>
  );
}

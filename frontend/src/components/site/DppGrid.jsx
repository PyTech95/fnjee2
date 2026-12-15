import { Link } from "react-router-dom";

// Today's DPP as a grid (meeting 15 Dec sketch): subjects across, Class XI / XII down.
// Each cell is one tap to today's set for that subject and class.
const TONE = {
  Physics: "#0054CE",
  Chemistry: "#C26A00",
  Mathematics: "#7B4FD0",
  Biology: "#1F8A55",
};

export default function DppGrid({ subjects = ["Physics", "Chemistry", "Mathematics", "Biology"], hrefFor, onPick, busyKey, testId = "dpp-grid" }) {
  const cell = (s, cls) => {
    const key = `${s}-${cls}`;
    const inner = (
      <>
        <span className="block text-[13px] text-[var(--muted,#64718A)]">Class {cls === "11" ? "XI" : "XII"}</span>
        <span className="block font-semibold" style={{ color: TONE[s] || "#0A2250" }}>{busyKey === key ? "Building…" : "Start today's set"}</span>
      </>
    );
    const cls_ = "block rounded-xl border border-[var(--line,#D9E2EF)] bg-white px-3 py-2.5 text-left hover:border-current transition-colors";
    if (onPick) {
      return <button type="button" key={key} data-testid={`${testId}-${s.toLowerCase()}-${cls}`} disabled={!!busyKey}
        onClick={() => onPick(s, cls)} className={cls_} style={{ color: TONE[s] }}>{inner}</button>;
    }
    return <Link key={key} to={hrefFor(s, cls)} data-testid={`${testId}-${s.toLowerCase()}-${cls}`} className={cls_} style={{ color: TONE[s] }}>{inner}</Link>;
  };
  return (
    <div className="overflow-x-auto" data-testid={testId}>
      <div className="grid gap-2 min-w-[520px]" style={{ gridTemplateColumns: `repeat(${subjects.length}, minmax(0, 1fr))` }}>
        {subjects.map((s) => (
          <div key={s} className="pb-1 font-semibold text-[15px]" style={{ color: TONE[s] || "#0A2250", fontFamily: '"Bricolage Grotesque", sans-serif' }}>{s}</div>
        ))}
        {subjects.map((s) => cell(s, "11"))}
        {subjects.map((s) => cell(s, "12"))}
      </div>
    </div>
  );
}

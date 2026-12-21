/**
 * Class 11 + 12 (default, like NEET and JEE) / Class 11 only / Class 12 only.
 * value: "" | "11" | "12"; onChange(next).
 */
const OPTIONS = [["", "Class 11 + 12"], ["11", "Class 11"], ["12", "Class 12"]];

export default function ClassSwitch({ value = "", onChange, testId = "class-switch" }) {
  return (
    <div role="radiogroup" aria-label="Class" data-testid={testId} className="inline-flex rounded-full border p-0.5 bg-muted/40">
      {OPTIONS.map(([v, label]) => {
        const on = value === v;
        return (
          <button key={v || "all"} type="button" role="radio" aria-checked={on} data-testid={`${testId}-${v || "all"}`}
            onClick={() => onChange(v)}
            className={`px-3.5 py-1.5 rounded-full text-sm transition-colors ${on ? "bg-primary text-primary-foreground" : "text-muted-foreground hover:text-foreground"}`}>
            {label}
          </button>
        );
      })}
    </div>
  );
}

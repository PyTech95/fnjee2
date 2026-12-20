import { Label } from "@/components/ui/label";
import { Input } from "@/components/ui/input";
import { Switch } from "@/components/ui/switch";
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select";

// Meeting 15 Dec (admin): every paper says which exam it is for, whether it is full-length or part-wise
// (or a free subjective / sample paper), and the date & time it opens (and optionally closes).
export const EXAM_OPTIONS = [
  ["NEET", "NEET"], ["JEE Main", "JEE Main"], ["JEE Advanced", "JEE Advanced"],
  ["Foundation", "Class 9–10 (Pre-Foundation)"], ["Board", "Board exams"], ["Olympiad", "Olympiad"], ["CUET", "CUET (UG)"],
];
export const TYPE_OPTIONS = [
  ["full_length", "Full-length paper"], ["part_wise", "Part-wise paper"],
  ["subjective", "Subjective paper (free)"], ["sample", "Sample paper (free)"],
];

const pad = (n) => String(n).padStart(2, "0");
export const toLocalInput = (iso) => {
  if (!iso) return "";
  const d = new Date(iso);
  if (Number.isNaN(d.getTime())) return "";
  return `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}T${pad(d.getHours())}:${pad(d.getMinutes())}`;
};
export const fromLocalInput = (v) => (v ? new Date(v).toISOString() : "");

export const paperSettingsFrom = (t = {}) => ({
  exam: t.exam || "", paper_type: t.paper_type || "", is_free: !!t.is_free,
  starts_local: toLocalInput(t.starts_at), ends_local: toLocalInput(t.ends_at),
});
export const paperSettingsBody = (p) => ({
  exam: p.exam || "", paper_type: p.paper_type || "", is_free: !!p.is_free,
  starts_at: fromLocalInput(p.starts_local), ends_at: fromLocalInput(p.ends_local),
});

export default function PaperSettings({ value, onChange, testIdPrefix = "paper" }) {
  const set = (k, v) => onChange({ ...value, [k]: v });
  const freeByType = ["subjective", "sample"].includes(value.paper_type);
  const badRange = value.starts_local && value.ends_local && new Date(value.ends_local) <= new Date(value.starts_local);
  return (
    <div className="space-y-4" data-testid={`${testIdPrefix}-settings`}>
      <div className="grid md:grid-cols-2 gap-4">
        <div>
          <Label>Exam</Label>
          <Select value={value.exam || "none"} onValueChange={(v) => set("exam", v === "none" ? "" : v)}>
            <SelectTrigger data-testid={`${testIdPrefix}-exam`}><SelectValue placeholder="Choose the exam" /></SelectTrigger>
            <SelectContent>
              <SelectItem value="none">Not set</SelectItem>
              {EXAM_OPTIONS.map(([v, l]) => <SelectItem key={v} value={v}>{l}</SelectItem>)}
            </SelectContent>
          </Select>
        </div>
        <div>
          <Label>Paper type</Label>
          <Select value={value.paper_type || "none"} onValueChange={(v) => set("paper_type", v === "none" ? "" : v)}>
            <SelectTrigger data-testid={`${testIdPrefix}-type`}><SelectValue placeholder="Choose the type" /></SelectTrigger>
            <SelectContent>
              <SelectItem value="none">Not set</SelectItem>
              {TYPE_OPTIONS.map(([v, l]) => <SelectItem key={v} value={v}>{l}</SelectItem>)}
            </SelectContent>
          </Select>
        </div>
        <div>
          <Label htmlFor={`${testIdPrefix}-opens`}>Opens on (date and time)</Label>
          <Input id={`${testIdPrefix}-opens`} data-testid={`${testIdPrefix}-opens`} type="datetime-local" value={value.starts_local}
            onChange={(e) => set("starts_local", e.target.value)} />
          <div className="text-xs text-muted-foreground mt-1">Leave empty to open it as soon as it is published.</div>
        </div>
        <div>
          <Label htmlFor={`${testIdPrefix}-closes`}>Closes on <span className="font-normal text-muted-foreground">(optional)</span></Label>
          <Input id={`${testIdPrefix}-closes`} data-testid={`${testIdPrefix}-closes`} type="datetime-local" value={value.ends_local}
            onChange={(e) => set("ends_local", e.target.value)} />
          <div className={`text-xs mt-1 ${badRange ? "text-red-600" : "text-muted-foreground"}`}>
            {badRange ? "The closing time must be after the opening time." : "After this, students can't start it (results stay)."}
          </div>
        </div>
      </div>
      <label className="flex items-center justify-between gap-3 rounded-lg border border-border px-3 py-2">
        <span>
          <span className="font-medium">Free for every student</span>
          <span className="block text-xs text-muted-foreground">{freeByType ? "Subjective and sample papers are always free." : "Shows a \"Free\" label on the website and in My tests."}</span>
        </span>
        <Switch checked={value.is_free || freeByType} disabled={freeByType} onCheckedChange={(v) => set("is_free", v)} data-testid={`${testIdPrefix}-free`} />
      </label>
    </div>
  );
}

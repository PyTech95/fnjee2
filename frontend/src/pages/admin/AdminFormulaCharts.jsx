import { useEffect, useState } from "react";
import { Card } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select";
import { api } from "@/lib/api";
import { toast } from "sonner";
import { fileToDataUrl } from "@/components/admin/ImageCropDialog";
import { resolveMediaUrl } from "@/components/QuestionContent";
import { Upload, Trash2, FileText, Loader2 } from "lucide-react";

const SUBJECTS = ["Physics", "Chemistry", "Mathematics", "Biology"];
const EMPTY = { title: "", subject: "Physics", student_class: "11", chapter: "", file: null };

// Formula charts (meeting 15 Dec): upload a picture or PDF per chapter; students and visitors see them free.
export default function AdminFormulaCharts() {
  const [list, setList] = useState(null);
  const [f, setF] = useState(EMPTY);
  const [chapters, setChapters] = useState([]);
  const [busy, setBusy] = useState(false);
  const load = () => api.get("/public/formula-charts").then((r) => setList(r.data));
  useEffect(() => { load(); }, []);
  useEffect(() => {
    api.get("/questions/chapters", { params: { subject: f.subject } })
      .then((r) => setChapters((r.data?.chapters || r.data || []).map((c) => (typeof c === "string" ? c : c.chapter || c.name)).filter(Boolean)))
      .catch(() => setChapters([]));
  }, [f.subject]);

  const upload = async () => {
    if (!f.title.trim()) return toast.error("Give the chart a title");
    if (!f.file) return toast.error("Choose a picture or PDF");
    if (f.file.size > 10 * 1024 * 1024) return toast.error("The file must be under 10 MB");
    setBusy(true);
    try {
      const file = await fileToDataUrl(f.file);
      await api.post("/admin/formula-charts", { title: f.title, subject: f.subject, student_class: f.student_class, chapter: f.chapter, file });
      toast.success("Formula chart added");
      setF({ ...EMPTY, subject: f.subject, student_class: f.student_class });
      load();
    } catch (e) {
      toast.error(e?.response?.data?.detail || "Upload failed");
    } finally { setBusy(false); }
  };
  const remove = async (c) => {
    try { await api.delete(`/admin/formula-charts/${c.id}`); toast.success("Removed"); load(); }
    catch (e) { toast.error(e?.response?.data?.detail || "Couldn't remove it"); }
  };

  return (
    <div data-testid="admin-formula-charts-page" className="space-y-6">
      <div>
        <h1 className="font-display font-bold text-3xl tracking-tight">Formula charts</h1>
        <p className="text-muted-foreground mt-1">Upload one sheet per chapter (picture or PDF). They appear free on the website and in the student app.</p>
      </div>
      <Card className="p-6 space-y-4">
        <div className="grid md:grid-cols-2 gap-4">
          <div><Label htmlFor="fc-title">Title</Label><Input id="fc-title" data-testid="fc-title" value={f.title} onChange={(e) => setF({ ...f, title: e.target.value })} placeholder="e.g. Laws of Motion — all formulas" /></div>
          <div className="grid grid-cols-2 gap-3">
            <div><Label>Subject</Label>
              <Select value={f.subject} onValueChange={(v) => setF({ ...f, subject: v, chapter: "" })}>
                <SelectTrigger data-testid="fc-subject"><SelectValue /></SelectTrigger>
                <SelectContent>{SUBJECTS.map((s) => <SelectItem key={s} value={s}>{s}</SelectItem>)}</SelectContent>
              </Select>
            </div>
            <div><Label>Class</Label>
              <Select value={f.student_class} onValueChange={(v) => setF({ ...f, student_class: v })}>
                <SelectTrigger><SelectValue /></SelectTrigger>
                <SelectContent>
                  <SelectItem value="11">Class XI</SelectItem><SelectItem value="12">Class XII</SelectItem>
                  <SelectItem value="10">Class 10</SelectItem><SelectItem value="9">Class 9</SelectItem>
                </SelectContent>
              </Select>
            </div>
          </div>
          <div><Label htmlFor="fc-ch">Chapter</Label>
            <Input id="fc-ch" list="fc-chapters" value={f.chapter} onChange={(e) => setF({ ...f, chapter: e.target.value })} placeholder="Type or pick a chapter" />
            <datalist id="fc-chapters">{chapters.map((c) => <option key={c} value={c} />)}</datalist>
          </div>
          <div><Label htmlFor="fc-file">Picture or PDF</Label>
            <Input id="fc-file" data-testid="fc-file" type="file" accept="image/png,image/jpeg,image/webp,application/pdf" onChange={(e) => setF({ ...f, file: e.target.files?.[0] || null })} />
          </div>
        </div>
        <Button onClick={upload} disabled={busy} className="rounded-full" data-testid="fc-upload">
          {busy ? <Loader2 className="h-4 w-4 mr-2 animate-spin" /> : <Upload className="h-4 w-4 mr-2" />}Add formula chart
        </Button>
      </Card>

      <Card className="p-6">
        <h2 className="font-display font-semibold text-lg">Uploaded charts {list ? `(${list.length})` : ""}</h2>
        {list === null ? <div className="text-muted-foreground mt-3">Loading…</div> : list.length === 0 ? (
          <div className="text-muted-foreground mt-3">None yet.</div>
        ) : (
          <ul className="mt-4 divide-y divide-border">
            {list.map((c) => (
              <li key={c.id} className="py-3 flex items-center gap-3">
                {c.kind === "image" ? <img src={resolveMediaUrl(c.file_url)} alt="" className="h-12 w-12 rounded object-cover bg-muted" />
                  : <span className="h-12 w-12 rounded bg-muted grid place-items-center"><FileText className="h-5 w-5 text-primary" /></span>}
                <a href={resolveMediaUrl(c.file_url)} target="_blank" rel="noopener noreferrer" className="min-w-0 flex-1 hover:underline">
                  <div className="font-medium truncate">{c.title}</div>
                  <div className="text-xs text-muted-foreground truncate">{[c.subject, c.student_class && `Class ${c.student_class}`, c.chapter].filter(Boolean).join(" · ")}</div>
                </a>
                <Button size="sm" variant="ghost" onClick={() => remove(c)} aria-label={`Remove ${c.title}`}><Trash2 className="h-4 w-4 text-red-500" /></Button>
              </li>
            ))}
          </ul>
        )}
      </Card>
    </div>
  );
}

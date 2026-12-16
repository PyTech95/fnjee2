import { useEffect, useState } from "react";
import { Input } from "@/components/ui/input";
import { Textarea } from "@/components/ui/textarea";
import { Label } from "@/components/ui/label";
import { Button } from "@/components/ui/button";
import { Switch } from "@/components/ui/switch";
import { toast } from "sonner";
import { useImageCrop, fileToDataUrl } from "@/components/admin/ImageCropDialog";
import { resolveMediaUrl } from "@/components/QuestionContent";
import { Camera, Save, Loader2, ExternalLink } from "lucide-react";

const SUBJECTS = ["Physics", "Chemistry", "Mathematics", "Biology"];
const EXAMS = ["NEET", "JEE Main", "JEE Advanced", "Board", "Class 9–10", "Olympiad"];
const CLASSES = ["Class 9", "Class 10", "Class 11", "Class 12", "Dropper"];

// A teacher's public profile (meeting 15 Dec: "every teacher has their own profile").
// Used by the teacher (My profile) and by the admin (Teachers' profiles), who also decides
// whether it is shown on the website.
export default function FacultyProfileForm({ initial, onSave, admin = false }) {
  const [f, setF] = useState(null);
  const [busy, setBusy] = useState(false);
  const [cropImage, cropDialog] = useImageCrop({ title: "Crop the photo", description: "Drag a square around the face, or use the whole picture." });

  useEffect(() => {
    if (!initial) return;
    setF({
      display_name: initial.name || "", headline: initial.headline || "", subjects: initial.subjects || [],
      exams: initial.exams || [], classes: initial.classes || [], qualification: initial.qualification || "",
      experience_years: initial.experience_years_set ?? (initial.teaching_since ? "" : initial.experience_years ?? ""), bio: initial.bio || "",
      website: initial.website || "", teaching_since: initial.teaching_since ?? "", location: initial.location || "",
      achievements: (initial.achievements || []).join("\n"), photo: initial.photo || "",
      show_on_site: !!initial.show_on_site, order: initial.order ?? 100,
    });
  }, [initial]);

  if (!f) return null;
  const upd = (k, v) => setF((x) => ({ ...x, [k]: v }));
  const toggle = (k, v) => upd(k, f[k].includes(v) ? f[k].filter((x) => x !== v) : [...f[k], v]);

  const pickPhoto = async (e) => {
    const file = e.target.files?.[0];
    e.target.value = "";
    if (!file) return;
    if (!/^image\/(png|jpe?g|webp)$/.test(file.type)) return toast.error("Choose a PNG, JPG or WEBP photo");
    const cropped = await cropImage(file);
    if (!cropped) return;
    const url = await fileToDataUrl(cropped);
    if (url.length > 10 * 1024 * 1024) return toast.error("That photo is too large — use one under 7 MB");
    upd("photo", url);
  };

  const save = async () => {
    if (!f.display_name.trim()) return toast.error("Add the name to show on the website");
    if (f.website.trim() && !/^https:\/\/\S+\.\S+/.test(f.website.trim())) return toast.error("The website link must start with https://");
    setBusy(true);
    try {
      const body = {
        display_name: f.display_name, headline: f.headline, subjects: f.subjects, exams: f.exams, classes: f.classes,
        qualification: f.qualification, bio: f.bio,
        experience_years: f.experience_years === "" ? null : Number(f.experience_years),
        website: f.website.trim(), location: f.location,
        teaching_since: f.teaching_since === "" ? null : Number(f.teaching_since),
        achievements: f.achievements.split("\n").map((x) => x.trim()).filter(Boolean),
        photo: f.photo,
      };
      if (admin) { body.show_on_site = f.show_on_site; body.order = Number(f.order) || 100; }
      await onSave(body);
      toast.success("Profile saved");
    } catch (e) {
      toast.error(e?.response?.data?.detail || "Couldn't save the profile");
    } finally { setBusy(false); }
  };

  const chips = (k, opts) => (
    <div className="flex flex-wrap gap-2 mt-2">
      {opts.map((o) => (
        <button key={o} type="button" onClick={() => toggle(k, o)} aria-pressed={f[k].includes(o)}
          className={`rounded-full px-3 py-1.5 text-sm border ${f[k].includes(o) ? "bg-primary text-primary-foreground border-primary" : "border-border hover:border-primary/50"}`}>{o}</button>
      ))}
    </div>
  );

  return (
    <div className="space-y-5" data-testid="faculty-profile-form">
      {cropDialog}
      <div className="flex flex-wrap items-center gap-5">
        {f.photo ? <img src={resolveMediaUrl(f.photo)} alt="" className="h-24 w-24 rounded-full object-cover bg-muted" />
          : <div className="h-24 w-24 rounded-full bg-muted grid place-items-center text-muted-foreground"><Camera className="h-7 w-7" /></div>}
        <div className="flex flex-wrap gap-2">
          <label className="inline-flex">
            <input type="file" accept="image/png,image/jpeg,image/webp" className="sr-only" onChange={pickPhoto} data-testid="faculty-photo-input" />
            <span className="cursor-pointer rounded-full border border-border px-4 py-2 text-sm font-medium hover:border-primary">{f.photo ? "Change photo" : "Add a photo"}</span>
          </label>
          {f.photo && <Button type="button" variant="ghost" className="rounded-full" onClick={() => upd("photo", "")}>Remove photo</Button>}
        </div>
      </div>

      <div className="grid md:grid-cols-2 gap-4">
        <div><Label htmlFor="fp-name">Name on the website</Label><Input id="fp-name" data-testid="faculty-name" value={f.display_name} onChange={(e) => upd("display_name", e.target.value)} placeholder="e.g. Dr. Anita Sharma" /></div>
        <div><Label htmlFor="fp-head">One line about you</Label><Input id="fp-head" data-testid="faculty-headline" value={f.headline} onChange={(e) => upd("headline", e.target.value)} placeholder="e.g. Physics for NEET and JEE, 12 years in Kota" maxLength={160} /></div>
        <div><Label htmlFor="fp-q">Qualification</Label><Input id="fp-q" value={f.qualification} onChange={(e) => upd("qualification", e.target.value)} placeholder="e.g. M.Sc. Physics, IIT Delhi" /></div>
        <div className="grid grid-cols-2 gap-3">
          <div><Label htmlFor="fp-since">Teaching since (year)</Label><Input id="fp-since" type="number" min="1951" max={new Date().getFullYear()} placeholder="e.g. 2007" value={f.teaching_since} onChange={(e) => upd("teaching_since", e.target.value)} /></div>
          <div><Label htmlFor="fp-x">Years of teaching</Label><Input id="fp-x" type="number" min="0" max="60" disabled={f.teaching_since !== ""} placeholder={f.teaching_since !== "" ? "worked out" : ""} value={f.teaching_since !== "" ? "" : f.experience_years} onChange={(e) => upd("experience_years", e.target.value)} /></div>
        </div>
        <div><Label htmlFor="fp-loc">Teaches from</Label><Input id="fp-loc" value={f.location} onChange={(e) => upd("location", e.target.value)} placeholder="e.g. Patna · live online across India" /></div>
        <div><Label htmlFor="fp-web">Own website <span className="font-normal text-muted-foreground">(optional)</span></Label><Input id="fp-web" data-testid="faculty-website" value={f.website} onChange={(e) => upd("website", e.target.value)} placeholder="https://" inputMode="url" /></div>
      </div>
      <div><Label>Subjects</Label>{chips("subjects", SUBJECTS)}</div>
      <div><Label>Exams</Label>{chips("exams", EXAMS)}</div>
      <div><Label>Classes</Label>{chips("classes", CLASSES)}</div>
      <div><Label htmlFor="fp-bio">About you</Label><Textarea id="fp-bio" data-testid="faculty-bio" rows={6} value={f.bio} onChange={(e) => upd("bio", e.target.value)} placeholder="How you teach, what students can expect from your classes and papers." /></div>
      <div><Label htmlFor="fp-ach">Highlights <span className="font-normal text-muted-foreground">(one per line)</span></Label><Textarea id="fp-ach" rows={3} value={f.achievements} onChange={(e) => upd("achievements", e.target.value)} placeholder={"e.g. Wrote the FNJEE Physics formula charts\nTaught 3,000+ NEET students"} /></div>

      {admin && (
        <div className="grid md:grid-cols-2 gap-4 rounded-xl border border-border p-4">
          <label className="flex items-center justify-between gap-3">
            <span><span className="font-medium">Show on the website</span><span className="block text-xs text-muted-foreground">Appears on the Teachers page and the home page.</span></span>
            <Switch checked={f.show_on_site} onCheckedChange={(v) => upd("show_on_site", v)} data-testid="faculty-show" />
          </label>
          <div><Label htmlFor="fp-o">Position on the Teachers page</Label><Input id="fp-o" type="number" value={f.order} onChange={(e) => upd("order", e.target.value)} /><div className="text-xs text-muted-foreground mt-1">Smaller numbers come first.</div></div>
        </div>
      )}

      <div className="flex flex-wrap items-center gap-3">
        {!admin && (
          <span className="text-sm text-muted-foreground order-last basis-full">
            {initial?.show_on_site ? "Your profile is live on the website." : "Your profile appears on the website once the admin turns it on."}
          </span>
        )}
        <Button type="button" onClick={save} disabled={busy} className="rounded-full" data-testid="faculty-save">
          {busy ? <Loader2 className="h-4 w-4 mr-2 animate-spin" /> : <Save className="h-4 w-4 mr-2" />}Save profile
        </Button>
        {initial?.slug && initial.show_on_site && (
          <a href={`/teachers/${initial.slug}`} target="_blank" rel="noopener noreferrer" className="text-sm font-medium text-primary inline-flex items-center gap-1">
            See it on the website <ExternalLink className="h-3.5 w-3.5" />
          </a>
        )}
      </div>
    </div>
  );
}

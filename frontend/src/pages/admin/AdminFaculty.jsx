import { useEffect, useState } from "react";
import { Card } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Dialog, DialogContent, DialogHeader, DialogTitle, DialogDescription } from "@/components/ui/dialog";
import { api } from "@/lib/api";
import { resolveMediaUrl } from "@/components/QuestionContent";
import FacultyProfileForm from "@/components/FacultyProfileForm";
import { Pencil } from "lucide-react";

// Admin: every teacher's public profile, and whether it shows on the website (meeting 15 Dec).
// Teacher accounts themselves are created on the Teachers page.
export default function AdminFaculty() {
  const [list, setList] = useState(null);
  const [edit, setEdit] = useState(null);
  const load = () => api.get("/admin/faculty").then((r) => setList(r.data));
  useEffect(() => { load(); }, []);

  return (
    <div data-testid="admin-faculty-page" className="space-y-6">
      <div>
        <h1 className="font-display font-bold text-3xl tracking-tight">Teachers on the website</h1>
        <p className="text-muted-foreground mt-1">Teachers with a login fill in their own profile (Teacher panel → My profile). Check it, add a photo if needed, then turn on "Show on the website".</p>
      </div>
      {list === null ? <div className="text-muted-foreground">Loading…</div> : list.length === 0 ? (
        <Card className="p-6 text-muted-foreground">No teacher accounts yet. Create one on the Teachers page first.</Card>
      ) : (
        <div className="grid md:grid-cols-2 xl:grid-cols-3 gap-4">
          {list.map((t) => (
            <Card key={t.id} className="p-5 flex gap-4" data-testid={`faculty-row-${t.id}`}>
              {t.photo ? <img src={resolveMediaUrl(t.photo)} alt="" className="h-16 w-16 rounded-full object-cover bg-muted shrink-0" />
                : <div className="h-16 w-16 rounded-full bg-muted grid place-items-center font-semibold shrink-0">{(t.name || "?").slice(0, 1)}</div>}
              <div className="min-w-0 flex-1">
                <div className="font-semibold truncate">{t.name}</div>
                <div className="text-xs text-muted-foreground truncate">{t.has_login ? t.email : "Website profile — no login account"}</div>
                <div className="text-sm mt-1 truncate">{t.headline || t.subjects.join(", ") || <span className="text-muted-foreground">Profile not filled in yet</span>}</div>
                <div className="mt-3 flex items-center gap-2">
                  {t.show_on_site ? <Badge className="rounded-full bg-emerald-600">On the website</Badge> : <Badge variant="secondary" className="rounded-full">Hidden</Badge>}
                  <Button size="sm" variant="outline" className="rounded-full ml-auto" onClick={() => setEdit(t)} data-testid={`faculty-edit-${t.id}`}><Pencil className="h-3.5 w-3.5 mr-1.5" />Edit</Button>
                </div>
              </div>
            </Card>
          ))}
        </div>
      )}
      <Dialog open={!!edit} onOpenChange={(o) => { if (!o) setEdit(null); }}>
        <DialogContent className="max-w-3xl w-[calc(100%-1.5rem)] max-h-[90vh] overflow-y-auto">
          <DialogHeader>
            <DialogTitle>{edit?.name}</DialogTitle>
            <DialogDescription>{edit?.has_login ? `Public profile for ${edit?.email}` : "Website profile (this teacher has no login account)"}</DialogDescription>
          </DialogHeader>
          {edit && <FacultyProfileForm admin initial={edit} onSave={async (body) => {
            const r = await api.put(`/admin/faculty/${edit.id}`, body);
            setEdit(r.data); load();
          }} />}
        </DialogContent>
      </Dialog>
    </div>
  );
}

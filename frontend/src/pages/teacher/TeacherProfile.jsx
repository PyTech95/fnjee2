import { useEffect, useState } from "react";
import { Card } from "@/components/ui/card";
import { api } from "@/lib/api";
import FacultyProfileForm from "@/components/FacultyProfileForm";

// The teacher writes their own public profile (meeting 15 Dec).
export default function TeacherProfile() {
  const [p, setP] = useState(null);
  useEffect(() => { api.get("/teacher/profile").then((r) => setP(r.data)); }, []);
  return (
    <div data-testid="teacher-profile-page" className="space-y-6 max-w-3xl">
      <div>
        <h1 className="font-display font-bold text-3xl tracking-tight">My profile</h1>
        <p className="text-muted-foreground mt-1">This is what students and parents see about you on the FNJEE website.</p>
      </div>
      <Card className="p-6">
        {p ? <FacultyProfileForm initial={p} onSave={async (body) => { const r = await api.put("/teacher/profile", body); setP(r.data); }} />
          : <div className="text-muted-foreground">Loading your profile…</div>}
      </Card>
    </div>
  );
}

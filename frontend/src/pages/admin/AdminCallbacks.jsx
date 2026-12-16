import { useEffect, useState } from "react";
import { Card } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select";
import { api } from "@/lib/api";
import { toast } from "sonner";
import { Phone, MessageCircle } from "lucide-react";

const LABEL = { new: "New", called: "Called", closed: "Closed" };
const when = (iso) => new Date(iso).toLocaleString("en-IN", { timeZone: "Asia/Kolkata", day: "numeric", month: "short", hour: "numeric", minute: "2-digit" });

// "Request a call back" forms sent from the website's home page.
export default function AdminCallbacks() {
  const [rows, setRows] = useState(null);
  const load = () => api.get("/admin/callbacks").then((r) => setRows(r.data)).catch(() => setRows([]));
  useEffect(() => { load(); }, []);
  const setStatus = async (id, status) => {
    try { await api.put(`/admin/callbacks/${id}`, { status }); setRows((l) => l.map((r) => (r.id === id ? { ...r, status } : r))); }
    catch (e) { toast.error(e?.response?.data?.detail || "Couldn't update"); }
  };
  const fresh = (rows || []).filter((r) => r.status === "new").length;
  return (
    <div data-testid="admin-callbacks-page" className="space-y-6">
      <div>
        <h1 className="font-display font-bold text-3xl tracking-tight">Website enquiries</h1>
        <p className="text-muted-foreground mt-1">Students and parents who asked for a call back on the website.{rows ? ` ${fresh} new.` : ""}</p>
      </div>
      {rows === null ? <div className="text-muted-foreground">Loading…</div> : rows.length === 0 ? (
        <Card className="p-6 text-muted-foreground">No enquiries yet. They appear here when someone fills in "Request a call back" on the home page.</Card>
      ) : (
        <div className="grid md:grid-cols-2 xl:grid-cols-3 gap-4">
          {rows.map((r) => (
            <Card key={r.id} className="p-5" data-testid={`callback-${r.id}`}>
              <div className="flex items-start justify-between gap-3">
                <div className="min-w-0">
                  <div className="font-semibold truncate">{r.name}</div>
                  <div className="text-xs text-muted-foreground">{when(r.created_at)}</div>
                </div>
                {r.status === "new" ? <Badge className="rounded-full bg-amber-500">New</Badge> : <Badge variant="secondary" className="rounded-full">{LABEL[r.status]}</Badge>}
              </div>
              <div className="mt-2 text-sm text-muted-foreground">{[r.student_class, r.exam].filter(Boolean).join(" · ") || "Class and exam not given"}</div>
              {r.message && <div className="mt-1 text-sm">{r.message}</div>}
              <div className="mt-4 flex flex-wrap items-center gap-2">
                <a href={`tel:+91${r.phone}`} className="inline-flex items-center gap-1.5 rounded-full border border-border px-3 py-1.5 text-sm font-medium hover:border-primary"><Phone className="h-3.5 w-3.5" />{r.phone}</a>
                <a href={`https://wa.me/91${r.phone}`} target="_blank" rel="noopener noreferrer" className="inline-flex items-center gap-1.5 rounded-full border border-emerald-300 bg-emerald-50 px-3 py-1.5 text-sm font-medium text-emerald-800"><MessageCircle className="h-3.5 w-3.5" />WhatsApp</a>
                <div className="ml-auto w-[120px]">
                  <Select value={r.status} onValueChange={(v) => setStatus(r.id, v)}>
                    <SelectTrigger className="h-8" aria-label="Status"><SelectValue /></SelectTrigger>
                    <SelectContent>{Object.entries(LABEL).map(([v, l]) => <SelectItem key={v} value={v}>{l}</SelectItem>)}</SelectContent>
                  </Select>
                </div>
              </div>
            </Card>
          ))}
        </div>
      )}
    </div>
  );
}

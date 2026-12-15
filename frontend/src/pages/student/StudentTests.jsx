import { useEffect, useState } from "react";
import { testsApi, attemptsApi } from "@/lib/api";
import { Card } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Link } from "react-router-dom";
import { Clock, BookOpen, CheckCircle2, CalendarClock } from "lucide-react";
import { useAuth } from "@/contexts/AuthContext";
import { EXAMS, PAPER_TYPES, examsForTarget, paperExam, paperType, paperFree, fmtWhen } from "@/lib/site";

const opensLater = (t) => t.starts_at && new Date(t.starts_at).getTime() > Date.now();

const SYSTEM_TYPES = ["dpp", "drill", "parent_custom", "personal", "practice", "pyq", "wrong_retest", "teacher_paper"];
const closedNow = (t) => t.ends_at && new Date(t.ends_at).getTime() <= Date.now();

// My tests (meeting 15 Dec): papers for the student's own exam (NEET or JEE) first, grouped as
// free demo, full-length, part-wise, free subjective / sample papers, then tests given to them and practice.
export default function StudentTests() {
  const { user } = useAuth();
  const [tests, setTests] = useState(null);
  const [attempts, setAttempts] = useState([]);
  const mine = examsForTarget(user?.exam_target);
  const [scope, setScope] = useState("mine");

  useEffect(() => {
    testsApi.list().then(setTests);
    attemptsApi.list().then(setAttempts);
  }, []);

  const submitted = attempts.filter(a => a.status === "submitted");
  const byTest = {};
  submitted.forEach(a => { (byTest[a.test_id] = byTest[a.test_id] || []).push(a); });
  Object.values(byTest).forEach(l => l.sort((x, y) => (x.submitted_at || "").localeCompare(y.submitted_at || "")));

  const all = tests || [];
  const isPaper = (t) => !SYSTEM_TYPES.includes(t.exam_type) && !(t.assigned_to || []).length;
  const inScope = (t) => scope === "all" || !mine.length || mine.includes(paperExam(t)) || !paperExam(t);
  const papers = all.filter((t) => isPaper(t) && inScope(t));
  const groups = [
    { id: "demo", title: "Free demo test", list: papers.filter((t) => t.is_demo) },
    { id: "full", title: "Full-length papers", list: papers.filter((t) => !t.is_demo && paperType(t) === "full_length") },
    { id: "part", title: "Part-wise papers", list: papers.filter((t) => !t.is_demo && paperType(t) === "part_wise") },
    { id: "free", title: "Subjective and sample papers", list: papers.filter((t) => !t.is_demo && ["subjective", "sample"].includes(paperType(t))) },
    { id: "given", title: "Given to you", list: all.filter((t) => (t.assigned_to || []).includes(user?.id) && !SYSTEM_TYPES.includes(t.exam_type)) },
    { id: "practice", title: "Your practice, DPPs and parent tests", list: all.filter((t) => SYSTEM_TYPES.includes(t.exam_type)) },
  ].filter((g) => g.list.length);
  const examNames = mine.length ? mine.map((m) => EXAMS.find((e) => e.id === m)?.label || m).join(" + ") : "";

  return (
    <div data-testid="student-tests-page" className="space-y-8">
      <div className="flex flex-wrap items-end justify-between gap-4">
        <div>
          <h1 className="font-display font-bold text-3xl tracking-tight">My tests</h1>
          <p className="text-muted-foreground mt-1">{examNames ? `Papers for ${examNames}. ` : ""}Each paper opens at the date and time shown.</p>
        </div>
        {mine.length > 0 && (
          <div className="inline-flex rounded-full border border-border p-1" role="group" aria-label="Which papers">
            {[["mine", `My exam${mine.length > 1 ? "s" : ""}`], ["all", "All exams"]].map(([v, l]) => (
              <button key={v} type="button" onClick={() => setScope(v)} aria-pressed={scope === v} data-testid={`tests-scope-${v}`}
                className={`rounded-full px-4 py-1.5 text-sm font-medium ${scope === v ? "bg-primary text-primary-foreground" : "text-muted-foreground"}`}>{l}</button>
            ))}
          </div>
        )}
      </div>

      {tests === null ? <div className="text-muted-foreground">Loading your tests…</div> : groups.length === 0 ? (
        <div className="text-muted-foreground">No tests yet. New papers appear here as soon as they are scheduled.</div>
      ) : groups.map((g) => (
        <section key={g.id} data-testid={`tests-group-${g.id}`}>
          <h2 className="font-display font-semibold text-xl mb-3">{g.title} <span className="text-muted-foreground font-normal text-base">({g.list.length})</span></h2>
          <div className="grid md:grid-cols-2 gap-4">
            {g.list.map((t) => <TestCard key={t.id} t={t} list={byTest[t.id] || []} />)}
          </div>
        </section>
      ))}
    </div>
  );
}

function TestCard({ t, list }) {
  const past = list.length > 0;
  const original = list[0];
  const best = list.reduce((m, a) => (a.score > (m?.score ?? -1) ? a : m), list[0]);
  const improved = list.length > 1 && best.score > original.score;
  const exam = paperExam(t);
  return (
    <Card className="en-card p-5" data-testid={`test-card-${t.id}`}>
      <div className="min-w-0">
        <div className="flex flex-wrap items-center gap-2 mb-2">
          {exam && <Badge variant="secondary" className="rounded-full">{exam}</Badge>}
          <Badge variant="outline" className="rounded-full">{SYSTEM_TYPES.includes(t.exam_type) ? t.exam_type.replace("_", " ") : PAPER_TYPES[paperType(t)]}</Badge>
          {paperFree(t) && <Badge className="rounded-full bg-amber-100 text-amber-800 border border-amber-200 hover:bg-amber-100" data-testid={`free-${t.id}`}>Free</Badge>}
          {t.created_by_role === "parent" && <Badge className="rounded-full bg-accent/15 text-accent border-accent/30" variant="outline">Parent-assigned</Badge>}
        </div>
        <div className="font-display font-semibold text-lg">{t.title}</div>
        <div className="text-sm text-muted-foreground line-clamp-2 mt-1">{t.description}</div>
        <TestContent content={t.content} testId={t.id} />
        <div className="flex flex-wrap gap-3 text-xs text-muted-foreground mt-3">
          <span className="flex items-center gap-1"><Clock className="h-3.5 w-3.5" /> {t.duration_minutes} min</span>
          <span className="flex items-center gap-1"><BookOpen className="h-3.5 w-3.5" /> {t.question_ids?.length} qs</span>
          <span>Total: {t.total_marks} marks</span>
          {t.ends_at && !closedNow(t) && <span>Closes {fmtWhen(t.ends_at)}</span>}
        </div>
      </div>
      <div className="mt-4 flex flex-wrap items-center justify-between gap-2">
        {past ? (
          <>
            <div className="text-sm">
              <div className="text-muted-foreground">Original</div>
              <div className="font-semibold">{original.score} / {original.total_marks}</div>
              {list.length > 1 && (
                <div className="mt-1 text-xs" data-testid={`best-score-${t.id}`}>
                  <span className="text-muted-foreground">Best of {list.length}: </span>
                  <span className={improved ? "font-semibold text-emerald-600" : "font-semibold"}>{best.score} / {best.total_marks}</span>
                  {improved && <span className="text-emerald-600 ml-1">▲ +{best.score - original.score}</span>}
                </div>
              )}
            </div>
            <div className="flex flex-wrap gap-2">
              <Link to={`/student/results/${best.id}`}><Button data-testid={`view-result-${t.id}`} variant="outline" className="rounded-full"><CheckCircle2 className="h-4 w-4 mr-2" />Result</Button></Link>
              {!closedNow(t) && <Link to={`/student/cbt/${t.id}?retake=1`}><Button data-testid={`retake-${t.id}`} className="rounded-full">Retake</Button></Link>}
            </div>
          </>
        ) : opensLater(t) ? (
          <div className="ml-auto flex items-center gap-2 text-sm" data-testid={`opens-${t.id}`}>
            <span className="text-muted-foreground flex items-center gap-1"><CalendarClock className="h-4 w-4" /> Opens {fmtWhen(t.starts_at)}</span>
            <Button disabled className="rounded-full">Start Test</Button>
          </div>
        ) : closedNow(t) ? (
          <div className="ml-auto text-sm text-muted-foreground" data-testid={`closed-${t.id}`}>Closed on {fmtWhen(t.ends_at)}</div>
        ) : (
          <div className="ml-auto flex gap-2">
            <Link to={`/student/cbt/${t.id}`}><Button data-testid={`cbt-test-${t.id}`} className="rounded-full">Start Test</Button></Link>
          </div>
        )}
      </div>
    </Card>
  );
}

// Subject + chapter chips so a student knows what a drill / retest / DPP covers.
const SUBJECT_TONE = {
  Physics: "bg-sky-500/10 text-sky-700 dark:text-sky-300",
  Chemistry: "bg-amber-500/10 text-amber-700 dark:text-amber-300",
  Biology: "bg-emerald-500/10 text-emerald-700 dark:text-emerald-300",
  Mathematics: "bg-violet-500/10 text-violet-700 dark:text-violet-300",
};
function TestContent({ content, testId }) {
  if (!content || (!content.subjects?.length && !content.chapters?.length)) return null;
  const chapters = content.chapters || [];
  const more = Math.max(0, (content.chapter_count || chapters.length) - 2);
  return (
    <div className="mt-2 flex flex-wrap gap-1.5" data-testid={`test-content-${testId}`}>
      {(content.subjects || []).map((s) => (
        <span key={s} className={`rounded-full px-2.5 py-0.5 text-[11px] font-semibold ${SUBJECT_TONE[s] || "bg-muted text-foreground"}`}>{s}</span>
      ))}
      {chapters.slice(0, 2).map((c) => (
        <span key={c} className="rounded-full border px-2.5 py-0.5 text-[11px] text-muted-foreground max-w-[220px] truncate" title={c}>{c}</span>
      ))}
      {more > 0 && <span className="rounded-full border px-2 py-0.5 text-[11px] text-muted-foreground">+{more} chapters</span>}
    </div>
  );
}

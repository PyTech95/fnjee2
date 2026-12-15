import { useEffect, useMemo, useState } from "react";
import { Link } from "react-router-dom";
import { Accordion, AccordionItem, AccordionTrigger, AccordionContent } from "@/components/ui/accordion";
import { useSEO } from "@/lib/useSEO";
import { api } from "@/lib/api";
import { CONTACT, EXAMS, PAPER_TYPES, examSlug, examYear, fmtWhen, fmtTime, dayNum, monShort } from "@/lib/site";
import CbtPaletteArt from "@/components/site/CbtPaletteArt";
import DppGrid from "@/components/site/DppGrid";
import { Phone, Mail, MessageCircle, CalendarClock, Clock, UserRound } from "lucide-react";
import { resolveMediaUrl } from "@/components/QuestionContent";

const FAQS = [
  { q: "Is the test screen the same as the real exam?", a: "Yes. Every paper runs on the NTA-style computer-based-test screen: the same question palette, Save & Next, Mark for review, timer and negative marking. Practising on it means the real exam feels familiar." },
  { q: "When do the papers open?", a: "Each full-length and part-wise paper has a date and time set by our teachers. You can see the schedule on the Test papers page; a paper opens at its time and you write it within the time limit." },
  { q: "What can I do for free?", a: "The demo test for NEET or JEE, today's DPP, sample papers, Board subjective papers and formula charts are free for every student." },
  { q: "Who makes the papers?", a: "Our teachers set and check the papers and solutions. Each teacher has a profile on the Teachers page that shows what they teach." },
  { q: "Can I use FNJEE with my coaching or school?", a: "Yes. Most students use FNJEE for timed practice and full-length papers alongside their classes." },
];

const CLASS_TILES = [
  { c: "Class 9", title: "Class 9–10", line: "Pre-Foundation batch: Science and Maths with early NEET / JEE practice." },
  { c: "Class 11", title: "Class 11", line: "Two-year batches that build the full NEET or JEE syllabus." },
  { c: "Class 12", title: "Class 12", line: "One-year batches, full-length papers and revision for this year's exam." },
  { c: "Dropper", title: "Droppers", line: "Full-syllabus papers on a fixed schedule, with analysis after each one." },
];

const demoHref = (exam) => (exam === "NEET" ? "/demo?exam=NEET" : exam.startsWith("JEE") ? "/demo?exam=JEE" : null);

export default function MarketingHome() {
  const y1 = examYear(1);
  useSEO({
    title: `FNJEE.com — NEET & JEE ${y1} CBT Test Papers and Teachers`,
    description: "Full-length and part-wise NEET, JEE Main and JEE Advanced test papers on the real computer-based-test screen, on a fixed schedule — plus free demo tests, DPPs, sample papers and formula charts.",
    canonical: "https://fnjee.com/",
    ogImage: "https://fnjee.com/og-image.jpg",
    jsonLd: [
      { "@context": "https://schema.org", "@type": "Organization", name: "FNJEE.com", url: "https://fnjee.com/",
        logo: "https://fnjee.com/icon-512.png", email: CONTACT.email, telephone: CONTACT.phone.replace(/\s/g, ""),
        description: "Computer-based test papers and teachers for NEET and JEE aspirants." },
      { "@context": "https://schema.org", "@type": "FAQPage",
        mainEntity: FAQS.map((f) => ({ "@type": "Question", name: f.q, acceptedAnswer: { "@type": "Answer", text: f.a } })) },
    ],
  });

  const [exam, setExam] = useState("NEET");
  const [papers, setPapers] = useState(null);
  const [stats, setStats] = useState(null);
  const [faculty, setFaculty] = useState(null);

  useEffect(() => {
    api.get("/public/papers").then((r) => setPapers(r.data)).catch(() => setPapers([]));
    api.get("/public/stats").then((r) => setStats(r.data)).catch(() => {});
    api.get("/public/faculty").then((r) => setFaculty(r.data)).catch(() => setFaculty([]));
  }, []);

  const forExam = useMemo(() => (papers || []).filter((p) => p.exam === exam && !p.demo), [papers, exam]);
  const nextUp = forExam.find((p) => p.status === "upcoming");
  const openCount = forExam.filter((p) => p.status === "open").length;
  const examLabel = EXAMS.find((e) => e.id === exam)?.label || exam;
  const schedule = (papers || []).filter((p) => p.status !== "closed" && !p.demo).slice(0, 6);

  return (
    <div data-testid="marketing-home">
      {/* ===== Hero: pick your exam, see the exam screen ===== */}
      <section className="bg-[linear-gradient(180deg,#F3F7FD_0%,#ffffff_100%)]">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 pt-12 pb-16 lg:pt-20 lg:pb-24 grid lg:grid-cols-[1fr_1.05fr] gap-12 lg:gap-16 items-center">
          <div>
            <h1 className="font-extrabold text-[2.6rem] leading-[1.02] sm:text-[3.4rem] lg:text-[4.1rem]" data-testid="hero-title">
              Sit the real exam before the real exam.
            </h1>
            <p className="mt-6 text-lg sm:text-xl leading-relaxed max-w-xl">
              Full-length and part-wise test papers for NEET and JEE on the NTA computer-based-test screen — on fixed dates, with solutions from our teachers.
            </p>

            <div className="mt-8">
              <div className="text-[15px] font-semibold text-[var(--ink)]" id="exam-picker-label">I'm preparing for</div>
              <div role="tablist" aria-labelledby="exam-picker-label" className="mt-2 flex flex-wrap gap-2" data-testid="hero-exam-picker">
                {EXAMS.map((e) => (
                  <button key={e.id} role="tab" aria-selected={exam === e.id} type="button" onClick={() => setExam(e.id)}
                    data-testid={`hero-exam-${examSlug(e.id)}`}
                    className={`rounded-xl px-4 py-2.5 text-[16px] font-semibold border transition-colors ${exam === e.id ? "bg-[var(--ink)] border-[var(--ink)] text-white" : "bg-white border-[var(--line)] text-[var(--ink)] hover:border-[var(--blue)]"}`}>
                    {e.label}
                  </button>
                ))}
              </div>
              <p className="mt-4 text-[16px] min-h-[1.6em]" data-testid="hero-next-paper" aria-live="polite">
                {papers === null ? " " : nextUp ? (
                  <>Next {examLabel} paper: <b className="text-[var(--ink)]">{nextUp.title}</b>, {fmtWhen(nextUp.starts_at)}</>
                ) : openCount ? (
                  <><b className="text-[var(--ink)]">{openCount} {examLabel} {openCount === 1 ? "paper is" : "papers are"} open</b> — start any time.</>
                ) : (
                  <>New {examLabel} papers are being scheduled. Start with the free demo.</>
                )}
              </p>
              <div className="mt-5 flex flex-wrap gap-3">
                {demoHref(exam) ? (
                  <Link to={demoHref(exam)} data-testid="hero-demo-btn" className="mkt-btn-primary px-6 py-3.5 text-[17px] font-semibold">Take the free {exam === "NEET" ? "NEET" : "JEE"} demo test</Link>
                ) : (
                  <Link to={`/test-papers?exam=${examSlug(exam)}`} className="mkt-btn-primary px-6 py-3.5 text-[17px] font-semibold">See {examLabel} papers</Link>
                )}
                <Link to={`/test-papers?exam=${examSlug(exam)}`} data-testid="hero-papers-btn" className="mkt-btn-quiet px-6 py-3.5 text-[17px] font-semibold">
                  {demoHref(exam) ? `See all ${examLabel} papers` : "See the test schedule"}
                </Link>
              </div>
            </div>
          </div>

          <CbtPaletteArt exam={exam} />
        </div>
      </section>

      {/* ===== Real numbers ===== */}
      {stats && stats.questions > 0 && (
        <section className="border-y border-[var(--line)]" data-testid="home-stats">
          <div className="max-w-7xl mx-auto px-4 sm:px-6 py-6 flex flex-wrap items-baseline gap-x-10 gap-y-3">
            <div><span className="font-display font-bold text-3xl text-[var(--ink)] tabular-nums">{stats.questions.toLocaleString("en-IN")}</span> <span className="ml-1">questions with solutions</span></div>
            {Object.entries(stats.by_subject || {}).filter(([, n]) => n > 0).map(([s, n]) => (
              <div key={s}><span className="font-semibold text-[var(--ink)] tabular-nums">{n.toLocaleString("en-IN")}</span> <span className="text-[var(--muted)]">{s}</span></div>
            ))}
            {stats.papers > 0 && <div><span className="font-semibold text-[var(--ink)] tabular-nums">{stats.papers}</span> <span className="text-[var(--muted)]">test papers</span></div>}
          </div>
        </section>
      )}

      {/* ===== The two parts ===== */}
      <section className="max-w-7xl mx-auto px-4 sm:px-6 py-16 lg:py-24">
        <h2 className="font-bold text-3xl sm:text-[2.6rem] leading-tight max-w-2xl">FNJEE has two parts: test papers to practise on, and the teachers who make them.</h2>
        <div className="mt-10 grid lg:grid-cols-2 gap-5">
          <div className="rounded-3xl bg-[var(--ink)] text-white p-7 sm:p-9" data-testid="part-test-papers">
            <h3 className="font-bold text-2xl sm:text-3xl !text-white">Test papers</h3>
            <p className="mt-2 text-white/75 max-w-md">Every paper opens on a set date and time and runs on the real exam screen. Results and solutions come straight after.</p>
            <dl className="mt-7 divide-y divide-white/15 border-y border-white/15">
              {[["NEET", "neet"], ["JEE Main", "jee-main"], ["JEE Advanced", "jee-advanced"]].map(([name, slug]) => (
                <div key={slug} className="py-3.5 flex flex-wrap items-center gap-x-4 gap-y-2">
                  <dt className="w-36 font-semibold text-[17px]">{name}</dt>
                  <dd className="flex flex-wrap gap-2">
                    <Link to={`/test-papers?exam=${slug}&type=full_length`} className="rounded-lg bg-white/10 hover:bg-white/20 px-3 py-1.5 text-[15px] font-medium">Full-length</Link>
                    <Link to={`/test-papers?exam=${slug}&type=part_wise`} className="rounded-lg bg-white/10 hover:bg-white/20 px-3 py-1.5 text-[15px] font-medium">Part-wise</Link>
                  </dd>
                </div>
              ))}
              <div className="py-3.5 flex flex-wrap items-center gap-x-4 gap-y-2">
                <dt className="w-36 font-semibold text-[17px]">Class 9–10, Boards</dt>
                <dd className="flex flex-wrap gap-2">
                  <Link to="/test-papers?exam=foundation" className="rounded-lg bg-white/10 hover:bg-white/20 px-3 py-1.5 text-[15px] font-medium">Pre-Foundation</Link>
                  <Link to="/test-papers?exam=board&type=subjective" className="rounded-lg bg-white/10 hover:bg-white/20 px-3 py-1.5 text-[15px] font-medium">Subjective papers</Link>
                </dd>
              </div>
            </dl>
            <Link to="/test-papers" className="mt-7 inline-flex rounded-xl bg-white text-[var(--ink)] px-5 py-3 font-semibold hover:bg-[var(--mist)]">See the test schedule</Link>
          </div>

          <div className="rounded-3xl bg-[var(--mist)] p-7 sm:p-9 flex flex-col" data-testid="part-teachers">
            <h3 className="font-bold text-2xl sm:text-3xl">Teachers</h3>
            <p className="mt-2 max-w-md">Each teacher has their own profile: the subjects and classes they teach, their experience, and how to learn with them.</p>
            <div className="mt-7 flex-1">
              {faculty && faculty.length > 0 ? (
                <ul className="grid gap-3">
                  {faculty.slice(0, 3).map((t) => (
                    <li key={t.id}>
                      <Link to={`/teachers/${t.slug}`} className="flex items-center gap-4 rounded-2xl bg-white p-3 border border-transparent hover:border-[var(--blue)]">
                        <Avatar t={t} size="h-14 w-14" />
                        <span className="min-w-0">
                          <span className="block font-semibold text-[17px] text-[var(--ink)]">{t.name}
                            <span className="ml-2 font-normal text-[14px] text-[var(--muted)]">{t.subjects.join(", ")}</span></span>
                          {t.headline && <span className="block text-[15px] leading-snug">{t.headline}</span>}
                        </span>
                      </Link>
                    </li>
                  ))}
                </ul>
              ) : (
                <div className="rounded-2xl border border-dashed border-[#b9c9e3] bg-white/60 p-5 text-[16px]">
                  Teacher profiles are being added. Each one will show the teacher's subjects, classes and experience.
                </div>
              )}
            </div>
            <Link to="/teachers" className="mt-7 self-start mkt-btn-primary px-5 py-3 font-semibold">Meet the teachers</Link>
          </div>
        </div>
      </section>

      {/* ===== Schedule ===== */}
      <section className="bg-[#F7FAFE] border-y border-[var(--line)]">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 py-16 lg:py-20">
          <div className="flex flex-wrap items-end justify-between gap-4">
            <div>
              <h2 className="font-bold text-3xl sm:text-4xl">Test schedule</h2>
              <p className="mt-2 max-w-xl">Papers open at the time shown (Indian time). Sign in a few minutes early.</p>
            </div>
            <Link to="/test-papers" className="font-semibold text-[var(--blue)] mkt-link">All papers</Link>
          </div>
          <div className="mt-8" data-testid="home-schedule">
            {papers === null ? (
              <div className="h-24" />
            ) : schedule.length === 0 ? (
              <div className="rounded-2xl border border-[var(--line)] bg-white p-6">
                The next papers will appear here as soon as they are scheduled. Meanwhile, try the <Link to="/demo" className="text-[var(--blue)] font-semibold mkt-link">free demo test</Link>.
              </div>
            ) : (
              <ul className="divide-y divide-[var(--line)] rounded-2xl border border-[var(--line)] bg-white overflow-hidden">
                {schedule.map((p) => <ScheduleRow key={p.id} p={p} />)}
              </ul>
            )}
          </div>
        </div>
      </section>

      {/* ===== Free ===== */}
      <section className="max-w-7xl mx-auto px-4 sm:px-6 py-16 lg:py-24">
        <h2 className="font-bold text-3xl sm:text-4xl">Free for every student</h2>
        <div className="mt-10 grid lg:grid-cols-[1.35fr_1fr] gap-10 items-start">
          <div id="dpp">
            <h3 className="font-bold text-xl">Today's DPP</h3>
            <p className="mt-1 mb-4">Daily practice problems. Pick a subject and class; a fresh set is ready each day.</p>
            <DppGrid hrefFor={(s, c) => `/signup?next=${encodeURIComponent(`/student/dpp?subject=${s}&class=${c}`)}`} testId="home-dpp-grid" />
          </div>
          <ul className="divide-y divide-[var(--line)] border-y border-[var(--line)]">
            {[
              { to: "/demo?exam=NEET", t: "NEET demo test", d: "Physics, Chemistry and Biology on the exam screen." },
              { to: "/demo?exam=JEE", t: "JEE demo test", d: "Physics, Chemistry and Maths, with numerical questions." },
              { to: "/test-papers?type=sample", t: "Sample papers", d: "Previous-pattern papers with full solutions." },
              { to: "/test-papers?exam=board&type=subjective", t: "Board subjective papers", d: "Class 10 and 12 questions with model answers." },
              { to: "/free#formula-charts", t: "Formula charts", d: "One sheet per chapter for quick revision." },
            ].map((x) => (
              <li key={x.t}>
                <Link to={x.to} className="group flex items-start justify-between gap-4 py-4">
                  <span>
                    <span className="block font-semibold text-[17px] text-[var(--ink)] group-hover:text-[var(--blue)]">{x.t}</span>
                    <span className="block text-[15px] text-[var(--muted)]">{x.d}</span>
                  </span>
                  <span className="mkt-free shrink-0 mt-0.5">Free</span>
                </Link>
              </li>
            ))}
          </ul>
        </div>
      </section>

      {/* ===== By class ===== */}
      <section className="max-w-7xl mx-auto px-4 sm:px-6 pb-16 lg:pb-24">
        <h2 className="font-bold text-3xl sm:text-4xl">Courses by class</h2>
        <div className="mt-8 grid sm:grid-cols-2 lg:grid-cols-4 gap-4">
          {CLASS_TILES.map((c) => (
            <Link key={c.c} to={`/courses?c=${encodeURIComponent(c.c)}`} data-testid={`class-tile-${c.c.replace(/\s/g, "-").toLowerCase()}`}
              className="rounded-2xl border border-[var(--line)] p-6 hover:border-[var(--blue)] transition-colors">
              <div className="font-display font-bold text-2xl text-[var(--ink)]">{c.title}</div>
              <p className="mt-2 text-[15px]">{c.line}</p>
            </Link>
          ))}
        </div>
      </section>

      {/* ===== Teachers ===== */}
      {faculty && faculty.length > 0 && (
        <section className="bg-[var(--mist)]">
          <div className="max-w-7xl mx-auto px-4 sm:px-6 py-16 lg:py-20">
            <div className="flex flex-wrap items-end justify-between gap-4">
              <h2 className="font-bold text-3xl sm:text-4xl">Our teachers</h2>
              <Link to="/teachers" className="font-semibold text-[var(--blue)] mkt-link">All teachers</Link>
            </div>
            <ul className="mt-8 grid sm:grid-cols-2 lg:grid-cols-3 gap-5">
              {faculty.slice(0, 6).map((t) => (
                <li key={t.id}>
                  <Link to={`/teachers/${t.slug}`} className="block rounded-2xl bg-white p-5 h-full border border-transparent hover:border-[var(--blue)]">
                    <div className="flex items-center gap-4">
                      <Avatar t={t} size="h-16 w-16" />
                      <div className="min-w-0">
                        <div className="font-display font-bold text-xl text-[var(--ink)] truncate">{t.name}</div>
                        <div className="text-[15px] text-[var(--muted)]">{t.subjects.join(", ")}{t.experience_years ? ` · ${t.experience_years} years` : ""}</div>
                      </div>
                    </div>
                    {t.headline && <p className="mt-4 text-[15px]">{t.headline}</p>}
                  </Link>
                </li>
              ))}
            </ul>
          </div>
        </section>
      )}

      {/* ===== Questions ===== */}
      <section className="max-w-3xl mx-auto px-4 sm:px-6 py-16 lg:py-24">
        <h2 className="font-bold text-3xl sm:text-4xl">Questions students ask</h2>
        <Accordion type="single" collapsible className="mt-6">
          {FAQS.map((f, i) => (
            <AccordionItem key={i} value={`f${i}`} className="border-[var(--line)]">
              <AccordionTrigger className="text-left text-[17px] font-semibold text-[var(--ink)] hover:no-underline">{f.q}</AccordionTrigger>
              <AccordionContent className="text-[16px] leading-relaxed text-[var(--text)]">{f.a}</AccordionContent>
            </AccordionItem>
          ))}
        </Accordion>
      </section>

      {/* ===== Contact ===== */}
      <section className="max-w-7xl mx-auto px-4 sm:px-6 pb-16 lg:pb-24">
        <div className="rounded-3xl border border-[var(--line)] p-7 sm:p-10 grid lg:grid-cols-[1fr_auto] gap-6 items-center">
          <div>
            <h2 className="font-bold text-2xl sm:text-3xl">Not sure which paper or course fits?</h2>
            <p className="mt-2">Call or WhatsApp us, Monday to Saturday, 9 am to 8 pm.</p>
          </div>
          <div className="flex flex-wrap gap-3">
            <a href={CONTACT.phoneHref} className="mkt-btn-primary px-5 py-3 font-semibold inline-flex items-center gap-2"><Phone className="h-4 w-4" aria-hidden="true" />{CONTACT.phone}</a>
            <a href={CONTACT.whatsappHref} target="_blank" rel="noopener noreferrer" className="mkt-btn-quiet px-5 py-3 font-semibold inline-flex items-center gap-2"><MessageCircle className="h-4 w-4" aria-hidden="true" />WhatsApp</a>
            <a href={CONTACT.emailHref} className="mkt-btn-quiet px-5 py-3 font-semibold inline-flex items-center gap-2"><Mail className="h-4 w-4" aria-hidden="true" />{CONTACT.email}</a>
          </div>
        </div>
      </section>
    </div>
  );
}

export function Avatar({ t, size = "h-12 w-12" }) {
  if (t.photo) return <img src={resolveMediaUrl(t.photo)} alt="" className={`${size} rounded-full object-cover shrink-0 bg-[var(--mist)]`} loading="lazy" />;
  const initials = (t.name || "?").split(/\s+/).filter(Boolean).slice(0, 2).map((w) => w[0]).join("").toUpperCase();
  return <span className={`${size} rounded-full shrink-0 grid place-items-center bg-[var(--ink)] text-white font-semibold`} aria-hidden="true">{initials || <UserRound className="h-5 w-5" />}</span>;
}

export function ScheduleRow({ p, startHref }) {
  const when = p.starts_at;
  return (
    <li className="flex flex-wrap sm:flex-nowrap items-center gap-4 sm:gap-6 px-4 sm:px-6 py-4" data-testid={`paper-row-${p.id}`}>
      <div className="w-14 shrink-0 text-center" aria-hidden={!when}>
        {when ? (
          <>
            <div className="font-display font-bold text-3xl leading-none text-[var(--ink)]">{dayNum(when)}</div>
            <div className="text-[13px] font-semibold text-[var(--muted)]">{monShort(when)}</div>
          </>
        ) : (
          <div className="mx-auto h-10 w-10 rounded-full bg-[#e9f7ef] grid place-items-center"><span className="h-2.5 w-2.5 rounded-full bg-[var(--q-ans)]" /></div>
        )}
      </div>
      <div className="flex-1 min-w-[200px]">
        <div className="font-semibold text-[17px] text-[var(--ink)]">{p.title}</div>
        <div className="mt-0.5 flex flex-wrap items-center gap-x-3 gap-y-1 text-[14px] text-[var(--muted)]">
          {p.exam && <span>{p.exam}</span>}
          <span>{PAPER_TYPES[p.paper_type] || "Paper"}</span>
          {p.duration_minutes > 0 && <span className="inline-flex items-center gap-1"><Clock className="h-3.5 w-3.5" aria-hidden="true" />{p.duration_minutes} min</span>}
          {p.questions > 0 && <span>{p.questions} questions</span>}
          {p.free && <span className="mkt-free">Free</span>}
        </div>
      </div>
      <div className="w-full sm:w-auto sm:text-right">
        {p.status === "upcoming" ? (
          <div className="inline-flex items-center gap-1.5 text-[15px] font-semibold text-[var(--ink)]"><CalendarClock className="h-4 w-4" aria-hidden="true" />Opens {fmtTime(when)}</div>
        ) : p.status === "closed" ? (
          <div className="text-[15px] text-[var(--muted)]">Closed</div>
        ) : (
          <Link to={startHref ? startHref(p) : `/login?next=${encodeURIComponent(`/student/cbt/${p.id}`)}`}
            className="mkt-btn-primary inline-flex px-4 py-2 text-[15px] font-semibold" data-testid={`paper-start-${p.id}`}>Start</Link>
        )}
      </div>
    </li>
  );
}

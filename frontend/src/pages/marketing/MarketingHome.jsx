import { useEffect, useMemo, useState } from "react";
import { Link } from "react-router-dom";
import { motion, AnimatePresence, useReducedMotion } from "framer-motion";
import { Accordion, AccordionItem, AccordionTrigger, AccordionContent } from "@/components/ui/accordion";
import { useSEO } from "@/lib/useSEO";
import { api } from "@/lib/api";
import { CONTACT, EXAMS, examSlug, examYear, fmtWhen, whatsappLink } from "@/lib/site";
import CbtPaletteArt from "@/components/site/CbtPaletteArt";
import DppGrid from "@/components/site/DppGrid";
import CallbackForm from "@/components/site/CallbackForm";
import { Avatar, Eyebrow, ScheduleRow, toneOf } from "@/components/site/shared";
import {
  AtomArt, BenzeneArt, DnaArt, FlaskArt, ProjectileArt, GraphArt, PaperArt, StackArt, BooksArt, BoardArt, PhoneResultArt,
} from "@/components/site/Illustrations";
import { Reveal, Stagger, StaggerItem, Counter } from "./motion";
import {
  Phone, MessageCircle, PlayCircle, CalendarClock, BookOpenCheck, GraduationCap, FileText, HelpCircle, MonitorSmartphone,
  Timer, BadgeCheck, CheckCircle2, Award, Clock3, School, Zap, Sigma, ScrollText, ClipboardList, Star, Smartphone, ExternalLink,
  Presentation, PencilLine, LineChart, Gift,
} from "lucide-react";

const FAQS = [
  { q: "Is the test screen the same as the real exam?", a: "Yes. Every paper runs on the NTA-style computer-based-test screen: the same question palette, Save & Next, Mark for review, timer and negative marking. Practising on it means the real exam feels familiar." },
  { q: "When do the papers open?", a: "Each full-length and part-wise paper has a date and time set by our teachers. You can see the schedule on the Test papers page; a paper opens at its time and you write it within the time limit." },
  { q: "What can I do for free?", a: "The demo test for NEET or JEE, today's DPP, sample papers, Board subjective papers and formula charts are free for every student." },
  { q: "Who makes the papers?", a: "Our teachers set and check the papers and solutions. Each teacher has a profile on the Teachers page that shows what they teach." },
  { q: "Do you have tests for Class 9 and 10?", a: "Yes. The Pre-Foundation batch has Science and Maths tests for Class 9 and 10, and there are Board-pattern subjective papers for Class 10 and 12." },
  { q: "Can I use FNJEE with my coaching or school?", a: "Yes. Most students use FNJEE for timed practice and full-length papers alongside their classes." },
  { q: "Is there a mobile app?", a: "Yes, FNJEE is on Google Play for Android phones. Everything also works in the browser on a phone or laptop." },
];

const HERO_EXAMS = ["NEET", "JEE Main", "JEE Advanced"];
const FORMULAS = [
  { t: "F = ma", s: { left: "45%", top: "4%", "--r": "-6deg", "--d": "8s" } },
  { t: "PV = nRT", s: { left: "1.5%", top: "58%", "--r": "5deg", "--d": "9s", "--delay": "1s" } },
  { t: "E = hν", s: { right: "1.5%", top: "30%", "--r": "8deg", "--d": "7s", "--delay": ".5s" } },
  { t: "pH = −log[H⁺]", s: { left: "31%", bottom: "17%", "--r": "-4deg", "--d": "10s", "--delay": "2s" } },
  { t: "sin²θ + cos²θ = 1", s: { right: "8%", bottom: "17%", "--r": "3deg", "--d": "9s", "--delay": "1.5s" } },
  { t: "ATP → ADP + Pᵢ", s: { left: "27%", top: "3%", "--r": "4deg", "--d": "11s", "--delay": ".8s" } },
];
const CLASS_CHIPS = [["Class 9", "#0054CE"], ["Class 10", "#E8542F"], ["Class 11", "#C26A00"], ["Class 12", "#1F8A55"], ["Dropper", "#6B3FC4"]];

const openCount = (papers, exam, type) => (papers || []).filter((p) => p.exam === exam && p.paper_type === type && p.status !== "closed" && !p.demo).length;
const PAPER_CARDS = {
  NEET: [
    { Art: PaperArt, tint: "#E8F0FF", title: "Full-length papers", line: "Physics, Chemistry and Biology in one sitting, on a fixed date and time.", to: "/test-papers?exam=neet&type=full_length", type: "full_length" },
    { Art: StackArt, tint: "#FFF1DC", title: "Part-wise papers", line: "A few chapters at a time, so you test each part of the syllabus as you finish it.", to: "/test-papers?exam=neet&type=part_wise", type: "part_wise" },
    { Art: DnaArt, tint: "#E4F7EC", title: "Subject CBT", line: "One subject on the exam screen: Biology, Physics or Chemistry.", to: "/test-papers?exam=neet&subject=Biology",
      chips: [["Biology", "/test-papers?exam=neet&subject=Biology"], ["Physics", "/test-papers?exam=neet&subject=Physics"], ["Chemistry", "/test-papers?exam=neet&subject=Chemistry"]] },
  ],
  "JEE Main": [
    { Art: PaperArt, tint: "#E8F0FF", title: "Full-length papers", line: "Physics, Chemistry and Maths with numerical-answer questions, on a fixed date and time.", to: "/test-papers?exam=jee-main&type=full_length", type: "full_length" },
    { Art: StackArt, tint: "#FFF1DC", title: "Part-wise papers", line: "A few chapters at a time, so you test each part of the syllabus as you finish it.", to: "/test-papers?exam=jee-main&type=part_wise", type: "part_wise" },
    { Art: ProjectileArt, tint: "#F0EAFE", title: "JEE demo test", line: "Try the exam screen once before your first scheduled paper.", to: "/demo?exam=JEE", free: true, cta: "Start the demo" },
  ],
  "JEE Advanced": [
    { Art: PaperArt, tint: "#E8F0FF", title: "Full-length papers", line: "Advanced-pattern papers with multi-correct and numerical questions.", to: "/test-papers?exam=jee-advanced&type=full_length", type: "full_length" },
    { Art: StackArt, tint: "#FFF1DC", title: "Part-wise papers", line: "Advanced-level problems from a few chapters at a time.", to: "/test-papers?exam=jee-advanced&type=part_wise", type: "part_wise" },
    { Art: GraphArt, tint: "#F0EAFE", title: "JEE demo test", line: "A JEE Advanced-pattern demo on the real exam screen.", to: "/demo?exam=JEE", free: true, cta: "Start the demo" },
  ],
  Foundation: [
    { Art: BooksArt, tint: "#E8F0FF", title: "Pre-Foundation tests", line: "Science and Maths tests for Class 9 and 10, in the NEET and JEE style.", to: "/test-papers?exam=foundation" },
    { Art: BoardArt, tint: "#E4F7EC", title: "Pre-Foundation batch", line: "The Class 9–10 course: chapter tests, daily practice and a progress report for parents.", to: "/courses/pre-foundation-9-10", cta: "See the course" },
    { Art: FlaskArt, tint: "#FFF1DC", title: "Today's DPP", line: "A short daily practice set. Pick a subject and start.", to: "/free#dpp", free: true, cta: "Open today's DPP" },
  ],
  Board: [
    { Art: BoardArt, tint: "#E4F7EC", title: "Subjective papers", line: "Board-pattern written questions for Class 10 and 12, with model answers.", to: "/test-papers?exam=board&type=subjective", free: true },
    { Art: PaperArt, tint: "#E8F0FF", title: "Sample papers", line: "Full sample papers to practise the Board format.", to: "/test-papers?type=sample", free: true },
    { Art: GraphArt, tint: "#F0EAFE", title: "Formula charts", line: "One sheet per chapter for quick revision before the exam.", to: "/free#formula-charts", free: true, cta: "Open formula charts" },
  ],
  Olympiad: [
    { Art: AtomArt, tint: "#F0EAFE", title: "Olympiad practice tests", line: "Higher-order questions in Maths, Physics, Chemistry and Biology for Class 9 to 12.", to: "/test-papers?exam=olympiad", type: "full_length" },
    { Art: BooksArt, tint: "#E8F0FF", title: "Class 9 to 12", line: "Three practice tests for each class, with full solutions and animated explanations.", to: "/test-papers?exam=olympiad" },
    { Art: FlaskArt, tint: "#FFF1DC", title: "Today's DPP", line: "A short daily practice set. Pick a subject and start.", to: "/free#dpp", free: true, cta: "Open today's DPP" },
  ],
  CUET: [
    { Art: PaperArt, tint: "#E8F0FF", title: "CUET (UG) mock tests", line: "50 questions in 60 minutes per subject, on the Class 12 NCERT syllabus.", to: "/test-papers?exam=cuet", type: "part_wise" },
    { Art: DnaArt, tint: "#E4F7EC", title: "Subject tests", line: "Physics, Chemistry, Biology or Mathematics — one domain subject at a time.", to: "/test-papers?exam=cuet&subject=Biology",
      chips: [["Biology", "/test-papers?exam=cuet&subject=Biology"], ["Physics", "/test-papers?exam=cuet&subject=Physics"], ["Chemistry", "/test-papers?exam=cuet&subject=Chemistry"], ["Mathematics", "/test-papers?exam=cuet&subject=Mathematics"]] },
    { Art: GraphArt, tint: "#F0EAFE", title: "Formula charts", line: "One sheet per chapter for quick revision before the exam.", to: "/free#formula-charts", free: true, cta: "Open formula charts" },
  ],
};

const CLASS_TILES = [
  { c: "Class 9", title: "Class 9–10", line: "Pre-Foundation: Science and Maths with early NEET and JEE practice.", Art: BooksArt, tint: "#E8F0FF" },
  { c: "Class 11", title: "Class 11", line: "Two-year batches that build the full NEET or JEE syllabus.", Art: ProjectileArt, tint: "#F0EAFE" },
  { c: "Class 12", title: "Class 12", line: "One-year batches, full-length papers and revision for this year's exam.", Art: FlaskArt, tint: "#FFF1DC" },
  { c: "Dropper", title: "Droppers", line: "Full-syllabus papers on a fixed schedule, with analysis after each one.", Art: PaperArt, tint: "#E4F7EC" },
];

const STEPS = [
  { icon: Presentation, t: "Learn the chapter", d: "Classes and notes from your teacher, concept first.", tone: "#0054CE", bg: "#E8F0FF" },
  { icon: PencilLine, t: "Solve today's DPP", d: "A short daily set for one subject and class.", tone: "#C26A00", bg: "#FFF1DC" },
  { icon: MonitorSmartphone, t: "Write the scheduled paper", d: "Part-wise and full-length papers on the real exam screen.", tone: "#6B3FC4", bg: "#F0EAFE" },
  { icon: LineChart, t: "Read your result", d: "Score, time per question and step-by-step solutions.", tone: "#1F8A55", bg: "#E4F7EC" },
];

const FREE_TILES = [
  { to: "/demo?exam=NEET", t: "NEET demo test", d: "Physics, Chemistry and Biology on the exam screen.", icon: PlayCircle, tone: "#1F8A55", bg: "#E4F7EC" },
  { to: "/demo?exam=JEE", t: "JEE demo test", d: "Physics, Chemistry and Maths, with numerical questions.", icon: PlayCircle, tone: "#0054CE", bg: "#E8F0FF" },
  { to: "/test-papers?type=sample", t: "Sample papers", d: "Full papers with solutions.", icon: ClipboardList, tone: "#6B3FC4", bg: "#F0EAFE" },
  { to: "/test-papers?exam=board&type=subjective", t: "Board subjective papers", d: "Class 10 and 12, with model answers.", icon: ScrollText, tone: "#C2371B", bg: "#FFE9E3" },
  { to: "/free#formula-charts", t: "Formula charts", d: "One sheet per chapter.", icon: Sigma, tone: "#C26A00", bg: "#FFF1DC" },
];

const shortName = (n = "") => n.replace(/\s*\(.*?\)\s*/g, "").trim();
const hostOf = (url = "") => url.replace(/^https?:\/\//, "").replace(/\/.*$/, "");
const EASE = [0.22, 1, 0.36, 1];
const rise = { hidden: { opacity: 0, y: 26 }, show: { opacity: 1, y: 0, transition: { duration: 0.7, ease: EASE } } };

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

  const [papers, setPapers] = useState(null);
  const [stats, setStats] = useState(null);
  const [faculty, setFaculty] = useState(null);
  useEffect(() => {
    api.get("/public/papers").then((r) => setPapers(r.data)).catch(() => setPapers([]));
    api.get("/public/stats").then((r) => setStats(r.data)).catch(() => {});
    api.get("/public/faculty").then((r) => setFaculty(r.data)).catch(() => setFaculty([]));
  }, []);

  return (
    <div data-testid="marketing-home">
      <Hero y1={y1} papers={papers} faculty={faculty} />
      <StatsCard stats={stats} faculty={faculty} />
      <DemoAndCallback />
      <ExamStrip />
      <PapersSection papers={papers} />
      <TeachersSection faculty={faculty} />
      <NightBanner />
      <ClassesSection />
      <HowItWorks />
      <ScheduleSection papers={papers} />
      <FreeSection />
      <FaqSection />
      <FinalCta />
    </div>
  );
}

/* ================= Hero ================= */
function Hero({ y1, papers, faculty }) {
  const reduce = useReducedMotion();
  const [exam, setExam] = useState("NEET");
  const next = useMemo(() => (papers || []).find((p) => p.status === "upcoming" && !p.demo), [papers]);
  const open = (papers || []).filter((p) => p.status === "open" && !p.demo).length;
  return (
    <section className="mkt-hero mkt-dark relative overflow-hidden text-white">
      <div className="absolute inset-0 pointer-events-none" aria-hidden="true">
        <div className="absolute inset-0 mkt-dots" />
        <div className="absolute -left-12 top-24 opacity-30 mkt-float" style={{ "--d": "9s" }}><AtomArt className="h-44 w-44" /></div>
        <div className="absolute left-[41%] top-[52%] opacity-25 hidden lg:block"><BenzeneArt className="h-24 w-24" /></div>
        <div className="absolute right-2 bottom-24 opacity-25 hidden xl:block mkt-float" style={{ "--d": "10s", "--delay": "1s" }}><DnaArt className="h-52" a="#9BF0C0" b="#7FE3FF" /></div>
        {FORMULAS.map((f) => (
          <span key={f.t} className="absolute hidden md:inline-flex mkt-glass rounded-full px-3.5 py-1 text-[13px] font-semibold text-white/90 mkt-float" style={f.s}>{f.t}</span>
        ))}
      </div>

      <div className="relative max-w-7xl mx-auto px-4 sm:px-6 pt-10 pb-32 sm:pt-24 lg:pt-24 lg:pb-44 grid lg:grid-cols-[1.02fr_1fr] gap-12 sm:gap-24 lg:gap-14 items-center">
        <motion.div initial={reduce ? false : "hidden"} animate="show" variants={{ show: { transition: { staggerChildren: 0.1 } } }}>
          <motion.div variants={rise} className="mkt-glass inline-flex items-center gap-2 rounded-full px-4 py-1.5 text-[14px] sm:text-[15px] font-semibold">
            <span className="h-2.5 w-2.5 rounded-full bg-[#FFD23F] mkt-blink" aria-hidden="true" />
            NEET and JEE {y1} batches are open
          </motion.div>
          <motion.h1 variants={rise} className="mt-5 font-extrabold text-[2.35rem] leading-[1.06] sm:text-[3.1rem] lg:text-[3.5rem]" data-testid="hero-title">
            Test papers and teachers for NEET, JEE and Classes 9–12
            <span className="block mkt-yellow">Practise on the real exam screen</span>
          </motion.h1>
          <motion.p variants={rise} className="mt-5 text-lg sm:text-xl text-white/85 max-w-xl">
            Full-length and part-wise papers on fixed dates, with solutions from our teachers. Online across India.
          </motion.p>
          <motion.div variants={rise} className="mt-7 flex flex-wrap gap-3">
            <Link to="/demo" data-testid="hero-demo-btn" className="inline-flex items-center gap-2 rounded-full bg-white px-6 py-3.5 text-[17px] font-bold text-[var(--blue)] shadow-[0_14px_30px_-12px_rgba(0,0,0,.5)] hover:bg-[#FFF6CF] transition-colors">
              <PlayCircle className="h-5 w-5" aria-hidden="true" />Take the free demo test
            </Link>
            <a href={CONTACT.phoneHref} data-testid="hero-call-btn" className="inline-flex items-center gap-2 rounded-full mkt-glass px-6 py-3.5 text-[17px] font-semibold hover:bg-white/20 transition-colors">
              <Phone className="h-5 w-5" aria-hidden="true" />Or call {CONTACT.phone}
            </a>
          </motion.div>
          {faculty && faculty.length > 0 && (
            <motion.ul variants={rise} className="mt-7 flex flex-wrap gap-x-6 gap-y-3" data-testid="hero-teachers">
              {faculty.slice(0, 3).map((t) => (
                <li key={t.id}>
                  <Link to={`/teachers/${t.slug}`} className="group inline-flex items-center gap-2.5">
                    <Avatar t={t} size="h-11 w-11 ring-2 ring-white/70" text="text-sm" />
                    <span className="leading-tight">
                      <span className="block text-[13px] text-white/70">{t.subjects[0] || "Teacher"} with</span>
                      <span className="block font-semibold group-hover:underline">{shortName(t.name)}</span>
                    </span>
                  </Link>
                </li>
              ))}
            </motion.ul>
          )}
        </motion.div>

        <motion.div className="relative" initial={reduce ? false : { opacity: 0, y: 40, scale: 0.96 }} animate={{ opacity: 1, y: 0, scale: 1 }} transition={{ duration: 0.9, ease: EASE, delay: 0.25 }}>
          <div className="absolute -inset-6 rounded-[2.5rem] bg-white/10 blur-2xl" aria-hidden="true" />
          <div className="relative">
            <div role="tablist" aria-label="Preview the exam screen" className="mb-3 flex flex-wrap gap-2" data-testid="hero-exam-picker">
              {HERO_EXAMS.map((e) => (
                <button key={e} role="tab" type="button" aria-selected={exam === e} onClick={() => setExam(e)} data-testid={`hero-exam-${examSlug(e)}`}
                  className={`rounded-full px-4 py-1.5 text-[14px] font-semibold transition-colors ${exam === e ? "bg-white text-[var(--blue)]" : "mkt-glass text-white hover:bg-white/20"}`}>{e}</button>
              ))}
            </div>
            <CbtPaletteArt exam={exam} />

            {/* floating cards */}
            <div className="hidden sm:flex absolute -left-8 -bottom-10 items-center gap-3 rounded-2xl bg-white px-4 py-3 text-[var(--ink)] mkt-shadow mkt-float-s" style={{ "--d": "5.5s" }} aria-hidden="true">
              <ScoreRing />
              <div className="leading-tight">
                <div className="text-[12px] text-[var(--muted)]">Result straight after</div>
                <div className="font-display font-bold text-xl">612 <span className="text-sm font-semibold text-[var(--muted)]">/ 720</span></div>
                <div className="text-[11px] text-[var(--muted)]">sample result</div>
              </div>
            </div>
            <div className="hidden sm:block absolute right-0 -top-[4.75rem] max-w-[260px] rounded-2xl bg-white px-4 py-3 text-[var(--ink)] mkt-shadow mkt-float-s" style={{ "--d": "6.5s", "--delay": "1.2s" }} data-testid="hero-next-paper">
              <div className="flex items-center gap-2 text-[12px] font-semibold text-[var(--blue)]"><CalendarClock className="h-4 w-4" aria-hidden="true" />{next ? "Next paper" : open ? "Open now" : "Free demo"}</div>
              <div className="mt-0.5 font-semibold leading-snug">{next ? next.title : open ? `${open} test ${open === 1 ? "paper" : "papers"} to start` : "NEET and JEE demo tests"}</div>
              {next && <div className="text-[13px] text-[var(--muted)]">{fmtWhen(next.starts_at)}</div>}
            </div>
          </div>
        </motion.div>
      </div>

      <svg className="absolute bottom-0 inset-x-0 w-full h-10 sm:h-14 text-white" viewBox="0 0 1440 60" preserveAspectRatio="none" aria-hidden="true">
        <path fill="currentColor" d="M0,40 C240,70 480,0 720,22 C960,44 1200,66 1440,26 L1440,60 L0,60 Z" />
      </svg>
    </section>
  );
}

function ScoreRing() {
  const reduce = useReducedMotion();
  const C = 2 * Math.PI * 20;
  return (
    <svg viewBox="0 0 52 52" className="h-14 w-14">
      <circle cx="26" cy="26" r="20" fill="none" stroke="#E3E8F0" strokeWidth="6" />
      <circle cx="26" cy="26" r="20" fill="none" stroke="#1FA463" strokeWidth="6" strokeLinecap="round" transform="rotate(-90 26 26)"
        strokeDasharray={C} strokeDashoffset={reduce ? C * 0.15 : C}>
        {reduce ? null : <animate attributeName="stroke-dashoffset" from={C} to={C * 0.15} dur="1.6s" begin="1s" fill="freeze" />}
      </circle>
      <text x="26" y="30" textAnchor="middle" fontSize="11" fontWeight="800" fill="#0A2250">85%</text>
    </svg>
  );
}

/* ================= Stats card (overlaps the hero) ================= */
function StatsCard({ stats, faculty }) {
  const items = [];
  if (stats?.questions > 0) items.push({ icon: BookOpenCheck, tone: "#C26A00", bg: "#FFF1DC", value: `${stats.questions.toLocaleString("en-IN")}`, label: "questions with solutions" });
  if (stats?.papers > 0) items.push({ icon: FileText, tone: "#1F8A55", bg: "#E4F7EC", value: `${stats.papers}`, label: `test ${stats.papers === 1 ? "paper" : "papers"} on the exam screen` });
  (faculty || []).filter((t) => t.experience_years).slice(0, 2).forEach((t) => {
    const tone = toneOf(t);
    items.push({ icon: Award, tone: tone.ink, bg: tone.bg, value: `${t.experience_years}+`, label: `years of teaching ${(t.subjects[0] || "").toLowerCase()} · ${shortName(t.name)}` });
  });
  const fill = [
    { icon: MonitorSmartphone, tone: "#0054CE", bg: "#E8F0FF", value: "CBT", label: "the same screen as the real exam" },
    { icon: CalendarClock, tone: "#6B3FC4", bg: "#F0EAFE", value: "Fixed dates", label: "every paper opens on its date and time" },
    { icon: Gift, tone: "#C2371B", bg: "#FFE9E3", value: "Free", label: "demo test, DPP and formula charts" },
    { icon: Timer, tone: "#1F8A55", bg: "#E4F7EC", value: "Instant", label: "result and solutions after you submit" },
  ];
  while (items.length < 4) items.push(fill[items.length]);
  return (
    <section className="relative z-10 -mt-24 lg:-mt-28 max-w-6xl mx-auto px-4 sm:px-6" data-testid="home-stats">
      <Reveal className="rounded-3xl bg-white border border-[var(--line)] mkt-shadow p-5 sm:p-7">
        <ul className="grid grid-cols-2 lg:grid-cols-4 gap-x-4 gap-y-6">
          {items.slice(0, 4).map((it) => (
            <li key={it.label} className="flex items-center gap-3">
              <span className="h-12 w-12 shrink-0 rounded-2xl grid place-items-center" style={{ background: it.bg, color: it.tone }}><it.icon className="h-6 w-6" aria-hidden="true" /></span>
              <span className="min-w-0">
                <span className="block font-display font-extrabold text-2xl sm:text-[1.7rem] leading-none" style={{ color: it.tone }}>
                  {/^\d/.test(it.value) ? <Counter value={it.value} /> : it.value}
                </span>
                <span className="block mt-1 text-[13px] sm:text-[14px] leading-tight text-[var(--muted)]">{it.label}</span>
              </span>
            </li>
          ))}
        </ul>
        <div className="mt-6 pt-5 border-t border-[var(--line)] flex flex-wrap items-center gap-x-4 gap-y-3">
          <span className="font-semibold text-[var(--ink)]">Choose your class</span>
          <div className="flex flex-wrap gap-2">
            {CLASS_CHIPS.map(([c, tone]) => (
              <Link key={c} to={`/courses?c=${encodeURIComponent(c)}`} data-testid={`class-chip-${c.replace(/\s/g, "-").toLowerCase()}`}
                className="inline-flex items-center gap-2 rounded-full border border-[var(--line)] bg-white px-3.5 py-1.5 text-[15px] font-semibold text-[var(--ink)] hover:border-[var(--blue)] hover:bg-[var(--mist)] transition-colors">
                <span className="h-2 w-2 rounded-full" style={{ background: tone }} aria-hidden="true" />{c === "Dropper" ? "Droppers" : c}
              </Link>
            ))}
          </div>
        </div>
      </Reveal>
    </section>
  );
}

/* ================= Free demo + call back (warm card) ================= */
function DemoAndCallback() {
  const facts = [
    { icon: MonitorSmartphone, k: "Screen", v: "NTA-style CBT" },
    { icon: Timer, k: "Result", v: "Straight after you submit" },
    { icon: Gift, k: "Cost", v: "Free" },
  ];
  const steps = ["Pick NEET or JEE", "Write the demo test", "See score and solutions"];
  return (
    <section className="max-w-6xl mx-auto px-4 sm:px-6 pt-12 lg:pt-16">
      <Reveal className="mkt-warm rounded-[2rem] p-6 sm:p-10 grid lg:grid-cols-[1.1fr_.9fr] gap-8 lg:gap-10 items-center mkt-shadow">
        <div>
          <span className="inline-flex items-center gap-1.5 rounded-full bg-white border border-[#F2D58C] px-3 py-1 text-[14px] font-semibold text-[#7A5200]"><Star className="h-4 w-4 fill-current" aria-hidden="true" />Free for every student</span>
          <h2 className="mt-4 font-extrabold text-3xl sm:text-[2.6rem] leading-tight">Free demo test</h2>
          <p className="mt-2 font-bold text-lg text-[#B45F06]">See the real exam screen before you pay anything.</p>
          <p className="mt-3 max-w-lg">One demo test for NEET and one for JEE, on the same computer-based-test screen as our scheduled papers. Your score and the solutions open as soon as you submit.</p>
          <ul className="mt-5 grid grid-cols-3 gap-3">
            {facts.map((f) => (
              <li key={f.k} className="rounded-2xl bg-white/80 border border-[#F2D58C] p-3">
                <f.icon className="h-5 w-5 text-[#B45F06]" aria-hidden="true" />
                <div className="mt-1.5 text-[13px] text-[#7A5200]">{f.k}</div>
                <div className="font-semibold text-[var(--ink)] leading-tight">{f.v}</div>
              </li>
            ))}
          </ul>
          <div className="mt-6">
            <div className="text-[14px] font-bold text-[#B45F06]">How it works</div>
            <ol className="mt-3 grid grid-cols-3 gap-2 relative">
              <span className="absolute top-5 left-[16%] right-[16%] border-t-2 border-dashed border-[#E9C46A]" aria-hidden="true" />
              {steps.map((s, i) => (
                <li key={s} className="relative text-center">
                  <span className="mx-auto grid h-10 w-10 place-items-center rounded-full bg-white border-2 border-[#F4B840] font-display font-bold text-[#B45F06]">{i + 1}</span>
                  <span className="mt-2 block text-[14px] font-semibold text-[var(--ink)] leading-tight">{s}</span>
                </li>
              ))}
            </ol>
          </div>
          <div className="mt-7 flex flex-wrap gap-3">
            <Link to="/demo?exam=NEET" data-testid="demo-neet-btn" className="mkt-btn-primary px-5 py-3 font-semibold">Start the NEET demo</Link>
            <Link to="/demo?exam=JEE" data-testid="demo-jee-btn" className="mkt-btn-quiet px-5 py-3 font-semibold">Start the JEE demo</Link>
          </div>
        </div>
        <CallbackForm />
      </Reveal>
    </section>
  );
}

/* ================= Moving strip ================= */
function ExamStrip() {
  const items = ["NEET (UG)", "JEE Main", "JEE Advanced", "Class 9–10 Pre-Foundation", "Board exams", "Full-length papers", "Part-wise papers", "Today's DPP", "Formula charts"];
  return (
    <div className="mt-14 lg:mt-20 bg-[var(--ink)] text-white overflow-hidden py-3.5" aria-hidden="true">
      <div className="mkt-strip">
        {[...items, ...items].map((t, i) => (
          <span key={i} className="inline-flex items-center gap-5 pr-5 text-[17px] font-display font-semibold whitespace-nowrap">
            {t}<Star className="h-4 w-4 text-[#FFD23F] fill-current" />
          </span>
        ))}
      </div>
    </div>
  );
}

/* ================= Test papers ================= */
function PapersSection({ papers }) {
  const [exam, setExam] = useState("NEET");
  const reduce = useReducedMotion();
  const cards = PAPER_CARDS[exam] || [];
  return (
    <section className="max-w-7xl mx-auto px-4 sm:px-6 py-16 lg:py-24" data-testid="part-test-papers">
      <Reveal className="text-center">
        <Eyebrow icon={FileText}>Test papers</Eyebrow>
        <h2 className="mt-4 font-extrabold text-3xl sm:text-[2.6rem] leading-tight">Find the right test paper</h2>
        <p className="mt-3 max-w-2xl mx-auto text-lg">Pick your exam. Every paper opens on its date and time and runs on the real exam screen.</p>
      </Reveal>
      <div role="tablist" aria-label="Exam" className="mt-8 mx-auto flex w-fit max-w-full flex-wrap justify-center gap-1.5 rounded-2xl bg-[var(--mist)] p-1.5" data-testid="papers-exam-tabs">
        {EXAMS.map((e) => (
          <button key={e.id} role="tab" type="button" aria-selected={exam === e.id} onClick={() => setExam(e.id)} data-testid={`papers-tab-${examSlug(e.id)}`}
            className={`rounded-xl px-4 py-2 text-[15px] font-semibold transition-colors ${exam === e.id ? "bg-white text-[var(--blue)] shadow-sm" : "text-[var(--ink)] hover:bg-white/60"}`}>{e.label}</button>
        ))}
      </div>
      <AnimatePresence mode="wait">
        <motion.div key={exam} initial={reduce ? false : { opacity: 0, y: 18 }} animate={{ opacity: 1, y: 0 }} exit={reduce ? undefined : { opacity: 0, y: -10 }}
          transition={{ duration: 0.3, ease: EASE }} className="mt-10 grid md:grid-cols-3 gap-6">
          {cards.map((c) => {
            const n = c.type ? openCount(papers, exam, c.type) : 0;
            return (
              <article key={c.title} className="rounded-3xl bg-white border border-[var(--line)] overflow-hidden flex flex-col mkt-lift">
                <div className="relative h-44 grid place-items-center" style={{ background: c.tint }}>
                  <c.Art className="h-36 w-auto" />
                  <div className="absolute left-4 top-4 flex gap-2">
                    {c.free && <span className="mkt-free">Free</span>}
                    {n > 0 && <span className="rounded-full bg-white px-2.5 text-[13px] font-semibold leading-[1.6rem] text-[var(--ink)] border border-[var(--line)]">{n} open or coming up</span>}
                  </div>
                </div>
                <div className="p-6 flex-1 flex flex-col">
                  <h3 className="font-bold text-xl">{c.title}</h3>
                  <p className="mt-2 text-[16px] flex-1">{c.line}</p>
                  {c.chips && (
                    <div className="mt-3 flex flex-wrap gap-2">
                      {c.chips.map(([l, to]) => <Link key={l} to={to} className="rounded-lg bg-[var(--mist)] px-3 py-1 text-[14px] font-semibold text-[var(--ink)] hover:text-[var(--blue)]">{l} CBT</Link>)}
                    </div>
                  )}
                  <div className="mt-5 grid grid-cols-2 gap-2">
                    <Link to={c.to} className="mkt-btn-primary py-2.5 text-center text-[15px] font-semibold">{c.cta || "See papers"}</Link>
                    <a href={whatsappLink(`Hello FNJEE, I want to know about ${exam === "Foundation" ? "Class 9–10" : exam} ${c.title.toLowerCase()}.`)} target="_blank" rel="noopener noreferrer"
                      className="inline-flex items-center justify-center gap-1.5 rounded-xl border border-[#BFE8CD] bg-[#E9F9EF] py-2.5 text-[15px] font-semibold text-[#0F5132] hover:bg-[#dcf5e5]">
                      <MessageCircle className="h-4 w-4" aria-hidden="true" />Ask on WhatsApp
                    </a>
                  </div>
                </div>
              </article>
            );
          })}
        </motion.div>
      </AnimatePresence>
      <div className="mt-8 text-center">
        <Link to="/test-papers" className="font-semibold text-[var(--blue)] mkt-link">See every paper and its date</Link>
      </div>
    </section>
  );
}

/* ================= Teachers ================= */
const SUBJECT_ART = { Physics: AtomArt, Chemistry: BenzeneArt, Biology: DnaArt, Mathematics: BenzeneArt };
function TeachersSection({ faculty }) {
  const list = faculty || [];
  const names = list.slice(0, 2).map((t) => shortName(t.name));
  return (
    <section className="bg-[#F5F8FD] border-y border-[var(--line)]" data-testid="part-teachers">
      <div className="max-w-6xl mx-auto px-4 sm:px-6 py-16 lg:py-24">
        <Reveal className="text-center">
          <Eyebrow icon={GraduationCap}>Our teachers</Eyebrow>
          <h2 className="mt-4 font-extrabold text-3xl sm:text-[2.6rem] leading-tight">
            {names.length === 0 ? "Meet the teachers" : <>Taught by {names[0]} <span className="text-[var(--blue)]">{names[1] ? `and ${names[1]}` : "and team"}</span></>}
          </h2>
          <p className="mt-3 max-w-2xl mx-auto text-lg">The teachers who set our papers and write the solutions. Open a profile to see what each one teaches.</p>
        </Reveal>

        {faculty !== null && list.length === 0 && (
          <div className="mt-10 rounded-2xl border border-dashed border-[#b9c9e3] bg-white p-6 text-center">Teacher profiles are being added.</div>
        )}

        <div className="mt-10 space-y-6">
          {list.slice(0, 2).map((t) => <TeacherFeature key={t.id} t={t} />)}
        </div>

        {list.length > 2 && (
          <ul className="mt-6 grid sm:grid-cols-2 lg:grid-cols-3 gap-5">
            {list.slice(2, 8).map((t) => (
              <li key={t.id}>
                <Link to={`/teachers/${t.slug}`} className="flex items-center gap-4 rounded-2xl bg-white border border-[var(--line)] p-4 mkt-lift">
                  <Avatar t={t} size="h-16 w-16" />
                  <span className="min-w-0">
                    <span className="block font-display font-bold text-lg text-[var(--ink)] truncate">{t.name}</span>
                    <span className="block text-[14px] text-[var(--muted)] truncate">{t.subjects.join(", ")}{t.experience_years ? ` · ${t.experience_years} years` : ""}</span>
                  </span>
                </Link>
              </li>
            ))}
          </ul>
        )}
        {list.length > 0 && (
          <div className="mt-8 text-center"><Link to="/teachers" className="font-semibold text-[var(--blue)] mkt-link">All teachers</Link></div>
        )}
      </div>
    </section>
  );
}

function TeacherFeature({ t }) {
  const tone = toneOf(t);
  const Art = SUBJECT_ART[t.subjects[0]] || AtomArt;
  const classNums = t.classes.map((c) => parseInt(c.replace(/\D/g, ""), 10)).filter(Boolean);
  const classText = classNums.length > 1 ? `${Math.min(...classNums)}–${Math.max(...classNums)}` : t.classes[0] || "";
  const tiles = [
    t.experience_years ? { icon: Clock3, v: `${t.experience_years}+`, k: "Years teaching", s: t.teaching_since ? `Since ${t.teaching_since}` : "", tone: "#0054CE", bg: "#E8F0FF" } : null,
    t.qualification ? { icon: Award, v: t.qualification, k: "Qualification", small: true, tone: "#1F8A55", bg: "#E4F7EC" } : null,
    classText ? { icon: School, v: classText, k: classNums.length > 1 ? "Classes" : "Class", s: t.classes.includes("Dropper") ? "and droppers" : "", tone: "#C2371B", bg: "#FFE9E3" } : null,
    t.exams.length ? { icon: BadgeCheck, v: `${t.exams.length}`, k: t.exams.length === 1 ? "Exam" : "Exams", s: t.exams.slice(0, 3).join(", "), tone: "#B45F06", bg: "#FFF4D6" } : null,
  ].filter(Boolean);
  return (
    <Reveal as="article" className="rounded-3xl bg-white border border-[var(--line)] overflow-hidden mkt-shadow grid md:grid-cols-[300px_1fr]" data-testid={`teacher-feature-${t.slug}`}>
      <div className="relative min-h-[260px] overflow-hidden text-white" style={{ background: tone.grad }}>
        <div className="absolute inset-0 mkt-dots" aria-hidden="true" />
        <Art className="absolute -right-8 -top-8 h-44 w-44 opacity-30" />
        <div className="relative h-full flex flex-col items-center justify-center px-6 pt-8 pb-20">
          <Avatar t={t} size="h-36 w-36 ring-4 ring-white/50 shadow-xl" text="text-5xl" />
        </div>
        <div className="absolute inset-x-0 bottom-0 bg-gradient-to-t from-black/60 to-transparent px-5 pt-10 pb-4">
          <div className="font-display font-bold text-xl">{t.name}</div>
          <div className="text-[14px] text-white/85">{[t.subjects.join(", "), t.location].filter(Boolean).join(" · ")}</div>
        </div>
      </div>
      <div className="p-6 sm:p-8">
        <h3 className="font-bold text-2xl">{t.headline || `${t.subjects.join(", ")} with ${shortName(t.name)}`}</h3>
        {t.bio && <p className="mt-3 text-[16px] leading-relaxed">{t.bio.split(/\n\n+/)[0]}</p>}
        {tiles.length > 0 && (
          <ul className="mt-5 grid grid-cols-2 lg:grid-cols-4 gap-3">
            {tiles.map((x) => (
              <li key={x.k} className="rounded-2xl p-3.5" style={{ background: x.bg }}>
                <x.icon className="h-5 w-5" style={{ color: x.tone }} aria-hidden="true" />
                <div className={`mt-1.5 font-display font-extrabold leading-tight ${x.small ? "text-[15px]" : "text-2xl"}`} style={{ color: x.tone }}>{x.v}</div>
                <div className="mt-0.5 text-[14px] font-semibold text-[var(--ink)]">{x.k}</div>
                {x.s && <div className="text-[12.5px] text-[var(--muted)] leading-tight">{x.s}</div>}
              </li>
            ))}
          </ul>
        )}
        {t.achievements.length > 0 && (
          <ul className="mt-5 grid sm:grid-cols-2 gap-x-6 gap-y-2">
            {t.achievements.slice(0, 4).map((a) => (
              <li key={a} className="flex items-start gap-2 text-[15px]"><CheckCircle2 className="h-5 w-5 shrink-0 text-[var(--q-ans)]" aria-hidden="true" />{a}</li>
            ))}
          </ul>
        )}
        <div className="mt-6 flex flex-wrap gap-3">
          <Link to={`/teachers/${t.slug}`} className="mkt-btn-primary px-5 py-2.5 font-semibold">View profile</Link>
          {t.website && (
            <a href={t.website} target="_blank" rel="noopener noreferrer" className="mkt-btn-quiet px-5 py-2.5 font-semibold inline-flex items-center gap-2">
              Visit {hostOf(t.website)}<ExternalLink className="h-4 w-4" aria-label="opens in a new tab" />
            </a>
          )}
        </div>
      </div>
    </Reveal>
  );
}

/* ================= Dark banner ================= */
function NightBanner() {
  return (
    <section className="max-w-7xl mx-auto px-4 sm:px-6 py-16 lg:py-24">
      <Reveal className="mkt-night mkt-dark relative overflow-hidden rounded-[2rem] text-white grid lg:grid-cols-[1.2fr_.8fr] items-center">
        <div className="absolute inset-0 mkt-dots opacity-60" aria-hidden="true" />
        <div className="relative p-7 sm:p-12">
          <h2 className="font-extrabold text-3xl sm:text-5xl leading-[1.05]">The exam hall comes to your screen.</h2>
          <p className="mt-4 text-lg text-white/80 max-w-lg">The same question palette, timer and marking as the real computer-based test, on your phone or laptop. Your result and solutions open as soon as you submit.</p>
          <ul className="mt-6 flex flex-wrap gap-2">
            {[[MonitorSmartphone, "NTA-style screen"], [Timer, "Timed papers"], [Zap, "Instant result"]].map(([Icon, l]) => (
              <li key={l} className="mkt-glass inline-flex items-center gap-2 rounded-full px-3.5 py-1.5 text-[14px] font-semibold"><Icon className="h-4 w-4" aria-hidden="true" />{l}</li>
            ))}
          </ul>
          <div className="mt-8 flex flex-wrap gap-3">
            <Link to="/demo" className="inline-flex items-center gap-2 rounded-full bg-white px-6 py-3 font-bold text-[var(--blue)] hover:bg-[#FFF6CF] transition-colors"><PlayCircle className="h-5 w-5" aria-hidden="true" />Take the free demo</Link>
            <a href={CONTACT.playHref} target="_blank" rel="noopener noreferrer" data-testid="play-link" className="inline-flex items-center gap-2 rounded-full mkt-glass px-6 py-3 font-semibold hover:bg-white/20 transition-colors">
              <Smartphone className="h-5 w-5" aria-hidden="true" />Get the Android app
            </a>
          </div>
        </div>
        <div className="relative h-[300px] sm:h-[380px] lg:h-full lg:min-h-[420px]" aria-hidden="true">
          <div className="absolute left-1/2 top-1/2 -translate-x-1/2 -translate-y-1/2 opacity-40"><AtomArt className="h-[340px] w-[340px]" /></div>
          <div className="absolute inset-0 grid place-items-center">
            <div className="mkt-float-s" style={{ "--d": "6s" }}><PhoneResultArt className="h-[280px] sm:h-[350px] lg:h-[380px] drop-shadow-[0_30px_40px_rgba(0,0,0,.45)]" /></div>
          </div>
        </div>
      </Reveal>
    </section>
  );
}

/* ================= Courses by class ================= */
function ClassesSection() {
  return (
    <section className="max-w-7xl mx-auto px-4 sm:px-6 pb-16 lg:pb-24">
      <Reveal className="text-center">
        <Eyebrow icon={School}>Courses</Eyebrow>
        <h2 className="mt-4 font-extrabold text-3xl sm:text-[2.6rem] leading-tight">Courses for every class</h2>
      </Reveal>
      <Stagger className="mt-10 grid sm:grid-cols-2 lg:grid-cols-4 gap-5">
        {CLASS_TILES.map((c) => (
          <StaggerItem key={c.c}>
            <Link to={`/courses?c=${encodeURIComponent(c.c)}`} data-testid={`class-tile-${c.c.replace(/\s/g, "-").toLowerCase()}`}
              className="block h-full rounded-3xl border border-[var(--line)] overflow-hidden bg-white mkt-lift">
              <div className="h-36 grid place-items-center" style={{ background: c.tint }}><c.Art className="h-28 w-auto" /></div>
              <div className="p-5">
                <div className="font-display font-bold text-2xl text-[var(--ink)]">{c.title}</div>
                <p className="mt-1.5 text-[15px]">{c.line}</p>
              </div>
            </Link>
          </StaggerItem>
        ))}
      </Stagger>
    </section>
  );
}

/* ================= How it works ================= */
function HowItWorks() {
  return (
    <section className="bg-[#F5F8FD] border-y border-[var(--line)]">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 py-16 lg:py-24">
        <Reveal className="text-center">
          <Eyebrow icon={BookOpenCheck}>How FNJEE works</Eyebrow>
          <h2 className="mt-4 font-extrabold text-3xl sm:text-[2.6rem] leading-tight">Four steps, <span className="text-[var(--blue)]">every week</span></h2>
        </Reveal>
        <div className="relative mt-12">
          <div className="hidden lg:block absolute top-9 left-[12%] right-[12%] border-t-2 border-dashed border-[#B9C9E3]" aria-hidden="true" />
          <Stagger className="relative grid sm:grid-cols-2 lg:grid-cols-4 gap-6">
            {STEPS.map((s, i) => (
              <StaggerItem key={s.t} className="text-center">
                <div className="relative mx-auto h-[72px] w-[72px] rounded-3xl grid place-items-center bg-white border border-[var(--line)] mkt-shadow" style={{ color: s.tone }}>
                  <s.icon className="h-8 w-8" aria-hidden="true" />
                  <span className="absolute -top-2 -right-2 h-7 w-7 rounded-full grid place-items-center text-[13px] font-bold text-white" style={{ background: s.tone }}>{i + 1}</span>
                </div>
                <h3 className="mt-5 font-bold text-xl">{s.t}</h3>
                <p className="mt-1.5 text-[16px] max-w-[26ch] mx-auto">{s.d}</p>
              </StaggerItem>
            ))}
          </Stagger>
        </div>
      </div>
    </section>
  );
}

/* ================= Schedule ================= */
function ScheduleSection({ papers }) {
  const schedule = (papers || []).filter((p) => p.status !== "closed" && !p.demo).slice(0, 6);
  return (
    <section className="max-w-6xl mx-auto px-4 sm:px-6 py-16 lg:py-24">
      <Reveal className="flex flex-wrap items-end justify-between gap-4">
        <div>
          <Eyebrow icon={CalendarClock}>Test schedule</Eyebrow>
          <h2 className="mt-4 font-extrabold text-3xl sm:text-[2.6rem] leading-tight">Coming up and open now</h2>
          <p className="mt-2 max-w-xl text-lg">Papers open at the time shown (Indian time). Sign in a few minutes early.</p>
        </div>
        <Link to="/test-papers" className="mkt-btn-quiet px-5 py-2.5 font-semibold">All papers</Link>
      </Reveal>
      <Reveal className="mt-8" data-testid="home-schedule">
        {papers === null ? <div className="h-24" /> : schedule.length === 0 ? (
          <div className="rounded-3xl border border-[var(--line)] bg-white p-6 sm:p-8 flex flex-wrap items-center gap-5">
            <PaperArt className="h-24 w-auto" />
            <div className="flex-1 min-w-[220px]">
              <div className="font-display font-bold text-xl text-[var(--ink)]">The next papers are being scheduled</div>
              <p className="mt-1">They will appear here with their date and time. Meanwhile, try the free demo test.</p>
            </div>
            <Link to="/demo" className="mkt-btn-primary px-5 py-3 font-semibold">Take the free demo</Link>
          </div>
        ) : (
          <ul className="divide-y divide-[var(--line)] rounded-3xl border border-[var(--line)] bg-white overflow-hidden mkt-shadow">
            {schedule.map((p) => <ScheduleRow key={p.id} p={p} />)}
          </ul>
        )}
      </Reveal>
    </section>
  );
}

/* ================= Free ================= */
function FreeSection() {
  return (
    <section className="mkt-warm border-x-0">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 py-16 lg:py-24">
        <Reveal className="text-center">
          <span className="inline-flex items-center gap-1.5 rounded-full bg-white border border-[#F2D58C] px-3 py-1 text-[14px] font-semibold text-[#7A5200]"><Gift className="h-4 w-4" aria-hidden="true" />No payment, no card</span>
          <h2 className="mt-4 font-extrabold text-3xl sm:text-[2.6rem] leading-tight">Free for every student</h2>
        </Reveal>
        <div className="mt-10 grid lg:grid-cols-[1.15fr_1fr] gap-6 items-start">
          <Reveal className="rounded-3xl bg-white border border-[#F2D58C] p-6 sm:p-7 mkt-shadow" id="dpp">
            <div className="flex items-start justify-between gap-3">
              <div>
                <h3 className="font-bold text-2xl flex items-center gap-2"><Zap className="h-6 w-6 text-[#F07A1A]" aria-hidden="true" />Today's DPP</h3>
                <p className="mt-1">Daily practice problems. Pick a subject and class; a fresh set is ready each day.</p>
              </div>
              <span className="mkt-free shrink-0">Free</span>
            </div>
            <div className="mt-5"><DppGrid hrefFor={(s, c) => `/signup?next=${encodeURIComponent(`/student/dpp?subject=${s}&class=${c}`)}`} testId="home-dpp-grid" /></div>
          </Reveal>
          <Stagger className="grid sm:grid-cols-2 gap-4">
            {FREE_TILES.map((x, i) => (
              <StaggerItem key={x.t} className={i === FREE_TILES.length - 1 ? "sm:col-span-2" : ""}>
                <Link to={x.to} className="flex h-full items-start gap-3 rounded-2xl bg-white border border-[#F2D58C] p-4 mkt-lift">
                  <span className="h-11 w-11 shrink-0 rounded-xl grid place-items-center" style={{ background: x.bg, color: x.tone }}><x.icon className="h-5 w-5" aria-hidden="true" /></span>
                  <span className="min-w-0">
                    <span className="block font-semibold text-[17px] text-[var(--ink)]">{x.t}</span>
                    <span className="block text-[14.5px] text-[var(--muted)] leading-snug">{x.d}</span>
                  </span>
                </Link>
              </StaggerItem>
            ))}
          </Stagger>
        </div>
      </div>
    </section>
  );
}

/* ================= FAQ ================= */
function FaqSection() {
  return (
    <section className="max-w-6xl mx-auto px-4 sm:px-6 py-16 lg:py-24 grid lg:grid-cols-[.8fr_1.2fr] gap-10 items-start">
      <Reveal className="lg:sticky lg:top-28">
        <Eyebrow icon={HelpCircle}>FAQs</Eyebrow>
        <h2 className="mt-4 font-extrabold text-3xl sm:text-[2.6rem] leading-[1.08]">Questions parents and students ask</h2>
        <div className="mt-6 rounded-2xl bg-[var(--mist)] p-5">
          <div className="font-semibold text-[var(--ink)]">Still have a question?</div>
          <p className="text-[15px]">Talk to us on a call or WhatsApp.</p>
          <div className="mt-3 flex flex-wrap gap-2">
            <a href={CONTACT.phoneHref} className="inline-flex items-center gap-2 rounded-full bg-white border border-[var(--line)] px-4 py-2 font-semibold text-[var(--blue)] hover:border-[var(--blue)]"><Phone className="h-4 w-4" aria-hidden="true" />{CONTACT.phone}</a>
            <a href={whatsappLink("Hello FNJEE, I have a question.")} target="_blank" rel="noopener noreferrer" className="inline-flex items-center gap-2 rounded-full bg-white border border-[#BFE8CD] px-4 py-2 font-semibold text-[#0F5132] hover:bg-[#E9F9EF]"><MessageCircle className="h-4 w-4" aria-hidden="true" />WhatsApp</a>
          </div>
        </div>
      </Reveal>
      <Reveal className="rounded-3xl bg-white border border-[var(--line)] mkt-shadow px-5 sm:px-7 py-2">
        <Accordion type="single" collapsible>
          {FAQS.map((f, i) => (
            <AccordionItem key={i} value={`f${i}`} className="border-[var(--line)] last:border-b-0">
              <AccordionTrigger className="text-left text-[17px] font-semibold text-[var(--ink)] hover:no-underline">{f.q}</AccordionTrigger>
              <AccordionContent className="text-[16px] leading-relaxed text-[var(--text)]">{f.a}</AccordionContent>
            </AccordionItem>
          ))}
        </Accordion>
      </Reveal>
    </section>
  );
}

/* ================= Final call ================= */
function FinalCta() {
  return (
    <section className="max-w-7xl mx-auto px-4 sm:px-6 pb-16 lg:pb-24">
      <Reveal className="mkt-hero mkt-dark relative overflow-hidden rounded-[2rem] text-white px-6 py-12 sm:px-12 sm:py-16 text-center">
        <div className="absolute inset-0 mkt-dots" aria-hidden="true" />
        <div className="absolute -left-10 -bottom-12 opacity-30" aria-hidden="true"><AtomArt className="h-52 w-52" /></div>
        <div className="absolute right-6 top-6 opacity-30 hidden sm:block" aria-hidden="true"><BenzeneArt className="h-24 w-24" /></div>
        <div className="relative">
          <h2 className="font-extrabold text-3xl sm:text-5xl leading-tight">Start with one free test today.</h2>
          <p className="mt-3 text-lg text-white/85 max-w-xl mx-auto">Take the demo, see your result, then choose the papers and course that fit your class.</p>
          <div className="mt-8 flex flex-wrap justify-center gap-3">
            <Link to="/demo" className="inline-flex items-center gap-2 rounded-full bg-white px-6 py-3.5 text-[17px] font-bold text-[var(--blue)] hover:bg-[#FFF6CF] transition-colors"><PlayCircle className="h-5 w-5" aria-hidden="true" />Take the free demo test</Link>
            <a href={CONTACT.phoneHref} className="inline-flex items-center gap-2 rounded-full mkt-glass px-6 py-3.5 text-[17px] font-semibold hover:bg-white/20 transition-colors"><Phone className="h-5 w-5" aria-hidden="true" />{CONTACT.phone}</a>
            <a href={whatsappLink("Hello FNJEE, I want to know about the courses.")} target="_blank" rel="noopener noreferrer" className="inline-flex items-center gap-2 rounded-full bg-[#22C35E] px-6 py-3.5 text-[17px] font-semibold text-white hover:bg-[#1BAA50] transition-colors"><MessageCircle className="h-5 w-5" aria-hidden="true" />WhatsApp</a>
          </div>
        </div>
      </Reveal>
    </section>
  );
}

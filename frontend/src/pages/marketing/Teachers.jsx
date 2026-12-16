import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { useSEO } from "@/lib/useSEO";
import { api } from "@/lib/api";
import { CONTACT, whatsappLink } from "@/lib/site";
import { Avatar, PageHero, toneOf } from "@/components/site/shared";
import { CheckCircle2, ExternalLink, MapPin, MessageCircle } from "lucide-react";

const ORIGIN = "https://fnjee.com";
const hostOf = (url = "") => url.replace(/^https?:\/\//, "").replace(/\/.*$/, "");
const shortName = (n = "") => n.replace(/\s*\(.*?\)\s*/g, "").trim();

// Teachers — the second part of the site (meeting 15 Dec): every teacher has their own profile.
export function TeachersIndex() {
  useSEO({
    title: "Our Teachers — NEET & JEE Faculty · FNJEE.com",
    description: "Meet the FNJEE teachers who set and explain our NEET and JEE test papers: subjects, classes and experience.",
    canonical: `${ORIGIN}/teachers`,
  });
  const [list, setList] = useState(null);
  const [subject, setSubject] = useState("");
  useEffect(() => { api.get("/public/faculty").then((r) => setList(r.data)).catch(() => setList([])); }, []);
  const subjects = [...new Set((list || []).flatMap((t) => t.subjects))];
  const shown = (list || []).filter((t) => !subject || t.subjects.includes(subject));

  return (
    <div data-testid="teachers-page">
      <PageHero title="Our teachers">The people who set our papers, write the solutions and teach the classes. Open a profile to see what each teacher teaches.</PageHero>
      <div className="max-w-6xl mx-auto px-4 sm:px-6 py-10 lg:py-12">
        {subjects.length > 1 && (
          <div className="flex flex-wrap gap-2" role="group" aria-label="Subject">
            {["", ...subjects].map((s) => (
              <button key={s || "all"} type="button" aria-pressed={subject === s} onClick={() => setSubject(s)}
                className={`rounded-xl px-4 py-2 text-[15px] font-semibold border ${subject === s ? "bg-[var(--ink)] border-[var(--ink)] text-white" : "bg-white border-[var(--line)] text-[var(--ink)] hover:border-[var(--blue)]"}`}>
                {s || "All subjects"}
              </button>
            ))}
          </div>
        )}

        {list === null ? <div className="h-40" /> : shown.length === 0 ? (
          <div className="mt-8 rounded-2xl border border-[var(--line)] p-6 sm:p-8" data-testid="teachers-empty">
            <div className="font-display font-bold text-xl text-[var(--ink)]">Teacher profiles are being added</div>
            <p className="mt-2">Each profile will show the teacher's subjects, classes and experience. To talk to us now, call or WhatsApp <a href={CONTACT.phoneHref} className="text-[var(--blue)] font-semibold">{CONTACT.phone}</a>.</p>
          </div>
        ) : (
          <ul className="mt-8 grid sm:grid-cols-2 lg:grid-cols-3 gap-6" data-testid="teachers-list">
            {shown.map((t) => {
              const tone = toneOf(t);
              return (
                <li key={t.id}>
                  <Link to={`/teachers/${t.slug}`} className="block h-full rounded-3xl bg-white border border-[var(--line)] overflow-hidden mkt-lift">
                    <div className="relative h-28" style={{ background: tone.grad }}><div className="absolute inset-0 mkt-dots" aria-hidden="true" /></div>
                    <div className="relative px-6 pb-6 -mt-12">
                      <Avatar t={t} size="h-24 w-24 ring-4 ring-white" text="text-3xl" />
                      <div className="mt-3 font-display font-bold text-2xl text-[var(--ink)]">{t.name}</div>
                      <div className="mt-1 text-[15px] font-semibold" style={{ color: tone.ink }}>
                        {[t.subjects.join(", "), t.experience_years ? `${t.experience_years}+ years teaching` : ""].filter(Boolean).join(" · ")}
                      </div>
                      {t.headline && <p className="mt-3 text-[16px]">{t.headline}</p>}
                      {t.exams.length > 0 && (
                        <div className="mt-4 flex flex-wrap gap-1.5">
                          {t.exams.map((e) => <span key={e} className="rounded-lg bg-[var(--mist)] px-2.5 py-1 text-[13px] font-semibold text-[var(--ink)]">{e}</span>)}
                        </div>
                      )}
                    </div>
                  </Link>
                </li>
              );
            })}
          </ul>
        )}
      </div>
    </div>
  );
}

export function TeacherProfilePage() {
  const { slug } = useParams();
  const [t, setT] = useState(undefined);
  useEffect(() => { api.get(`/public/faculty/${slug}`).then((r) => setT(r.data)).catch(() => setT(null)); }, [slug]);
  useSEO({
    title: t ? `${t.name} — ${t.subjects.join(", ") || "Teacher"} · FNJEE.com` : "Teacher · FNJEE.com",
    description: t ? (t.headline || `${t.name} teaches ${t.subjects.join(", ")} at FNJEE.`) : "FNJEE teacher profile.",
    canonical: `${ORIGIN}/teachers/${slug}`,
    jsonLd: t ? [{ "@context": "https://schema.org", "@type": "Person", name: t.name, jobTitle: "Teacher",
      worksFor: { "@type": "Organization", name: "FNJEE.com" }, knowsAbout: t.subjects, ...(t.website ? { url: t.website } : {}) }] : undefined,
  });

  if (t === undefined) return <div className="h-96" />;
  if (t === null) return (
    <div className="max-w-3xl mx-auto px-4 sm:px-6 py-20">
      <h1 className="font-bold text-3xl">This profile isn't available</h1>
      <p className="mt-3">It may have been moved. See <Link to="/teachers" className="text-[var(--blue)] font-semibold mkt-link">all teachers</Link>.</p>
    </div>
  );
  const tone = toneOf(t);
  const facts = [
    ["Subjects", t.subjects.join(", ")],
    ["Exams", t.exams.join(", ")],
    ["Classes", t.classes.join(", ")],
    ["Experience", t.experience_years ? `${t.experience_years}+ years${t.teaching_since ? ` (teaching since ${t.teaching_since})` : ""}` : ""],
    ["Qualification", t.qualification],
    ["Teaches from", t.location],
  ].filter(([, v]) => v);

  return (
    <div data-testid="teacher-profile-page">
      <section className="relative overflow-hidden text-white mkt-dark" style={{ background: tone.grad }}>
        <div className="absolute inset-0 mkt-dots" aria-hidden="true" />
        <div className="relative max-w-5xl mx-auto px-4 sm:px-6 py-10 lg:py-14 flex flex-wrap items-center gap-6 sm:gap-8">
          <Avatar t={t} size="h-32 w-32 sm:h-40 sm:w-40 ring-4 ring-white/50 shadow-xl" text="text-5xl" />
          <div className="min-w-0 flex-1">
            <Link to="/teachers" className="text-[15px] font-semibold text-white/80 hover:text-white">All teachers</Link>
            <h1 className="mt-1 font-extrabold text-4xl sm:text-5xl">{t.name}</h1>
            {t.headline && <p className="mt-2 text-xl text-white/90">{t.headline}</p>}
            {t.location && <p className="mt-2 inline-flex items-center gap-1.5 text-white/80"><MapPin className="h-4 w-4" aria-hidden="true" />{t.location}</p>}
          </div>
        </div>
      </section>

      <div className="max-w-5xl mx-auto px-4 sm:px-6 py-10 lg:py-12 grid lg:grid-cols-[1fr_320px] gap-8 items-start">
        <div>
          {t.bio && <div className="text-[17px] leading-relaxed whitespace-pre-line max-w-[70ch]">{t.bio}</div>}
          {t.achievements.length > 0 && (
            <div className="mt-8">
              <h2 className="font-bold text-2xl">Highlights</h2>
              <ul className="mt-3 space-y-2">
                {t.achievements.map((a) => <li key={a} className="flex items-start gap-2"><CheckCircle2 className="h-5 w-5 mt-0.5 shrink-0 text-[var(--q-ans)]" aria-hidden="true" />{a}</li>)}
              </ul>
            </div>
          )}
          <div className="mt-10 flex flex-wrap gap-3">
            <Link to="/test-papers" className="mkt-btn-primary px-5 py-3 font-semibold">See the test papers</Link>
            <a href={whatsappLink(`Hello FNJEE, I want to know about ${t.subjects[0] || ""} classes with ${shortName(t.name)}.`)} target="_blank" rel="noopener noreferrer"
              className="inline-flex items-center gap-2 rounded-xl border border-[#BFE8CD] bg-[#E9F9EF] px-5 py-3 font-semibold text-[#0F5132] hover:bg-[#dcf5e5]">
              <MessageCircle className="h-5 w-5" aria-hidden="true" />Ask about classes on WhatsApp
            </a>
          </div>
        </div>
        <aside className="rounded-3xl border border-[var(--line)] bg-white p-6 mkt-shadow">
          <dl className="space-y-4">
            {facts.map(([k, v]) => (
              <div key={k}><dt className="text-[14px] text-[var(--muted)]">{k}</dt><dd className="font-semibold text-[var(--ink)]">{v}</dd></div>
            ))}
          </dl>
          {t.website && (
            <a href={t.website} target="_blank" rel="noopener noreferrer" data-testid="teacher-website"
              className="mt-5 w-full mkt-btn-quiet px-4 py-2.5 font-semibold inline-flex items-center justify-center gap-2">
              Visit {hostOf(t.website)}<ExternalLink className="h-4 w-4" aria-label="opens in a new tab" />
            </a>
          )}
        </aside>
      </div>
    </div>
  );
}

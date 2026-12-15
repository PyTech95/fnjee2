import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { useSEO } from "@/lib/useSEO";
import { api } from "@/lib/api";
import { CONTACT } from "@/lib/site";
import { Avatar } from "./MarketingHome";
import { resolveMediaUrl } from "@/components/QuestionContent";

const ORIGIN = "https://fnjee.com";

// Teachers — the second part of the site (meeting 15 Dec): every teacher has their own profile,
// written by the teacher and shown once the admin turns it on.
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
    <div data-testid="teachers-page" className="max-w-6xl mx-auto px-4 sm:px-6 py-12 lg:py-16">
      <h1 className="font-extrabold text-4xl sm:text-5xl">Our teachers</h1>
      <p className="mt-3 text-lg max-w-2xl">The people who set our papers, write the solutions and teach the live classes. Open a profile to see what each teacher teaches.</p>

      {subjects.length > 1 && (
        <div className="mt-8 flex flex-wrap gap-2" role="group" aria-label="Subject">
          {["", ...subjects].map((s) => (
            <button key={s || "all"} type="button" aria-pressed={subject === s} onClick={() => setSubject(s)}
              className={`rounded-xl px-4 py-2 text-[15px] font-semibold border ${subject === s ? "bg-[var(--ink)] border-[var(--ink)] text-white" : "bg-white border-[var(--line)] text-[var(--ink)] hover:border-[var(--blue)]"}`}>
              {s || "All subjects"}
            </button>
          ))}
        </div>
      )}

      {list === null ? <div className="h-40" /> : shown.length === 0 ? (
        <div className="mt-10 rounded-2xl border border-[var(--line)] p-6 sm:p-8" data-testid="teachers-empty">
          <div className="font-display font-bold text-xl text-[var(--ink)]">Teacher profiles are being added</div>
          <p className="mt-2">Each profile will show the teacher's subjects, classes and experience. To talk to a teacher now, call or WhatsApp <a href={CONTACT.phoneHref} className="text-[var(--blue)] font-semibold">{CONTACT.phone}</a>.</p>
        </div>
      ) : (
        <ul className="mt-10 grid sm:grid-cols-2 lg:grid-cols-3 gap-5" data-testid="teachers-list">
          {shown.map((t) => (
            <li key={t.id}>
              <Link to={`/teachers/${t.slug}`} className="block h-full rounded-2xl border border-[var(--line)] p-6 hover:border-[var(--blue)] transition-colors">
                <Avatar t={t} size="h-20 w-20" />
                <div className="mt-4 font-display font-bold text-2xl text-[var(--ink)]">{t.name}</div>
                <div className="mt-1 text-[15px] text-[var(--muted)]">
                  {[t.subjects.join(", "), t.experience_years ? `${t.experience_years} years teaching` : ""].filter(Boolean).join(" · ")}
                </div>
                {t.headline && <p className="mt-3 text-[16px]">{t.headline}</p>}
                {t.exams.length > 0 && (
                  <div className="mt-4 flex flex-wrap gap-1.5">
                    {t.exams.map((e) => <span key={e} className="rounded-lg bg-[var(--mist)] px-2.5 py-1 text-[13px] font-semibold text-[var(--ink)]">{e}</span>)}
                  </div>
                )}
              </Link>
            </li>
          ))}
        </ul>
      )}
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
      worksFor: { "@type": "Organization", name: "FNJEE.com" }, knowsAbout: t.subjects }] : undefined,
  });

  if (t === undefined) return <div className="h-96" />;
  if (t === null) return (
    <div className="max-w-3xl mx-auto px-4 sm:px-6 py-20">
      <h1 className="font-bold text-3xl">This profile isn't available</h1>
      <p className="mt-3">It may have been moved. See <Link to="/teachers" className="text-[var(--blue)] font-semibold mkt-link">all teachers</Link>.</p>
    </div>
  );
  const facts = [
    ["Subjects", t.subjects.join(", ")],
    ["Exams", t.exams.join(", ")],
    ["Classes", t.classes.join(", ")],
    ["Experience", t.experience_years ? `${t.experience_years} years` : ""],
    ["Qualification", t.qualification],
  ].filter(([, v]) => v);

  return (
    <div data-testid="teacher-profile-page" className="max-w-5xl mx-auto px-4 sm:px-6 py-12 lg:py-16">
      <Link to="/teachers" className="text-[15px] font-semibold text-[var(--blue)] mkt-link">All teachers</Link>
      <div className="mt-6 grid md:grid-cols-[220px_1fr] gap-8 items-start">
        <div>
          {t.photo ? <img src={resolveMediaUrl(t.photo)} alt={t.name} className="w-full max-w-[220px] aspect-square rounded-3xl object-cover bg-[var(--mist)]" />
            : <Avatar t={t} size="h-40 w-40 text-4xl" />}
        </div>
        <div>
          <h1 className="font-extrabold text-4xl sm:text-5xl">{t.name}</h1>
          {t.headline && <p className="mt-3 text-xl">{t.headline}</p>}
          {facts.length > 0 && (
            <dl className="mt-6 grid sm:grid-cols-2 gap-x-8 gap-y-3 border-y border-[var(--line)] py-5">
              {facts.map(([k, v]) => (
                <div key={k}><dt className="text-[14px] text-[var(--muted)]">{k}</dt><dd className="font-semibold text-[var(--ink)]">{v}</dd></div>
              ))}
            </dl>
          )}
          {t.bio && <div className="mt-6 text-[17px] leading-relaxed whitespace-pre-line max-w-[70ch]">{t.bio}</div>}
          {t.achievements.length > 0 && (
            <div className="mt-8">
              <h2 className="font-bold text-2xl">Highlights</h2>
              <ul className="mt-3 space-y-2 list-disc pl-5">{t.achievements.map((a) => <li key={a}>{a}</li>)}</ul>
            </div>
          )}
          <div className="mt-10 flex flex-wrap gap-3">
            <Link to="/test-papers" className="mkt-btn-primary px-5 py-3 font-semibold">See the test papers</Link>
            <a href={CONTACT.whatsappHref} target="_blank" rel="noopener noreferrer" className="mkt-btn-quiet px-5 py-3 font-semibold">Ask about classes on WhatsApp</a>
          </div>
        </div>
      </div>
    </div>
  );
}

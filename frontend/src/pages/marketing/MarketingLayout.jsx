import { Link, NavLink, Outlet, useLocation, Navigate } from "react-router-dom";
import { useAuth } from "@/contexts/AuthContext";
import { isNativeApp, dashboardFor } from "@/lib/native";
import { useState, useEffect, useRef } from "react";
import { Menu, X, ChevronDown, Phone, Mail, MessageCircle } from "lucide-react";
import { CONTACT, examYear } from "@/lib/site";
import { AnnouncementBar, FloatingContact } from "@/components/site/shared";

// Meeting 15 Dec: navigation like the reference site, but simpler — two clear parts (Test papers and
// Teachers), then Courses, Free and Contact. Each menu is a short list of plain links.
function menus() {
  const y1 = examYear(1), y2 = examYear(2);
  return [
    {
      id: "papers", label: "Test papers",
      groups: [
        { title: "NEET", links: [
          { to: "/test-papers?exam=neet&type=full_length", label: "Full-length papers" },
          { to: "/test-papers?exam=neet&type=part_wise", label: "Part-wise papers" },
          { to: "/test-papers?exam=neet&subject=Physics", label: "Physics CBT" },
          { to: "/test-papers?exam=neet&subject=Chemistry", label: "Chemistry CBT" },
          { to: "/test-papers?exam=neet&subject=Biology", label: "Biology CBT" },
        ] },
        { title: "JEE Main", links: [
          { to: "/test-papers?exam=jee-main&type=full_length", label: "Full-length papers" },
          { to: "/test-papers?exam=jee-main&type=part_wise", label: "Part-wise papers" },
        ] },
        { title: "JEE Advanced", links: [
          { to: "/test-papers?exam=jee-advanced&type=full_length", label: "Full-length papers" },
          { to: "/test-papers?exam=jee-advanced&type=part_wise", label: "Part-wise papers" },
        ] },
        { title: "Class 9–10 and Boards", links: [
          { to: "/test-papers?exam=foundation", label: "Pre-Foundation tests" },
          { to: "/test-papers?exam=board&type=subjective", label: "Board subjective papers" },
          { to: "/test-papers?type=sample", label: "Sample papers" },
        ] },
      ],
      footer: { to: "/test-papers", label: "See every paper and its date" },
    },
    { id: "teachers", label: "Teachers", to: "/teachers" },
    {
      id: "courses", label: "Courses",
      groups: [
        { title: "By class", links: [
          { to: "/courses?c=Class%209", label: "Class 9–10 · Pre-Foundation" },
          { to: "/courses?c=Class%2011", label: "Class 11" },
          { to: "/courses?c=Class%2012", label: "Class 12" },
          { to: "/courses?c=Dropper", label: "Droppers" },
        ] },
        { title: "By exam", links: [
          { to: `/courses?t=NEET%20${y1}`, label: `NEET ${y1}` },
          { to: `/courses?t=NEET%20${y2}`, label: `NEET ${y2}` },
          { to: `/courses?t=JEE%20${y1}`, label: `JEE ${y1}` },
          { to: `/courses?t=JEE%20${y2}`, label: `JEE ${y2}` },
        ] },
        { title: "More", links: [
          { to: "/courses/board-subjective-papers", label: "Board exam papers" },
          { to: "/pricing", label: "Fees and plans" },
          { to: "/olympiads", label: "Olympiads" },
        ] },
      ],
      footer: { to: "/courses", label: "All courses" },
    },
    {
      id: "free", label: "Free",
      groups: [
        { title: "Try the exam", links: [
          { to: "/demo?exam=NEET", label: "NEET demo test" },
          { to: "/demo?exam=JEE", label: "JEE demo test" },
        ] },
        { title: "Practise", links: [
          { to: "/free#dpp", label: "Today's DPP" },
          { to: "/test-papers?type=sample", label: "Sample papers" },
          { to: "/test-papers?exam=board&type=subjective", label: "Board subjective papers" },
        ] },
        { title: "Revise", links: [
          { to: "/free#formula-charts", label: "Formula charts" },
          { to: "/blog", label: "Study guides" },
        ] },
      ],
      footer: { to: "/free", label: "Everything that's free" },
    },
    { id: "contact", label: "Contact", to: "/contact" },
  ];
}

export default function MarketingLayout() {
  const [mobile, setMobile] = useState(false);
  const [open, setOpen] = useState(null);           // id of the open desktop menu
  const loc = useLocation();
  const { user, loading } = useAuth();
  const headerRef = useRef(null);
  useEffect(() => { setMobile(false); setOpen(null); }, [loc.pathname, loc.search, loc.hash]);
  useEffect(() => {
    if (!open) return;
    const onKey = (e) => { if (e.key === "Escape") setOpen(null); };
    const onClick = (e) => { if (headerRef.current && !headerRef.current.contains(e.target)) setOpen(null); };
    document.addEventListener("keydown", onKey);
    document.addEventListener("mousedown", onClick);
    return () => { document.removeEventListener("keydown", onKey); document.removeEventListener("mousedown", onClick); };
  }, [open]);

  // Inside the Android / iOS app the marketing site (pricing, courses…) is skipped: the app is
  // for studying, and app stores don't allow selling outside their in-app purchase systems.
  if (isNativeApp()) {
    if (loading) return null;
    return <Navigate to={user ? dashboardFor(user.role) : "/login"} replace />;
  }

  const MENUS = menus();
  const current = MENUS.find((m) => m.id === open);

  return (
    <div data-testid="marketing-layout" className="mkt min-h-screen flex flex-col">
      <AnnouncementBar />
      <header ref={headerRef} className="sticky top-0 z-50 bg-white/95 backdrop-blur border-b border-[var(--line)]">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 h-[68px] flex items-center justify-between gap-4">
          <Link to="/" className="flex items-center shrink-0" data-testid="brand-link" aria-label="FNJEE home">
            <img src="/fnjee-logo.png" alt="FNJEE.com — Forum for NEET JEE" className="h-10 w-auto" />
          </Link>

          <nav className="hidden lg:flex items-center gap-1" aria-label="Main">
            {MENUS.map((m) => m.to ? (
              <NavLink key={m.id} to={m.to} data-testid={`marketing-nav-${m.id}`}
                className={({ isActive }) => `px-3.5 py-2 rounded-lg text-[15px] font-semibold transition-colors ${isActive ? "text-[var(--blue)]" : "text-[var(--ink)] hover:bg-[var(--mist)]"}`}>
                {m.label}
              </NavLink>
            ) : (
              <button key={m.id} type="button" data-testid={`marketing-nav-${m.id}`}
                aria-expanded={open === m.id} aria-controls="site-menu-panel"
                onClick={() => setOpen(open === m.id ? null : m.id)}
                onMouseEnter={() => open && setOpen(m.id)}
                className={`px-3.5 py-2 rounded-lg text-[15px] font-semibold inline-flex items-center gap-1 transition-colors ${open === m.id ? "bg-[var(--mist)] text-[var(--blue)]" : "text-[var(--ink)] hover:bg-[var(--mist)]"}`}>
                {m.label}
                <ChevronDown className={`h-4 w-4 transition-transform ${open === m.id ? "rotate-180" : ""}`} aria-hidden="true" />
              </button>
            ))}
          </nav>

          <div className="hidden lg:flex items-center gap-2 shrink-0">
            <Link to="/demo" data-testid="header-demo-test" className="px-3 py-2 rounded-lg text-[15px] font-semibold text-[var(--blue)] hover:bg-[var(--mist)]">Free demo test</Link>
            {user ? (
              <Link to={dashboardFor(user.role)} className="mkt-btn-primary px-5 py-2.5 text-[15px] font-semibold">My dashboard</Link>
            ) : (
              <>
                <Link to="/login" data-testid="header-signin" className="px-3 py-2 rounded-lg text-[15px] font-semibold text-[var(--ink)] hover:bg-[var(--mist)]">Sign in</Link>
                <Link to="/signup" data-testid="header-start-free" className="mkt-btn-primary px-5 py-2.5 text-[15px] font-semibold">Start free</Link>
              </>
            )}
          </div>

          <button data-testid="mobile-menu-btn" className="lg:hidden p-2 -mr-2 rounded-lg text-[var(--ink)]" onClick={() => setMobile((v) => !v)}
            aria-label={mobile ? "Close menu" : "Open menu"} aria-expanded={mobile}>
            {mobile ? <X className="h-6 w-6" /> : <Menu className="h-6 w-6" />}
          </button>
        </div>

        {/* desktop menu panel */}
        {current && (
          <div id="site-menu-panel" data-testid={`menu-panel-${current.id}`} className="hidden lg:block absolute inset-x-0 top-full bg-white border-b border-[var(--line)] shadow-[0_24px_40px_-28px_rgba(10,34,80,.45)]">
            <div className="max-w-7xl mx-auto px-6 py-7">
              <div className={`grid gap-8 ${current.groups.length === 4 ? "grid-cols-4" : "grid-cols-3"}`}>
                {current.groups.map((g) => (
                  <div key={g.title}>
                    <div className="text-sm font-semibold text-[var(--muted)] mb-2">{g.title}</div>
                    <ul className="space-y-0.5">
                      {g.links.map((l) => (
                        <li key={l.to}><Link to={l.to} className="block -mx-2 px-2 py-1.5 rounded-md text-[16px] font-medium text-[var(--ink)] hover:bg-[var(--mist)] hover:text-[var(--blue)]">{l.label}</Link></li>
                      ))}
                    </ul>
                  </div>
                ))}
              </div>
              {current.footer && (
                <div className="mt-6 pt-4 border-t border-[var(--line)]">
                  <Link to={current.footer.to} className="text-[15px] font-semibold text-[var(--blue)] mkt-link">{current.footer.label}</Link>
                </div>
              )}
            </div>
          </div>
        )}

        {/* mobile menu */}
        {mobile && (
          <div className="lg:hidden border-t border-[var(--line)] bg-white max-h-[calc(100vh-68px)] overflow-y-auto" data-testid="mobile-menu">
            <div className="px-4 py-3">
              {MENUS.map((m) => m.to ? (
                <Link key={m.id} to={m.to} className="block py-3 text-[17px] font-semibold text-[var(--ink)] border-b border-[var(--line)]">{m.label}</Link>
              ) : (
                <details key={m.id} className="group border-b border-[var(--line)]">
                  <summary className="list-none py-3 flex items-center justify-between text-[17px] font-semibold text-[var(--ink)] cursor-pointer">
                    {m.label}<ChevronDown className="h-5 w-5 transition-transform group-open:rotate-180" aria-hidden="true" />
                  </summary>
                  <div className="pb-3 space-y-3">
                    {m.groups.map((g) => (
                      <div key={g.title}>
                        <div className="text-sm font-semibold text-[var(--muted)]">{g.title}</div>
                        <div className="mt-1 flex flex-col">
                          {g.links.map((l) => <Link key={l.to} to={l.to} className="py-1.5 text-[16px] text-[var(--ink)]">{l.label}</Link>)}
                        </div>
                      </div>
                    ))}
                  </div>
                </details>
              ))}
              <div className="pt-4 pb-2 grid grid-cols-2 gap-2">
                <Link to="/demo" className="mkt-btn-quiet py-3 text-center font-semibold">Free demo test</Link>
                {user
                  ? <Link to={dashboardFor(user.role)} className="mkt-btn-primary py-3 text-center font-semibold">My dashboard</Link>
                  : <Link to="/signup" className="mkt-btn-primary py-3 text-center font-semibold">Start free</Link>}
              </div>
              {!user && <Link to="/login" className="block py-2 text-center font-semibold text-[var(--blue)]">Sign in</Link>}
            </div>
          </div>
        )}
      </header>

      <main className="flex-1"><Outlet /></main>

      <SiteFooter />
      <FloatingContact />
    </div>
  );
}

function SiteFooter() {
  const y1 = examYear(1);
  return (
    <footer className="bg-[var(--ink)] text-white/80">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 py-14">
        <div className="grid gap-10 lg:grid-cols-[1.2fr_2fr]">
          <div>
            <div className="inline-flex rounded-xl bg-white px-3 py-2"><img src="/fnjee-logo.png" alt="FNJEE.com" className="h-9 w-auto" /></div>
            <p className="mt-4 max-w-sm text-[15px] leading-relaxed text-white/70">
              Computer-based test papers for NEET and JEE, set and explained by our teachers. Practise on the same screen you will see on exam day.
            </p>
            <ul className="mt-5 space-y-2 text-[15px]">
              <li><a href={CONTACT.phoneHref} className="inline-flex items-center gap-2 text-white hover:text-[var(--sky)]"><Phone className="h-4 w-4" aria-hidden="true" />{CONTACT.phone}</a></li>
              <li><a href={CONTACT.whatsappHref} target="_blank" rel="noopener noreferrer" className="inline-flex items-center gap-2 text-white hover:text-[var(--sky)]"><MessageCircle className="h-4 w-4" aria-hidden="true" />WhatsApp us</a></li>
              <li><a href={CONTACT.emailHref} className="inline-flex items-center gap-2 text-white hover:text-[var(--sky)]"><Mail className="h-4 w-4" aria-hidden="true" />{CONTACT.email}</a></li>
            </ul>
          </div>
          <div className="grid grid-cols-2 md:grid-cols-4 gap-8">
            <FooterCol title="Test papers" links={[
              { to: "/test-papers?exam=neet", label: "NEET papers" },
              { to: "/test-papers?exam=jee-main", label: "JEE Main papers" },
              { to: "/test-papers?exam=jee-advanced", label: "JEE Advanced papers" },
              { to: "/test-papers?exam=board&type=subjective", label: "Board subjective papers" },
              { to: "/test-papers", label: "Test schedule" },
            ]} />
            <FooterCol title="Learn" links={[
              { to: "/teachers", label: "Our teachers" },
              { to: "/courses", label: `Courses for ${y1}` },
              { to: "/courses?c=Class%209", label: "Class 9–10 Pre-Foundation" },
              { to: "/pricing", label: "Fees and plans" },
            ]} />
            <FooterCol title="Free" links={[
              { to: "/demo", label: "Free demo test" },
              { to: "/free#dpp", label: "Today's DPP" },
              { to: "/free#formula-charts", label: "Formula charts" },
              { to: "/blog", label: "Study guides" },
            ]} />
            <FooterCol title="FNJEE" links={[
              { to: "/contact", label: "Contact" },
              { to: "/faq", label: "Questions and answers" },
              { to: "/cities", label: "Cities" },
              { to: "/privacy", label: "Privacy policy" },
              { to: "/terms", label: "Terms of use" },
              { to: "/delete-account", label: "Delete account" },
            ]} />
          </div>
        </div>
      </div>
      <div className="border-t border-white/10">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 py-5 text-sm text-white/55">
          © {new Date().getFullYear()} FNJEE.com · Forum for NEET JEE
        </div>
      </div>
    </footer>
  );
}

function FooterCol({ title, links }) {
  return (
    <div>
      <div className="text-[15px] font-semibold text-white mb-3">{title}</div>
      <ul className="space-y-2">
        {links.map((l) => (
          <li key={l.to}><Link to={l.to} className="text-[15px] text-white/70 hover:text-white">{l.label}</Link></li>
        ))}
      </ul>
    </div>
  );
}

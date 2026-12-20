// Site-wide facts for the public pages (meeting 15 Dec).

// Contact — fnjee.com email and the call / WhatsApp number.
export const CONTACT = {
  phone: "+91 93183 52433",
  phoneHref: "tel:+919318352433",
  whatsappHref: "https://wa.me/919318352433",
  email: "support@fnjee.com",
  emailHref: "mailto:support@fnjee.com",
  playHref: "https://play.google.com/store/apps/details?id=com.fnjee.app",
};
export const whatsappLink = (text) => `${CONTACT.whatsappHref}?text=${encodeURIComponent(text)}`;

// The NEET / JEE sitting a batch aims at, worked out from today so years change by themselves.
// NEET is in May and JEE finishes by June: from June the next sitting is next year.
// (Same rule as exam_year() in the backend.)
export function examYear(yearsAhead = 1, now = new Date()) {
  const first = now.getMonth() >= 5 ? now.getFullYear() + 1 : now.getFullYear();
  return first + Math.max(1, yearsAhead) - 1;
}

export const EXAMS = [
  { id: "NEET", label: "NEET", subjects: ["Physics", "Chemistry", "Biology"] },
  { id: "JEE Main", label: "JEE Main", subjects: ["Physics", "Chemistry", "Mathematics"] },
  { id: "JEE Advanced", label: "JEE Advanced", subjects: ["Physics", "Chemistry", "Mathematics"] },
  { id: "Foundation", label: "Class 9–10", subjects: ["Physics", "Chemistry", "Biology", "Mathematics"] },
  { id: "Board", label: "Boards", subjects: ["Physics", "Chemistry", "Biology", "Mathematics"] },
  { id: "Olympiad", label: "Olympiad", subjects: ["Mathematics", "Physics", "Chemistry", "Biology"] },
  { id: "CUET", label: "CUET", subjects: ["Physics", "Chemistry", "Biology", "Mathematics"] },
];

export const PAPER_TYPES = {
  full_length: "Full-length",
  part_wise: "Part-wise",
  subjective: "Subjective",
  sample: "Sample paper",
};

export const examSlug = (id) => (id || "").toLowerCase().replace(/\s+/g, "-");
export const examFromSlug = (slug) => EXAMS.find((e) => examSlug(e.id) === (slug || "").toLowerCase())?.id || "";

// "JEE" / "NEET" / "JEE + NEET" (a student's sign-up choice) → the exams whose papers they see first.
export function examsForTarget(target = "") {
  const t = String(target).toUpperCase();
  const out = [];
  if (t.includes("NEET")) out.push("NEET");
  if (t.includes("JEE")) out.push("JEE Main", "JEE Advanced");
  if (t.includes("9") || t.includes("FOUNDATION")) out.push("Foundation");
  if (t.includes("BOARD")) out.push("Board");
  if (t.includes("OLYMPIAD")) out.push("Olympiad");
  if (t.includes("CUET")) out.push("CUET");
  return out;
}

const IST = { timeZone: "Asia/Kolkata" };
export const fmtDay = (iso) => new Date(iso).toLocaleDateString("en-IN", { ...IST, weekday: "short", day: "numeric", month: "short" });
export const fmtTime = (iso) => new Date(iso).toLocaleTimeString("en-IN", { ...IST, hour: "numeric", minute: "2-digit" });
export const fmtWhen = (iso) => `${fmtDay(iso)}, ${fmtTime(iso)}`;
export const dayNum = (iso) => new Date(iso).toLocaleDateString("en-IN", { ...IST, day: "numeric" });
export const monShort = (iso) => new Date(iso).toLocaleDateString("en-IN", { ...IST, month: "short" });

// Same rules as paper_exam() / paper_type_of() / paper_is_free() in the backend, for test docs.
export function paperExam(t) {
  if (EXAMS.some((e) => e.id === t.exam)) return t.exam;
  const title = (t.title || "").toLowerCase();
  if (title.includes("advanced")) return "JEE Advanced";
  if (title.includes("jee")) return "JEE Main";
  if (title.includes("neet")) return "NEET";
  if (title.includes("board") || title.includes("cbse")) return "Board";
  if (title.includes("olympiad")) return "Olympiad";
  if (title.includes("cuet")) return "CUET";
  const subs = t.subjects || [];
  if (subs.includes("Mathematics")) return "JEE Main";
  if (subs.includes("Biology")) return "NEET";
  return null;
}
export function paperType(t) {
  if (PAPER_TYPES[t.paper_type]) return t.paper_type;
  if (["chapter_wise", "topic_wise"].includes(t.exam_type)) return "part_wise";
  if (t.exam_type === "subjective") return "subjective";
  return "full_length";
}
export const paperFree = (t) => !!(t.is_free || t.is_demo || ["subjective", "sample"].includes(paperType(t)));

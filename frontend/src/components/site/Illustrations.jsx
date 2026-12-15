import { useId } from "react";
import { useReducedMotion } from "framer-motion";

// Original SVG artwork for the public site. Each picture has a small looping motion
// (electrons orbit, bubbles rise, a ball flies the parabola) that stops for "reduce motion".

const ORBIT = "M 18,100 a 82,30 0 1,0 164,0 a 82,30 0 1,0 -164,0";

export function AtomArt({ className = "", tone = "light" }) {
  const still = useReducedMotion();
  const id = useId().replace(/:/g, "");
  const ring = tone === "light" ? "rgba(255,255,255,.75)" : "#0054CE";
  const dot = tone === "light" ? "#FFD23F" : "#00B3FE";
  return (
    <svg viewBox="0 0 200 200" className={className} aria-hidden="true">
      <defs>
        <radialGradient id={`core${id}`} cx="35%" cy="30%">
          <stop offset="0" stopColor={tone === "light" ? "#ffffff" : "#FFE58A"} /><stop offset="1" stopColor={tone === "light" ? "#BFE9FF" : "#F4A300"} />
        </radialGradient>
      </defs>
      {[0, 60, 120].map((r, i) => (
        <g key={r} transform={`rotate(${r} 100 100)`}>
          <path d={ORBIT} fill="none" stroke={ring} strokeWidth="2.2" />
          <circle r="6.5" fill={dot} cx={still ? 18 : 0} cy={still ? 100 : 0}>
            {still ? null : <animateMotion dur={`${3.4 + i * 0.9}s`} repeatCount="indefinite" path={ORBIT} />}
          </circle>
        </g>
      ))}
      <circle cx="100" cy="100" r="17" fill={`url(#core${id})`} />
      <circle cx="94" cy="94" r="5" fill="#fff" opacity=".55" />
    </svg>
  );
}

export function BenzeneArt({ className = "", stroke = "rgba(255,255,255,.8)" }) {
  return (
    <svg viewBox="0 0 120 120" className={className} aria-hidden="true">
      <g className="mkt-spin" style={{ "--d": "40s" }}>
        <polygon points="60,10 103,35 103,85 60,110 17,85 17,35" fill="none" stroke={stroke} strokeWidth="3" strokeLinejoin="round" />
        <circle cx="60" cy="60" r="27" fill="none" stroke={stroke} strokeWidth="2.5" strokeDasharray="6 7" />
      </g>
    </svg>
  );
}

export function DnaArt({ className = "", a = "#1FA463", b = "#00B3FE" }) {
  const rungs = Array.from({ length: 9 }, (_, i) => i);
  return (
    <svg viewBox="0 0 120 220" className={className} aria-hidden="true">
      {rungs.map((i) => {
        const y = 22 + i * 22;
        const x = 60 + Math.sin((i / 8) * Math.PI * 2) * 34;
        return <line key={i} x1={x} y1={y} x2={120 - x} y2={y} stroke={i % 2 ? a : b} strokeWidth="4" strokeLinecap="round" opacity=".55" />;
      })}
      <path d="M60,10 C110,40 110,70 60,100 C10,130 10,160 60,190 C85,205 95,212 100,216" fill="none" stroke={a} strokeWidth="6" strokeLinecap="round" className="mkt-draw-loop" style={{ "--len": 330 }} />
      <path d="M60,10 C10,40 10,70 60,100 C110,130 110,160 60,190 C35,205 25,212 20,216" fill="none" stroke={b} strokeWidth="6" strokeLinecap="round" className="mkt-draw-loop" style={{ "--len": 330 }} />
    </svg>
  );
}

export function FlaskArt({ className = "" }) {
  const id = useId().replace(/:/g, "");
  return (
    <svg viewBox="0 0 200 200" className={className} aria-hidden="true">
      <defs>
        <linearGradient id={`liq${id}`} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#FFB547" /><stop offset="1" stopColor="#F07A1A" />
        </linearGradient>
        <clipPath id={`clip${id}`}><path d="M82,30 h36 v52 l44,78 a12,12 0 0 1 -10,18 h-104 a12,12 0 0 1 -10,-18 l44,-78 z" /></clipPath>
      </defs>
      <g clipPath={`url(#clip${id})`}>
        <rect x="20" y="112" width="160" height="80" fill={`url(#liq${id})`} />
        <path d="M20,112 q20,-9 40,0 t40,0 t40,0 t40,0 v10 h-160 z" fill="#FFD08A" />
        {[[72, 168, 5, 0], [100, 176, 7, 0.7], [126, 166, 4, 1.3], [88, 150, 3.5, 1.9], [114, 148, 5, 0.3]].map(([cx, cy, r, d], i) => (
          <circle key={i} cx={cx} cy={cy} r={r} fill="#fff" opacity=".8" className="mkt-bubble" style={{ "--delay": `${d}s`, "--d": `${2.2 + i * 0.3}s` }} />
        ))}
      </g>
      <path d="M82,30 h36 v52 l44,78 a12,12 0 0 1 -10,18 h-104 a12,12 0 0 1 -10,-18 l44,-78 z" fill="none" stroke="#0A2250" strokeWidth="5" strokeLinejoin="round" />
      <rect x="74" y="20" width="52" height="12" rx="6" fill="#0A2250" />
      {[[100, 8, 4, 0.2], [112, 2, 3, 1.1], [90, 0, 2.5, 1.7]].map(([cx, cy, r, d], i) => (
        <circle key={i} cx={cx} cy={cy + 12} r={r} fill="#F07A1A" opacity=".7" className="mkt-bubble" style={{ "--delay": `${d}s` }} />
      ))}
    </svg>
  );
}

const FLIGHT = "M 30,150 Q 100,-10 170,150";
export function ProjectileArt({ className = "" }) {
  const still = useReducedMotion();
  return (
    <svg viewBox="0 0 200 180" className={className} aria-hidden="true">
      <line x1="22" y1="150" x2="186" y2="150" stroke="#0A2250" strokeWidth="4" strokeLinecap="round" />
      <line x1="30" y1="158" x2="30" y2="22" stroke="#0A2250" strokeWidth="4" strokeLinecap="round" />
      <path d={FLIGHT} fill="none" stroke="#0054CE" strokeWidth="4" strokeDasharray="3 9" strokeLinecap="round" />
      <path d="M52,150 A22,22 0 0 0 44,133" fill="none" stroke="#E8542F" strokeWidth="3.5" strokeLinecap="round" />
      <text x="58" y="140" fontSize="15" fontWeight="700" fill="#E8542F">θ</text>
      <line x1="100" y1="70" x2="100" y2="150" stroke="#7B4FD0" strokeWidth="2.5" strokeDasharray="5 5" />
      <text x="106" y="112" fontSize="14" fontWeight="700" fill="#7B4FD0">H</text>
      <circle r="10" fill="#F4B840" stroke="#0A2250" strokeWidth="3" cx={still ? 100 : 0} cy={still ? 70 : 0}>
        {still ? null : <animateMotion dur="3.2s" repeatCount="indefinite" path={FLIGHT} keyPoints="0;1;1" keyTimes="0;0.8;1" calcMode="linear" />}
      </circle>
    </svg>
  );
}

export function GraphArt({ className = "" }) {
  return (
    <svg viewBox="0 0 200 180" className={className} aria-hidden="true">
      {[50, 80, 110, 140].map((y) => <line key={y} x1="30" y1={y} x2="186" y2={y} stroke="#D6CCF5" strokeWidth="1.5" />)}
      {[60, 90, 120, 150].map((x) => <line key={x} x1={x} y1="24" x2={x} y2="158" stroke="#D6CCF5" strokeWidth="1.5" />)}
      <line x1="22" y1="150" x2="186" y2="150" stroke="#0A2250" strokeWidth="4" strokeLinecap="round" />
      <line x1="30" y1="158" x2="30" y2="22" stroke="#0A2250" strokeWidth="4" strokeLinecap="round" />
      <path d="M30,140 C60,140 70,40 100,40 C130,40 140,120 180,30" fill="none" stroke="#7B4FD0" strokeWidth="5" strokeLinecap="round" className="mkt-draw-loop" style={{ "--len": 300 }} />
      <path d="M100,40 L100,150" stroke="#7B4FD0" strokeWidth="2" strokeDasharray="5 5" />
      <circle cx="100" cy="40" r="7" fill="#F4B840" stroke="#0A2250" strokeWidth="3" className="mkt-blink" />
      <text x="134" y="92" fontSize="26" fontWeight="700" fill="#0A2250" fontStyle="italic">∫</text>
      <text x="150" y="88" fontSize="14" fontWeight="700" fill="#0A2250">f(x)dx</text>
    </svg>
  );
}

export function PaperArt({ className = "" }) {
  return (
    <svg viewBox="0 0 220 180" className={className} aria-hidden="true">
      <rect x="44" y="22" width="112" height="142" rx="10" fill="#C9DAFB" transform="rotate(-6 100 93)" />
      <rect x="50" y="18" width="112" height="146" rx="10" fill="#fff" stroke="#0A2250" strokeWidth="4" />
      <rect x="64" y="32" width="60" height="8" rx="4" fill="#0054CE" />
      {[0, 1, 2, 3].map((i) => (
        <g key={i}>
          <rect x="64" y={54 + i * 24} width="50" height="6" rx="3" fill="#C4CFE0" />
          {[0, 1, 2, 3].map((j) => (
            <circle key={j} cx={124 + j * 9} cy={57 + i * 24} r="3.6" fill={j === (i + 1) % 4 ? "#1FA463" : "#fff"} stroke={j === (i + 1) % 4 ? "#1FA463" : "#9AA9C2"} strokeWidth="1.6" />
          ))}
        </g>
      ))}
      <circle cx="170" cy="126" r="34" fill="#FFD23F" stroke="#0A2250" strokeWidth="4" />
      <circle cx="170" cy="126" r="3.5" fill="#0A2250" />
      <line x1="170" y1="126" x2="170" y2="104" stroke="#0A2250" strokeWidth="4" strokeLinecap="round" className="mkt-tick" style={{ "--d": "8s" }} />
      <line x1="170" y1="126" x2="184" y2="126" stroke="#0A2250" strokeWidth="4" strokeLinecap="round" />
    </svg>
  );
}

export function StackArt({ className = "" }) {
  const cards = [["#FFD9CF", "#E8542F", "Ch 3", 0], ["#D9F2E4", "#1FA463", "Ch 2", 0.5], ["#DCE8FF", "#0054CE", "Ch 1", 1]];
  return (
    <svg viewBox="0 0 220 180" className={className} aria-hidden="true">
      {cards.map(([bg, ink, label, d], i) => (
        <g key={label} className="mkt-float-s" style={{ "--delay": `${d}s`, "--d": "4.5s" }}>
          <rect x={36 + i * 22} y={24 + i * 26} width="120" height="76" rx="12" fill={bg} stroke="#0A2250" strokeWidth="4" />
          <rect x={50 + i * 22} y={38 + i * 26} width="44" height="20" rx="10" fill={ink} />
          <text x={72 + i * 22} y={52.5 + i * 26} textAnchor="middle" fontSize="12" fontWeight="700" fill="#fff">{label}</text>
          <rect x={50 + i * 22} y={68 + i * 26} width="80" height="6" rx="3" fill="#0A2250" opacity=".25" />
          <rect x={50 + i * 22} y={80 + i * 26} width="56" height="6" rx="3" fill="#0A2250" opacity=".25" />
        </g>
      ))}
    </svg>
  );
}

export function BooksArt({ className = "" }) {
  return (
    <svg viewBox="0 0 220 180" className={className} aria-hidden="true">
      <rect x="40" y="118" width="130" height="28" rx="6" fill="#0054CE" stroke="#0A2250" strokeWidth="4" />
      <rect x="52" y="90" width="120" height="28" rx="6" fill="#F4B840" stroke="#0A2250" strokeWidth="4" />
      <rect x="44" y="62" width="112" height="28" rx="6" fill="#1FA463" stroke="#0A2250" strokeWidth="4" />
      <rect x="56" y="126" width="36" height="6" rx="3" fill="#fff" opacity=".8" />
      <rect x="66" y="98" width="36" height="6" rx="3" fill="#0A2250" opacity=".5" />
      <rect x="58" y="70" width="36" height="6" rx="3" fill="#fff" opacity=".8" />
      <g className="mkt-float-s" style={{ "--d": "3.6s" }}>
        <path d="M150,20 l18,18 l-52,52 l-22,4 l4,-22 z" fill="#FFD23F" stroke="#0A2250" strokeWidth="4" strokeLinejoin="round" />
        <path d="M98,72 l-4,22 l22,-4 z" fill="#0A2250" />
        <path d="M150,20 l18,18" stroke="#E8542F" strokeWidth="9" strokeLinecap="round" />
      </g>
      <line x1="24" y1="148" x2="196" y2="148" stroke="#0A2250" strokeWidth="4" strokeLinecap="round" />
    </svg>
  );
}

export function BoardArt({ className = "" }) {
  return (
    <svg viewBox="0 0 220 180" className={className} aria-hidden="true">
      <rect x="20" y="18" width="180" height="120" rx="10" fill="#17503A" stroke="#8A5A2B" strokeWidth="8" />
      <text x="36" y="50" fontSize="16" fontWeight="700" fill="#FFE58A" fontStyle="italic">F = ma</text>
      <text x="36" y="76" fontSize="14" fontWeight="600" fill="#fff" fontStyle="italic">v² = u² + 2as</text>
      <path d="M36,112 q14,-28 28,0 t28,0 t28,0 t28,0" fill="none" stroke="#7FE3FF" strokeWidth="3.5" strokeLinecap="round" className="mkt-draw-loop" style={{ "--len": 220 }} />
      <circle cx="170" cy="52" r="16" fill="none" stroke="#fff" strokeWidth="2.5" strokeDasharray="4 5" className="mkt-spin" style={{ "--d": "14s" }} />
      <rect x="84" y="142" width="52" height="8" rx="4" fill="#8A5A2B" />
      <rect x="92" y="150" width="10" height="20" rx="3" fill="#8A5A2B" /><rect x="118" y="150" width="10" height="20" rx="3" fill="#8A5A2B" />
    </svg>
  );
}

export function PendulumArt({ className = "" }) {
  return (
    <svg viewBox="0 0 120 150" className={className} aria-hidden="true">
      <rect x="20" y="8" width="80" height="8" rx="4" fill="rgba(255,255,255,.8)" />
      <g className="mkt-swing">
        <line x1="60" y1="14" x2="60" y2="110" stroke="rgba(255,255,255,.8)" strokeWidth="3" />
        <circle cx="60" cy="120" r="15" fill="#FFD23F" />
      </g>
    </svg>
  );
}

/* A phone showing a result screen: the score ring fills and the subject bars grow. */
export function PhoneResultArt({ className = "" }) {
  const still = useReducedMotion();
  const C = 2 * Math.PI * 44;
  const bars = [["Physics", "#0054CE", 0.78], ["Chemistry", "#F07A1A", 0.86], ["Biology", "#1FA463", 0.92]];
  return (
    <svg viewBox="0 0 240 440" className={className} aria-hidden="true">
      <rect x="8" y="8" width="224" height="424" rx="36" fill="#0A2250" stroke="#2B4C8F" strokeWidth="4" />
      <rect x="20" y="22" width="200" height="396" rx="26" fill="#F5F8FD" />
      <rect x="92" y="28" width="56" height="10" rx="5" fill="#0A2250" />
      <text x="36" y="72" fontSize="15" fontWeight="700" fill="#0A2250">Your result</text>
      <text x="36" y="90" fontSize="10.5" fill="#64718A">Sample screen</text>
      <circle cx="120" cy="158" r="44" fill="none" stroke="#DDE6F3" strokeWidth="12" />
      <circle cx="120" cy="158" r="44" fill="none" stroke="#1FA463" strokeWidth="12" strokeLinecap="round"
        strokeDasharray={C} strokeDashoffset={still ? C * 0.15 : C} transform="rotate(-90 120 158)">
        {still ? null : <animate attributeName="stroke-dashoffset" from={C} to={C * 0.15} dur="1.8s" begin="0.4s" fill="freeze" />}
      </circle>
      <text x="120" y="156" textAnchor="middle" fontSize="24" fontWeight="800" fill="#0A2250">612</text>
      <text x="120" y="174" textAnchor="middle" fontSize="11" fill="#64718A">out of 720</text>
      {bars.map(([name, color, v], i) => (
        <g key={name}>
          <text x="36" y={240 + i * 40} fontSize="11.5" fontWeight="600" fill="#33415C">{name}</text>
          <rect x="36" y={247 + i * 40} width="168" height="9" rx="4.5" fill="#DDE6F3" />
          <rect x="36" y={247 + i * 40} width={168 * v} height="9" rx="4.5" fill={color}
            style={still ? undefined : { transformOrigin: "36px 0", animation: `mkt-grow 1.4s ease-out ${0.6 + i * 0.25}s both` }} />
        </g>
      ))}
      <rect x="36" y="362" width="168" height="36" rx="12" fill="#0054CE" />
      <text x="120" y="385" textAnchor="middle" fontSize="13" fontWeight="700" fill="#fff">See solutions</text>
    </svg>
  );
}

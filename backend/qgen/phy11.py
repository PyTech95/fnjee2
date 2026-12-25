"""Physics, Class 11 — mechanics, properties of matter, heat, oscillations and waves."""
from . import fig
from .core import Fraction as F
from .core import Q, dp2, family, fr, need, nf, ordinal, pi, realistic
from .m9g import triple

P, C = "Physics", 11
G10 = "Take g = 10 m/s²."


# ----------------------------------------------------------------------------- units and measurements
@family(P, C, "Units and Measurements", "Propagation of errors", "medium", n=240)
def p11_errors(r):
    a, b = r.pick([0.5, 1, 1.5, 2, 2.5, 3, 4]), r.pick([0.5, 1, 1.5, 2, 3])
    what, x, y, p, q, law = r.pick([
        ("the kinetic energy of a body", "its mass", "its speed", 1, 2, "K = ½mv²"),
        ("the density of a cube", "its mass", "the length of its edge", 1, 3, "ρ = m/l³"),
        ("the value of g found with a simple pendulum", "the length of the pendulum", "its time period", 1, 2, "g = 4π²l/T²"),
        ("the resistance of a wire", "the potential difference across it", "the current through it", 1, 1, "R = V/I"),
        ("the pressure exerted by a force on a square plate", "the force", "the side of the plate", 1, 2, "P = F/l²"),
        ("the volume of a cylinder", "its height", "its radius", 1, 2, "V = πr²h"),
        ("the area of a rectangle", "its length", "its breadth", 1, 1, "A = lb")])
    v = p * a + q * b
    return Q(f"The percentage errors in the measurement of {x} and {y} are {nf(a)}% and {nf(b)}% respectively. "
             f"Find the maximum percentage error in {what}.", v, "%", [a + b if q != 1 else a * b + 1, abs(a - q * b) or v + 1, a + b / 2],
             f"Since {law}, the maximum percentage error = {nf(a)}% + {'' if q == 1 else str(q) + ' × '}{nf(b)}% = {nf(v)}%.")


@family(P, C, "Units and Measurements", "Units and significant figures", "easy", n=600)
def p11_units(r):
    t = r.int(1, 3)
    if t == 1:
        k = r.int(1, 30)
        if r.chance():
            return Q(f"Express a speed of {18 * k} km/h in m/s.", 5 * k, "m/s", [18 * k * 3.6, 3 * k, 10 * k],
                     f"1 km/h = 5/18 m/s, so {18 * k} km/h = {18 * k} × 5/18 = {5 * k} m/s.")
        return Q(f"Express a speed of {5 * k} m/s in km/h.", 18 * k, "km/h", [5 * k / 3.6, 15 * k, 5 * k * 60],
                 f"1 m/s = 18/5 km/h, so {5 * k} m/s = {5 * k} × 18/5 = {18 * k} km/h.")
    if t == 2:
        d = r.int(6, 136) / 10
        return Q(f"The density of a substance is {nf(d)} g/cm³. Express it in kg/m³.", d * 1000, "kg/m³", [d * 100, d * 10, d / 1000],
                 f"1 g/cm³ = 1000 kg/m³, so {nf(d)} g/cm³ = {nf(d * 1000)} kg/m³.")
    digits = str(r.int(1, 9)) + "".join(str(r.int(0, 9)) for _ in range(r.int(1, 2)))
    z, lead, unit = r.int(0, 2), r.int(0, 2), r.pick([" m", " kg", " s", " N", " cm"])
    if r.chance():
        need(lead + len(digits) + z <= 4)
        txt, why = "0." + "0" * lead + digits + "0" * z, "Zeros to the left of the first non-zero digit are not significant; zeros at the end after the decimal point are."
    else:
        need(len(digits) + z <= 5)
        cut = r.int(1, len(digits) - 1)
        txt, why = digits[:cut] + "." + digits[cut:] + "0" * z, "Every digit is significant, including the zeros at the end after the decimal point."
    n = len(digits) + z
    return Q(f"How many significant figures are there in the measurement {txt}{unit}?", n, "", [n + lead + 1 if lead else n + 1, n - z if z else n - 1, n + 2],
             f"{why} So {txt}{unit} has {n} significant figures.")


# ----------------------------------------------------------------------------- motion in a straight line
@family(P, C, "Motion in a Straight Line", "Equations of motion", "easy", n=1500)
def p11_kinematics(r):
    obj = r.pick(["car", "bus", "scooter", "train", "truck", "motorcycle"])
    u, a, t = r.int(0, 24, 2), r.pick([0.5, 1, 1.5, 2, 2.5, 3, 4, 5]), r.int(2, 20)
    v, s = u + a * t, u * t + a * t * t / 2
    start = "starting from rest" if u == 0 else f"moving at {u} m/s"
    k = r.int(1, 5)
    if k <= 2:
        realistic(obj, speed=v, accel=a)
    if k == 1:
        return Q(f"A {obj} {start} accelerates uniformly at {nf(a)} m/s² for {t} s. Find the velocity it attains.", v, "m/s",
                 [a * t if u else v + a, s, u + a], f"v = u + at = {u} + {nf(a)} × {t} = {nf(v)} m/s.")
    if k == 2:
        return Q(f"A {obj} {start} accelerates uniformly at {nf(a)} m/s² for {t} s. Find the distance it covers in this time.", s, "m",
                 [u * t + a * t * t, v * t, u * t or s / 2], f"s = ut + ½at² = {u} × {t} + ½ × {nf(a)} × {t}² = {nf(s)} m.")
    if k == 3:
        u2, d = r.pick([6, 8, 10, 12, 15, 16, 18, 20, 24, 25, 30, 36, 40]), r.pick([0.5, 1, 1.5, 2, 2.5, 3, 4, 5, 6, 8])
        dist = F(u2 * u2 * 2, int(d * 4))
        need(dist.denominator in (1, 2))
        realistic(obj, speed=u2, brake=d)
        return Q(f"The brakes of a {obj} moving at {u2} m/s produce a uniform retardation of {nf(d)} m/s². How far does the {obj} travel before it stops?",
                 dist, "m", [u2 / d, dist * 2, dist / 2], f"v² = u² − 2as with v = 0 gives s = u²/(2a) = {u2}²/(2 × {nf(d)}) = {nf(dist)} m.")
    if k == 4:
        u2, tt = r.pick([6, 8, 10, 12, 15, 18, 20, 24, 25, 30, 36]), r.pick([2, 3, 4, 5, 6, 8, 10, 12, 15, 16, 20, 24, 25, 30, 40])
        acc = F(u2, tt)
        need(acc.denominator in (1, 2, 4, 5))
        realistic(obj, speed=u2, brake=acc)
        return Q(f"A {obj} moving at {u2} m/s is brought to rest in {tt} s by applying the brakes. Find the magnitude of its retardation, assumed uniform.",
                 acc, "m/s²", [u2 * tt, acc / 2, acc * 2], f"a = (v − u)/t = (0 − {u2})/{tt}, so the retardation is {nf(acc)} m/s².")
    u2, v2, a2 = r.int(0, 20, 2), r.int(6, 40, 2), r.pick([0.25, 0.5, 0.75, 1, 1.5, 2, 2.5, 4, 5])
    need(v2 > u2)
    dist = F(v2 * v2 - u2 * u2) / F(int(a2 * 4), 2)
    need(dist.denominator == 1)
    realistic(obj, speed=v2, accel=a2)
    txt = f"A {obj} starts from rest and reaches a speed of {v2} m/s after covering {nf(dist)} m" if u2 == 0 else \
        f"A {obj} speeds up uniformly from {u2} m/s to {v2} m/s while covering {nf(dist)} m"
    return Q(f"{txt}. Find its acceleration{', assumed uniform' if u2 == 0 else ''}.", a2, "m/s²",
             [F(v2 - u2) / dist, a2 * 2, a2 / 2], f"v² − u² = 2as, so a = ({v2}² − {u2}²)/(2 × {nf(dist)}) = {nf(a2)} m/s².")


@family(P, C, "Motion in a Straight Line", "Motion under gravity", "medium", n=330)
def p11_freefall(r):
    k, g = r.int(1, 5), r.pick([10, 9.8])
    t = r.pick([1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5]) if k in (1, 2) else r.int(1, 6) if k == 5 else r.pick([0.5, 1, 1.5, 2, 2.5, 3])
    what, G = r.pick(["stone", "ball", "coin", "marble"] if k in (1, 2, 5) else ["stone", "ball", "cricket ball", "tennis ball"]), f"Take g = {nf(g)} m/s²."
    h, u = g * t * t / 2, g * t
    if k == 1:
        dp2(h)
        place = r.pick(["a wall", "a building"] if h <= 12 else ["a tower", "a building", "a cliff"] if h <= 80 else ["a tower", "a cliff"])
        return Q(f"A {what} is dropped from the top of {place} {nf(h)} m high. How long does it take to reach the ground? {G}", t, "s",
                 [2 * t, t / 2, t + 1], f"h = ½gt², so t = √(2h/g) = √(2 × {nf(h)}/{nf(g)}) = {nf(t)} s.")
    if k == 2:
        dp2(h)
        return Q(f"A {what} is dropped from a height of {nf(h)} m. With what speed does it strike the ground? {G}", u, "m/s",
                 [u / 2, u * 2, g * h / 10], f"v² = 2gh = 2 × {nf(g)} × {nf(h)} = {nf(u * u)}, so v = {nf(u)} m/s.")
    if k == 3:
        dp2(h)
        return Q(f"A {what} is thrown vertically upwards with a speed of {nf(u)} m/s. Find the maximum height it reaches. {G}", h, "m",
                 [2 * h, u, h / 2], f"At the highest point v = 0, so h = u²/(2g) = {nf(u)}²/(2 × {nf(g)}) = {nf(h)} m.")
    if k == 4:
        return Q(f"A {what} is thrown vertically upwards with a speed of {nf(u)} m/s. After how long does it return to the point of projection? {G}",
                 2 * t, "s", [t, 4 * t, t / 2], f"Time of ascent = u/g = {nf(t)} s. The time of descent is the same, so the total time = {nf(2 * t)} s.")
    n = t + 1
    d = g * (2 * n - 1) / 2
    return Q(f"A {what} falls freely from rest. Find the distance it covers during the {ordinal(n)} second of its fall. {G}", d, "m",
             [g * n * n / 2, g * n, g * (2 * n + 1) / 2], f"Distance in the nth second = (g/2)(2n − 1) = {nf(g / 2)} × {2 * n - 1} = {nf(d)} m.")


@family(P, C, "Motion in a Straight Line", "Average speed and relative velocity", "medium", n=900)
def p11_avg_speed(r):
    k = r.int(1, 4)
    who = r.pick(["A car", "A bus", "A truck", "A train"])
    if k <= 2:
        v1, v2 = r.int(20, 90, 5), r.int(20, 90, 5)
        need(v1 != v2)
        hm, am = F(2 * v1 * v2, v1 + v2), F(v1 + v2, 2)
        if k == 1:
            need(hm.denominator == 1)
            return Q(f"{who} covers the first half of the distance between two towns at {v1} km/h and the second half at {v2} km/h. "
                     "Find its average speed for the whole journey.", hm, "km/h", [am, hm + 5, (v1 * v2) ** 0.5],
                     f"Average speed = 2v₁v₂/(v₁ + v₂) = (2 × {v1} × {v2})/({v1} + {v2}) = {nf(hm)} km/h.")
        return Q(f"{who} travels at {v1} km/h for the first half of the total time of a journey and at {v2} km/h for the second half. "
                 "Find its average speed for the journey.", am, "km/h", [hm, am + 5, abs(v1 - v2)],
                 f"The two speeds are kept up for equal times, so average speed = (v₁ + v₂)/2 = ({v1} + {v2})/2 = {nf(am)} km/h.")
    if k == 3:
        L, B, v, what = r.int(100, 400, 10), r.int(100, 800, 10), r.pick([10, 15, 20, 25, 30, 40]), r.pick(["bridge", "platform", "tunnel"])
        tt = F(L + B, v)
        need(tt.denominator == 1)
        return Q(f"A train {L} m long moving at {v} m/s crosses a {what} {B} m long. How much time does it take to cross the {what} completely?",
                 tt, "s", [F(B, v), F(L, v), tt + 5], f"Distance to be covered = {L} + {B} = {L + B} m, so time = {L + B}/{v} = {nf(tt)} s.")
    L1, L2, v1, v2, same = r.int(100, 300, 10), r.int(100, 300, 10), r.int(10, 40, 5), r.int(5, 30, 5), r.chance()
    rel = v1 - v2 if same else v1 + v2
    need(rel > 0)
    tt = F(L1 + L2, rel)
    need(tt.denominator == 1)
    return Q(f"Two trains {L1} m and {L2} m long run on parallel tracks at {v1} m/s and {v2} m/s in "
             f"{'the same direction. Find the time the faster train takes to pass the slower one' if same else 'opposite directions. Find the time they take to cross each other'}.",
             tt, "s", [F(L1 + L2, v1 + v2 if same else abs(v1 - v2) or 5), F(L1, rel), tt * 2],
             f"Relative speed = {v1} {'−' if same else '+'} {v2} = {rel} m/s and the distance to be covered = {L1} + {L2} = {L1 + L2} m. Time = {L1 + L2}/{rel} = {nf(tt)} s.")


@family(P, C, "Motion in a Straight Line", "Velocity–time graph", "medium", n=600)
def p11_vt_graph(r):
    times = [2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 24, 25, 30]
    v, t1, t2, t3 = r.int(4, 30, 2), r.pick(times), r.pick([4, 5, 6, 8, 10, 12, 15, 20, 30, 40]), r.pick(times)
    T = t1 + t2 + t3
    obj = r.pick(["car", "bus", "train", "motorcycle", "scooter"])
    realistic(obj, speed=v, accel=F(v, t1), brake=F(v, t3))
    svg = fig.graph([(0, 0), (t1, v), (t1 + t2, v), (T, 0)], "time (s)", "velocity (m/s)", [t1, t1 + t2, T], [v])
    story = (f"The velocity–time graph of a {obj} is shown in the figure. Its velocity rises uniformly from zero to {v} m/s in the first {t1} s, "
             f"stays constant for the next {t2} s and then falls uniformly to zero in a further {t3} s. ")
    alt = (f"A velocity–time graph: a straight line rising from the origin to {v} m/s at {t1} s, a horizontal part up to {t1 + t2} s "
           f"and a straight line falling to zero at {T} s.")
    k = r.int(1, 4)
    d = F(v * (T + t2), 2)
    if k == 1:
        return Q(story + "Find the total distance travelled.", d, "m", [v * T, v * t2, F(v * T, 2)],
                 f"Distance = area under the graph = ½ × ({T} + {t2}) × {v} = {nf(d)} m.", fig=svg, alt=alt)
    if k == 2:
        return Q(story + "Find the acceleration during the first part of the motion.", F(v, t1), "m/s²", [F(v, T), v * t1, F(t1, v)],
                 f"Acceleration = slope of the graph = {v}/{t1} = {nf(F(v, t1))} m/s².", fig=svg, alt=alt)
    if k == 3:
        return Q(story + "Find the retardation during the last part of the motion.", F(v, t3), "m/s²", [F(v, T), v * t3, F(v, t1) if t1 != t3 else F(v, t2 + t3)],
                 f"Retardation = {v}/{t3} = {nf(F(v, t3))} m/s².", fig=svg, alt=alt)
    return Q(story + "Find the average speed for the whole journey.", d / T, "m/s", [F(v, 2), v, F(v * t2, T)],
             f"Total distance = ½ × ({T} + {t2}) × {v} = {nf(d)} m in {T} s, so average speed = {nf(d)}/{T} = {nf(d / T)} m/s.", fig=svg, alt=alt)


# ----------------------------------------------------------------------------- motion in a plane
@family(P, C, "Motion in a Plane", "Projectile motion", "medium", n=520)
def p11_projectile(r):
    k = r.int(1, 6)
    proj, lo, hi, step = r.pick([("A ball", 10, 30, 2), ("A stone", 10, 30, 2), ("A cricket ball", 10, 40, 2), ("A javelin", 16, 30, 2), ("A football", 10, 30, 2),
                                 ("A shell", 40, 400, 20), ("A bullet", 100, 600, 50)])
    u = r.int(lo, hi, step)
    if k == 1:
        R = F(u * u, 10)
        return Q(f"{proj} is projected with a speed of {u} m/s at an angle of 45° to the horizontal. Find its horizontal range. {G10}", R, "m",
                 [F(u * u, 20), F(u * u, 40), F(u * u, 5)], f"R = u² sin 2θ/g = {u}² × sin 90°/10 = {nf(R)} m.")
    if k == 2:
        th, s2 = r.pick([(30, F(1, 4)), (45, F(1, 2)), (60, F(3, 4))])
        H = u * u * s2 / 20
        return Q(f"{proj} is projected with a speed of {u} m/s at an angle of {th}° to the horizontal. Find the maximum height it attains. {G10}", H, "m",
                 [u * u * s2 / 10, F(u * u, 20), H / 2], f"H = u² sin²θ/(2g) = {u}² × {fr(s2)}/20 = {nf(H)} m.")
    if k == 3:
        return Q(f"{proj} is projected with a speed of {u} m/s at an angle of 30° to the horizontal. Find its time of flight. {G10}", F(u, 10), "s",
                 [F(u, 5), F(u, 20), F(u, 4)], f"T = 2u sin θ/g = (2 × {u} × ½)/10 = {nf(F(u, 10))} s.")
    if k == 4:
        t, v = r.pick([1, 1.5, 2, 2.5, 3, 4, 5]), r.int(5, 30, 5)
        h = 5 * t * t
        place = r.pick(["a wall", "a building"] if h <= 12 else ["a tower", "a building", "a cliff"] if h <= 80 else ["a tower", "a cliff"])
        return Q(f"A ball is thrown horizontally with a speed of {v} m/s from the top of {place} {nf(h)} m high. "
                 f"How far from the foot of the {place[2:]} does it strike the ground? {G10}", v * t, "m", [v * t * 2, h, v * t / 2],
                 f"Time of fall = √(2h/g) = √({nf(2 * h)}/10) = {nf(t)} s. Horizontal distance = {v} × {nf(t)} = {nf(v * t)} m.")
    if k == 5:
        u = r.int(10, 26, 2)
        R = F(u * u, 10)
        who = r.pick(["a boy", "a girl", "a fielder", "an athlete"])
        he = "she" if who == "a girl" else "he" if who == "a boy" else "the " + who.split()[-1]
        return Q(f"The greatest horizontal distance to which {who} can throw a ball is {nf(R)} m. With what speed does {he} throw it? {G10}", u, "m/s",
                 [u * 2, u / 2, u + 10], f"The range is greatest for θ = 45°, where R = u²/g. So u = √(Rg) = √({nf(R)} × 10) = {u} m/s.")
    H = r.int(2, 80)
    return Q(f"A projectile fired at 45° to the horizontal rises to a maximum height of {H} m. Find its horizontal range.", 4 * H, "m", [2 * H, H, 8 * H],
             f"R/H = 4 cot θ, which is 4 for θ = 45°. So R = 4 × {H} = {4 * H} m.")


@family(P, C, "Motion in a Plane", "Vectors and relative motion", "medium", n=800)
def p11_vectors(r):
    k = r.int(1, 5)
    if k == 1:
        a, b, c = triple(r, 6, 130)
        return Q(f"Two forces of {a} N and {b} N act on a particle at right angles to each other. Find the magnitude of their resultant.", c, "N",
                 [a + b, abs(a - b), c + 2], f"R = √({a}² + {b}²) = √{c * c} = {c} N.")
    if k == 2:
        Fv, ang = r.int(2, 60), r.pick([120, 60, 90])
        txt = f"Two forces, each of magnitude {Fv} N, act at a point at an angle of {ang}° to each other. Find the magnitude of their resultant."
        if ang == 120:
            return Q(txt, Fv, "N", [2 * Fv, 0, Fv / 2], f"R = 2F cos(θ/2) = 2 × {Fv} × cos 60° = {Fv} N.")
        root = "√3" if ang == 60 else "√2"
        return Q(txt, f"{Fv}{root} N", "", [f"{Fv} N", f"{2 * Fv} N", f"{Fv}{'√2' if ang == 60 else '√3'} N"],
                 f"R = 2F cos(θ/2) = 2 × {Fv} × cos {ang // 2}° = {Fv}{root} N.")
    if k == 3:
        Fv = r.int(5, 200, 5)
        ang, comp, c, hint, fn = r.pick([(37, "horizontal", 0.8, " (Take cos 37° = 0.8.)", "cos"), (37, "vertical", 0.6, " (Take sin 37° = 0.6.)", "sin"),
                                         (53, "horizontal", 0.6, " (Take cos 53° = 0.6.)", "cos"), (53, "vertical", 0.8, " (Take sin 53° = 0.8.)", "sin"),
                                         (60, "horizontal", 0.5, "", "cos"), (30, "vertical", 0.5, "", "sin")])
        return Q(f"A force of {Fv} N acts at an angle of {ang}° to the horizontal. Find its {comp} component.{hint}", Fv * c, "N",
                 [Fv * (1.4 - c), Fv, Fv * c / 2], f"The {comp} component = F {fn} θ = {Fv} × {nf(c)} = {nf(Fv * c)} N.")
    if k == 4:
        w, vb, vr = r.int(60, 600, 20), r.pick([1.5, 2, 2.5, 3, 4, 5, 6, 8, 10]), r.pick([0.5, 1, 1.5, 2, 2.5, 3, 4])
        t = F(w * 2, int(vb * 2))
        need(t.denominator == 1)
        boat = "A boat that can move at {} m/s in still water is rowed" if vb <= 3 else "A motor boat that can move at {} m/s in still water is steered"
        base = (boat.format(nf(vb)) + f" straight across a river {w} m wide, always pointing at right angles to the bank. "
                f"The river flows at {nf(vr)} m/s. ")
        if r.chance():
            return Q(base + "How long does the boat take to cross the river?", t, "s", [w / vr, w / (vb + vr), t * 2],
                     f"Only the velocity across the river matters: t = {w}/{nf(vb)} = {nf(t)} s.")
        return Q(base + "How far downstream does the boat drift while crossing?", vr * t, "m", [w, vb * t / 2, vr * t * 2],
                 f"Time to cross = {w}/{nf(vb)} = {nf(t)} s. Drift = {nf(vr)} × {nf(t)} = {nf(vr * t)} m.")
    a, b, c = triple(r, 3, 41)
    if a <= 5 and b <= 4:
        who, a, b, c = "A swimmer", *r.pick([(a, b, c), (F(a, 2), F(b, 2), F(c, 2)), (a, b, c)])
    else:
        need(b <= 12 and a <= 40)
        who = r.pick(["A motor boat", "A boat", "A steamer"])
    return Q(f"{who} heads straight across a river at {nf(a)} km/h relative to the water while the river flows at {nf(b)} km/h. "
             f"Find the speed of the {who.split()[-1]} relative to the bank.", c, "km/h", [a + b, abs(a - b), c + 1],
             f"The two velocities are at right angles, so the resultant speed = √({nf(a)}² + {nf(b)}²) = {nf(c)} km/h.")


@family(P, C, "Motion in a Plane", "Uniform circular motion", "medium", n=800)
def p11_circular(r):
    k = r.int(1, 4)
    if k == 1:
        v, rad = r.int(4, 40), r.pick([20, 25, 32, 40, 45, 50, 64, 72, 80, 90, 100, 125, 128, 144, 160, 180, 200, 250, 320, 400])
        a = F(v * v, rad)
        need(a.denominator in (1, 2, 4, 5) and a <= 8)
        return Q(f"A car moves at a steady speed of {v} m/s round a circular track of radius {rad} m. Find its centripetal acceleration.", a, "m/s²",
                 [F(v, rad), a * 2, a / 2], f"a = v²/r = {v}²/{rad} = {nf(a)} m/s².")
    if k == 2:
        m, rad, v = r.pick([0.1, 0.2, 0.25, 0.5, 1, 2]), r.pick([0.5, 1, 2, 2.5]), r.int(2, 12)
        T = m * v * v / rad
        return Q(f"A stone of mass {nf(m)} kg tied to a string is whirled in a horizontal circle of radius {nf(rad)} m at a steady speed of {v} m/s. "
                 "Find the tension in the string.", T, "N", [m * v / rad, m * v * v, T / 2], f"T = mv²/r = {nf(m)} × {v}²/{nf(rad)} = {nf(T)} N.")
    if k == 3:
        N = r.pick([30, 45, 60, 90, 120, 150, 180, 210, 240, 300, 360, 420, 450, 480, 600, 720, 900, 1200, 1500, 1800])
        thing, w = r.pick(["The flywheel of an engine", "The blade of a ceiling fan", "The wheel of a machine", "A grinding wheel", "The drum of a washing machine"]), F(N, 30)
        return Q(f"{thing} makes {N} revolutions per minute. Find its angular speed.", f"{pi(w)} rad/s", "",
                 [f"{pi(w * 2)} rad/s", f"{pi(w / 2)} rad/s", f"{N}π rad/s", f"{pi(w * 4)} rad/s"], f"ω = 2πN/60 = 2π × {N}/60 = {pi(w)} rad/s.")
    v, mu = r.int(6, 36), r.pick([0.2, 0.25, 0.3, 0.4, 0.5, 0.6, 0.8])
    rad = F(v * v) / F(int(mu * 200), 20)
    need(rad.denominator == 1 and rad >= 18)
    return Q(f"A car takes a level circular turn of radius {nf(rad)} m. The coefficient of friction between the tyres and the road is {nf(mu)}. "
             f"Find the greatest speed at which the car can take the turn without skidding. {G10}", v, "m/s", [v * 2, v / 2, v + 5],
             f"v = √(μrg) = √({nf(mu)} × {nf(rad)} × 10) = √{v * v} = {v} m/s.")


# ----------------------------------------------------------------------------- laws of motion
@family(P, C, "Laws of Motion", "Newton's second law and momentum", "easy", n=1300)
def p11_newton(r):
    k = r.int(1, 5)
    m, a = r.pick([0.5, 1, 2, 2.5, 4, 5, 8, 10, 20, 50, 100, 500, 800, 1000, 1200]), r.pick([0.5, 1, 1.5, 2, 2.5, 3, 4, 5, 6])
    if k == 1:
        return Q(f"What force is needed to give a body of mass {nf(m)} kg an acceleration of {nf(a)} m/s²?", m * a, "N", [m / a, m + a, m * a * 2],
                 f"F = ma = {nf(m)} × {nf(a)} = {nf(m * a)} N.")
    if k == 2:
        return Q(f"A net force of {nf(m * a)} N acts on a body of mass {nf(m)} kg. Find the acceleration produced.", a, "m/s²", [a * 2, a / 2, a + 1],
                 f"a = F/m = {nf(m * a)}/{nf(m)} = {nf(a)} m/s².")
    if k == 3:
        m2, u, v, t = r.pick([2, 4, 5, 10, 20, 50]), r.int(0, 10), r.int(11, 30), r.pick([2, 4, 5, 10])
        f = F(m2 * (v - u), t)
        return Q(f"The velocity of a body of mass {m2} kg increases uniformly from {u} m/s to {v} m/s in {t} s. Find the force acting on it.", f, "N",
                 [m2 * (v - u), F(m2 * v, t) if u else f * 2, f / 2], f"F = m(v − u)/t = {m2} × ({v} − {u})/{t} = {nf(f)} N.")
    if k == 4:
        m2, u, v, t = r.pick([0.15, 0.16, 0.2, 0.25]), r.int(5, 30, 5), r.int(5, 40, 5), r.pick([0.01, 0.02, 0.04, 0.05, 0.1])
        f, dp = m2 * (u + v) / t, m2 * (u + v)
        return Q(f"A ball of mass {nf(m2)} kg moving at {u} m/s is hit by a bat and returns along the same line at {v} m/s. "
                 f"If the ball stays in contact with the bat for {nf(t)} s, find the average force exerted by the bat.", f, "N",
                 [m2 * abs(v - u) / t or f / 2, dp, f * 2],
                 f"Change in momentum = m(v + u) = {nf(m2)} × ({v} + {u}) = {nf(dp)} kg m/s. Average force = {nf(dp)}/{nf(t)} = {nf(f)} N.")
    M, mb, vb = r.pick([2, 3, 4, 5, 6, 8, 10]), r.pick([10, 20, 25, 40, 50]), r.pick([100, 150, 200, 300, 400, 500, 600])
    V = F(mb * vb, 1000 * M)
    return Q(f"A bullet of mass {mb} g is fired with a speed of {vb} m/s from a gun of mass {M} kg. Find the speed of recoil of the gun.", V, "m/s",
             [V * 10, V / 10, V * 2], f"Momentum is conserved: MV = mv, so V = ({nf(mb / 1000)} × {vb})/{M} = {nf(V)} m/s.")


@family(P, C, "Laws of Motion", "Connected bodies", "hard", n=800)
def p11_connected(r):
    k = r.int(1, 4)
    if k <= 2:
        m1, m2 = r.int(2, 14), r.int(1, 13)
        need(m1 > m2)
        a, T = F(10 * (m1 - m2), m1 + m2), F(20 * m1 * m2, m1 + m2)
        base = f"Two blocks of masses {m1} kg and {m2} kg are connected by a light string passing over a smooth, light pulley. "
        if k == 1:
            return Q(base + f"Find the acceleration of the blocks when they are released. {G10}", a, "m/s²", [F(10 * (m1 - m2), m1), a * 2, 10 - a],
                     f"a = (m₁ − m₂)g/(m₁ + m₂) = ({m1} − {m2}) × 10/({m1} + {m2}) = {nf(a)} m/s².")
        return Q(base + f"Find the tension in the string after the blocks are released. {G10}", T, "N", [10 * m1, 10 * m2, 5 * (m1 + m2)],
                 f"T = 2m₁m₂g/(m₁ + m₂) = (2 × {m1} × {m2} × 10)/({m1} + {m2}) = {nf(T)} N.")
    if k == 3:
        m1, m2, a = r.int(1, 12), r.int(1, 12), r.pick([1, 2, 3, 4, 5])
        Fv = (m1 + m2) * a
        need(m1 != m2)
        return Q(f"Two blocks of masses {m1} kg and {m2} kg are placed in contact on a smooth horizontal surface. A horizontal force of {Fv} N is applied to the "
                 f"{m1} kg block so that it pushes the other block. Find the force of contact between the two blocks.", m2 * a, "N", [m1 * a, Fv, Fv / 2],
                 f"Common acceleration = {Fv}/({m1} + {m2}) = {a} m/s². The contact force alone accelerates the {m2} kg block: N = {m2} × {a} = {m2 * a} N.")
    M, m = r.int(1, 14), r.int(1, 9)
    a = F(10 * m, M + m)
    base = (f"A block of mass {M} kg lying on a smooth horizontal table is connected by a light string, passing over a smooth pulley at the edge of the table, "
            f"to a block of mass {m} kg hanging freely. ")
    if r.chance():
        return Q(base + f"Find the acceleration of the blocks. {G10}", a, "m/s²", [F(10 * m, M), 10, a / 2],
                 f"The weight of the hanging block moves both blocks: a = mg/(M + m) = ({m} × 10)/({M} + {m}) = {nf(a)} m/s².")
    return Q(base + f"Find the tension in the string. {G10}", M * a, "N", [10 * m, 10 * M, M * a / 2],
             f"a = mg/(M + m) = {nf(a)} m/s². The tension alone accelerates the block on the table: T = Ma = {M} × {nf(a)} = {nf(M * a)} N.")


@family(P, C, "Laws of Motion", "Friction and inclined planes", "medium", n=1000)
def p11_friction(r):
    k = r.int(1, 5)
    m, mu = r.int(1, 40), r.pick([0.1, 0.2, 0.25, 0.3, 0.4, 0.5, 0.6])
    if k == 1:
        return Q(f"A block of mass {m} kg rests on a rough horizontal floor. The coefficient of static friction between the block and the floor is {nf(mu)}. "
                 f"Find the least horizontal force needed to start the block moving. {G10}", mu * m * 10, "N", [m * 10, mu * m, mu * m * 5],
                 f"F = μmg = {nf(mu)} × {m} × 10 = {nf(mu * m * 10)} N.")
    if k == 2:
        a = r.pick([0.5, 1, 1.5, 2, 3, 4])
        fr_, Fv = mu * m * 10, m * a + mu * m * 10
        return Q(f"A horizontal force of {nf(Fv)} N pulls a block of mass {m} kg along a rough horizontal surface. If the coefficient of kinetic friction is "
                 f"{nf(mu)}, find the acceleration of the block. {G10}", a, "m/s²", [Fv / m, a / 2, a + mu * 10],
                 f"Friction = μmg = {nf(fr_)} N. Net force = {nf(Fv)} − {nf(fr_)} = {nf(m * a)} N, so a = {nf(m * a)}/{m} = {nf(a)} m/s².")
    if k == 3:
        th, s = r.pick([(30, 0.5), (37, 0.6), (53, 0.8)])
        hint = "" if th == 30 else f" (sin {th}° = {nf(s)})"
        t = r.pick([1, 1.5, 2, 2.5, 3, 4])
        L, a = 5 * s * t * t, 10 * s
        alt = f"A block resting on a plane inclined at {th} degrees to the horizontal."
        if r.chance():
            return Q(f"A block slides from rest down a smooth plane inclined at {th}° to the horizontal{hint}. How long does it take to slide {nf(L)} m along the plane? {G10}",
                     t, "s", [t * 2, t + 1, t / 2], f"a = g sin θ = 10 × {nf(s)} = {nf(a)} m/s². From s = ½at², t = √(2 × {nf(L)}/{nf(a)}) = {nf(t)} s.",
                     fig=fig.incline(th), alt=alt)
        return Q(f"A block of mass {m} kg is placed on a smooth plane inclined at {th}° to the horizontal{hint}. Find the force, parallel to the plane, "
                 f"needed to hold the block at rest. {G10}", m * 10 * s, "N", [m * 10, m * 10 * (1.4 - s), m * s],
                 f"The component of the weight along the plane is mg sin θ = {m} × 10 × {nf(s)} = {nf(m * 10 * s)} N, and the force must balance it.",
                 fig=fig.incline(th), alt=alt)
    if k == 4:
        th, s, c, mu2 = r.pick([(37, 0.6, 0.8, 0.25), (37, 0.6, 0.8, 0.5), (53, 0.8, 0.6, 0.25), (53, 0.8, 0.6, 0.5), (53, 0.8, 0.6, 0.75)])
        a, fk = 10 * (s - mu2 * c), mu2 * m * 10 * c
        base = (f"A block of mass {m} kg slides down a rough plane inclined at {th}° to the horizontal (sin {th}° = {nf(s)}, cos {th}° = {nf(c)}). "
                f"The coefficient of kinetic friction is {nf(mu2)}. ")
        alt = f"A block resting on a plane inclined at {th} degrees to the horizontal."
        if r.chance():
            return Q(base + f"Find the force of friction on the block. {G10}", fk, "N", [mu2 * m * 10, mu2 * m * 10 * s, fk / 2],
                     f"Normal reaction = mg cos θ = {m} × 10 × {nf(c)} = {nf(m * 10 * c)} N. Friction = μN = {nf(mu2)} × {nf(m * 10 * c)} = {nf(fk)} N.",
                     fig=fig.incline(th), alt=alt)
        return Q(base + f"Find the acceleration of the block. {G10}", a, "m/s²", [10 * s, 10 * (s + mu2 * c), a / 2],
                 f"a = g(sin θ − μ cos θ) = 10 × ({nf(s)} − {nf(mu2)} × {nf(c)}) = {nf(a)} m/s².", fig=fig.incline(th), alt=alt)
    m2, a, up = r.int(50, 90, 5), r.pick([0.5, 1, 1.2, 1.5, 2, 2.5, 3, 4, 5]), r.chance()
    R = m2 * (10 + a if up else 10 - a)
    return Q(f"A man of mass {m2} kg stands on a weighing machine in a lift. Find the reading of the machine, in newtons, when the lift moves "
             f"{'upwards' if up else 'downwards'} with a uniform acceleration of {nf(a)} m/s². {G10}", R, "N", [m2 * 10, m2 * (10 - a if up else 10 + a), m2 * a],
             f"R = m(g {'+' if up else '−'} a) = {m2} × (10 {'+' if up else '−'} {nf(a)}) = {nf(R)} N.")


# ----------------------------------------------------------------------------- work, energy and power
@family(P, C, "Work, Energy and Power", "Work and energy", "medium", n=1400)
def p11_work(r):
    k = r.int(1, 6)
    if k == 1:
        Fv, s = r.int(5, 100, 5), r.int(2, 50)
        th, c, hint = r.pick([(60, 0.5, ""), (37, 0.8, " (cos 37° = 0.8)"), (53, 0.6, " (cos 53° = 0.6)"), (0, 1, "")])
        txt = (f"A force of {Fv} N moves a body through {s} m in its own direction. Find the work done by the force." if th == 0 else
               f"A force of {Fv} N acts on a body at an angle of {th}° to the direction of its displacement{hint}. Find the work done by the force when the body moves through {s} m.")
        return Q(txt, Fv * s * c, "J", [Fv * s * 2 if th == 0 else Fv * s, Fv * s * c / 2, Fv + s],
                 f"W = Fs cos θ = {Fv} × {s} × {nf(c)} = {nf(Fv * s * c)} J." if th else f"W = Fs = {Fv} × {s} = {Fv * s} J.")
    if k == 2:
        m, v = r.pick([0.2, 0.5, 1, 2, 4, 5, 10, 20, 50, 60, 100, 500, 1000]), r.int(2, 30)
        return Q(f"Find the kinetic energy of a body of mass {nf(m)} kg moving with a speed of {v} m/s.", m * v * v / 2, "J", [m * v * v, m * v / 2, m * v],
                 f"K = ½mv² = ½ × {nf(m)} × {v}² = {nf(m * v * v / 2)} J.")
    if k == 3:
        v, m, s = r.int(2, 20), r.pick([1, 2, 4, 5, 10]), r.pick([1, 2, 4, 5, 10, 20, 25])
        Fv = F(m * v * v, 2 * s)
        need(Fv.denominator == 1)
        return Q(f"A constant force of {nf(Fv)} N acts on a body of mass {m} kg, initially at rest, over a distance of {s} m. Find the speed acquired by the body.",
                 v, "m/s", [v * 2, v / 2, v + 2], f"Work done = Fs = {nf(Fv)} × {s} = {nf(Fv * s)} J = ½mv². So v = √(2 × {nf(Fv * s)}/{m}) = {v} m/s.")
    if k == 4:
        m, h = r.pick([0.5, 1, 2, 5, 10, 20, 40, 50, 60]), r.int(2, 60)
        return Q(f"Find the gain in the potential energy of a body of mass {nf(m)} kg when it is raised through a height of {h} m. {G10}", m * 10 * h, "J",
                 [m * h, m * 10 * h / 2, m * 10 + h], f"Gain in potential energy = mgh = {nf(m)} × 10 × {h} = {nf(m * 10 * h)} J.")
    if k == 5:
        ks, x = r.pick([100, 200, 400, 500, 800, 1000, 2000]), r.pick([1, 2, 4, 5, 10, 20])
        U = ks * x * x / 20000
        return Q(f"A spring of force constant {ks} N/m is compressed by {x} cm. Find the potential energy stored in it.", U, "J", [U * 2, ks * x / 100, U * 100],
                 f"U = ½kx² = ½ × {ks} × ({nf(x / 100)})² = {nf(U)} J.")
    h, v = r.pick([(0.2, 2), (0.45, 3), (0.8, 4), (1.25, 5), (1.8, 6), (2.45, 7), (3.2, 8), (5, 10), (7.2, 12), (11.25, 15), (20, 20), (31.25, 25), (45, 30)])
    what, way, lo, hi = r.pick([("A child", "a smooth slide", 0.8, 3.2), ("A small block", "a smooth curved track", 0.2, 5), ("A small block", "a frictionless inclined plane", 0.2, 5),
                                ("A ball", "a smooth curved track", 0.2, 7.2), ("A toy car", "a smooth curved track", 0.2, 1.8), ("A skier", "a frictionless snow slope", 5, 45),
                                ("A roller-coaster car", "a smooth track", 5, 45), ("A cyclist, without pedalling,", "a smooth slope", 1.25, 7.2)])
    need(lo <= h <= hi)
    return Q(f"{what} starts from rest at the top of {way} {nf(h)} m high. Find the speed at the bottom. {G10}", v, "m/s", [v * 2, 10 * h, v + 2],
             f"Loss of potential energy = gain in kinetic energy: mgh = ½mv², so v = √(2gh) = √(2 × 10 × {nf(h)}) = {v} m/s.")


@family(P, C, "Work, Energy and Power", "Power", "easy", n=900)
def p11_power(r):
    k = r.int(1, 4)
    if k == 1:
        m, h, t = r.int(20, 600, 20), r.int(5, 40, 5), r.pick([10, 20, 30, 40, 50, 60, 100, 120])
        Pw = F(m * 10 * h, t)
        need(Pw.denominator == 1)
        return Q(f"A pump lifts {m} kg of water to a tank {h} m above the ground in {t} s. Find the power of the pump. {G10}", Pw, "W", [F(m * h, t), m * 10 * h, Pw * 2],
                 f"P = mgh/t = ({m} × 10 × {h})/{t} = {nf(Pw)} W.")
    if k == 2:
        who = r.pick(["A boy", "A girl", "A man", "A woman"])
        m, h, t = r.int(30, 55, 5) if who in ("A boy", "A girl") else r.int(50, 80, 5), r.int(3, 18), r.pick([5, 6, 8, 10, 12, 15, 16, 20, 24, 25, 30, 40])
        Pw = F(m * 10 * h, t)
        need(Pw.denominator == 1 and h <= 0.8 * t)
        verb = "runs up" if h >= 0.45 * t else "climbs"
        return Q(f"{who} of mass {m} kg {verb} a flight of stairs {h} m high in {t} s. Find the power developed. {G10}", Pw, "W", [F(m * h, t), m * 10 * h, Pw / 2],
                 f"P = mgh/t = ({m} × 10 × {h})/{t} = {nf(Pw)} W.")
    if k == 3:
        Fv, v = r.int(200, 5000, 100), r.int(5, 40, 5)
        return Q(f"The engine of a car exerts a driving force of {Fv} N while the car moves at a steady speed of {v} m/s. Find the power delivered by the engine.",
                 Fv * v / 1000, "kW", [Fv / v, Fv * v / 100, Fv * v / 2000], f"P = Fv = {Fv} × {v} = {Fv * v} W = {nf(Fv * v / 1000)} kW.")
    thing, Pw = r.pick([("bulb", 40), ("bulb", 60), ("bulb", 100), ("ceiling fan", 60), ("ceiling fan", 75), ("ceiling fan", 80), ("electric iron", 750),
                        ("electric iron", 1000), ("room heater", 1000), ("room heater", 1500), ("room heater", 2000), ("water pump", 500), ("water pump", 750),
                        ("television set", 100), ("television set", 120), ("television set", 150), ("geyser", 2000), ("geyser", 3000)])
    hrs = r.pick([0.5, 1, 2, 3, 4, 5, 6, 8, 10])
    E = Pw * hrs / 1000
    return Q(f"How much electrical energy does a {Pw} W {thing} use in {nf(hrs)} {'hour' if hrs == 1 else 'hours'}? Give the answer in kilowatt-hours.", E, "kWh",
             [Pw * hrs, E * 10, E / 10], f"Energy = power × time = {nf(Pw / 1000)} kW × {nf(hrs)} h = {nf(E)} kWh.")


@family(P, C, "Work, Energy and Power", "Collisions", "hard", n=900)
def p11_collision(r):
    k = r.int(1, 4)
    m1, m2, u1 = r.int(1, 12), r.int(1, 12), r.int(2, 30)
    v = F(m1 * u1, m1 + m2)
    base = f"A body of mass {m1} kg moving at {u1} m/s collides with a body of mass {m2} kg at rest and sticks to it. "
    if k == 1:
        return Q(base + "Find their common velocity after the collision.", v, "m/s", [F(m1 * u1, m2), F(u1, 2) if m1 != m2 else u1, v * 2],
                 f"Momentum is conserved: {m1} × {u1} = ({m1} + {m2})v, so v = {nf(v)} m/s.")
    if k == 2:
        ki, kf = F(m1 * u1 * u1, 2), F(m1 + m2, 2) * v * v
        return Q(base + "Find the kinetic energy lost in the collision.", ki - kf, "J", [ki, kf, (ki - kf) / 2],
                 f"Common velocity = ({m1} × {u1})/({m1} + {m2}) = {nf(v)} m/s. Initial kinetic energy = ½ × {m1} × {u1}² = {nf(ki)} J; "
                 f"final kinetic energy = ½ × {m1 + m2} × ({nf(v)})² = {nf(kf)} J. Loss = {nf(ki - kf)} J.")
    if k == 3:
        mb, Mb = r.pick([(10, 990), (20, 980), (50, 950), (25, 975), (40, 960), (10, 1990), (20, 1980), (50, 1950), (40, 1960), (50, 4950), (20, 480), (10, 490), (25, 475)])
        vb = r.pick([100, 200, 250, 300, 400, 500, 600, 800])
        V = F(mb * vb, mb + Mb)
        return Q(f"A bullet of mass {mb} g moving horizontally at {vb} m/s strikes a wooden block of mass {Mb} g resting on a smooth table and gets embedded in it. "
                 "Find the velocity of the block just after the impact.", V, "m/s", [F(mb * vb, Mb) + 1, V * 2, V / 2],
                 f"Momentum is conserved: {mb} × {vb} = ({mb} + {Mb})V, so V = {mb * vb}/{mb + Mb} = {nf(V)} m/s.")
    h, e = r.pick([1, 2, 2.5, 4, 5, 8, 10, 12.5, 20, 25, 50]), r.pick([0.2, 0.4, 0.5, 0.6, 0.8, 0.9])
    return Q(f"A ball is dropped from a height of {nf(h)} m on to a hard floor. If the coefficient of restitution between the ball and the floor is {nf(e)}, "
             "find the height to which the ball rebounds.", e * e * h, "m", [e * h, h * (1 - e), e * e * h / 2],
             f"Speed after impact = e × speed before impact, and height ∝ (speed)². So h′ = e²h = ({nf(e)})² × {nf(h)} = {nf(e * e * h)} m.")


# ----------------------------------------------------------------------------- rotation and gravitation
@family(P, C, "System of Particles and Rotational Motion", "Centre of mass", "medium", n=800)
def p11_com(r):
    k = r.int(1, 3)
    if k == 1:
        m1, m2, d = r.int(1, 12), r.int(1, 12), r.int(2, 60)
        need(m1 != m2)
        x = F(m2 * d, m1 + m2)
        return Q(f"Two particles of masses {m1} kg and {m2} kg are {d} m apart. How far is their centre of mass from the {m1} kg particle?", x, "m",
                 [F(m1 * d, m1 + m2), F(d, 2), x / 2], f"Distance from the {m1} kg particle = m₂d/(m₁ + m₂) = ({m2} × {d})/({m1} + {m2}) = {nf(x)} m.")
    if k == 2:
        ms, xs = [r.int(1, 6) for _ in range(3)], sorted(r.some(range(0, 13), 3))
        x = F(sum(m * q for m, q in zip(ms, xs)), sum(ms))
        return Q(f"Particles of masses {ms[0]} kg, {ms[1]} kg and {ms[2]} kg are placed on the x-axis at x = {xs[0]} m, x = {xs[1]} m and x = {xs[2]} m respectively. "
                 "Find the x-coordinate of their centre of mass.", x, "m", [F(sum(xs), 3) if F(sum(xs), 3) != x else x + 1, x + 1, x / 2],
                 f"x = Σmx/Σm = ({ms[0]} × {xs[0]} + {ms[1]} × {xs[1]} + {ms[2]} × {xs[2]})/{sum(ms)} = {nf(x)} m.")
    m1, m2 = r.int(1, 8), r.int(1, 8)
    x1, y1, x2, y2 = r.int(0, 6), r.int(0, 6), r.int(1, 12), r.int(1, 12)
    need(m1 != m2 and (x1, y1) != (x2, y2))
    X, Y = F(m1 * x1 + m2 * x2, m1 + m2), F(m1 * y1 + m2 * y2, m1 + m2)
    ans = f"({nf(X)} m, {nf(Y)} m)"
    return Q(f"A particle of mass {m1} kg is at the point ({x1} m, {y1} m) and another of mass {m2} kg is at ({x2} m, {y2} m). Find the position of their centre of mass.",
             ans, "", [f"({nf(F(x1 + x2, 2))} m, {nf(F(y1 + y2, 2))} m)", f"({nf(Y)} m, {nf(X)} m)" if X != Y else f"({nf(X + 1)} m, {nf(Y)} m)",
                       f"({nf(F(m2 * x1 + m1 * x2, m1 + m2))} m, {nf(F(m2 * y1 + m1 * y2, m1 + m2))} m)"],
             f"X = ({m1} × {x1} + {m2} × {x2})/{m1 + m2} = {nf(X)} m and Y = ({m1} × {y1} + {m2} × {y2})/{m1 + m2} = {nf(Y)} m. The centre of mass is at {ans}.")


@family(P, C, "System of Particles and Rotational Motion", "Rotational motion", "medium", n=1100)
def p11_rotation(r):
    k = r.int(1, 5)
    if k == 1:
        body, axis, expr, c, sym = r.pick([
            ("a thin ring", "an axis through its centre perpendicular to its plane", "MR²", F(1), "radius"),
            ("a uniform disc", "an axis through its centre perpendicular to its plane", "½MR²", F(1, 2), "radius"),
            ("a solid sphere", "a diameter", "(2/5)MR²", F(2, 5), "radius"),
            ("a thin hollow sphere", "a diameter", "(2/3)MR²", F(2, 3), "radius"),
            ("a solid cylinder", "its own axis", "½MR²", F(1, 2), "radius"),
            ("a thin uniform rod", "an axis through its centre perpendicular to its length", "ML²/12", F(1, 12), "length"),
            ("a thin uniform rod", "an axis through one end perpendicular to its length", "ML²/3", F(1, 3), "length")])
        M, R = r.int(1, 30), r.pick([F(1, 10), F(1, 5), F(3, 10), F(2, 5), F(1, 2), F(3, 5), 1, 2, 3])
        I = c * M * R * R
        return Q(f"Find the moment of inertia of {body} of mass {M} kg and {sym} {nf(R)} m about {axis}.", I, "kg m²", [M * R * R if c != 1 else I / 2, I * 2, c * M * R],
                 f"I = {expr} = {'' if c == 1 else fr(c) + ' × '}{M} × ({nf(R)})² = {nf(I)} kg m².")
    I, al, w = r.pick([0.5, 1, 2, 2.5, 4, 5, 10]), r.pick([2, 3, 4, 5, 8, 10]), r.int(2, 30)
    if k == 2:
        return Q(f"A torque of {nf(I * al)} N m acts on a flywheel of moment of inertia {nf(I)} kg m². Find the angular acceleration produced.", al, "rad/s²",
                 [I * al * I, al * 2, al + 2], f"α = τ/I = {nf(I * al)}/{nf(I)} = {al} rad/s².")
    if k == 3:
        return Q(f"A wheel of moment of inertia {nf(I)} kg m² rotates at {w} rad/s. Find its rotational kinetic energy.", I * w * w / 2, "J", [I * w * w, I * w / 2, I * w],
                 f"K = ½Iω² = ½ × {nf(I)} × {w}² = {nf(I * w * w / 2)} J.")
    if k == 4:
        # a person: about 2–6 kg m² with the arms out and 1–3 kg m² with them folded
        I1, w1, I2 = r.pick([2, 2.4, 3, 3.6, 4, 4.5, 4.8, 5, 6]), r.int(2, 12), r.pick([1, 1.2, 1.5, 1.6, 1.8, 2, 2.4, 2.5, 3])
        need(I1 / 4 <= I2 <= I1 * 0.8)
        w2 = F(int(I1 * 10) * w1, int(I2 * 10))
        need(w2.denominator in (1, 2, 4, 5))
        who = r.pick(["A skater", "A dancer", "A gymnast", "A diver"])
        arms = "in a stretched-out position" if who == "A diver" else "with arms stretched out"
        fold = "On tucking in, the moment of inertia" if who == "A diver" else "On folding the arms the moment of inertia"
        return Q(f"{who} spinning at {w1} rad/s {arms} has a moment of inertia of {nf(I1)} kg m². {fold} "
                 f"falls to {nf(I2)} kg m². Find the new angular speed.", w2, "rad/s", [F(int(I2 * 10) * w1, int(I1 * 10)), w1, w2 * 2],
                 f"Angular momentum is conserved: I₁ω₁ = I₂ω₂, so ω₂ = ({nf(I1)} × {w1})/{nf(I2)} = {nf(w2)} rad/s.")
    Fv, d = r.int(10, 200, 10), r.pick([10, 15, 20, 25, 30, 40, 50])
    return Q(f"A force of {Fv} N is applied at right angles to a spanner at a distance of {d} cm from the nut. Find the torque acting on the nut.", Fv * d / 100, "N m",
             [Fv * d, Fv / d, Fv * d / 1000], f"τ = rF = {nf(d / 100)} × {Fv} = {nf(Fv * d / 100)} N m.")


@family(P, C, "Gravitation", "Gravitation and satellites", "medium", n=700)
def p11_gravitation(r):
    k = r.int(1, 5)
    if k == 1:
        htxt, fac = r.pick([("equal to the radius of the Earth", F(1, 4)), ("equal to half the radius of the Earth", F(4, 9)),
                            ("equal to twice the radius of the Earth", F(1, 9)), ("equal to three times the radius of the Earth", F(1, 16)),
                            ("equal to one-third of the radius of the Earth", F(9, 16)), ("equal to one-quarter of the radius of the Earth", F(16, 25))])
        W = fac.denominator * r.int(1, 40)
        return Q(f"A body weighs {W} N on the surface of the Earth. What will it weigh at a height above the surface {htxt}?", W * fac, "N", [F(W, 2), W * fac * 2, W],
                 f"g′ = g/(1 + h/R)² = {fr(fac)} g at this height, so the weight becomes {W} × {fr(fac)} = {nf(W * fac)} N.")
    if k == 2:
        kk, mm = r.pick([2, 3, 4, 6, 8, 9, 12, 16, 18, 20, 27]), r.pick([2, 3, 4])
        g2 = F(10 * kk, mm * mm)
        return Q(f"The mass of a planet is {kk} times and its radius is {mm} times that of the Earth. If g = 10 m/s² on the Earth, "
                 "find the acceleration due to gravity on the surface of the planet.", g2, "m/s²", [F(10 * kk, mm), 10 * kk, g2 * mm],
                 f"g = GM/R², so g′ = 10 × {kk}/{mm}² = {nf(g2)} m/s².")
    if k == 3:
        a, b, mult = r.pick([(4, 1, 2), (8, 2, 2), (9, 1, 3), (16, 4, 2), (18, 2, 3), (2, 8, F(1, 2)), (1, 4, F(1, 2)), (27, 3, 3), (12, 3, 2), (3, 12, F(1, 2)), (32, 2, 4), (16, 1, 4)])
        what = f"whose mass is {a} times and radius {b} times that of the Earth" if a != 1 and b != 1 else \
            (f"that has {a} times the mass of the Earth and the same radius" if b == 1 else f"that has the same mass as the Earth but {b} times its radius")
        return Q(f"The escape speed from the surface of the Earth is 11.2 km/s. Find the escape speed from the surface of a planet {what}.", 11.2 * mult, "km/s",
                 [11.2 * a / b if a / b != mult else 11.2 * 8, 11.2, 11.2 * mult * 2], f"Escape speed ∝ √(M/R), so v = 11.2 × √({a}/{b}) = 11.2 × {nf(mult)} = {nf(11.2 * mult)} km/s.")
    if k == 4:
        T0 = r.int(1, 30)
        f, mult = r.pick([(4, 8), (9, 27), (16, 64), (F(1, 4), F(1, 8))])
        need((T0 * mult).denominator == 1)
        return Q(f"A satellite moving in a circular orbit of radius R round a planet has a period of {T0} hours. Find the period of a satellite moving round the "
                 f"same planet in an orbit of radius {'R/4' if f < 1 else str(f) + 'R'}.", T0 * mult, "hours", [T0 * f, T0 * f * f if f > 1 else T0 * 4, T0],
                 f"T² ∝ r³, so the period changes by the factor ({fr(f)})^(3/2) = {fr(mult)}. New period = {T0} × {fr(mult)} = {nf(T0 * mult)} hours.")
    pair = r.pick(["two bodies", "two spheres", "two particles", "two stars", "a planet and its satellite"])
    how, mult = r.pick([("the distance between them is doubled", "F/4"), ("the distance between them is halved", "4F"), ("the distance between them is trebled", "F/9"),
                        ("the distance between them is reduced to one-third", "9F"), ("the mass of each of them is doubled", "4F"),
                        ("the mass of one of them is trebled", "3F"), ("the mass of each of them and the distance between them are all doubled", "F")])
    return Q(f"The gravitational force between {pair} is F. What does the force become if {how}?", mult, "",
             [x for x in ("F/4", "4F", "F/2", "2F", "F/9", "9F", "3F", "F") if x != mult][:5],
             f"F = Gm₁m₂/r². Putting in the changed values, the force becomes {mult}.")


# ----------------------------------------------------------------------------- properties of matter
@family(P, C, "Mechanical Properties of Solids", "Stress, strain and Young's modulus", "medium", n=800)
def p11_elastic(r):
    k = r.int(1, 4)
    if k == 1:
        Fv, A = r.int(100, 2000, 100), r.pick([1, 2, 4, 5, 10, 20, 25, 50])
        st = Fv / A * 1e6
        return Q(f"A load of {Fv} N hangs from a wire of cross-sectional area {A} mm². Find the tensile stress in the wire.", st, "N/m²",
                 [st / 1000, st * 10, st / 2], f"Stress = F/A = {Fv}/({A} × 10⁻⁶) = {nf(st)} N/m².")
    if k == 2:
        L, dl = r.pick([1, 2, 2.5, 4, 5]), r.pick([0.5, 1, 2, 2.5, 4, 5])
        e = dl / L / 1000
        return Q(f"A wire of length {nf(L)} m stretches by {nf(dl)} mm when a load is hung from it. Find the longitudinal strain produced.", e, "",
                 [e * 1000, e * 10, e / 10], f"Strain = ΔL/L = ({nf(dl)} × 10⁻³)/{nf(L)} = {nf(e)}.")
    if k == 3:
        L, A, Fv = r.pick([1, 2, 2.5, 4, 5]), r.pick([1, 2, 2.5, 4, 5]), r.int(100, 1000, 50)
        dl = Fv * L / (A * 200)                                   # in mm, with Y = 2 × 10¹¹ N/m²
        need(abs(dl * 1000 - round(dl * 1000)) < 1e-9)
        return Q(f"A steel wire of length {nf(L)} m and cross-sectional area {nf(A)} mm² carries a load of {Fv} N. Find the extension of the wire. "
                 "(Young's modulus of steel = 2 × 10¹¹ N/m².)", dl, "mm", [dl * 10, dl / 10, dl * 2],
                 f"ΔL = FL/(AY) = ({Fv} × {nf(L)})/({nf(A)} × 10⁻⁶ × 2 × 10¹¹) = {nf(dl / 1000)} m = {nf(dl)} mm.")
    s, e = r.int(1, 12), r.pick([0.5, 1, 2, 2.5, 4, 5])
    Y = s / e * 1e11
    return Q(f"A stress of {s} × 10⁸ N/m² produces a strain of {nf(e)} × 10⁻³ in a wire. Find Young's modulus of the material of the wire.", Y, "N/m²",
             [Y / 1000, Y * 10, Y / 10], f"Y = stress/strain = ({s} × 10⁸)/({nf(e)} × 10⁻³) = {nf(Y)} N/m².")


@family(P, C, "Mechanical Properties of Fluids", "Pressure and flow of fluids", "medium", n=1100)
def p11_fluids(r):
    k = r.int(1, 5)
    if k == 1:
        liq, rho = r.pick([("water", 1000), ("sea water", 1030), ("oil", 800), ("kerosene", 800), ("glycerine", 1260), ("mercury", 13600)])
        h = r.pick([0.1, 0.2, 0.25, 0.5, 0.76, 1, 2, 2.5, 5, 10, 20, 50]) if liq != "mercury" else r.pick([0.1, 0.2, 0.25, 0.5, 0.76])
        return Q(f"Find the pressure exerted by a column of {liq} {nf(h)} m high. (Density of {liq} = {rho} kg/m³; g = 10 m/s².)", rho * 10 * h, "Pa",
                 [rho * h, rho * 100 * h, rho * 5 * h], f"P = hρg = {nf(h)} × {rho} × 10 = {nf(rho * 10 * h)} Pa.")
    if k == 2:
        A1, A2, F1 = r.pick([2, 4, 5, 10]), r.pick([100, 200, 400, 500, 1000]), r.int(10, 200, 10)
        return Q(f"In a hydraulic lift the small piston has an area of {A1} cm² and the large piston an area of {A2} cm². What load can be raised on the large "
                 f"piston by a force of {F1} N applied to the small piston?", F(F1 * A2, A1), "N", [F(F1 * A1, A2), F1 * A2, F(F1 * A2, 2 * A1)],
                 f"The pressure is the same at both pistons: F₂ = F₁ × A₂/A₁ = {F1} × {A2}/{A1} = {nf(F(F1 * A2, A1))} N.")
    if k == 3:
        A1, A2, v1 = r.pick([6, 8, 10, 12, 20, 24, 30, 40]), r.pick([2, 3, 4, 5, 6]), r.pick([0.5, 1, 1.5, 2, 2.5, 3])
        v2 = F(A1, A2) * F(int(v1 * 2), 2)
        need(A1 > A2 and v2.denominator in (1, 2, 4))
        return Q(f"Water flows steadily through a horizontal pipe whose cross-sectional area narrows from {A1} cm² to {A2} cm². If the speed of the water in the "
                 f"wider part is {nf(v1)} m/s, find its speed in the narrower part.", v2, "m/s", [F(A2, A1) * F(int(v1 * 2), 2), v1, v2 * 2],
                 f"By the equation of continuity A₁v₁ = A₂v₂, so v₂ = ({A1} × {nf(v1)})/{A2} = {nf(v2)} m/s.")
    if k == 4:
        h, v = r.pick([(0.2, 2), (0.45, 3), (0.8, 4), (1.25, 5), (1.8, 6), (2.45, 7), (3.2, 8), (5, 10)])
        liq = r.pick(["water", "oil", "kerosene", "petrol"])
        tank = r.pick(["A tank", "A large drum", "An open vessel", "A storage tank"] if h <= 1.25 else ["A tall tank", "A storage tank", "An overhead tank"])
        need(h <= 3.2 or liq == "water")
        return Q(f"{tank} contains {liq}. A small hole is made in its wall {nf(h)} m below the free surface of the {liq}. "
                 f"Find the speed with which the {liq} comes out of the hole. {G10}", v, "m/s", [v * 2, 10 * h, v / 2],
                 f"v = √(2gh) = √(2 × 10 × {nf(h)}) = {v} m/s.")
    rho, V = r.int(200, 950, 50), r.pick([100, 200, 400, 500, 800, 1000, 2000])
    what = r.pick(["A block of wood", "A wooden block", "A plastic block", "A wooden cube"])
    return Q(f"{what} of volume {V} cm³ and density {rho} kg/m³ floats in water. Find the volume that stays under water.", V * rho / 1000, "cm³",
             [V * (1000 - rho) / 1000, V, V * rho / 2000],
             f"Weight of the body = weight of water displaced, so the fraction under water = {rho}/1000 = {nf(rho / 1000)}. "
             f"Volume under water = {nf(rho / 1000)} × {V} = {nf(V * rho / 1000)} cm³.")


# ----------------------------------------------------------------------------- heat and thermodynamics
@family(P, C, "Thermal Properties of Matter", "Heat and thermal expansion", "medium", n=1400)
def p11_thermal(r):
    k = r.int(1, 6)
    if k == 1:
        mat, c = r.pick([("water", 4200), ("copper", 400), ("iron", 450), ("aluminium", 900), ("lead", 130), ("brass", 380), ("glass", 840)])
        m, t1, t2 = r.pick([0.1, 0.2, 0.25, 0.5, 1, 2, 4, 5]), r.int(10, 40, 5), r.int(45, 100, 5)
        return Q(f"How much heat is needed to raise the temperature of {nf(m)} kg of {mat} from {t1} °C to {t2} °C? (Specific heat capacity of {mat} = {c} J/kg K.)",
                 m * c * (t2 - t1), "J", [m * c * t2, c * (t2 - t1), m * c * (t2 + t1)], f"Q = mcΔT = {nf(m)} × {c} × ({t2} − {t1}) = {nf(m * c * (t2 - t1))} J.")
    if k == 2:
        m1, m2, T1, T2 = r.int(50, 500, 50), r.int(50, 500, 50), r.int(50, 100, 5), r.int(5, 40, 5)
        T = F(m1 * T1 + m2 * T2, m1 + m2)
        need(m1 != m2 and T.denominator in (1, 2, 4, 5))
        return Q(f"{m1} g of water at {T1} °C is mixed with {m2} g of water at {T2} °C. Find the final temperature of the mixture, assuming that no heat is lost.",
                 T, "°C", [F(T1 + T2, 2), F(m2 * T1 + m1 * T2, m1 + m2), T + 5],
                 f"Heat lost by the hot water = heat gained by the cold water: {m1}({T1} − T) = {m2}(T − {T2}), which gives T = {nf(T)} °C.")
    if k == 3:
        m, T = r.int(5, 200, 5), r.int(0, 60, 5)
        if T == 0:
            return Q(f"How much heat is required to melt {m} g of ice at 0 °C? (Latent heat of fusion of ice = 80 cal/g.)", m * 80, "cal", [m * 8, m * 540, m * 40],
                     f"Q = mL = {m} × 80 = {m * 80} cal.")
        return Q(f"How much heat is required to change {m} g of ice at 0 °C into water at {T} °C? (Latent heat of fusion of ice = 80 cal/g; "
                 "specific heat of water = 1 cal/g °C.)", m * (80 + T), "cal", [m * 80, m * T, m * (540 + T)],
                 f"Q = mL + mcΔT = {m} × 80 + {m} × 1 × {T} = {m * (80 + T)} cal.")
    if k == 4:
        mat, a = r.pick([("steel", 1.2), ("brass", 1.8), ("aluminium", 2.4), ("copper", 1.7), ("iron", 1.2)])
        L, t1, t2 = r.pick([1, 2, 5, 10, 20, 50]), r.int(10, 30, 5), r.int(40, 130, 10)
        dl = L * a * (t2 - t1) / 100
        return Q(f"A {mat} rod is {L} m long at {t1} °C. By how much does its length increase when it is heated to {t2} °C? "
                 f"(Coefficient of linear expansion of {mat} = {a} × 10⁻⁵ per °C.)", dl, "mm", [dl * 10, dl / 10, L * a * t2 / 100],
                 f"ΔL = LαΔT = {L} × {a} × 10⁻⁵ × {t2 - t1} = {nf(dl / 1000)} m = {nf(dl)} mm.")
    if k == 5:
        c = r.int(-40, 200, 5)
        if r.chance():
            return Q(f"Express {nf(c)} °C on the Fahrenheit scale.", F(9 * c, 5) + 32, "°F", [F(9 * c, 5), F(5 * (c - 32), 9), c + 32],
                     f"F = (9/5)C + 32 = (9/5) × {br_(c)} + 32 = {nf(F(9 * c, 5) + 32)} °F.")
        return Q(f"Express {nf(c)} °C on the Kelvin scale.", c + 273, "K", [c - 273, c + 373, 273 - c], f"T = t + 273 = {nf(c)} + 273 = {c + 273} K.")
    kc, A, L, dT = r.pick([50, 80, 100, 200, 240, 400]), r.pick([1, 2, 4, 5, 10]), r.pick([0.2, 0.25, 0.5, 1, 2]), r.int(20, 100, 10)
    rate = kc * A * 1e-4 * dT / L
    return Q(f"A metal rod of length {nf(L)} m and cross-sectional area {A} cm² has its ends kept at {dT + 20} °C and 20 °C. If the thermal conductivity of the metal "
             f"is {kc} W/m K, find the rate at which heat flows along the rod.", rate, "W", [rate * 100, rate * L * L, rate / 2],
             f"Rate of flow of heat = kAΔT/L = ({kc} × {A} × 10⁻⁴ × {dT})/{nf(L)} = {nf(rate)} W.")


def br_(x):
    return f"({nf(x)})" if x < 0 else nf(x)


@family(P, C, "Thermodynamics", "First law and heat engines", "medium", n=1100)
def p11_thermo(r):
    k = r.int(1, 5)
    if k == 1:
        Qh, W = r.int(100, 2000, 50), r.int(50, 1500, 50)
        need(Qh != W)
        if r.chance():
            return Q(f"A gas absorbs {Qh} J of heat and does {W} J of work on its surroundings. Find the change in its internal energy.", Qh - W, "J",
                     [Qh + W, W - Qh, Qh], f"ΔU = Q − W = {Qh} − {W} = {nf(Qh - W)} J.")
        return Q(f"{W} J of work is done on a gas while it gives out {Qh} J of heat to the surroundings. Find the change in its internal energy.", W - Qh, "J",
                 [Qh + W, Qh - W, -Qh - W], f"Here Q = −{Qh} J and the work done by the gas is −{W} J, so ΔU = Q − W = −{Qh} + {W} = {nf(W - Qh)} J.")
    if k == 2:
        Pk, V1, dV = r.pick([1, 1.5, 2, 2.5, 3, 4, 5]), r.int(1, 10), r.int(1, 12)
        W = Pk * 100 * dV
        return Q(f"A gas expands from {V1} litres to {V1 + dV} litres against a constant pressure of {nf(Pk)} × 10⁵ Pa. Find the work done by the gas.", W, "J",
                 [Pk * 100 * (V1 + dV), W * 10, W / 100], f"W = PΔV = {nf(Pk)} × 10⁵ × ({V1 + dV} − {V1}) × 10⁻³ = {nf(W)} J.")
    if k == 3:
        T1, T2 = r.pick([(500, 300), (400, 300), (600, 300), (800, 400), (500, 400), (1000, 300), (600, 450), (750, 300), (400, 320), (800, 600), (500, 350),
                         (1000, 400), (900, 300 * 1 + 60), (600, 360), (1200, 300), (640, 400)])
        eff = F(100 * (T1 - T2), T1)
        if r.chance() and T1 - 273 > 0:
            return Q(f"A Carnot engine works between a source at {T1 - 273} °C and a sink at {T2 - 273} °C. Find its efficiency.", eff, "%",
                     [F(100 * (T1 - T2), T1 - 273), 100 - eff, eff / 2], f"In kelvin, T₁ = {T1} K and T₂ = {T2} K. η = 1 − T₂/T₁ = 1 − {T2}/{T1} = {nf(eff / 100)}, i.e. {nf(eff)}%.")
        return Q(f"A Carnot engine works between a source at {T1} K and a sink at {T2} K. Find its efficiency.", eff, "%", [100 - eff, F(100 * T2, T1) / 2, eff / 2],
                 f"η = 1 − T₂/T₁ = 1 − {T2}/{T1} = {nf(eff / 100)}, i.e. {nf(eff)}%.")
    if k == 4:
        eta, Q1 = r.pick([20, 25, 30, 40, 50, 60]), r.int(200, 5000, 100)
        W = Q1 * eta / 100
        if r.chance():
            return Q(f"A heat engine of efficiency {eta}% takes in {Q1} J of heat from the source in each cycle. Find the work done per cycle.", W, "J",
                     [Q1 - W, Q1, W / 2], f"W = ηQ₁ = {nf(eta / 100)} × {Q1} = {nf(W)} J.")
        return Q(f"A heat engine of efficiency {eta}% takes in {Q1} J of heat from the source in each cycle. How much heat does it reject to the sink per cycle?",
                 Q1 - W, "J", [W, Q1, (Q1 - W) / 2], f"Work done = {nf(eta / 100)} × {Q1} = {nf(W)} J. Heat rejected = Q₁ − W = {Q1} − {nf(W)} = {nf(Q1 - W)} J.")
    T1, T2 = r.pick([(300, 270), (300, 250), (300, 240), (320, 280), (310, 248), (300, 260), (303, 273), (300, 275), (320, 256), (315, 252), (308, 264), (290, 261)])
    cop = F(T2, T1 - T2)
    need(cop.denominator in (1, 2, 4, 5))
    return Q(f"A refrigerator has to keep its inside at {nf(T2 - 273)} °C when the room temperature is {T1 - 273} °C. Find the greatest coefficient of performance it can have.",
             cop, "", [F(T1, T1 - T2), F(T1 - T2, T2) * 10, cop / 2], f"In kelvin, T₁ = {T1} K and T₂ = {T2} K. β = T₂/(T₁ − T₂) = {T2}/{T1 - T2} = {nf(cop)}.")


@family(P, C, "Kinetic Theory", "Gas laws and kinetic theory", "medium", n=900)
def p11_kinetic(r):
    k = r.int(1, 5)
    gas = r.pick(["A gas", "Some air", "Oxygen", "Nitrogen", "Helium", "Hydrogen"])
    if k == 1:
        V1, P1, P2 = r.int(2, 60), r.pick([1, 2, 3, 4, 5, 6, 8]), r.pick([1, 2, 3, 4, 5, 6, 8, 10])
        V2 = F(V1 * P1, P2)
        need(P1 != P2 and V2.denominator in (1, 2, 4, 5))
        return Q(f"{gas} occupies {V1} litres at a pressure of {P1} atm. What volume will it occupy at {P2} atm if the temperature stays the same?", V2, "litres",
                 [F(V1 * P2, P1), V1, V2 * 2], f"At constant temperature P₁V₁ = P₂V₂, so V₂ = ({P1} × {V1})/{P2} = {nf(V2)} litres.")
    pairs = [(27, 327), (27, 127), (27, 627), (0, 273), (27, 177), (-73, 127), (127, 327), (27, 87), (-23, 27), (27, 227), (-73, 27), (127, 527), (7, 147), (17, 162)]
    if k == 2:
        t1, t2 = r.pick(pairs)
        V1 = r.int(1, 12) * (t1 + 273) // 2 if r.chance() else r.int(1, 30) * 10
        V2 = F(V1 * (t2 + 273), t1 + 273)
        need(V2.denominator in (1, 2, 4, 5) and 20 <= V1 <= 4000)
        return Q(f"{gas} has a volume of {V1} cm³ at {nf(t1)} °C. Find its volume at {t2} °C if the pressure is kept constant.", V2, "cm³",
                 [F(V1 * t2, abs(t1) or 27), V1, V2 * 2], f"V₁/T₁ = V₂/T₂ with T₁ = {t1 + 273} K and T₂ = {t2 + 273} K. So V₂ = {V1} × {t2 + 273}/{t1 + 273} = {nf(V2)} cm³.")
    if k == 3:
        t1, n = r.pick([27, 0, -73, 127, -173, 77, -23, 177, 227]), r.pick([2, 3])
        T2 = n * n * (t1 + 273)
        g2 = r.pick(["a gas", "oxygen", "nitrogen", "hydrogen", "helium", "argon", "carbon dioxide"])
        return Q(f"The rms speed of the molecules of {g2} at {nf(t1)} °C is v. At what temperature will the rms speed become {n}v?", T2 - 273, "°C",
                 [n * n * abs(t1) or 546, T2, n * (t1 + 273) - 273], f"The rms speed ∝ √T, so the absolute temperature must become {n}² = {n * n} times: "
                 f"T₂ = {n * n} × {t1 + 273} K = {T2} K = {T2 - 273} °C.")
    if k == 4:
        t1, t2 = r.pick(pairs)
        P1 = r.pick([1, 1.5, 2, 2.5, 3, 4, 5, 6])
        P2 = F(int(P1 * 2), 2) * F(t2 + 273, t1 + 273)
        need(P2.denominator in (1, 2, 4, 5, 10))
        return Q(f"A gas in a closed cylinder is at a pressure of {nf(P1)} atm at {nf(t1)} °C. Find its pressure when it is heated to {t2} °C, the volume staying the same.",
                 P2, "atm", [P1, P2 * 2, P1 * 2 if P2 != P1 * 2 else P1 * 3],
                 f"At constant volume P₁/T₁ = P₂/T₂ with T₁ = {t1 + 273} K and T₂ = {t2 + 273} K. So P₂ = {nf(P1)} × {t2 + 273}/{t1 + 273} = {nf(P2)} atm.")
    n, T = r.pick([0.5, 1, 2, 3, 4, 5, 10]), r.int(200, 600, 20)
    U = 1.5 * 8.3 * n * T
    return Q(f"Find the total translational kinetic energy of the molecules in {nf(n)} mol of an ideal gas at {T} K. (R = 8.3 J/mol K.)", U, "J",
             [8.3 * n * T, U / 3, 2.5 * 8.3 * n * T], f"E = (3/2)nRT = 1.5 × {nf(n)} × 8.3 × {T} = {nf(U)} J.")


# ----------------------------------------------------------------------------- oscillations and waves
@family(P, C, "Oscillations", "Simple harmonic motion", "medium", n=1100)
def p11_shm(r):
    k = r.int(1, 6)
    if k == 1:
        A, w = r.int(2, 20), r.pick([F(1, 4), F(2, 5), F(1, 2), 1, 2, 4, 5, 8, 10, 20, 25, 40, 50])
        eqn = f"x = {A} sin({'' if w == 1 else nf(w)}πt)"
        base = f"A particle executes simple harmonic motion according to the equation {eqn}, where x is in centimetres and t is in seconds. "
        ask = r.int(1, 3)
        if ask == 1:
            return Q(base + "Find the time period of the motion.", F(2) / w, "s", [w / 2, F(1) / w, w], f"ω = {pi(w)} rad/s, so T = 2π/ω = {nf(F(2) / w)} s.")
        if ask == 2:
            return Q(base + "Find the frequency of the motion.", F(w) / 2, "Hz", [F(2) / w, w, w * 2], f"ω = {pi(w)} rad/s, so f = ω/2π = {nf(F(w) / 2)} Hz.")
        return Q(base + "Find the maximum speed of the particle.", f"{pi(A * w)} cm/s", "", [f"{pi(A * w * w)} cm/s", f"{nf(A * w)} cm/s", f"{pi(A * w * 2)} cm/s", f"{pi(F(A) / w)} cm/s"],
                 f"Maximum speed = Aω = {A} × {pi(w)} = {pi(A * w)} cm/s.")
    if k == 2:
        A, w = r.int(1, 20), r.pick([2, 4, 5, 10, 20, 50])
        if r.chance():
            return Q(f"A particle in simple harmonic motion has an amplitude of {A} cm and an angular frequency of {w} rad/s. Find its maximum speed.", A * w / 100,
                     "m/s", [A * w, A * w * w / 100, A * w / 1000], f"Maximum speed = Aω = {nf(A / 100)} × {w} = {nf(A * w / 100)} m/s.")
        return Q(f"A particle in simple harmonic motion has an amplitude of {A} cm and an angular frequency of {w} rad/s. Find its maximum acceleration.",
                 A * w * w / 100, "m/s²", [A * w / 100, A * w * w, A * w * w / 200], f"Maximum acceleration = Aω² = {nf(A / 100)} × {w}² = {nf(A * w * w / 100)} m/s².")
    if k == 3:
        T0 = r.pick([1, 1.2, 1.5, 1.8, 2, 2.4, 3, 3.6, 4])
        how, mult = r.pick([("is made four times as long", 2), ("is made nine times as long", 3), ("is reduced to one-quarter", F(1, 2)),
                            ("is made sixteen times as long", 4), ("is reduced to one-ninth", F(1, 3))])
        T = F(int(T0 * 10), 10) * mult
        need(T.denominator in (1, 2, 5, 10))
        return Q(f"A simple pendulum has a time period of {nf(T0)} s. What will its time period be if its length {how}?", T, "s", [F(int(T0 * 10), 10) * mult * mult, T0, T / 2],
                 f"T ∝ √l, so the period is multiplied by {fr(mult)}: new period = {nf(T0)} × {fr(mult)} = {nf(T)} s.")
    if k == 4:
        m, w = r.pick([0.1, 0.2, 0.25, 0.5, 1, 2, 4]), r.pick([2, 4, 5, 10, 20])
        kk = m * w * w
        return Q(f"A block of mass {nf(m)} kg attached to a spring of force constant {nf(kk)} N/m oscillates on a smooth horizontal surface. "
                 "Find the angular frequency of the oscillations.", w, "rad/s", [w * w, w * 2, w / 2], f"ω = √(k/m) = √({nf(kk)}/{nf(m)}) = √{w * w} = {w} rad/s.")
    if k == 5:
        n, E = r.pick([2, 4]), r.int(1, 30) * 16
        pe = F(E, n * n)
        return Q(f"The total energy of a particle executing simple harmonic motion is {E} J. Find its kinetic energy when its displacement is "
                 f"{'half' if n == 2 else 'one-quarter of'} the amplitude.", E - pe, "J", [pe, F(E, n), F(E, 2) if n != 2 else F(E, 8)],
                 f"Potential energy ∝ x², so at x = A/{n} it is E/{n * n} = {nf(pe)} J. Kinetic energy = {E} − {nf(pe)} = {nf(E - pe)} J.")
    N, t = r.int(10, 60, 5), r.int(10, 120, 5)
    T = F(t, N)
    need(T.denominator in (1, 2, 4, 5) and T != 1)
    if r.chance():
        return Q(f"A simple pendulum makes {N} oscillations in {t} s. Find its time period.", T, "s", [F(N, t), T * 2, T / 2], f"T = time/number of oscillations = {t}/{N} = {nf(T)} s.")
    need(F(N, t).denominator in (1, 2, 4, 5))
    return Q(f"A simple pendulum makes {N} oscillations in {t} s. Find its frequency.", F(N, t), "Hz", [T, F(N, t) * 2, N * t], f"f = number of oscillations/time = {N}/{t} = {nf(F(N, t))} Hz.")


@family(P, C, "Waves", "Waves and sound", "medium", n=1200)
def p11_waves(r):
    k = r.int(1, 6)
    if k == 1:
        v, f = r.pick([330, 340, 350, 332, 336, 344]), r.pick([100, 110, 125, 160, 165, 170, 200, 250, 256, 320, 330, 340, 400, 500, 512, 680, 850, 1000])
        lam = F(v, f)
        need(lam.denominator in (1, 2, 4, 5, 8, 10, 20, 25, 40, 50))
        return Q(f"A tuning fork of frequency {f} Hz sends out sound waves in air. If the speed of sound in air is {v} m/s, find the wavelength of the waves.",
                 lam, "m", [F(f, v), lam * 2, lam / 2], f"λ = v/f = {v}/{f} = {nf(lam)} m.")
    if k == 2:
        v, mu = r.pick([10, 20, 30, 40, 50, 60, 80, 100, 120, 150, 200]), r.pick([0.001, 0.002, 0.004, 0.005, 0.01, 0.02, 0.04, 0.05])
        T = mu * v * v
        return Q(f"A string of mass per unit length {nf(mu)} kg/m is stretched with a tension of {nf(T)} N. Find the speed of transverse waves on the string.",
                 v, "m/s", [v * 2, v / 2, v * 10], f"v = √(T/μ) = √({nf(T)}/{nf(mu)}) = √{v * v} = {v} m/s.")
    if k == 3:
        L, v, n = r.pick([0.25, 0.4, 0.5, 0.75, 0.8, 1, 1.2, 1.5, 2]), r.pick([60, 80, 90, 100, 120, 150, 180, 200, 240, 300]), r.int(1, 3)
        f = F(n * v) / F(int(L * 40), 20)
        need(f.denominator in (1, 2))
        name = {1: "fundamental frequency", 2: "frequency of the second harmonic", 3: "frequency of the third harmonic"}[n]
        return Q(f"A wire {nf(L)} m long is fixed at both ends. The speed of transverse waves on it is {v} m/s. Find the {name} of the wire.", f, "Hz",
                 [f / 2, f * 2, F(v) / F(int(L * 40), 40)], f"f = {'n' if n > 1 else ''}v/2L = ({str(n) + ' × ' if n > 1 else ''}{v})/(2 × {nf(L)}) = {nf(f)} Hz.")
    if k == 4:
        v, f, closed = r.pick([320, 330, 336, 340, 344, 350]), r.pick([100, 125, 160, 170, 200, 250, 256, 320, 340, 400, 500]), r.chance()
        L = F(v * 100, (4 if closed else 2) * f)
        need(L.denominator in (1, 2, 4, 5))
        return Q(f"Find the fundamental frequency of an organ pipe {nf(L)} cm long that is {'closed at one end' if closed else 'open at both ends'}. "
                 f"(Speed of sound in air = {v} m/s.)", f, "Hz", [f * 2 if closed else F(f, 2), f * 4, f + 20],
                 f"f = v/{'4' if closed else '2'}L = {v}/({'4' if closed else '2'} × {nf(L / 100)}) = {f} Hz.")
    if k == 5:
        f1, d = r.int(200, 600), r.int(2, 9)
        return Q(f"Two tuning forks of frequencies {f1} Hz and {f1 + d} Hz are sounded together. How many beats are heard per second?", d, "", [2 * d, f1 + d // 2, d + 1],
                 f"Beat frequency = difference of the two frequencies = {f1 + d} − {f1} = {d} per second.")
    A, a, b = r.pick([0.01, 0.02, 0.05, 0.1]), r.pick([F(1, 2), 1, 2, 4, 5, 10]), r.pick([10, 20, 40, 50, 100, 200, 400])
    eqn = f"y = {nf(A)} sin({'' if a == 1 else nf(a)}πx − {b}πt)"
    base = f"A wave travelling along a string is described by {eqn}, where x and y are in metres and t is in seconds. "
    ask = r.int(1, 3)
    if ask == 1:
        return Q(base + "Find the speed of the wave.", F(b) / a, "m/s", [F(a) / b, b, F(b) / a * 2], f"v = ω/k = {b}π/{pi(a)} = {nf(F(b) / a)} m/s.")
    if ask == 2:
        return Q(base + "Find the wavelength of the wave.", F(2) / a, "m", [a, F(1) / a if a != 2 else 4, F(4) / a], f"k = {pi(a)} rad/m, so λ = 2π/k = {nf(F(2) / a)} m.")
    return Q(base + "Find the frequency of the wave.", F(b, 2), "Hz", [b, b * 2, F(b, 4)], f"ω = {b}π rad/s, so f = ω/2π = {nf(F(b, 2))} Hz.")

"""Physics, Classes 9 and 10 — motion, force, gravitation, work, sound, light, the eye, electricity."""
from . import fig
from .core import Fraction as F
from .core import Q, eqs, family, need, nf, realistic, sig
from .phy12 import SERIES2, inv_sum, net

P = "Physics"
G10 = "(Take g = 10 m/s².)"


@family(P, 9, "Motion", "Speed, velocity and acceleration", "easy", n=1500)
def p9_motion(r):
    t = r.int(1, 6)
    who = r.pick(["A bus", "A car", "A train", "A motorcycle", "A scooter", "A truck"])
    if t == 1:
        d, tm = r.int(20, 600, 10), r.pick([0.5, 1, 1.5, 2, 2.5, 3, 4, 5, 6, 8])
        v = F(d * 2, int(tm * 2))
        need(v.denominator in (1, 2, 4, 5) and 15 <= v <= 120)
        realistic(who, cruise=v)
        return Q(f"{who} covers a distance of {d} km in {nf(tm)} {'hour' if tm == 1 else 'hours'}. Find its average speed.", v, "km/h", [d * tm, v * 2, v / 2],
                 f"Average speed = total distance/total time = {d}/{nf(tm)} = {nf(v)} km/h.")
    if t == 2:
        u, v, tm = r.int(0, 20, 2), r.int(10, 40, 2), r.pick([2, 4, 5, 8, 10, 20])
        need(v > u)
        a = F(v - u, tm)
        realistic(who, speed=v, accel=a)
        return Q(f"{who} {'starting from rest' if u == 0 else f'moving at {u} m/s'} reaches a velocity of {v} m/s in {tm} s. Find its acceleration.", a, "m/s²",
                 [F(v + u, tm) if u else F(v, 2 * tm), F(v, tm) if u else a * 2, (v - u) * tm], f"a = (v − u)/t = ({v} − {u})/{tm} = {nf(a)} m/s².")
    if t == 3:
        u, a, tm = r.int(0, 20, 5), r.pick([0.5, 1, 1.5, 2, 2.5, 4, 5]), r.int(2, 12)
        s = u * tm + a * tm * tm / 2
        realistic(who, speed=u + a * tm, accel=a)
        return Q(f"{who} {'starts from rest and' if u == 0 else f'moving at {u} m/s'} accelerates uniformly at {nf(a)} m/s² for {tm} s. How far does it travel in this time?",
                 s, "m", [u * tm + a * tm * tm, (u + a * tm) * tm, a * tm * tm / 2 if u else s * 2], f"s = ut + ½at² = {u} × {tm} + ½ × {nf(a)} × {tm}² = {nf(s)} m.")
    if t == 4:
        k = r.int(1, 8)
        realistic(who, speed=5 * k)
        if r.chance():
            return Q(f"{who} is moving at {18 * k} km/h. Express this speed in m/s.", 5 * k, "m/s", [18 * k * 3.6, 10 * k, 3 * k], f"{18 * k} km/h = {18 * k} × 5/18 = {5 * k} m/s.")
        return Q(f"{who} is moving at {5 * k} m/s. Express this speed in km/h.", 18 * k, "km/h", [5 * k / 3.6, 15 * k, 10 * k], f"{5 * k} m/s = {5 * k} × 18/5 = {18 * k} km/h.")
    if t == 5:
        # a person on a circular track: joggers 2–4 m/s, runners 4–8 m/s, cyclists 5.5–11 m/s
        verb, speeds = r.pick([("jogs", [2, 2.5, 4]), ("runs", [4, 5, 5.5, 8]), ("cycles", [5.5, 8, 10, 11])])
        dia, sp, n = r.pick([70, 140, 210, 280]), F(r.pick(speeds)), r.pick([1, 1, 2, 3, 4, 5])
        circ = 22 * dia // 7
        tm = F(n * circ) / sp
        need(tm.denominator == 1 and tm <= 900)
        name = r.name()
        rounds = "once" if n == 1 else "twice" if n == 2 else f"{n} times"
        return Q(f"{name} {verb} {rounds} round a circular track of diameter {dia} m in {nf(tm)} s. Find the average speed of {name}. (Use π = 22/7.)", sp, "m/s",
                 [F(n * dia) / tm, sp * 2, F(circ) / tm if n > 1 else F(circ, 2) / tm],
                 f"Circumference = (22/7) × {dia} = {circ} m" + ("" if n == 1 else f", so the distance covered = {n} × {circ} = {n * circ} m") +
                 f". Average speed = {n * circ}/{nf(tm)} = {nf(sp)} m/s.")
    d1, d2, name = r.int(2, 30), r.int(2, 30), r.name()
    a, b = r.pick([("east", "west"), ("north", "south")])
    need(d1 > d2)
    if r.chance():
        return Q(f"{name} walks {d1} m due {a} and then turns back and walks {d2} m due {b}. Find the total distance covered by {name}.", d1 + d2, "m", [d1 - d2, d1, 2 * d1],
                 f"Distance is the total length of the path: {d1} + {d2} = {d1 + d2} m.")
    return Q(f"{name} walks {d1} m due {a} and then turns back and walks {d2} m due {b}. Find the magnitude of {name}'s displacement.", d1 - d2, "m", [d1 + d2, d1, d2],
             f"Displacement is the shortest distance between the starting and final positions: {d1} − {d2} = {d1 - d2} m towards the {a}.")


@family(P, 9, "Motion", "Graphs of motion", "medium", n=700)
def p9_graph(r):
    t = r.int(1, 4)
    if t <= 2:
        v, t1 = r.int(4, 40, 2), r.pick([2, 4, 5, 6, 8, 10, 12, 15, 16, 20, 25, 30])
        obj = r.pick(["car", "bus", "bicycle", "scooter", "motorcycle"])
        realistic(obj, speed=v, accel=F(v, t1))
        svg = fig.graph([(0, 0), (t1, v)], "time (s)", "velocity (m/s)", [t1], [v])
        story = f"The velocity–time graph of a {obj} is the straight line shown in the figure: its velocity rises uniformly from zero to {v} m/s in {t1} s. "
        alt = f"A velocity–time graph that is a straight line from the origin to the point where the time is {t1} s and the velocity is {v} m/s."
        if t == 1:
            return Q(story + "Find the acceleration of the " + obj + ".", F(v, t1), "m/s²", [v * t1, F(t1, v), F(v, 2 * t1)], f"Acceleration = slope of the graph = {v}/{t1} = {nf(F(v, t1))} m/s².", fig=svg, alt=alt)
        return Q(story + "Find the distance it travels in this time.", F(v * t1, 2), "m", [v * t1, F(v, t1), v * t1 * 2], f"Distance = area under the graph = ½ × {t1} × {v} = {nf(F(v * t1, 2))} m.", fig=svg, alt=alt)
    if t == 3:
        d, t1 = r.int(10, 400, 10), r.pick([2, 4, 5, 8, 10, 12, 15, 16, 20, 25, 30, 40, 50])
        sp = F(d, t1)
        need(sp.denominator in (1, 2, 4, 5))
        who = r.pick(["cyclist", "runner", "car", "bus", "scooter"])
        realistic(who, speed=sp)
        need(sp >= (2 if who in ("cyclist", "runner") else 5))
        svg = fig.graph([(0, 0), (t1, d)], "time (s)", "distance (m)", [t1], [d])
        return Q(f"The distance–time graph of a {who} is the straight line shown in the figure: it passes through the origin and through the point where the time is {t1} s "
                 f"and the distance is {d} m. Find the speed of the {who}.", sp, "m/s", [d * t1, F(t1, d), sp * 2], f"Speed = slope of the distance–time graph = {d}/{t1} = {nf(sp)} m/s.", fig=svg,
                 alt=f"A distance–time graph that is a straight line from the origin to the point where the time is {t1} s and the distance is {d} m.")
    v, t1, t2 = r.int(4, 30, 2), r.pick([4, 5, 6, 8, 10, 12, 15, 20, 25, 30]), r.pick([5, 6, 8, 10, 12, 15, 20, 30, 40])
    obj = r.pick(["train", "bus", "car", "motorcycle"])
    realistic(obj, speed=v, accel=F(v, t1))
    svg = fig.graph([(0, 0), (t1, v), (t1 + t2, v)], "time (s)", "velocity (m/s)", [t1, t1 + t2], [v])
    d = F(v * t1, 2) + v * t2
    return Q(f"The velocity–time graph of a {obj} is shown in the figure. The {obj} speeds up uniformly from rest to {v} m/s in {t1} s and then moves at this steady velocity for "
             f"another {t2} s. Find the total distance it covers.", d, "m", [v * (t1 + t2), v * t2, F(v * (t1 + t2), 2)],
             f"Distance = area under the graph = ½ × {t1} × {v} + {t2} × {v} = {nf(F(v * t1, 2))} + {v * t2} = {nf(d)} m.", fig=svg,
             alt=f"A velocity–time graph: a straight line rising from the origin to {v} m/s at {t1} s, followed by a horizontal line up to {t1 + t2} s.")


@family(P, 9, "Force and Laws of Motion", "Newton's laws and momentum", "easy", n=1400)
def p9_force(r):
    t = r.int(1, 5)
    m, a = r.pick([0.5, 1, 2, 4, 5, 8, 10, 20, 50, 100, 200, 500, 1000, 1200, 1500]), r.pick([0.5, 1, 1.5, 2, 2.5, 3, 4, 5])
    if t == 1:
        if r.chance():
            return Q(f"What force is needed to produce an acceleration of {nf(a)} m/s² in a body of mass {nf(m)} kg?", m * a, "N", [m / a, m + a, m * a * 2], f"F = ma = {nf(m)} × {nf(a)} = {nf(m * a)} N.")
        return Q(f"A force of {nf(m * a)} N acts on a body of mass {nf(m)} kg. Find the acceleration produced.", a, "m/s²", [a * 2, a / 2, a + 1], f"a = F/m = {nf(m * a)}/{nf(m)} = {nf(a)} m/s².")
    if t == 2:
        # things that move, each with masses (kg) and speeds (m/s) it can really have
        thing, masses, lo, hi = r.pick([
            ("A cricket ball", [0.15, 0.16], 10, 40), ("A football", [0.4, 0.45], 5, 30), ("A hockey ball", [0.16], 5, 40), ("A tennis ball", [0.06], 10, 50),
            ("A trolley", [2, 4, 5, 8, 10, 12, 20], 1, 8), ("A boy on a bicycle", [40, 50, 60, 70], 2, 12), ("An athlete", [50, 55, 60, 65, 70, 80], 4, 10),
            ("A scooter with its rider", [150, 160, 180, 200], 5, 20), ("A car", [800, 1000, 1200, 1500], 5, 30), ("A truck", [5000, 6000, 8000, 10000], 5, 25),
            ("A bullet", [0.01, 0.02, 0.025, 0.04, 0.05], 100, 800)])
        m2, v = r.pick(masses), r.int(lo, hi) if hi <= 60 else r.int(lo, hi, 50)
        total = "total " if " on " in thing or " with " in thing else ""
        verb, whose = ("runs", "the athlete's") if thing == "An athlete" else ("moves", "its")
        return Q(f"{thing} of {total}mass {nf(m2)} kg {verb} with a velocity of {v} m/s. Find {whose} momentum.", sig(m2 * v, 6), "kg m/s", [m2 * v * v / 2, m2 / v, m2 * v * 2],
                 f"p = mv = {nf(m2)} × {v} = {nf(sig(m2 * v, 6))} kg m/s.")
    if t == 3:
        m2, u, tm = r.pick([500, 800, 1000, 1200, 1500, 2000]), r.pick([10, 15, 20, 25, 30]), r.pick([2, 4, 5, 10])
        Fv = F(m2 * u, tm)
        need(F(u, tm) <= 8)
        return Q(f"A car of mass {m2} kg moving at {u} m/s is brought to rest in {tm} s by applying the brakes. Find the magnitude of the force exerted by the brakes.", Fv, "N",
                 [m2 * u, F(m2 * u, 2 * tm), m2 * u * tm], f"a = (0 − {u})/{tm} = {nf(F(-u, tm))} m/s². Force = ma = {m2} × {nf(F(u, tm))} = {nf(Fv)} N (opposing the motion).")
    if t == 4:
        M, mb, vb = r.pick([2, 3, 4, 5, 6, 8, 10]), r.pick([10, 20, 25, 40, 50]), r.pick([100, 150, 200, 300, 400, 500])
        V = F(mb * vb, 1000 * M)
        return Q(f"A bullet of mass {mb} g is fired from a rifle of mass {M} kg with a velocity of {vb} m/s. Find the recoil velocity of the rifle.", V, "m/s", [V * 10, V / 10, V * 2],
                 f"Total momentum before firing is zero, so MV = mv: V = ({nf(mb / 1000)} × {vb})/{M} = {nf(V)} m/s, opposite to the bullet.")
    if r.chance(0.35):
        # shunting: railway wagons couple and move on together
        m1, m2, u1 = r.pick([8, 10, 12, 15, 16, 20, 24, 30]), r.pick([8, 10, 12, 15, 16, 20, 24, 30]), r.pick([1, 1.5, 2, 2.5, 3, 4, 5, 6])
        v = F(m1 * int(u1 * 2), 2 * (m1 + m2))
        need(v.denominator in (1, 2, 4, 5, 8, 10))
        return Q(f"A railway wagon of mass {m1} tonnes moving at {nf(u1)} m/s runs into a stationary wagon of mass {m2} tonnes and gets coupled to it. "
                 "Find the velocity with which the two wagons move on together.", v, "m/s", [F(m1 * int(u1 * 2), 2 * m2), F(int(u1 * 2), 4) if m1 != m2 else F(int(u1 * 2), 2) + 1, v * 2],
                 f"Momentum before = momentum after: {m1} × {nf(u1)} = ({m1} + {m2})v, so v = {nf(v)} m/s. (The masses may be left in tonnes, as the unit cancels.)")
    m1, m2, u1 = r.int(1, 12), r.int(1, 12), r.pick([1, 1.5, 2, 2.5, 3, 4, 5, 6, 7, 8, 9, 10])
    v = F(m1 * int(u1 * 2), 2 * (m1 + m2))
    need(v.denominator in (1, 2, 4, 5, 8, 10))
    return Q(f"A trolley of mass {m1} kg moving at {nf(u1)} m/s collides with a stationary trolley of mass {m2} kg, and the two move on together. Find their common velocity.", v, "m/s",
             [F(m1 * int(u1 * 2), 2 * m2), F(int(u1 * 2), 4) if m1 != m2 else F(int(u1 * 2), 2) + 1, v * 2], f"Momentum before = momentum after: {m1} × {nf(u1)} = ({m1} + {m2})v, so v = {nf(v)} m/s.")


@family(P, 9, "Gravitation", "Weight, free fall, pressure and density", "easy", n=1500)
def p9_gravitation(r):
    t = r.int(1, 6)
    if t == 1:
        m, g = r.int(1, 120), r.pick([10, 9.8])
        if r.chance():
            return Q(f"Find the weight of a body of mass {m} kg on the surface of the Earth. (Take g = {nf(g)} m/s².)", m * g, "N", [m, m * g / 2, m / g * 10], f"W = mg = {m} × {nf(g)} = {nf(m * g)} N.")
        W = r.int(1, 100) * 6
        return Q(f"An object weighs {W} N on the Earth. What will it weigh on the Moon, where the acceleration due to gravity is one-sixth of that on the Earth?", W // 6, "N", [W * 6, W, W // 3],
                 f"Weight on the Moon = (1/6) × weight on the Earth = {W}/6 = {W // 6} N.")
    if t == 2:
        tm = r.pick([1, 1.5, 2, 2.5, 3, 3.5, 4, 5, 6])
        what = r.pick(["A stone", "A ball", "A coin", "A marble"])
        if r.chance():
            need(tm <= 5)
            place = "building" if tm <= 4 else "tower"
            return Q(f"{what} is dropped from the top of a {place} and takes {nf(tm)} s to reach the ground. Find the height of the {place}. {G10}", 5 * tm * tm, "m", [10 * tm, 10 * tm * tm, 5 * tm],
                     f"h = ½gt² = ½ × 10 × {nf(tm)}² = {nf(5 * tm * tm)} m.")
        return Q(f"{what} is dropped from a height and falls freely for {nf(tm)} s. Find its velocity at the end of this time. {G10}", 10 * tm, "m/s", [5 * tm * tm, 5 * tm, 20 * tm],
                 f"v = u + gt = 0 + 10 × {nf(tm)} = {nf(10 * tm)} m/s.")
    if t == 3:
        Fv, A = r.int(20, 2000, 20), r.pick([0.01, 0.02, 0.05, 0.1, 0.2, 0.25, 0.5, 1, 2, 4])
        return Q(f"A force of {Fv} N acts at right angles on a surface of area {nf(A)} m². Find the pressure on the surface.", Fv / A, "Pa", [Fv * A, Fv / A / 10, Fv / A * 2],
                 f"Pressure = thrust/area = {Fv}/{nf(A)} = {nf(Fv / A)} Pa.")
    if t == 4:
        V, d = r.pick([10, 20, 25, 40, 50, 100, 200, 250, 500]), r.pick([0.8, 0.9, 1.2, 2.5, 2.7, 7.8, 8.9, 10.5, 11.3, 13.6, 19.3])
        if r.chance():
            return Q(f"A solid has a mass of {nf(V * d)} g and a volume of {V} cm³. Find its density.", d, "g/cm³", [V * d * V, 1 / d, d * 10], f"Density = mass/volume = {nf(V * d)}/{V} = {nf(d)} g/cm³.")
        return Q(f"The density of a substance is {nf(d)} g/cm³. Find the mass of {V} cm³ of the substance.", V * d, "g", [V / d, V + d, V * d * 10], f"Mass = density × volume = {nf(d)} × {V} = {nf(V * d)} g.")
    if t == 5:
        V = r.pick([50, 100, 200, 250, 400, 500, 1000, 2000])
        return Q(f"A body of volume {V} cm³ is completely immersed in water. Find the buoyant force acting on it. (Density of water = 1000 kg/m³; g = 10 m/s².)", V / 100, "N",
                 [V / 10, V / 1000, V], f"Buoyant force = weight of water displaced = ρVg = 1000 × {nf(V * 1e-6)} × 10 = {nf(V / 100)} N.")
    d = r.pick([800, 900, 1200, 2500, 2700, 7800, 8900, 10500, 13600, 19300, 500, 600])
    return Q(f"The density of a substance is {d} kg/m³. Find its relative density. (Density of water = 1000 kg/m³.)", d / 1000, "", [d, d / 100, 1000 / d],
             f"Relative density = density of the substance/density of water = {d}/1000 = {nf(d / 1000)}.")


@family(P, 9, "Work and Energy", "Work, energy and power", "easy", n=1600)
def p9_work(r):
    t = r.int(1, 6)
    if t == 1:
        Fv, s = r.int(5, 500, 5), r.int(1, 50)
        return Q(f"A force of {Fv} N moves a body through a distance of {s} m in the direction of the force. Find the work done.", Fv * s, "J", [Fv + s, Fv / s, Fv * s / 2], f"W = F × s = {Fv} × {s} = {Fv * s} J.")
    if t == 2:
        m, v = r.pick([0.2, 0.5, 1, 2, 4, 5, 10, 20, 40, 50, 100, 1000, 1500]), r.int(2, 30)
        return Q(f"Find the kinetic energy of a body of mass {nf(m)} kg moving with a velocity of {v} m/s.", m * v * v / 2, "J", [m * v * v, m * v / 2, m * v], f"KE = ½mv² = ½ × {nf(m)} × {v}² = {nf(m * v * v / 2)} J.")
    if t == 3:
        m, h = r.pick([0.5, 1, 2, 5, 10, 20, 25, 40, 50]), r.int(1, 50)
        return Q(f"Find the potential energy of a body of mass {nf(m)} kg kept at a height of {h} m above the ground. {G10}", m * 10 * h, "J", [m * h, m * 10 * h / 2, m * 10 + h],
                 f"PE = mgh = {nf(m)} × 10 × {h} = {nf(m * 10 * h)} J.")
    if t == 4:
        W, tm = r.int(100, 9000, 100), r.pick([2, 4, 5, 10, 20, 25, 50, 60, 100])
        return Q(f"A machine does {W} J of work in {tm} s. Find its power.", F(W, tm), "W", [W * tm, F(W, 2 * tm), F(tm, W) * 1000], f"Power = work/time = {W}/{tm} = {nf(F(W, tm))} W.")
    if t == 5:
        Pw, hrs, days, rate = r.pick([40, 60, 100, 500, 750, 1000, 1500, 2000]), r.int(1, 10), r.pick([10, 15, 20, 30]), r.pick([3, 4, 5, 6, 7, 8])
        units = F(Pw * hrs * days, 1000)
        if r.chance():
            return Q(f"An electrical appliance of power {Pw} W is used for {hrs} {'hour' if hrs == 1 else 'hours'} every day. How many units (kWh) of electrical energy does it use in {days} days?",
                     units, "units", [units * 1000, units / days, units * 10], f"Energy = power × time = {nf(Pw / 1000)} kW × {hrs} h × {days} = {nf(units)} kWh, i.e. {nf(units)} units.")
        return Q(f"An electrical appliance of power {Pw} W is used for {hrs} {'hour' if hrs == 1 else 'hours'} every day. Find the cost of the energy it uses in {days} days at ₹{rate} per unit.",
                 units * rate, "₹", [units, units * rate * 10, units * rate / 2], f"Energy used = {nf(Pw / 1000)} kW × {hrs} h × {days} = {nf(units)} units. Cost = {nf(units)} × ₹{rate} = ₹{nf(units * rate)}.")
    h, v = r.pick([(5, 10), (20, 20), (45, 30), (80, 40), (125, 50), (1.25, 5), (0.8, 4), (3.2, 8), (7.2, 12), (11.25, 15), (1.8, 6)])
    what = r.pick(["A ball", "A stone", "A mango", "A coconut", "An apple"])
    need(h <= {"A mango": 7.2, "An apple": 5, "A coconut": 20}.get(what, 80))
    return Q(f"{what} falls freely from a height of {nf(h)} m. Using the law of conservation of energy, find its speed just before it hits the ground. {G10}", v, "m/s", [v * 2, 10 * h, v / 2],
             f"Loss of potential energy = gain in kinetic energy: mgh = ½mv², so v = √(2gh) = √(2 × 10 × {nf(h)}) = {v} m/s.")


@family(P, 9, "Sound", "Wave speed, echo and SONAR", "easy", n=1100)
def p9_sound(r):
    t = r.int(1, 5)
    if t == 1:
        v, f = r.pick([330, 340, 344, 350, 336]), r.pick([100, 110, 170, 200, 220, 250, 344, 400, 440, 500, 680, 850, 1000, 1720, 2000])
        lam = F(v, f)
        need(lam.denominator in (1, 2, 4, 5, 8, 10, 20, 25, 40, 50, 100, 125))
        return Q(f"A sound wave has a frequency of {f} Hz and travels at {v} m/s. Find its wavelength.", lam, "m", [F(f, v), lam * 2, v * f], f"λ = v/f = {v}/{f} = {nf(lam)} m.")
    if t == 2:
        f = r.pick([2, 4, 5, 10, 20, 25, 40, 50, 100, 200, 250, 500, 1000])
        if r.chance():
            return Q(f"The frequency of a vibrating source is {f} Hz. Find its time period.", F(1, f), "s", [f, F(1, 2 * f), F(2, f)], f"T = 1/f = 1/{f} = {nf(F(1, f))} s.")
        tm = r.pick([2, 5, 10, 20, 30, 60])
        return Q(f"A source of sound vibrates with a frequency of {f} Hz. How many vibrations does it make in {tm} s?", f * tm, "", [F(f, tm), f + tm, f * tm * 2], f"Number of vibrations = frequency × time = {f} × {tm} = {f * tm}.")
    if t == 3:
        v, tm = r.pick([330, 332, 336, 340, 344, 346, 350]), r.pick([0.5, 0.8, 1, 1.2, 1.5, 2, 2.5, 3, 4])
        who = r.pick(["A boy", "A girl", "A person"])
        return Q(f"{who} claps near a cliff and hears the echo {nf(tm)} s later. If the speed of sound in air is {v} m/s, find the distance of the cliff from the person.", v * tm / 2, "m",
                 [v * tm, v * tm / 4, v / tm], f"The sound travels to the cliff and back: 2d = v × t = {v} × {nf(tm)} = {nf(v * tm)} m, so d = {nf(v * tm / 2)} m.")
    if t == 4:
        tm, v = r.pick([0.4, 0.5, 0.8, 1, 1.2, 1.5, 2, 2.4, 3, 3.4, 4]), r.pick([1500, 1520, 1530, 1450])
        return Q(f"A ship sends out an ultrasonic pulse that returns from the sea-bed and is detected after {nf(tm)} s. If the speed of ultrasound in sea water is {v} m/s, "
                 "find the depth of the sea.", v * tm / 2, "m", [v * tm, v * tm / 4, v / tm], f"The pulse covers twice the depth: depth = (v × t)/2 = ({v} × {nf(tm)})/2 = {nf(v * tm / 2)} m.")
    tm, v = r.int(1, 12), r.pick([330, 340, 344, 350])
    return Q(f"The sound of thunder is heard {tm} s after the flash of lightning is seen. If sound travels at {v} m/s in air, how far away did the lightning strike?", v * tm, "m",
             [v * tm / 2, v / tm, v * tm * 2], f"Light reaches almost at once, so distance = speed of sound × time = {v} × {tm} = {v * tm} m.")


# ----------------------------------------------------------------------------- class 10
@family(P, 10, "Light - Reflection and Refraction", "Mirrors, lenses and refraction", "medium", n=1300)
def p10_light(r):
    t = r.int(1, 6)
    f = r.pick([5, 6, 8, 10, 12, 15, 18, 20, 24, 30])
    if t <= 2:
        m = F(r.pick([F(1, 2), 1, 2, 3, F(1, 3), 4, F(3, 2), F(2, 3), F(1, 4)]))
        u, v = f * (m + 1) / m, f * (m + 1)
        need(u.denominator == 1 and v.denominator == 1)
        if t == 1:
            return Q(f"An object is placed at a distance of {nf(u)} cm in front of a concave mirror of focal length {f} cm. At what distance from the mirror is the image formed?", v, "cm",
                     [F(u * f, u + f), u + f, v * 2], f"1/v + 1/u = 1/f with u = −{nf(u)} cm and f = −{f} cm: 1/v = −1/{f} + 1/{nf(u)}, so v = −{nf(v)} cm. The image is real and {nf(v)} cm in front of the mirror.")
        return Q(f"An object is placed at a distance of {nf(u)} cm from a convex lens of focal length {f} cm. At what distance from the lens is the image formed?", v, "cm",
                 [F(u * f, u + f), u + f, v * 2], f"1/v − 1/u = 1/f with u = −{nf(u)} cm: 1/v = 1/{f} − 1/{nf(u)}, so v = {nf(v)} cm. The image is real and {nf(v)} cm from the lens on the other side.")
    if t == 3:
        u, v, h = r.pick([10, 12, 15, 20, 24, 30, 40]), r.pick([10, 15, 20, 30, 40, 60, 80]), r.pick([1, 2, 3, 4, 5])
        m = F(v, u)
        need(u != v)
        return Q(f"An object {h} cm high is placed {u} cm in front of a concave mirror, and a real image is formed {v} cm in front of the mirror. Find the height of the image.",
                 h * m, "cm", [h * F(u, v), h + abs(v - u), h * m * 2], f"Magnification = −v/u = −({v}/{u}) = {nf(-m)}, so the image is inverted and {h} × {nf(m)} = {nf(h * m)} cm high.")
    if t == 4:
        f2, kind = r.pick([10, 20, 25, 40, 50, 100, 200]), r.pick(["convex", "concave"])
        Pw = F(100, f2) * (1 if kind == "convex" else -1)
        return Q(f"Find the power of a {kind} lens of focal length {f2} cm.", Pw, "D", [-Pw, Pw * 100, F(f2, 100)], f"P = 1/f (in metres) = {'' if kind == 'convex' else '−'}1/{nf(f2 / 100)} = {nf(Pw)} D.")
    med, n = r.pick([("glass", F(3, 2)), ("water", F(4, 3)), ("diamond", F(12, 5)), ("a liquid", F(5, 4)), ("ice", F(13, 10)), ("kerosene", F(36, 25)), ("a crystal", F(2)), ("a plastic", F(8, 5))])
    nt = nf(n) if n.denominator in (1, 2, 4, 5, 10, 25) else f"{n.numerator}/{n.denominator}"
    if t == 5:
        v = sig(3e8 / float(n), 3)
        return Q(f"The refractive index of {med} is {nt}. Find the speed of light in {med}. (Speed of light in vacuum = 3 × 10⁸ m/s.)", v, "m/s", [sig(3e8 * float(n), 3), 3e8, sig(1.5e8 / float(n), 3)],
                 f"v = c/n = (3 × 10⁸)/{nt if '/' not in nt else '(' + nt + ')'} {eqs(v)} {nf(v)} m/s.")
    k = r.pick([1.2, 1.25, 1.5, 1.6, 1.8, 2, 2.25, 2.4, 2.5])
    v = 3 / k
    return Q(f"Light travels at {nf(v)} × 10⁸ m/s in a transparent medium. Find the refractive index of the medium. (Speed of light in vacuum = 3 × 10⁸ m/s.)" if abs(v * 1000 - round(v * 1000)) < 1e-9 else
             f"Light travels at {nf(3e8 / k)} m/s in a transparent medium. Find the refractive index of the medium. (Speed of light in vacuum = 3 × 10⁸ m/s.)", k, "", [1 / k * 3, k * 2, k / 2],
             f"n = c/v = (3 × 10⁸)/({nf(3e8 / k)}) = {nf(k)}.")


@family(P, 10, "The Human Eye and the Colourful World", "Correction of defects of vision", "medium", n=120)
def p10_eye(r):
    if r.chance():
        x = r.pick([40, 50, 80, 100, 125, 150, 200, 250, 400, 25, 60, 75, 160])
        Pw = F(-100, x)
        need(Pw.denominator in (1, 2, 4, 5, 8))
        who = r.pick(["A student", "A boy", "A girl", "A person"])
        far = f"{x} cm" if x < 100 else f"{nf(x / 100)} m"
        how = r.pick([f"cannot see objects clearly beyond {far}", f"has a far point of {far}", f"can see clearly only up to a distance of {far}"])
        return Q(f"{who} with myopia {how}. Find the power of the lens needed to correct this defect.", Pw, "D", [-Pw, Pw * 2, F(-x, 100)],
                 f"The lens must form the image of a distant object at the far point, so f = " + (f"−{x} cm = " if x < 100 else "") + f"−{nf(x / 100)} m. P = 1/f = {nf(Pw)} D (a concave lens).")
    N = r.pick([50, 75, 100, 125, 150, 40, 60, 80])
    Pw = F(4 * (N - 25), N)
    v = sig(float(Pw), 3)
    who = r.pick(["A person", "A man", "A woman", "A teacher"])
    return Q(f"The near point of {who.lower()} with hypermetropia is {N} cm. Find the power of the lens needed so that the person can read a book held 25 cm from the eye.", v, "D",
             [-float(v), sig(100 / N, 3), sig(float(Pw) * 2, 3)], f"u = −25 cm and v = −{N} cm. 1/f = 1/v − 1/u = −1/{N} + 1/25, which gives f = {nf(sig(100 / float(Pw), 3))} cm. "
             f"P = 100/f {eqs(v)} +{nf(v)} D (a convex lens).")


@family(P, 10, "Electricity", "Current, potential difference, resistance and power", "easy", n=1600)
def p10_electricity(r):
    t = r.int(1, 7)
    if t == 1:
        I, tm = r.pick([0.2, 0.5, 1, 1.5, 2, 2.5, 3, 4, 5]), r.pick([10, 20, 30, 60, 120, 300, 600])
        if r.chance():
            return Q(f"A current of {nf(I)} A flows through a bulb for {tm} s. How much charge passes through the bulb?", I * tm, "C", [I / tm, I * tm * 60, I + tm], f"Q = I × t = {nf(I)} × {tm} = {nf(I * tm)} C.")
        return Q(f"A charge of {nf(I * tm)} C flows through a wire in {tm} s. Find the current in the wire.", I, "A", [I * tm * tm, I * 2, I / 2], f"I = Q/t = {nf(I * tm)}/{tm} = {nf(I)} A.")
    if t == 2:
        V, q = r.pick([1.5, 3, 6, 9, 12, 24, 110, 220]), r.pick([2, 5, 10, 20, 50, 100])
        return Q(f"How much work is done in moving a charge of {q} C across two points having a potential difference of {nf(V)} V?", V * q, "J", [V / q, V + q, V * q / 2], f"W = V × Q = {nf(V)} × {q} = {nf(V * q)} J.")
    if t == 3:
        R, I = r.pick([2, 4, 5, 8, 10, 12, 20, 25, 40, 50, 100, 200, 440]), r.pick([0.1, 0.2, 0.25, 0.5, 1, 1.5, 2, 2.5, 4, 5])
        k = r.int(1, 3)
        if k == 1:
            return Q(f"A potential difference of {nf(R * I)} V is applied across a resistor of {R} Ω. Find the current flowing through it.", I, "A", [R * I * R, I * 2, I / 2], f"I = V/R = {nf(R * I)}/{R} = {nf(I)} A.")
        if k == 2:
            return Q(f"A current of {nf(I)} A flows through a conductor when the potential difference across it is {nf(R * I)} V. Find its resistance.", R, "Ω", [R * I * I, R * 2, R / 2], f"R = V/I = {nf(R * I)}/{nf(I)} = {R} Ω.")
        return Q(f"A current of {nf(I)} A flows through a resistor of {R} Ω. Find the potential difference across the resistor.", R * I, "V", [R / I, R + I, R * I * 2], f"V = IR = {nf(I)} × {R} = {nf(R * I)} V.")
    if t == 4:
        R0 = r.int(2, 40, 2)
        how, mult, why = r.pick([("its length is doubled, the thickness staying the same", 2, "R is proportional to the length"), ("its length is halved, the thickness staying the same", F(1, 2), "R is proportional to the length"),
                                 ("its area of cross-section is doubled, the length staying the same", F(1, 2), "R is inversely proportional to the area of cross-section"),
                                 ("its length is made three times, the thickness staying the same", 3, "R is proportional to the length"),
                                 ("its area of cross-section is halved, the length staying the same", 2, "R is inversely proportional to the area of cross-section")])
        return Q(f"A wire has a resistance of {R0} Ω. What will its resistance be if {how}?", R0 * mult, "Ω", [R0, R0 * (1 / F(mult)), R0 * mult * 2], f"{why}, so the new resistance = {R0} × {nf(F(mult))} = {nf(R0 * mult)} Ω.")
    if t == 5:
        I, R, tm = r.pick([0.5, 1, 2, 3, 4, 5]), r.pick([2, 5, 10, 20, 50, 100]), r.pick([10, 30, 60, 120, 300])
        return Q(f"A current of {nf(I)} A flows for {tm} s through a heater coil of resistance {R} Ω. Find the heat produced.", I * I * R * tm, "J", [I * R * tm, I * I * R, I * I * R * tm / 2],
                 f"H = I²Rt = ({nf(I)})² × {R} × {tm} = {nf(I * I * R * tm)} J.")
    if t == 6:
        V, I = r.pick([6, 12, 110, 220, 230, 240]), r.pick([0.25, 0.5, 1, 2, 2.5, 4, 5, 10])
        thing = r.pick(["bulb", "heater", "motor", "toaster", "iron"])
        return Q(f"An electric {thing} draws a current of {nf(I)} A from a {V} V supply. Find the power of the {thing}.", V * I, "W", [V / I, V + I, V * I / 2], f"P = VI = {V} × {nf(I)} = {nf(V * I)} W.")
    Pw, V = r.pick([(100, 220), (1000, 220), (500, 250), (200, 200), (40, 200), (60, 240), (100, 200), (25, 200), (1000, 250), (2000, 250), (100, 250), (1100, 220), (2200, 220),
                    (440, 220), (880, 220), (50, 200), (1000, 200), (2000, 200)])
    return Q(f"An electric bulb is rated {Pw} W, {V} V. Find the resistance of its filament when it is glowing." if Pw <= 200 else f"An electric heater is rated {Pw} W, {V} V. Find the resistance of its element when it is working.",
             F(V * V, Pw), "Ω", [F(V, Pw) * 100, F(Pw, V), F(V * V, Pw) * 2], f"P = V²/R, so R = V²/P = {V}²/{Pw} = {nf(F(V * V, Pw))} Ω.")


@family(P, 10, "Electricity", "Resistors in series and parallel", "medium", n=1200)
def p10_circuits(r):
    t = r.int(1, 4)
    if t <= 2:
        kind, vals, svg, alt, desc, total, work = net(r, "Ω")
        if t == 1:
            return Q(f"In the figure, {desc} between the points A and B. Find the total resistance between A and B.", total, "Ω",
                     [sum(vals) if kind != "series" else inv_sum(vals), total * 2, inv_sum(vals) if kind == "mixed" else total / 2], work, fig=svg, alt=alt)
        V = r.pick([2, 3, 4, 6, 9, 12, 18, 24, 30])
        I = F(V) / total
        return Q(f"In the figure, {desc} between the points A and B. A battery of {V} V is connected across A and B. Find the current drawn from the battery.", I, "A",
                 [F(V) / sum(vals) if kind != "series" else I * 2, I * 2 if kind != "series" else I / 2, F(V) * total], f"{work} Current = V/R = {V}/{nf(total)} = {nf(I)} A.", fig=svg, alt=alt)
    if t == 3:
        R1, R2, V = r.int(1, 20), r.int(1, 20), r.pick([3, 6, 9, 10, 12, 20, 24, 30, 60])
        I = F(V, R1 + R2)
        need(R1 != R2 and I.denominator in (1, 2, 4, 5, 10))
        return Q(f"Two resistors of {R1} Ω and {R2} Ω are connected in series to a {V} V battery. Find the potential difference across the {R1} Ω resistor.", I * R1, "V", [I * R2, F(V, 2), V],
                 f"Total resistance = {R1} + {R2} = {R1 + R2} Ω, so the current = {V}/{R1 + R2} = {nf(I)} A. Potential difference across {R1} Ω = {nf(I)} × {R1} = {nf(I * R1)} V.")
    R1, R2 = r.pick(SERIES2)
    V = r.pick([6, 12, 18, 24, 30, 60]) 
    I1, I2 = F(V, R1), F(V, R2)
    need(R1 != R2)
    return Q(f"Two resistors of {R1} Ω and {R2} Ω are connected in parallel across a {V} V battery. Find the total current drawn from the battery.", I1 + I2, "A", [F(V, R1 + R2), I1, abs(I1 - I2)],
             f"Current through {R1} Ω = {V}/{R1} = {nf(I1)} A and through {R2} Ω = {V}/{R2} = {nf(I2)} A. Total current = {nf(I1)} + {nf(I2)} = {nf(I1 + I2)} A.")


@family(P, 10, "Magnetic Effects of Electric Current", "Domestic electric circuits", "medium", n=450)
def p10_domestic(r):
    t = r.int(1, 2)
    V = 220
    if t == 1:
        Pw = r.pick([440, 550, 660, 880, 1100, 1320, 1540, 1760, 2200, 2420, 2640, 3300, 4400, 110, 220])
        thing = r.pick(["An electric oven", "An electric iron", "A room heater", "A geyser", "An electric kettle"]) if Pw >= 440 else r.pick(["A lamp", "A fan"])
        I = F(Pw, V)
        return Q(f"{thing} of power rating {Pw} W is operated on a {V} V domestic circuit. Find the current it draws.", I, "A", [F(V, Pw) * 100, I * 2, I / 2],
                 f"P = VI, so I = P/V = {Pw}/{V} = {nf(I)} A.")
    ps = r.some([220, 440, 660, 880, 1100, 1320, 110, 330, 550], r.int(2, 3))
    I = F(sum(ps), V)
    lst = ", ".join(f"{p} W" for p in ps[:-1]) + f" and {ps[-1]} W"
    return Q(f"Appliances rated {lst} are all switched on together in a {V} V household circuit. Find the total current drawn from the mains.", I, "A", [F(max(ps), V), I * 2, F(sum(ps), 2 * V)],
             f"The appliances are in parallel, so the total power = {' + '.join(str(p) for p in ps)} = {sum(ps)} W. Total current = {sum(ps)}/{V} = {nf(I)} A.")

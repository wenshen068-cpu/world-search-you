"""PRG-DIAL-01. Global 30 fps cues and a batch bridge to SIGN-DIAL v002."""
import json
import math
from pathlib import Path
import subprocess

from ..playback import SHOTS

TOKENS = ("dial_gold_main", "dial_gold_sub", "dial_saturn_purple", "dial_glint")
HANDS = (96.37, 76.40, 264.00)


def _progress(f, start, end):
    return min(1, max(0, (f - start + 1) / (end - start + 1)))


def _ease(t):
    return t*t*(3-2*t)


def _smile(f):
    # Cubic Hermite, shared slope at the approved intermediate pose.
    a, b, v, w, t, length = ((0, 1.5, 0, .54, _progress(f, 7794, 7798), 5)
                             if f <= 7798 else
                             (1.5, 5.75, .54, 0, _progress(f, 7799, 7805), 7))
    return a+(b-a)*_ease(t)+length*t*(1-t)*(v*(1-t)-w*t)


def at(f, *, center=None, radius=None, shoulder=None, axis=None, scale=1,
       blocked=False, avoid=(), legible=True, base=None, main=None, sub=None):
    """Query in paper coordinates. Missing registration is explicit in needs."""
    if type(f) is not int:
        raise TypeError("integer F required")
    shot = next((s for s in SHOTS if s.start <= f <= s.end), None)
    n = shot.number if shot else 0
    phase = "full"
    if shot:
        name = shot.shot
        if f < shot.entry or f >= shot.exit+2:
            phase = "off"
        elif f < shot.entry+2 or f >= shot.exit:
            phase = "rails"
    elif 2312 <= f <= 2323:
        name, phase = "II-2b", "glimpse"
    elif 5891 <= f <= 5996:
        name = "VI-S7"
    elif 6857 <= f <= 7012:
        name = "VII-d"
        if f < 6869:
            phase = "fragments"
        elif f == 7012:
            phase = "off"
        elif f >= 6961:
            phase = "withdraw"
    else:
        name, phase = None, "off"

    if n == 9 and 8352 <= f <= 8355:
        phase = ("gold", "rails", "rails", "off")[f-8352]

    d = dict(frame=f, shot=name, number=n, phase=phase, layer="L-Paper",
             theme="indigo" if n in (1, 6) else "warm", needs=[],
             glass_clear=n == 9 and f >= 8356, supersample=4,
             planets=False, purple=False, hands=(), minor=0, inner=0, major=0)
    if phase == "off":
        return d
    need = d["needs"]
    p = lambda a, b: _progress(f, a, b)
    e = lambda a, b: _ease(p(a, b))
    if n in (1, 2):
        d.update(kind="V8" if n == 1 else "V3",
                 rotation=-1.5*p(593, 612) if n == 1 else 0,
                 moving=0 if n == 1 else -3+e(1884,1894)+3*e(1895,1900)-e(1901,1906),
                 nodes=(4 if n == 1 else 2) if phase == "full" else 0)
        need.append("original")
        return d
    if phase == "glimpse":
        need.extend(["shortArc", "darkPurple"])
        return dict(d, kind="inner-arc")
    if n in (6, 8):
        if center is None:
            center = (392,356) if n == 6 else (640,333)
        if radius is None:
            radius = 295 if n == 6 else 298
    if center is None:
        need.append("center")
    if radius is None:
        need.append("radius")
    elif not math.isfinite(radius) or radius <= 0:
        raise ValueError("positive radius required")
    if not math.isfinite(scale) or scale <= 0:
        raise ValueError("positive paper scale required")
    if phase in ("fragments", "withdraw"):
        need.append(phase)
    if n == 4:
        need.append("vacancy")
    if n == 6:
        d["nameLeft"] = 735  # v002 README, reserved text edge in paper space
    if n in (3, 5, 7):
        need.append("arcClip")
    # Outer angles are clockwise from paper noon. Planets have independent bearings.
    r, lift, reduction = base or 0, 0, 0
    # Pre-register to the final gap / second long tick, avoiding large snap turns.
    if n == 4 and center is not None and base is None:
        if shoulder is None:
            need.append("shoulder")
        else:
            x,y = (a+.85*b for a,b in zip(center,shoulder))
            if (x,y) == (790,420):
                raise ValueError("gap target coincides with centre")
            r = (math.degrees(math.atan2(790-x,y-420))-55+180)%360-180
    if n == 7 and base is None:
        if axis is None:
            need.append("axis")
        else:
            r = (axis-72-324/17+3+90)%180-90
    m = 293 if main is None else main
    s = 98 if sub is None else sub
    if n in (4,7):
        if main is None:
            m += r
        if sub is None:
            s += r
    if n == 3:
        r += (e(3063,3065)-e(3066,3070)+2*e(3075,3077)-e(3078,3082)
              -3*e(3083,3091)+7*e(3092,3096))
        m -= 4*e(3059,3070)
        s -= 3*e(3071,3082)
        lift = e(3092,3096)-e(3097,3101)
    elif n == 4:
        m -= 4*e(3654,3670)
        r += .5*(e(3654,3663)+e(3666,3670))
        if f >= 3671:
            if shoulder is None:
                if "shoulder" not in need:
                    need.append("shoulder")
            elif center is not None:
                center = tuple(a+.85*b*e(3671,3686) for a,b in zip(center,shoulder))
                x,y = center
                if (x,y) == (790,420):
                    raise ValueError("gap target coincides with centre")
                target = math.degrees(math.atan2(790-x,y-420))-54
                delta = (target-r+180)%360-180
                turn = delta*e(3671,3686)
                r += turn
                m += turn
    elif n == 5:
        step = 1.75*(e(5214,5217)+e(5222,5225)+e(5230,5233))
        r += step
        m += step
    elif n == 6:
        rest = 1-e(5386,5399)
        r, m, s = -3*rest, 293-4*rest, 98+3*rest
    elif n == 7:
        m -= 4*e(6564,6573)
        r -= 3*e(6564,6573)+.35*e(6602,6605)
        if f >= 6606:
            if axis is None:
                if "axis" not in need:
                    need.append("axis")
            else:
                r += min(((axis-r-72-i*324/17+90)%180-90 for i in (0,1)), key=abs)
            s += (1.4,-.65,.25)[f-6606] if f <= 6608 else 0
    elif n == 8:
        r, m, s = _smile(f), 292-e(7794,7798), 103
        if f >= 7798:
            lift, reduction = 1, .38
    elif n == 9:
        m -= 3*e(8324,8336)-2*e(8337,8341)
        r += .4*(e(8324,8336)-e(8337,8341))-.75*p(8342,8351)

    size = min(1,radius/295)*scale if radius else None
    reason = None
    if lift:
        # Conservative bound of the tilted 30 px ring including its stroke.
        if center is not None and radius is not None:
            a = math.radians(r+46.3+7.7*lift)
            dist = radius*(.97+(.097 if n == 8 else .09)*lift)
            cx, cy = center[0]+dist*math.sin(a), center[1]-dist*math.cos(a)
            extent = 16*min(1,radius/295)
            for left,top,right,bottom in avoid:
                if right < left or bottom < top:
                    raise ValueError("invalid exclusion rectangle")
                if math.hypot(max(left-cx,0,cx-right), max(top-cy,0,cy-bottom)) <= extent:
                    blocked = True
        if blocked or not legible:
            reason = "occluded" if blocked else "unreadable"
        elif size is None or 13*size < 7 or 30*size < 16:
            reason = "unbound" if size is None else "undersize"
        elif n == 3 and math.sin(math.radians(r+46.3+7.7*lift)) <= 0:
            reason = "wrong-side"
        if reason:
            lift = 0
    detail = phase in ("full","withdraw")
    small = radius is not None and radius < 180
    full_ticks = n in (6,8,9) or name == "VII-d"
    d.update(kind="v002", center=center, radius=radius, rotation=r, main=m, sub=s,
             small=small, reduction=reduction, planets=detail or phase == "gold", purple=detail,
             major=18 if detail else 0, minor=(17 if small else 51) if detail else 0,
             inner=(60 if full_ticks and not small else 12) if detail else 0,
             hands=HANDS if detail else (), parked=not lift, fallback=reason,
             satAngle=r+46.3+7.7*lift, satRatio=.97+(.097 if n == 8 else .09)*lift,
             tilt=-39+11*lift, palm=n == 5 and f >= 5239,
             withdrawProgress=p(6961,7012) if name == "VII-d" else 0)
    return d


def vectors(requests, palette=None):
    """Batch [(at(...), bindings), ...] -> SVG group strings, without rasterization."""
    data = json.dumps([list(requests), palette], allow_nan=False)
    proc = subprocess.run(["node", str(Path(__file__).with_name("vector.cjs"))],
                          input=data, capture_output=True, encoding="utf-8")
    if proc.returncode:
        raise ValueError(proc.stderr)
    return json.loads(proc.stdout)

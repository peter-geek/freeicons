"""
Original icon designs (drawn on a 24 x 24 grid, exported to a 512 x 512 viewBox).

Roles used by each element (see generate_icons.py for how they render):
  b   body      - outlined in line styles, filled in solid
  l   line      - stroked in every style
  c   cut       - stroked in line styles, knocked OUT of solid shapes
  o   outline   - stroked in line styles only
  h   hole      - knocked out of solid only
  s   solid     - filled in solid only
  k   knockout  - shape drawn on top with a small gap around it (all styles)
  kf  knockfill - filled shape drawn on top with a gap (all styles)
  cl  gap line  - line drawn on top with a gap around it (all styles)
  d   dot       - filled dot in every style
  dc  dot cut   - filled dot in line styles, punched hole in solid
"""
import math, os, sys
from shapely.geometry import Point, Polygon, LineString, box
from shapely.ops import unary_union
from shapely import affinity

# ---------------------------------------------------------------- helpers
def _is_pt(p):
    return isinstance(p, tuple) and len(p) == 2 and all(isinstance(v, (int, float)) for v in p)

def pts(*parts):
    out = []
    for p in parts:
        seq = [p] if _is_pt(p) else list(p)
        for q in seq:
            if not out or (abs(out[-1][0] - q[0]) > 1e-9 or abs(out[-1][1] - q[1]) > 1e-9):
                out.append((float(q[0]), float(q[1])))
    return out

def pt(cx, cy, r, a):
    return (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))

def arc(cx, cy, r, a0, a1, ry=None):
    ry = r if ry is None else ry
    n = max(8, int(abs(a1 - a0) / 4))
    res = []
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n)
        res.append((cx + r * math.cos(a), cy + ry * math.sin(a)))
    return res

def bez(p0, p1, p2, p3, n=24):
    res = []
    for i in range(n + 1):
        t = i / n
        u = 1 - t
        x = u**3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t**3 * p3[0]
        y = u**3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t**3 * p3[1]
        res.append((x, y))
    return res

def C(cx, cy, r):
    return Point(cx, cy).buffer(r, quad_segs=32)

def E(cx, cy, rx, ry):
    return affinity.scale(Point(cx, cy).buffer(1, quad_segs=32), rx, ry, origin=(cx, cy))

def R(x, y, w, h, r=0):
    if r <= 0:
        return box(x, y, x + w, y + h)
    r = min(r, w / 2 - 1e-3, h / 2 - 1e-3)
    return box(x + r, y + r, x + w - r, y + h - r).buffer(r, quad_segs=16)

def P(*parts):
    return Polygon(pts(*parts)).buffer(0)

def L(*parts):
    return LineString(pts(*parts))

def U(*gs):
    return unary_union(list(gs))

def head(tip, d, ln=4.0, ang=42):
    """Arrow head polyline whose tip is at `tip`, pointing in direction `d` (deg)."""
    a1 = math.radians(d + 180 - ang)
    a2 = math.radians(d + 180 + ang)
    return L((tip[0] + ln * math.cos(a1), tip[1] + ln * math.sin(a1)), tip,
             (tip[0] + ln * math.cos(a2), tip[1] + ln * math.sin(a2)))

# ---------------------------------------------------------------- roles
def _mk(role, *gs, **kw):
    return [(role, L(g) if isinstance(g, list) else g, kw) for g in gs]

def b(*g):  return _mk('b', *g)
def l(*g):  return _mk('l', *g)
def c(*g):  return _mk('c', *g)
def o(*g):  return _mk('o', *g)
def h(*g):  return _mk('h', *g)
def s(*g):  return _mk('s', *g)
def k(*g):  return _mk('k', *g)
def w(*g):  return _mk('w', *g)    # lettering: filled in line styles, punched out of solid
def ks(*g): return _mk('ks', *g)   # separate tile: plain body in line styles, gap-separated in solid
def kf(*g): return _mk('kf', *g)
def f(*g):  return _mk('f', *g)
def cl(*g): return _mk('cl', *g)
def d(x, y, r=1.25, fixed=False):  return [('d', Point(x, y), {'r': r, 'fixed': fixed})]
def dc(x, y, r=1.25, fixed=False): return [('dc', Point(x, y), {'r': r, 'fixed': fixed})]

def cat(*lists):
    out = []
    for x in lists:
        out.extend(x)
    return out

def tf(elems, fn):
    return [(r, fn(g), kw) for (r, g, kw) in elems]

def rot(elems, deg):
    return tf(elems, lambda g: affinity.rotate(g, deg, origin=(12, 12)))

def mirror_x(elems):
    return tf(elems, lambda g: affinity.scale(g, -1, 1, origin=(12, 12)))

def mirror_y(elems):
    return tf(elems, lambda g: affinity.scale(g, 1, -1, origin=(12, 12)))

def move(elems, dx, dy):
    return tf(elems, lambda g: affinity.translate(g, dx, dy))

def scale(elems, f):
    return tf(elems, lambda g: affinity.scale(g, f, f, origin=(12, 12)))

ICONS = {}

# ---- lettering (fixed weight so letters stay legible in every style) -------------------
_GLYPHS = {
    'P': lambda: [pts((0, 4.4), (0, 0), (1.7, 0), arc(1.7, 1.1, 1.1, 270, 450), (0, 2.2))],
    'D': lambda: [pts((0, 0), (0, 4.4), (1.1, 4.4), bez((1.1, 4.4), (3.1, 4.4), (3.1, 0), (1.1, 0)), (0, 0))],
    'F': lambda: [[(2.8, 0), (0, 0), (0, 4.4)], [(0, 2.1), (2.2, 2.1)]],
    'C': lambda: [arc(1.6, 2.2, 1.6, 45, 315, ry=2.2)],
    'S': lambda: [pts(bez((2.8, 0.7), (2.3, -0.2), (0.2, -0.2), (0.2, 1.1)), bez((0.2, 1.1), (0.2, 2.3), (2.9, 2.0), (2.9, 3.3)),
                      bez((2.9, 3.3), (2.9, 4.7), (0.6, 4.7), (0.1, 3.7)))],
    'V': lambda: [[(0, 0), (1.5, 4.4), (3, 0)]],
    'W': lambda: [[(0, 0), (0.9, 4.4), (1.9, 1.4), (2.9, 4.4), (3.8, 0)]],
    'X': lambda: [[(0, 0), (3, 4.4)], [(3, 0), (0, 4.4)]],
    'U': lambda: [pts((0, 0), (0, 3), arc(1.5, 3, 1.5, 180, 0), (3, 0))],
    'N': lambda: [[(0, 4.4), (0, 0), (3, 4.4), (3, 0)]],
    'A': lambda: [[(0, 4.4), (1.5, 0), (3, 4.4)], [(0.6, 2.9), (2.4, 2.9)]],
    'Z': lambda: [[(0, 0), (3, 0), (0, 4.4), (3, 4.4)]],
    'I': lambda: [[(1.5, 0), (1.5, 4.4)], [(0.4, 0), (2.6, 0)], [(0.4, 4.4), (2.6, 4.4)]],
    '9': lambda: [arc(1.45, 1.5, 1.45, 0, 360), pts((2.9, 1.5), (2.9, 2.6), bez((2.9, 2.6), (2.9, 3.8), (2, 4.4), (0.4, 4.4)))],
    '1': lambda: [[(0.3, 1.0), (1.6, 0), (1.6, 4.4)]],
    '2': lambda: [pts(arc(1.4, 1.3, 1.3, 200, 380), (0, 4.4), (2.9, 4.4))],
    '3': lambda: [pts(arc(1.4, 1.15, 1.15, 210, 450), (1.3, 2.3)), arc(1.4, 3.25, 1.15, 270, 510)],
}
_GLYPH_W = {'W': 3.8, 'D': 2.7, 'C': 3.0, '1': 2.0, '2': 2.9, '3': 2.6}


def text_geom(s, x, y, scale=1.0, weight=0.85):
    """Lettering as a filled geometry; (x, y) = top-left, letters 4.4*scale tall."""
    parts, cx = [], x
    for ch in s:
        for line in _GLYPHS[ch]():
            pl = [(cx + px * scale, y + py * scale) for px, py in line]
            parts.append(LineString(pl).buffer(weight * scale / 2, cap_style='round', join_style='round'))
        cx += (_GLYPH_W.get(ch, 3.0) + 0.9) * scale
    return unary_union(parts)


def text_width(s, scale=1.0):
    return (sum(_GLYPH_W.get(ch, 3.0) for ch in s) + 0.9 * (len(s) - 1)) * scale

def icon(name):
    def deco(fn):
        ICONS[name] = fn
        return fn
    return deco

# ---------------------------------------------------------------- reusable parts
def ring():
    return b(C(12, 12, 9.5))

def user_parts(cx=12, top=14, half=8, bottom=21, head_y=7.5, head_r=3.75):
    shoulders = P((cx - half, bottom),
                  bez((cx - half, bottom), (cx - half, top + 2.5), (cx - half / 2, top), (cx, top)),
                  bez((cx, top), (cx + half / 2, top), (cx + half, top + 2.5), (cx + half, bottom)))
    return cat(b(C(cx, head_y, head_r)), b(shoulders))

def small_user():
    return cat(b(C(9, 7.5, 3.5)), b(P((2.5, 20.5), bez((2.5, 20.5), (2.5, 16), (5.5, 13.5), (9, 13.5)),
                                       bez((9, 13.5), (12.5, 13.5), (15.5, 16), (15.5, 20.5)))))

def bell_body():
    return P((4, 17), bez((4, 17), (5.5, 15.5), (6, 14), (6, 11)),
             bez((6, 11), (6, 7.2), (8.7, 4.5), (12, 4.5)),
             bez((12, 4.5), (15.3, 4.5), (18, 7.2), (18, 11)),
             bez((18, 11), (18, 14), (18.5, 15.5), (20, 17)))

def eye_body():
    return P((2, 12), bez((2, 12), (4.5, 7), (8, 5), (12, 5)), bez((12, 5), (16, 5), (19.5, 7), (22, 12)),
             bez((22, 12), (19.5, 17), (16, 19), (12, 19)), bez((12, 19), (8, 19), (4.5, 17), (2, 12)))

def shield_body():
    return P((12, 2.5), (20, 5.5), (20, 11), bez((20, 11), (20, 16), (16.5, 19.5), (12, 21.5)),
             bez((12, 21.5), (7.5, 19.5), (4, 16), (4, 11)), (4, 5.5))

def file_parts():
    return cat(b(P((5, 2.5), (14, 2.5), (19, 7.5), (19, 21.5), (5, 21.5))),
               c(L((14, 2.5), (14, 7.5), (19, 7.5))))

def cloud_body():
    return U(C(7, 14.5, 4), C(12, 10, 5.5), C(17, 13.5, 5), box(7, 13.5, 17, 18.5))

def speaker():
    return b(P((3, 9.5), (7, 9.5), (12, 5), (12, 19), (7, 14.5), (3, 14.5)))

def check_mark(x0=7.5, y0=12.5):
    return L((x0, y0), (x0 + 3, y0 + 3), (x0 + 9, y0 - 3.5))

def arrow_right():
    return cat(l(L((4, 12), (20, 12))), l(L((14, 6), (20, 12), (14, 18))))

def chevron_right():
    return l(L((9, 5.5), (15.5, 12), (9, 18.5)))

def thumbs_up_parts():
    hand = P((8.5, 10.5), (11, 4), bez((11, 4), (13, 3.5), (14.8, 5), (14.2, 7.5)), (13.5, 10),
             (18.5, 10), bez((18.5, 10), (20, 10), (21, 11.5), (20.6, 13)), (19, 19.5),
             bez((19, 19.5), (18.7, 20.5), (18, 21), (17, 21)), (8.5, 21))
    return cat(b(hand), b(R(2.5, 10.5, 4, 10.5, 1)))

# ---------------------------------------------------------------- icons
@icon('house')
def _(): return cat(b(P((3.5, 10.5), (12, 3.5), (20.5, 10.5), (20.5, 20.5), (3.5, 20.5))),
                    o(L((10, 20.5), (10, 15), (14, 15), (14, 20.5))), h(R(10, 15, 4, 8, 0.5)))

@icon('user')
def _(): return user_parts()

@icon('users')
def _(): return cat(b(C(16.2, 7.2, 3)),
                    b(P((11, 18.5), bez((11, 18.5), (11, 15), (13.3, 12.8), (16.2, 12.8)),
                        bez((16.2, 12.8), (19.2, 12.8), (21.5, 15), (21.5, 18.5)))),
                    k(C(8.8, 8.6, 3.5)),
                    k(P((2.5, 21), bez((2.5, 21), (2.5, 16.6), (5.4, 14.4), (8.8, 14.4)),
                        bez((8.8, 14.4), (12.2, 14.4), (15.1, 16.6), (15.1, 21)))))

@icon('user-plus')
def _(): return cat(small_user(), l(L((19, 8), (19, 14)), L((16, 11), (22, 11))))

@icon('user-minus')
def _(): return cat(small_user(), l(L((16, 11), (22, 11))))

@icon('user-check')
def _(): return cat(small_user(), l(L((16, 11), (18, 13), (22, 8.5))))

@icon('user-xmark')
def _(): return cat(small_user(), l(L((16.5, 8.5), (21.5, 13.5)), L((21.5, 8.5), (16.5, 13.5))))

@icon('circle-user')
def _(): return cat(ring(), c(C(12, 9.5, 3).boundary),
                    c(L(bez((5.8, 18.8), (7.2, 16.2), (9.4, 15), (12, 15)),
                        bez((12, 15), (14.6, 15), (16.8, 16.2), (18.2, 18.8)))))

@icon('magnifying-glass')
def _(): return cat(b(C(10.5, 10.5, 7)), h(C(10.5, 10.5, 5)), l(L((15.6, 15.6), (20.5, 20.5))))

@icon('bell')
def _(): return cat(b(bell_body()), l(L((12, 4.5), (12, 2.5))),
                    l(L(bez((9.8, 19.5), (10.3, 21.2), (13.7, 21.2), (14.2, 19.5)))))

@icon('bell-slash')
def _(): return cat(b(bell_body()), l(L((12, 4.5), (12, 2.5))),
                    l(L(bez((9.8, 19.5), (10.3, 21.2), (13.7, 21.2), (14.2, 19.5)))),
                    cl(L((3, 3), (21, 21))))

@icon('heart')
def _(): return b(P((12, 20), bez((12, 20), (7, 16.5), (3, 13), (3, 8.5)),
                    bez((3, 8.5), (3, 5.5), (5.3, 3.5), (7.8, 3.5)),
                    bez((7.8, 3.5), (9.6, 3.5), (11.2, 4.6), (12, 6.2)),
                    bez((12, 6.2), (12.8, 4.6), (14.4, 3.5), (16.2, 3.5)),
                    bez((16.2, 3.5), (18.7, 3.5), (21, 5.5), (21, 8.5)),
                    bez((21, 8.5), (21, 13), (17, 16.5), (12, 20))))

@icon('star')
def _():
    p = []
    for i in range(10):
        p.append(pt(12, 12.8, 9.5 if i % 2 == 0 else 4.3, -90 + i * 36))
    return b(P(p))

@icon('star-half-stroke')
def _():
    p = [pt(12, 12.8, 9.5 if i % 2 == 0 else 4.3, -90 + i * 36) for i in range(10)]
    star = P(p)
    return cat(o(star), f(star.intersection(box(0, 0, 12, 24))),
               s(star.buffer(1)), h(star.buffer(-1.2).intersection(box(12.9, 0, 24, 24))))

@icon('gear')
def _():
    p = []
    n, ro, ri, two, twi = 8, 10, 7.4, 10, 16
    for i in range(n):
        a = i * 360 / n
        p += arc(12, 12, ri, a - twi - 1, a - twi)
        p += arc(12, 12, ro, a - two, a + two)
        p += arc(12, 12, ri, a + twi, a + 360 / n - twi)
    return cat(b(P(p)), o(C(12, 12, 3).boundary), h(C(12, 12, 3.25)))

@icon('bars')
def _(): return l(L((4, 6), (20, 6)), L((4, 12), (20, 12)), L((4, 18), (20, 18)))

@icon('xmark')
def _(): return l(L((6, 6), (18, 18)), L((18, 6), (6, 18)))

@icon('check')
def _(): return l(L((4.5, 12.5), (9.5, 17.5), (19.5, 6.5)))

@icon('plus')
def _(): return l(L((12, 4.5), (12, 19.5)), L((4.5, 12), (19.5, 12)))

@icon('minus')
def _(): return l(L((4.5, 12), (19.5, 12)))

@icon('chevron-right')
def _(): return chevron_right()

@icon('chevron-down')
def _(): return rot(chevron_right(), 90)

@icon('chevron-left')
def _(): return rot(chevron_right(), 180)

@icon('chevron-up')
def _(): return rot(chevron_right(), 270)

@icon('arrow-right')
def _(): return arrow_right()

@icon('arrow-down')
def _(): return rot(arrow_right(), 90)

@icon('arrow-left')
def _(): return rot(arrow_right(), 180)

@icon('arrow-up')
def _(): return rot(arrow_right(), 270)

@icon('arrow-up-right-from-square')
def _(): return cat(l(L((11, 4.5), (4.5, 4.5), (4.5, 19.5), (19.5, 19.5), (19.5, 13))),
                    l(L((11, 13), (20, 4)), L((14, 4), (20, 4), (20, 10))))

@icon('right-from-bracket')
def _(): return cat(l(L((10, 3.5), (5, 3.5), (5, 20.5), (10, 20.5))),
                    l(L((10, 12), (20.5, 12)), L((16, 7.5), (20.5, 12), (16, 16.5))))

@icon('right-to-bracket')
def _(): return cat(l(L((14, 3.5), (19, 3.5), (19, 20.5), (14, 20.5))),
                    l(L((3.5, 12), (14, 12)), L((9.5, 7.5), (14, 12), (9.5, 16.5))))

@icon('envelope')
def _(): return cat(b(R(2.5, 5, 19, 14, 2)), c(L((3.5, 6.5), (12, 13), (20.5, 6.5))))

@icon('envelope-open')
def _(): return cat(b(P((2.5, 10), (12, 3), (21.5, 10), (21.5, 20.5), (2.5, 20.5))),
                    c(L((3, 10.5), (12, 16), (21, 10.5))))

@icon('phone')
def _(): return b(P((4.5, 4.5), bez((4.5, 4.5), (4.5, 13.5), (10.5, 19.5), (19.5, 19.5)),
                    (19.5, 15.5), (15.5, 14), (13.5, 16),
                    bez((13.5, 16), (11, 14.8), (9.2, 13), (8, 10.5)), (10, 8.5), (8.5, 4.5)))

@icon('lock')
def _(): return cat(b(R(4.5, 10.5, 15, 11, 2.5)),
                    l(L((8, 10.5), (8, 7.5), arc(12, 7.5, 4, 180, 360), (16, 10.5))),
                    dc(12, 16, 1.5))

@icon('unlock')
def _(): return cat(b(R(4.5, 10.5, 15, 11, 2.5)),
                    l(L((8, 10.5), (8, 7), arc(12, 7, 4, 180, 335))),
                    dc(12, 16, 1.5))

@icon('key')
def _(): return cat(b(C(8, 16, 5)), dc(6.8, 17.2, 1.4),
                    l(L((11.5, 12.5), (20.5, 3.5)), L((17.5, 6.5), (20, 9)), L((14.8, 9.2), (16.8, 11.2))))

@icon('eye')
def _(): return cat(b(eye_body()), c(C(12, 12, 3.5).boundary))

@icon('eye-slash')
def _(): return cat(b(eye_body()), c(C(12, 12, 3.5).boundary), cl(L((3, 3), (21, 21))))

@icon('trash')
def _(): return cat(b(P((5.5, 6.5), (18.5, 6.5), (17.3, 21), (6.7, 21))),
                    l(L((3.5, 6.5), (20.5, 6.5)), L((9, 6.5), (9, 3.5), (15, 3.5), (15, 6.5))),
                    c(L((10, 10.5), (10, 17)), L((14, 10.5), (14, 17))))

@icon('pen')
def _(): return cat(b(P((3.5, 20.5), (4.5, 15.5), (15.5, 4.5), (19.5, 8.5), (8.5, 19.5))),
                    c(L((13, 7), (17, 11))))

@icon('pen-to-square')
def _(): return cat(l(L((11, 4), (4, 4), (4, 20), (20, 20), (20, 13))),
                    b(P((9, 15), (9.6, 11.6), (17.5, 3.7), (20.3, 6.5), (12.4, 14.4))))

@icon('clock')
def _(): return cat(ring(), c(L((12, 6.5), (12, 12), (15.5, 14.5))))

@icon('stopwatch')
def _(): return cat(b(C(12, 13.5, 8)), c(L((12, 9.5), (12, 13.5))), l(L((10, 2.5), (14, 2.5)), L((12, 2.5), (12, 5.5)), L((18.5, 6), (20, 4.5))))

@icon('cart-shopping')
def _(): return cat(l(L((2, 3.5), (4.8, 3.5), (7.2, 16), (18.5, 16))),
                    b(P((5.6, 6.5), (21, 6.5), (19.4, 13), (6.8, 13))),
                    b(C(8.5, 19.8, 1.6)), b(C(17, 19.8, 1.6)))

@icon('bag-shopping')
def _(): return cat(b(P((4.5, 8), (19.5, 8), (19, 21), (5, 21))),
                    l(L((8.5, 8), (8.5, 6.5), arc(12, 6.5, 3.5, 180, 360), (15.5, 8))),
                    c(L((8.5, 11), (8.5, 12)), L((15.5, 11), (15.5, 12))))

@icon('credit-card')
def _(): return cat(b(R(2.5, 5, 19, 14, 2)), c(L((2, 9.5), (22, 9.5))), c(L((6, 15), (10, 15))))

@icon('wallet')
def _(): return cat(b(R(3, 6, 18, 14.5, 2.5)), l(L((5, 6.2), (15.5, 3.5), (17, 6))),
                    k(R(14.5, 10.5, 7.5, 5, 1.5)), dc(17.5, 13, 0.9))

@icon('money-bill')
def _(): return cat(b(R(2, 5.5, 20, 13, 2)), c(C(12, 12, 3).boundary), dc(5.75, 12, 1), dc(18.25, 12, 1))

@icon('receipt')
def _(): return cat(b(P((5, 2.5), (19, 2.5), (19, 21.5), (16.7, 20), (14.3, 21.5), (12, 20), (9.7, 21.5), (7.3, 20), (5, 21.5))),
                    c(L((8.5, 7.5), (15.5, 7.5)), L((8.5, 11.5), (15.5, 11.5)), L((8.5, 15.5), (12.5, 15.5))))

@icon('dollar-sign')
def _(): return l(L(bez((16.5, 7.5), (15.8, 5.8), (14, 5), (12, 5)), bez((12, 5), (9.5, 5), (7.5, 6.3), (7.5, 8.5)),
                    bez((7.5, 8.5), (7.5, 13), (16.5, 11), (16.5, 15.5)), bez((16.5, 15.5), (16.5, 17.7), (14.5, 19), (12, 19)),
                    bez((12, 19), (10, 19), (8.2, 18.2), (7.5, 16.5))),
                  L((12, 2.5), (12, 21.5)))

@icon('store')
def _(): return cat(b(P((3, 9), (4.5, 3.5), (19.5, 3.5), (21, 9))),
                    c(L((9.3, 3.5), (8.8, 9)), L((14.7, 3.5), (15.2, 9))),
                    l(L((4.5, 11.5), (4.5, 20.5), (19.5, 20.5), (19.5, 11.5))),
                    l(L((9.5, 20.5), (9.5, 15), (14.5, 15), (14.5, 20.5))))

@icon('download')
def _(): return cat(l(L((12, 3.5), (12, 14.5)), L((7.5, 10), (12, 14.5), (16.5, 10))),
                    l(L((3.5, 15), (3.5, 20.5), (20.5, 20.5), (20.5, 15))))

@icon('upload')
def _(): return cat(l(L((12, 14.5), (12, 3.5)), L((7.5, 8), (12, 3.5), (16.5, 8))),
                    l(L((3.5, 15), (3.5, 20.5), (20.5, 20.5), (20.5, 15))))

@icon('cloud')
def _(): return b(cloud_body())

@icon('cloud-arrow-up')
def _(): return cat(b(cloud_body()), c(L((12, 17), (12, 11.5)), L((9.5, 14), (12, 11.5), (14.5, 14))))

@icon('cloud-arrow-down')
def _(): return cat(b(cloud_body()), c(L((12, 10.5), (12, 16)), L((9.5, 13.5), (12, 16), (14.5, 13.5))))

@icon('folder')
def _(): return b(P((2.5, 4.5), (9, 4.5), (11, 7), (21.5, 7), (21.5, 19.5), (2.5, 19.5)))

@icon('folder-open')
def _(): return cat(l(L((2.5, 19.5), (2.5, 4.5), (9, 4.5), (11, 7), (19, 7), (19, 10))),
                    b(P((2.5, 19.5), (6, 10.5), (22, 10.5), (18.5, 19.5))))

@icon('file')
def _(): return file_parts()

@icon('file-lines')
def _(): return cat(file_parts(), c(L((8.5, 12), (15.5, 12)), L((8.5, 15), (15.5, 15)), L((8.5, 18), (13, 18))))

@icon('copy')
def _(): return cat(b(R(3, 3, 12.5, 12.5, 2)), k(R(8.5, 8.5, 12.5, 12.5, 2)))

@icon('clipboard')
def _(): return cat(b(R(4, 4, 16, 18, 2.5)), k(R(8, 2, 8, 4, 1.2)))

@icon('floppy-disk')
def _(): return cat(b(P((3.5, 3.5), (17, 3.5), (20.5, 7), (20.5, 20.5), (3.5, 20.5))),
                    c(L((7.5, 3.5), (7.5, 8), (15.5, 8), (15.5, 3.5))), c(C(12, 14.5, 2.5).boundary))

@icon('print')
def _(): return cat(l(L((6, 9), (6, 3), (18, 3), (18, 9))), b(R(2.5, 9, 19, 8.5, 2)),
                    k(R(6, 14, 12, 7, 0.75)))

@icon('image')
def _(): return cat(b(R(2.5, 4, 19, 16, 2.5)),
                    c(L((2.5, 17.5), (8.5, 11.5), (13, 16), (15.5, 13.5), (21.5, 19))),
                    c(C(15.5, 8.5, 1.75).boundary))

@icon('camera')
def _(): return cat(b(U(R(2, 7, 20, 13.5, 2.5), P((8, 7.5), (9.5, 4.5), (14.5, 4.5), (16, 7.5)))),
                    c(C(12, 13.5, 3.75).boundary))

@icon('video')
def _(): return cat(b(R(2, 6, 13, 12, 2.5)), b(P((15, 10.5), (21.5, 7), (21.5, 17), (15, 13.5))))

@icon('play')
def _(): return b(P((7, 4), (19.5, 12), (7, 20)))

@icon('pause')
def _(): return b(R(6, 4.5, 3.5, 15, 1), R(14.5, 4.5, 3.5, 15, 1))

@icon('stop')
def _(): return b(R(5, 5, 14, 14, 2))

@icon('circle-play')
def _():
    tri = P((10, 8), (16, 12), (10, 16))
    return cat(ring(), o(tri), h(tri.buffer(0.6)))

@icon('music')
def _(): return cat(l(L((9, 17.5), (9, 5), (20, 3), (20, 15.5))), b(C(6.5, 17.5, 2.5)), b(C(17.5, 15.5, 2.5)))

@icon('headphones')
def _(): return cat(l(L(arc(12, 13.5, 8.5, 180, 360))), b(R(3.5, 13.5, 4.5, 7.5, 1.5)), b(R(16, 13.5, 4.5, 7.5, 1.5)))

@icon('microphone')
def _(): return cat(b(R(9, 2.5, 6, 11, 3)), l(L(arc(12, 10.5, 6.5, 0, 180))),
                    l(L((12, 17), (12, 21)), L((8.5, 21), (15.5, 21))))

@icon('volume-high')
def _(): return cat(speaker(), l(L(arc(13, 12, 3.5, -50, 50))), l(L(arc(13, 12, 7.5, -50, 50))))

@icon('volume-low')
def _(): return cat(speaker(), l(L(arc(13, 12, 3.5, -50, 50))))

@icon('volume-xmark')
def _(): return cat(speaker(), l(L((16, 9.5), (21, 14.5)), L((21, 9.5), (16, 14.5))))

@icon('share-nodes')
def _(): return cat(l(L((8.8, 10.7), (15.2, 6.8)), L((8.8, 13.3), (15.2, 17.2))),
                    k(C(17.5, 5.5, 2.8)), k(C(6.5, 12, 2.8)), k(C(17.5, 18.5, 2.8)))

@icon('link')
def _():
    one = LineString([(7.5, 16.5), (10.5, 13.5)]).buffer(3.25, quad_segs=16).boundary
    two = LineString([(13.5, 10.5), (16.5, 7.5)]).buffer(3.25, quad_segs=16).boundary
    return cat(l(one, two), cl(L((9, 15), (15, 9))))

@icon('paperclip')
def _():
    clip = L((13.5, 8), (13.5, 16), arc(11.75, 16, 1.75, 0, 180), (10, 6), arc(13, 6, 3, 180, 360),
             (16, 17), arc(12, 17, 4, 0, 180), (8, 9))
    return rot(l(clip), 40)

@icon('filter')
def _(): return b(P((3, 4), (21, 4), (14, 12.5), (14, 19), (10, 21), (10, 12.5)))

@icon('sliders')
def _(): return cat(l(L((4, 6), (20, 6)), L((4, 12), (20, 12)), L((4, 18), (20, 18))),
                    k(C(15, 6, 2.2)), k(C(8, 12, 2.2)), k(C(14, 18, 2.2)))

@icon('location-dot')
def _(): return cat(b(P((12, 21.5), bez((12, 21.5), (7, 15.5), (4.5, 12.3), (4.5, 9.5)),
                        bez((4.5, 9.5), (4.5, 5.4), (7.9, 2.5), (12, 2.5)),
                        bez((12, 2.5), (16.1, 2.5), (19.5, 5.4), (19.5, 9.5)),
                        bez((19.5, 9.5), (19.5, 12.3), (17, 15.5), (12, 21.5)))),
                    c(C(12, 9.5, 2.75).boundary))

@icon('map')
def _(): return cat(b(P((3, 6), (9, 3.5), (15, 6), (21, 3.5), (21, 18), (15, 20.5), (9, 18), (3, 20.5))),
                    c(L((9, 3.5), (9, 18)), L((15, 6), (15, 20.5))))

@icon('globe')
def _(): return cat(ring(), c(E(12, 12, 4.25, 9.5).boundary),
                    c(L((2.5, 12), (21.5, 12)), L((3.6, 7.5), (20.4, 7.5)), L((3.6, 16.5), (20.4, 16.5))))

@icon('compass')
def _(): return cat(ring(), kf(P((15.5, 8.5), (13.5, 13.5), (8.5, 15.5), (10.5, 10.5))))

@icon('comment')
def _(): return b(U(R(2.5, 3.5, 19, 14, 3), P((6, 15), (6, 21), (11.5, 16.5))))

@icon('comments')
def _(): return cat(b(U(R(2, 3, 13, 10, 2.5), P((4.5, 11), (4.5, 16), (8.5, 12.5)))),
                    k(U(R(9, 9, 13, 10, 2.5), P((19.5, 17), (19.5, 21.5), (15.5, 18.5)))))

@icon('paper-plane')
def _(): return cat(b(P((21.5, 2.5), (2.5, 10), (10, 13.5), (13.5, 21))), c(L((21.5, 2.5), (10, 14))))

@icon('inbox')
def _(): return cat(b(R(2.5, 4, 19, 16, 2)), c(L((2.5, 13), (8, 13), (9.5, 15.5), (14.5, 15.5), (16, 13), (21.5, 13))))

@icon('bookmark')
def _(): return b(P((6, 3), (18, 3), (18, 21), (12, 16.5), (6, 21)))

@icon('tag')
def _(): return cat(b(P((3, 3), (11.5, 3), (21, 12.5), (12.5, 21), (3, 11.5))), dc(7.5, 7.5, 1.5))

@icon('flag')
def _(): return cat(l(L((5, 21.5), (5, 3))),
                    b(P((5, 4), bez((5, 4), (9, 2), (12, 6), (19, 4)), (19, 14),
                        bez((19, 14), (12, 16), (9, 12), (5, 14)))))

@icon('circle-info')
def _(): return cat(ring(), c(L((12, 11), (12, 16.5))), dc(12, 7.75, 1.25))

@icon('circle-question')
def _(): return cat(ring(), c(L(arc(12, 9.5, 2.75, 180, 415), (12, 13.5))), dc(12, 17, 1.25))

@icon('circle-exclamation')
def _(): return cat(ring(), c(L((12, 7), (12, 13))), dc(12, 16.5, 1.25))

@icon('circle-check')
def _(): return cat(ring(), c(check_mark()))

@icon('circle-xmark')
def _(): return cat(ring(), c(L((8.5, 8.5), (15.5, 15.5)), L((15.5, 8.5), (8.5, 15.5))))

@icon('circle-plus')
def _(): return cat(ring(), c(L((12, 7.5), (12, 16.5)), L((7.5, 12), (16.5, 12))))

@icon('circle-minus')
def _(): return cat(ring(), c(L((7.5, 12), (16.5, 12))))

@icon('square-check')
def _(): return cat(b(R(3, 3, 18, 18, 3)), c(check_mark()))

@icon('triangle-exclamation')
def _(): return cat(b(P((12, 3), (21.5, 20), (2.5, 20))), c(L((12, 9), (12, 13.5))), dc(12, 16.5, 1.25))

@icon('shield')
def _(): return b(shield_body())

@icon('shield-check')
def _(): return cat(b(shield_body()), c(L((8, 12), (11, 15), (16, 9.5))))

@icon('chart-bar')
def _(): return cat(l(L((3, 3), (3, 21), (21, 21))),
                    b(R(7, 12.5, 3, 5, 0.6), R(12, 7.5, 3, 10, 0.6), R(17, 14, 3, 3.5, 0.6)))

@icon('chart-line')
def _(): return cat(l(L((3, 3), (3, 21), (21, 21))), l(L((7, 15.5), (11, 10.5), (14.5, 13.5), (20, 7))))

@icon('chart-pie')
def _():
    pie = C(11, 13, 8.5).difference(box(11, 0, 24, 13))
    slc = C(13, 11, 8.5).intersection(box(13, 0, 24, 11))
    return cat(b(pie), k(slc))

@icon('database')
def _(): return cat(b(U(E(12, 6, 8, 3), box(4, 6, 20, 18), E(12, 18, 8, 3))),
                    c(L(arc(12, 6, 8, 0, 180, ry=3))), c(L(arc(12, 12, 8, 0, 180, ry=3))))

@icon('server')
def _(): return cat(b(R(3, 3.5, 18, 7.5, 2), R(3, 13, 18, 7.5, 2)),
                    dc(7, 7.25, 1), dc(7, 16.75, 1), c(L((11, 7.25), (17, 7.25)), L((11, 16.75), (17, 16.75))))

@icon('wifi')
def _(): return cat(l(L(arc(12, 19.5, 14, 228, 312))), l(L(arc(12, 19.5, 9.5, 228, 312))),
                    l(L(arc(12, 19.5, 5, 228, 312))), d(12, 19.5, 1.6))

@icon('battery-full')
def _(): return cat(b(R(2, 7, 17.5, 10, 2)), l(L((22, 10.5), (22, 13.5))), kf(R(5, 10, 11.5, 4, 0.5)))

@icon('battery-half')
def _(): return cat(b(R(2, 7, 17.5, 10, 2)), l(L((22, 10.5), (22, 13.5))), kf(R(5, 10, 6, 4, 0.5)))

@icon('bolt')
def _(): return b(P((13.5, 2.5), (4.5, 13.5), (11.5, 13.5), (10.5, 21.5), (19.5, 10.5), (12.5, 10.5)))

@icon('sun')
def _(): return cat(b(C(12, 12, 4.5)), l(*[L(pt(12, 12, 7.5, a), pt(12, 12, 9.5, a)) for a in range(0, 360, 45)]))

@icon('moon')
def _(): return b(C(12, 12, 9).difference(C(17, 7.5, 7.5)))

@icon('power-off')
def _(): return l(L(arc(12, 13, 8, -50, 230)), L((12, 2.5), (12, 11.5)))

@icon('arrows-rotate')
def _():
    a0, a1 = 195, 345
    tip = pt(12, 12, 8, a1)
    half = cat(l(L(arc(12, 12, 8, a0, a1))), l(head(tip, a1 + 90, 4)))
    return cat(half, rot(half, 180))

@icon('rotate-right')
def _():
    a0, a1 = 120, 380
    tip = pt(12, 12, 8.5, a1)
    return cat(l(L(arc(12, 12, 8.5, a0, a1))), l(head(tip, a1 + 90, 4)))

@icon('spinner')
def _(): return l(L(arc(12, 12, 9, -90, 180)))

@icon('ellipsis')
def _(): return cat(d(5, 12, 1.75), d(12, 12, 1.75), d(19, 12, 1.75))

@icon('ellipsis-vertical')
def _(): return cat(d(12, 5, 1.75), d(12, 12, 1.75), d(12, 19, 1.75))

@icon('table-cells-large')
def _(): return b(R(3.5, 3.5, 7, 7, 1.5), R(13.5, 3.5, 7, 7, 1.5), R(3.5, 13.5, 7, 7, 1.5), R(13.5, 13.5, 7, 7, 1.5))

@icon('list')
def _(): return cat(d(4.5, 6, 1.3), d(4.5, 12, 1.3), d(4.5, 18, 1.3),
                    l(L((9, 6), (20, 6)), L((9, 12), (20, 12)), L((9, 18), (20, 18))))

@icon('thumbs-up')
def _(): return thumbs_up_parts()

@icon('thumbs-down')
def _(): return mirror_y(thumbs_up_parts())

@icon('gift')
def _():
    bow = l(L(bez((12, 7.5), (10.5, 3.5), (7, 3), (7, 5.2)), bez((7, 5.2), (7, 7), (10, 7.5), (12, 7.5))))
    return cat(b(R(3, 7.5, 18, 4.5, 1), R(4.5, 12, 15, 9, 1)),
               c(L((12, 7.5), (12, 21))), c(L((3, 12), (21, 12))), bow, mirror_x(bow))

@icon('truck')
def _(): return cat(b(R(2, 4.5, 12, 11.5, 1.5)), b(P((14, 8.5), (18.5, 8.5), (22, 12), (22, 16), (14, 16))),
                    k(C(7, 17.5, 2.25)), k(C(17.5, 17.5, 2.25)))

@icon('briefcase')
def _(): return cat(b(R(2.5, 7, 19, 13, 2)), l(L((8.5, 7), (8.5, 4), (15.5, 4), (15.5, 7))),
                    c(L((2.5, 12.5), (21.5, 12.5))))

@icon('building')
def _():
    win = []
    for y in (6, 10, 14):
        for x in (7.5, 14):
            win += dc(x + 1.25, y + 1.25, 1.25, fixed=True)
    return cat(b(R(4, 2.5, 16, 19, 1.5)), win, c(L((10, 21.5), (10, 18), (14, 18), (14, 21.5))))

@icon('graduation-cap')
def _(): return cat(b(P((12, 4), (22.5, 9), (12, 14), (1.5, 9))),
                    l(L((6, 11.5), (6, 16), bez((6, 16), (8, 18.5), (16, 18.5), (18, 16)), (18, 11.5))),
                    l(L((22, 9.5), (22, 15))))

@icon('book')
def _(): return cat(b(R(4, 2.5, 16, 19, 2)), c(L((4, 17.5), (20, 17.5))), c(L((8.5, 7), (15.5, 7))))

@icon('book-open')
def _(): return cat(b(P((2, 5), bez((2, 5), (5.5, 4), (9, 4.5), (12, 6.5)), (12, 20.5),
                        bez((12, 20.5), (9, 18.5), (5.5, 18), (2, 19)))),
                    b(P((22, 5), bez((22, 5), (18.5, 4), (15, 4.5), (12, 6.5)), (12, 20.5),
                        bez((12, 20.5), (15, 18.5), (18.5, 18), (22, 19)))),
                    c(L((12, 6.5), (12, 20.5))))

@icon('code')
def _(): return l(L((8, 6), (2.5, 12), (8, 18)), L((16, 6), (21.5, 12), (16, 18)), L((14, 4), (10, 20)))

@icon('terminal')
def _(): return l(L((4, 6), (10, 12), (4, 18)), L((12, 18), (20, 18)))

@icon('laptop')
def _(): return cat(b(R(4.5, 4, 15, 11, 1.5)), b(R(2, 17.5, 20, 2, 1)))

@icon('mobile')
def _(): return cat(b(R(6, 2, 12, 20, 2.5)), c(L((10.5, 18.5), (13.5, 18.5))))

@icon('desktop')
def _(): return cat(b(R(2, 3.5, 20, 13, 2)), l(L((12, 16.5), (12, 20.5)), L((8, 20.5), (16, 20.5))))

@icon('expand')
def _():
    corner = l(L((3.5, 9), (3.5, 3.5), (9, 3.5)))
    return cat(corner, rot(corner, 90), rot(corner, 180), rot(corner, 270))

@icon('compress')
def _():
    corner = l(L((3.5, 9), (9, 9), (9, 3.5)))
    return cat(corner, rot(corner, 90), rot(corner, 180), rot(corner, 270))

@icon('rocket')
def _():
    body = P((12, 2), bez((12, 2), (15.5, 5), (16.2, 9), (15.5, 15.5)), (8.5, 15.5),
             bez((8.5, 15.5), (7.8, 9), (8.5, 5), (12, 2)))
    fin = P((8.6, 11), (5.5, 14), (5.5, 18.5), (8.6, 15.8))
    rk = cat(b(body), b(fin), mirror_x(b(fin)), c(C(12, 9, 1.6).boundary), l(L((10.5, 18.5), (10.5, 21)), L((13.5, 18.5), (13.5, 21))))
    return rot(rk, 45)

@icon('fire')
def _(): return cat(b(P((12, 21.5), bez((12, 21.5), (7.5, 21.5), (4.5, 18.5), (4.5, 14.5)),
                        bez((4.5, 14.5), (4.5, 10), (8, 8), (9, 3)),
                        bez((9, 3), (11.5, 5.5), (12.5, 8), (12.5, 10)),
                        bez((12.5, 10), (13.5, 9), (14.5, 8), (15, 6.5)),
                        bez((15, 6.5), (18, 9), (19.5, 12), (19.5, 14.5)),
                        bez((19.5, 14.5), (19.5, 18.5), (16.5, 21.5), (12, 21.5)))),
                    c(L(bez((9.5, 17.5), (9.5, 19.5), (14.5, 19.5), (14.5, 17)))))

@icon('lightbulb')
def _(): return cat(b(P((9, 16.5), bez((9, 16.5), (9, 14), (5, 12.5), (5, 9)), bez((5, 9), (5, 5), (8.1, 2.5), (12, 2.5)),
                        bez((12, 2.5), (15.9, 2.5), (19, 5), (19, 9)), bez((19, 9), (19, 12.5), (15, 14), (15, 16.5)))),
                    l(L((9.5, 19.5), (14.5, 19.5)), L((10.5, 22), (13.5, 22))))

@icon('trophy')
def _():
    handle = l(L((6.5, 5), (3.5, 5), (3.5, 7), bez((3.5, 7), (3.5, 9.5), (5, 11), (7.2, 11))))
    return cat(b(P((6.5, 3), (17.5, 3), (17.5, 8.5), bez((17.5, 8.5), (17.5, 12), (15, 14.5), (12, 14.5)),
                   bez((12, 14.5), (9, 14.5), (6.5, 12), (6.5, 8.5)))),
               handle, mirror_x(handle), l(L((12, 14.5), (12, 18.5))), b(R(7.5, 18.5, 9, 3, 1)))

@icon('crown')
def _(): return cat(b(P((3, 7), (7.5, 12), (12, 4.5), (16.5, 12), (21, 7), (19, 18), (5, 18))), l(L((5, 21), (19, 21))))

@icon('id-card')
def _(): return cat(b(R(2, 4.5, 20, 15, 2)), c(C(8, 10.5, 2).boundary),
                    c(L(bez((5, 16), (5.5, 13.5), (10.5, 13.5), (11, 16)))),
                    c(L((14, 10), (18.5, 10)), L((14, 14), (18.5, 14))))

@icon('hashtag')
def _(): return l(L((10, 3.5), (8, 20.5)), L((16, 3.5), (14, 20.5)), L((4, 8.5), (20.5, 8.5)), L((3.5, 15.5), (20, 15.5)))

@icon('face-smile')
def _(): return cat(ring(), dc(9, 10, 1.25), dc(15, 10, 1.25), c(L(arc(12, 12, 5, 30, 150))))

@icon('hourglass')
def _(): return cat(b(P((6.5, 3), (17.5, 3), (17.5, 6), (12.6, 12), (17.5, 18), (17.5, 21), (6.5, 21), (6.5, 18), (11.4, 12), (6.5, 6))),
                    l(L((4.5, 3), (19.5, 3)), L((4.5, 21), (19.5, 21))))

@icon('toggle-on')
def _(): return cat(b(R(2, 6, 20, 12, 6)), dc(16, 12, 3.5, fixed=True))

@icon('toggle-off')
def _(): return cat(b(R(2, 6, 20, 12, 6)), c(C(8, 12, 3.5).boundary))

@icon('arrow-pointer')
def _(): return b(P((5, 2.5), (5, 19), (9.3, 15.2), (12, 21), (14.5, 19.8), (11.8, 14.2), (17.5, 14)))

@icon('house-chimney')
def _(): return cat(b(P((3.5, 10.5), (12, 3.5), (20.5, 10.5), (20.5, 20.5), (3.5, 20.5))),
                    l(L((16.5, 7), (16.5, 3.5), (18.5, 3.5), (18.5, 8.5))),
                    o(L((10, 20.5), (10, 15), (14, 15), (14, 20.5))), h(R(10, 15, 4, 8, 0.5)))

@icon('fingerprint')
def _(): return l(L(arc(12, 12, 9, 200, 340)), L(arc(12, 13, 6, 190, 350), (18, 16)),
                  L((6, 13), (6, 15), bez((6, 15), (6, 18), (7, 20), (8.5, 21.5))),
                  L(arc(12, 13, 3, 180, 360), (15, 16), bez((15, 16), (15, 18.5), (14.3, 20), (13.5, 21.5))),
                  L((12, 13), (12, 16), bez((12, 16), (12, 18), (11, 20), (10, 21.5))))

@icon('qrcode')
def _():
    sq = lambda x, y: cat(b(R(x, y, 7, 7, 1)), dc(x + 3.5, y + 3.5, 1.4, fixed=True))
    return cat(sq(3, 3), sq(14, 3), sq(3, 14), d(15.2, 15.2, 1.2, fixed=True), d(19.8, 15.2, 1.2, fixed=True),
               d(15.2, 19.8, 1.2, fixed=True), d(19.8, 19.8, 1.2, fixed=True), d(17.5, 17.5, 1.2, fixed=True))

@icon('thumbtack')
def _(): return cat(b(P((8, 3), (16, 3), (15, 4.5), (15.5, 10), (18.5, 13.5), (18.5, 15), (5.5, 15), (5.5, 13.5), (8.5, 10), (9, 4.5))),
                    l(L((12, 15), (12, 21.5))))

@icon('scissors')
def _(): return cat(k(C(6.5, 6.5, 3)), k(C(6.5, 17.5, 3)), l(L((9, 8.5), (20.5, 18.5)), L((9, 15.5), (20.5, 5.5))))

@icon('palette')
def _(): return cat(b(P(bez((12, 2.5), (6.5, 2.5), (2.5, 6.8), (2.5, 12)), bez((2.5, 12), (2.5, 17.5), (6.8, 21.5), (12, 21.5)),
                        bez((12, 21.5), (13.6, 21.5), (14.2, 20), (13.4, 18.8)), bez((13.4, 18.8), (12.4, 17.2), (13.4, 15.5), (15.3, 15.5)),
                        (18, 15.5), bez((18, 15.5), (20, 15.5), (21.5, 14), (21.5, 12)),
                        bez((21.5, 12), (21.5, 6.8), (17.3, 2.5), (12, 2.5)))),
                    dc(7.5, 12, 1.4), dc(9, 7.5, 1.4), dc(14, 6.5, 1.4), dc(17.5, 10, 1.4))

@icon('bullhorn')
def _(): return cat(b(P((3, 9), (12, 9), (19.5, 4), (19.5, 20), (12, 15), (3, 15))),
                    l(L((6.5, 15), (7.5, 20.5), (10.5, 20.5), (10, 15))), c(L((12, 9), (12, 15))))

@icon('arrow-right-arrow-left')
def _(): return l(L((4, 7.5), (19.5, 7.5)), L((15.5, 3.5), (19.5, 7.5), (15.5, 11.5)),
                  L((20, 16.5), (4.5, 16.5)), L((8.5, 12.5), (4.5, 16.5), (8.5, 20.5)))

@icon('sort')
def _(): return b(P((12, 3), (18, 9.5), (6, 9.5)), P((12, 21), (18, 14.5), (6, 14.5)))

@icon('at')
def _(): return cat(l(C(12, 12, 4).boundary), l(L((16, 8), (16, 13.5), bez((16, 13.5), (16, 16.5), (21, 16.5), (21, 12)),
                                                  bez((21, 12), (21, 6.5), (17, 3), (12, 3)),
                                                  bez((12, 3), (7, 3), (3, 7), (3, 12)),
                                                  bez((3, 12), (3, 17), (7, 21), (12, 21)), (15.5, 20.3))))

@icon('cube')
def _(): return cat(b(P((12, 2.5), (20.5, 7), (20.5, 17), (12, 21.5), (3.5, 17), (3.5, 7))),
                    c(L((3.5, 7), (12, 11.5), (20.5, 7)), L((12, 11.5), (12, 21.5))))

@icon('bug')
def _(): return cat(b(R(7, 7.5, 10, 13.5, 5)), l(L(arc(12, 7.5, 3, 180, 360))),
                    c(L((12, 11), (12, 21))),
                    l(L((7, 12.5), (3, 11.5)), L((17, 12.5), (21, 11.5)), L((7, 16.5), (3, 18)), L((17, 16.5), (21, 18)),
                      L((9.5, 5), (8, 2.5)), L((14.5, 5), (16, 2.5))))

@icon('cookie')
def _(): return cat(b(C(12, 12, 9.5)), dc(8.5, 9, 1.3), dc(14.5, 8, 1.3), dc(15.5, 14.5, 1.3), dc(9, 15.5, 1.3), dc(12, 12, 1))

@icon('bars-staggered')
def _(): return l(L((4, 6), (20, 6)), L((8, 12), (20, 12)), L((4, 18), (16, 18)))

@icon('circle-half-stroke')
def _(): return cat(ring(), kf(C(12, 12, 9.5).intersection(box(0, 0, 12, 24))),
                    h(C(12, 12, 7.75).intersection(box(12.75, 0, 24, 24))))

@icon('location-crosshairs')
def _(): return cat(b(C(12, 12, 7.5)), c(C(12, 12, 2.5).boundary),
                    l(L((12, 1.5), (12, 4.5)), L((12, 19.5), (12, 22.5)), L((1.5, 12), (4.5, 12)), L((19.5, 12), (22.5, 12))))

@icon('newspaper')
def _(): return cat(b(R(2.5, 4, 19, 16, 2)), c(L((6, 8), (12, 8)), L((6, 12), (18, 12)), L((6, 16), (18, 16))),
                    dc(16, 8, 1.6, fixed=True))

@icon('square-plus')
def _(): return cat(b(R(3, 3, 18, 18, 3)), c(L((12, 7.5), (12, 16.5)), L((7.5, 12), (16.5, 12))))

@icon('circle')
def _(): return ring()

@icon('square')
def _(): return b(R(3, 3, 18, 18, 3))


# ---------------------------------------------------------------- categories (for the website filters)
CATEGORIES = {
    'Interface': ['house', 'house-chimney', 'magnifying-glass', 'bars', 'bars-staggered', 'xmark', 'check', 'plus', 'minus',
                  'gear', 'sliders', 'filter', 'ellipsis', 'ellipsis-vertical', 'list', 'table-cells-large', 'expand',
                  'compress', 'toggle-on', 'toggle-off', 'arrow-pointer', 'spinner', 'square-check', 'square-plus',
                  'circle', 'square', 'sort', 'eye', 'eye-slash', 'star', 'star-half-stroke', 'heart', 'bookmark',
                  'link', 'trash', 'pen', 'pen-to-square', 'copy', 'clipboard', 'floppy-disk', 'print', 'download',
                  'upload', 'share-nodes', 'paperclip', 'thumbtack', 'scissors', 'hashtag', 'at', 'bell', 'bell-slash',
                  'power-off', 'circle-half-stroke'],
    'Arrows': ['chevron-up', 'chevron-down', 'chevron-left', 'chevron-right', 'arrow-up', 'arrow-down', 'arrow-left',
               'arrow-right', 'arrow-up-right-from-square', 'right-from-bracket', 'right-to-bracket', 'arrows-rotate',
               'rotate-right', 'arrow-right-arrow-left'],
    'Alerts & Status': ['circle-info', 'circle-question', 'circle-exclamation', 'circle-check', 'circle-xmark',
                        'circle-plus', 'circle-minus', 'triangle-exclamation', 'shield', 'shield-check', 'lock',
                        'unlock', 'key', 'fingerprint'],
    'Users': ['user', 'users', 'user-plus', 'user-minus', 'user-check', 'user-xmark', 'circle-user', 'id-card',
              'face-smile', 'thumbs-up', 'thumbs-down'],
    'Communication': ['envelope', 'envelope-open', 'phone', 'comment', 'comments', 'paper-plane', 'inbox', 'bullhorn',
                      'newspaper'],
    'Commerce': ['cart-shopping', 'bag-shopping', 'credit-card', 'wallet', 'money-bill', 'receipt', 'dollar-sign',
                 'store', 'tag', 'gift', 'truck', 'qrcode'],
    'Files & Data': ['folder', 'folder-open', 'file', 'file-lines', 'database', 'server', 'cloud', 'cloud-arrow-up',
                     'cloud-arrow-down', 'chart-bar', 'chart-line', 'chart-pie', 'book', 'book-open', 'cube'],
    'Media': ['image', 'camera', 'video', 'play', 'pause', 'stop', 'circle-play', 'music', 'headphones', 'microphone',
              'volume-high', 'volume-low', 'volume-xmark', 'palette'],
    'Devices & Tech': ['laptop', 'mobile', 'desktop', 'wifi', 'battery-full', 'battery-half', 'code', 'terminal', 'bug',
                       'cookie'],
    'Time & Places': ['calendar', 'clock', 'stopwatch', 'hourglass', 'location-dot', 'location-crosshairs', 'map',
                      'globe', 'compass', 'flag'],
    'Objects & Misc': ['briefcase', 'building', 'graduation-cap', 'lightbulb', 'trophy', 'crown', 'rocket', 'fire',
                       'bolt', 'sun', 'moon'],
}


# ---------------------------------------------------------------- batch files
# Each file in tools/batches/ adds more icons with `from icon_designs import *`.
import importlib as _importlib
_BATCH_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'batches')
if _BATCH_DIR not in sys.path:
    sys.path.insert(0, _BATCH_DIR)
for _f in sorted(os.listdir(_BATCH_DIR)):
    if _f.endswith('.py') and not _f.startswith('_'):
        _importlib.import_module(_f[:-3])

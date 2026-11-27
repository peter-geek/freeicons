"""Phase 2 - batch 22: Design & Shapes."""
from icon_designs import *
from p2_13_ui_misc import mod, scaled
from p2_19_weather import drop_poly


def ngon(n, r=10, cx=12, cy=12.4, start=-90):
    return P([pt(cx, cy, r, start + i * 360 / n) for i in range(n)])


def sparkle_poly(cx=12, cy=12, r=10, k=1.6):
    t = [(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)]
    q = [(cx + k, cy - k), (cx + k, cy + k), (cx - k, cy + k), (cx - k, cy - k)]
    parts = []
    for i in range(4):
        a, bb, cc = t[i], q[i], t[(i + 1) % 4]
        parts.append(bez(a, bb, bb, cc))
    return P(*parts)


def cube_parts(cx, cy, s):
    hexa = P([pt(cx, cy, s, -90 + i * 60) for i in range(6)])
    inner = [L((cx, cy), pt(cx, cy, s, 210)), L((cx, cy), pt(cx, cy, s, -30)), L((cx, cy), pt(cx, cy, s, 90))]
    return hexa, inner


# ---- basic shapes ---------------------------------------------------------------------------------------------
@icon('triangle')
def _(): return b(P((12, 3), (21.5, 20), (2.5, 20)))

@icon('pentagon')
def _(): return b(ngon(5))

@icon('hexagon')
def _(): return b(ngon(6, 10, 12, 12))

@icon('heptagon')
def _(): return b(ngon(7))

@icon('diamond')
def _(): return b(P((12, 2), (22, 12), (12, 22), (2, 12)))

@icon('diamond-turn-right')
def _(): return cat(b(P((12, 2), (22, 12), (12, 22), (2, 12))),
                    c(L((9, 15.5), (9, 12.6), bez((9, 12.6), (9, 11), (10, 10.2), (11.6, 10.2)), (14.4, 10.2))), c(head((15.2, 10.2), 0, 2.2)))

@icon('rectangle-horizontal')
def _(): return b(R(2, 6, 20, 12, 2))

@icon('rectangle-vertical')
def _(): return b(R(6, 2, 12, 20, 2))

@icon('rectangle-xmark')
def _(): return cat(b(R(2, 4, 20, 16, 2)), c(L((9, 9), (15, 15)), L((15, 9), (9, 15))))

@icon('rectangle-list')
def _(): return cat(b(R(2, 4, 20, 16, 2)), dc(6.4, 8.6, 1, fixed=True), dc(6.4, 12, 1, fixed=True), dc(6.4, 15.4, 1, fixed=True),
                    c(L((9.4, 8.6), (17.6, 8.6)), L((9.4, 12), (17.6, 12)), L((9.4, 15.4), (17.6, 15.4))))

@icon('rectangle-ad')
def _():
    tw = text_width('AD', 1.0)
    return cat(b(R(2, 4.5, 20, 15, 2)), w(text_geom('AD', 12 - tw / 2, 9.8, 1.0)))

@icon('slash')
def _(): return l(L((3, 3), (21, 21)))

@icon('circle-dot')
def _(): return cat(l(C(12, 12, 9.5).boundary), kf(C(12, 12, 4)))

@icon('circle-dashed')
def _(): return l(*[L(arc(12, 12, 9.5, a, a + 18)) for a in range(-81, 279, 30)])

@icon('square-dashed')
def _():
    corners = [L((3, 7.5), (3, 3), (7.5, 3)), L((16.5, 3), (21, 3), (21, 7.5)), L((21, 16.5), (21, 21), (16.5, 21)), L((7.5, 21), (3, 21), (3, 16.5))]
    mids = [L((10.5, 3), (13.5, 3)), L((21, 10.5), (21, 13.5)), L((10.5, 21), (13.5, 21)), L((3, 10.5), (3, 13.5))]
    return l(*corners, *mids)

@icon('burst')
def _(): return b(P([pt(12, 12, 10 if i % 2 == 0 else 7, -90 + i * 15) for i in range(24)]))

@icon('splotch')
def _():
    pts_ = []
    for i in range(72):
        a = math.radians(i * 5)
        r = 8.2 + 1.4 * math.sin(5 * a + 0.6) + 0.6 * math.sin(3 * a)
        pts_.append((12 + r * math.cos(a), 12 + r * math.sin(a)))
    return b(P(pts_))

@icon('spiral')
def _():
    pts_ = []
    for i in range(181):
        t = i / 180
        ang = t * 2.4 * 2 * math.pi
        r = 0.6 + 9 * t
        pts_.append((12 + r * math.cos(ang), 12 + r * math.sin(ang)))
    return l(L(pts_))

@icon('wave-square')
def _(): return l(L((1.5, 12), (4.5, 12), (4.5, 6), (9, 6), (9, 18), (15, 18), (15, 6), (19.5, 6), (19.5, 12), (22.5, 12)))

@icon('triangle-circle-square')
def _(): return cat(b(P((12, 2), (17.4, 10.6), (6.6, 10.6))), ks(C(7, 17, 4.4)), ks(R(13.4, 12.8, 8.2, 8.2, 1)))


# ---- 3D shapes ----------------------------------------------------------------------------------------------------
@icon('cone')
def _(): return cat(b(P((12, 2.5), (20, 18.5), arc(12, 18.5, 8, 0, 180, 3))), c(L(arc(12, 18.5, 8, 180, 360, 3))))

@icon('cylinder')
def _():
    top = E(12, 5.5, 8, 3)
    return cat(b(U(R(4, 5.5, 16, 13), top, E(12, 18.5, 8, 3))), c(top.boundary))

@icon('sphere')
def _(): return cat(b(C(12, 12, 9.5)), c(L(arc(12, 12, 9.5, 0, 180, 3.2)), L(arc(12, 12, 3.8, -90, 90, 9.5))))

@icon('pyramid')
def _(): return cat(b(P((12, 2.5), (21.5, 16.5), (13.5, 21.5), (2.5, 16))), c(L((12, 2.5), (13.5, 21.5))))

@icon('cubes')
def _():
    out = []
    for i, (cx, cy) in enumerate(((12, 6.8), (7.4, 15.6), (16.6, 15.6))):
        hexa, inner = cube_parts(cx, cy, 5.2)
        out += (b(hexa) if i == 0 else ks(hexa)) + c(*inner)
    return out


# ---- groups & layers ------------------------------------------------------------------------------------------------
@icon('layer-group')
def _(): return cat(b(P((12, 2.5), (21.5, 7.5), (12, 12.5), (2.5, 7.5))),
                    l(L((2.5, 12), (12, 17), (21.5, 12)), L((2.5, 16.5), (12, 21.5), (21.5, 16.5))))

@icon('object-group')
def _():
    handles = [R(x, y, 3.6, 3.6, 0.6) for x in (1.6, 18.8) for y in (1.6, 18.8)]
    return cat(l(L((5.2, 3.4), (18.8, 3.4)), L((5.2, 20.6), (18.8, 20.6)), L((3.4, 5.2), (3.4, 18.8)), L((20.6, 5.2), (20.6, 18.8))),
               ks(*handles), b(R(6.8, 6.8, 6.8, 6, 1)), ks(R(10.4, 10.8, 6.8, 6.4, 1)))

@icon('object-ungroup')
def _(): return cat(b(R(2.5, 2.5, 11, 9, 1.2)), ks(R(10.5, 12.5, 11, 9, 1.2)))

@icon('vector-polygon')
def _():
    vs = [(4, 4), (20, 6.4), (18, 20), (4.4, 18)]
    edges = [L(vs[i], vs[(i + 1) % 4]) for i in range(4)]
    return cat(l(*edges), *[k(R(x - 1.6, y - 1.6, 3.2, 3.2, 0.5)) for x, y in vs])

@icon('bezier-curve')
def _(): return cat(l(L(bez((4.5, 19), (4.8, 3.4), (19.2, 3.4), (19.5, 19)))), l(L((2.6, 7.4), (9.4, 7.4)), L((14.6, 7.4), (21.4, 7.4))),
                    k(R(9.6, 5, 4.8, 4.8, 0.8)), k(R(2.2, 16.8, 4.6, 4.6, 0.8)), k(R(17.2, 16.8, 4.6, 4.6, 0.8)), d(2.4, 7.4, 1.4), d(21.6, 7.4, 1.4))

@icon('hexagon-nodes')
def _():
    vs = [pt(12, 12, 9.6, -90 + i * 60) for i in range(6)]
    return cat(l(*[L(vs[i], vs[(i + 1) % 6]) for i in range(6)]), *[k(C(x, y, 1.7)) for x, y in vs])

@icon('hexagon-nodes-bolt')
def _(): return cat(scaled(ICONS['hexagon-nodes'](), 0.8, 10, 10), mod('bolt'))

@icon('crop')
def _(): return l(L((6, 2.5), (6, 18), (21.5, 18)), L((2.5, 6), (18, 6), (18, 21.5)), L((20.5, 3.5), (9.5, 14.5)))

@icon('crop-simple')
def _(): return l(L((6, 2.5), (6, 18), (21.5, 18)), L((2.5, 6), (18, 6), (18, 21.5)))

@icon('frame')
def _(): return l(L((7, 2), (7, 22)), L((17, 2), (17, 22)), L((2, 7), (22, 7)), L((2, 17), (22, 17)))

@icon('flip-horizontal')
def _(): return cat(b(P((8, 5), (8, 19), (2, 19))), l(P((16, 5), (16, 19), (22, 19)).boundary),
                    l(*[L((12, y), (12, y + 2)) for y in (2, 6, 10, 14, 18)]))

@icon('flip-vertical')
def _(): return rot(ICONS['flip-horizontal'](), 90)


# ---- colour & paint -------------------------------------------------------------------------------------------------
@icon('opacity')
def _():
    dp = drop_poly()
    return cat(l(dp.boundary), f(dp.intersection(box(0, 13.5, 24, 24))))

@icon('blend')
def _():
    a_, b_ = C(8.8, 12, 6.6), C(15.2, 12, 6.6)
    return cat(l(a_.boundary, b_.boundary), f(a_.intersection(b_)))

@icon('fill')
def _():
    bucket = affinity.rotate(R(4.5, 8.5, 11, 10, 1.5), -40, origin=(10, 13.5))
    return cat(b(bucket), l(L(bez((7, 9.5), (6.2, 4.5), (11, 2.6), (13, 6.4)))))

@icon('fill-drip')
def _():
    drop = U(C(19.5, 19.2, 2), P((17.6, 18.6), (19.5, 15.2), (21.4, 18.6)))
    return cat(ICONS['fill'](), k(drop))

@icon('eye-dropper-empty')
def _():
    parts = cat(ks(R(9.6, 1.6, 4.8, 6, 2.4)), ks(R(8, 7.6, 8, 2.4, 0.8)),
                b(U(R(10.3, 10, 3.4, 9.5, 0.8), P((10.3, 19.4), (13.7, 19.4), (12, 22.6)))))
    return rot(parts, 45)

@icon('paint-brush')
def _(): return cat(l(L((20.8, 3.2), (13.6, 10.4))), ks(affinity.rotate(R(10.4, 9.2, 5.2, 3, 0.6), -45, origin=(13, 10.7))),
                    b(P((10.3, 11.7), (12.3, 13.7), bez((12.3, 13.7), (12.6, 17.6), (9, 20.6), (2.8, 21.2)),
                        bez((2.8, 21.2), (3.2, 15.4), (6.4, 11.6), (10.3, 11.7)))))

@icon('brush')
def _(): return cat(b(R(5, 2.5, 14, 9.5, 2)), c(L((9.6, 2.5), (9.6, 7)), L((14.4, 2.5), (14.4, 7))),
                    ks(R(7, 12, 10, 3, 0.6)), ks(R(10.4, 15, 3.2, 7, 1.6)))

@icon('paint-roller')
def _(): return cat(b(R(2.5, 2.5, 15.5, 6.5, 1.5)), l(L((18, 5.75), (20.8, 5.75), (20.8, 11.4), (12, 11.4), (12, 14.2))), ks(R(10.4, 14.2, 3.2, 7.8, 1.2)))

@icon('swatchbook')
def _():
    card = R(3, 2.5, 7, 18.5, 1.5)
    piv = (6.5, 18.6)
    back = affinity.rotate(card, 62, origin=piv)
    mid = affinity.rotate(card, 31, origin=piv)
    return cat(b(back), k(mid), k(card), dc(6.5, 18, 1, fixed=True))

@icon('lasso')
def _(): return cat(l(E(12, 8.8, 9.2, 6).boundary), l(L(bez((7.4, 14), (6, 17), (9, 18.8), (7, 22)))), d(7.6, 14.4, 1.3))

@icon('spray-can-sparkles')
def _(): return cat(b(R(4.5, 9.5, 9, 12, 2)), ks(R(6.5, 5.5, 5, 4, 1)), ks(R(8, 3, 2, 2.5, 0.4)),
                    b(sparkle_poly(18.2, 6.2, 4, 0.7)), b(sparkle_poly(19, 14.4, 2.6, 0.5)))


# ---- sparkles & magic ------------------------------------------------------------------------------------------------
@icon('sparkle')
def _(): return b(sparkle_poly())

@icon('sparkles')
def _(): return cat(b(sparkle_poly(10, 13, 8.5, 1.4)), ks(sparkle_poly(18.6, 5, 3.6, 0.6)), ks(sparkle_poly(19, 17.6, 2.8, 0.5)))

@icon('sun-dim')
def _(): return cat(b(C(12, 12, 4.6)), *[d(*pt(12, 12, 8.4, a), 1.15) for a in range(0, 360, 45)])


def wand(s=1.0, cx=12, cy=12):
    stick = affinity.rotate(R(1.6, 10.7, 19, 2.6, 1.3), -45, origin=(11.1, 12))
    tip = L(pt(11.1, 12, 5.6, -45 + 90), pt(11.1, 12, 5.6, -45 - 90))
    sep = affinity.translate(affinity.rotate(L((0, -1.6), (0, 1.6)), -45, origin=(0, 0)), *pt(11.1, 12, 5.8, -45))
    return scaled(cat(b(stick), c(sep)), s, cx, cy)


@icon('wand-magic')
def _(): return wand()

@icon('wand-magic-sparkles')
def _(): return cat(wand(0.86, 10.6, 13.4), b(sparkle_poly(17.2, 4.6, 3.4, 0.6)), ks(sparkle_poly(5, 5, 2.6, 0.5)), ks(sparkle_poly(20, 13, 2.4, 0.45)))

@icon('wand-sparkles')
def _(): return cat(wand(0.86, 10.6, 13.4), b(sparkle_poly(18.4, 5.6, 4.2, 0.75)))

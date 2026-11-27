"""Phase 2 - batch 20: Home & Living (house variants, furniture, bathroom, kitchen, clothing, windows)."""
from icon_designs import *
from p1_10_files import mod_lock
from p2_13_ui_misc import mod, scaled
from p2_17_transport import waves
from p1_01_interface import base

SLASH = L((3, 3), (21, 21))


def house_poly():
    return P((3.5, 10.5), (12, 3.5), (20.5, 10.5), (20.5, 20.5), (3.5, 20.5))


def chimney():
    return l(L((16.5, 7), (16.5, 3.5), (18.5, 3.5), (18.5, 8.5)))


def door():
    return cat(o(L((10, 20.5), (10, 15), (14, 15), (14, 20.5))), h(R(10, 15, 4, 8, 0.5)))


def house_with(*inner, chim=False):
    return cat(b(house_poly()), chimney() if chim else [], *inner)


def house_small():
    return scaled(cat(b(house_poly()), door()), 0.8, 10, 10.5)


def arrow_mod(cx=17.5, cy=17.5, r=4.4):
    s = r * 0.48
    return cat(k(C(cx, cy, r)), c(L((cx - s, cy), (cx + s, cy)), L((cx + s * 0.1, cy - s * 0.8), (cx + s, cy), (cx + s * 0.1, cy + s * 0.8))))


def cross(cx, cy, s=2.6):
    return c(L((cx, cy - s), (cx, cy + s)), L((cx - s, cy), (cx + s, cy)))


def mini_flag(x, y, s=1.0):
    pole = L((x, y), (x, y - 8 * s))
    cloth = P((x, y - 8 * s), (x + 5.5 * s, y - 6.6 * s), (x, y - 5 * s))
    return cat(l(pole), b(cloth))


def mini_heart(cx, cy, s):
    return affinity.translate(affinity.scale(base('heart')[0][1], s, s, origin=(12, 12)), cx - 12, cy - 12)


# ---- house variants ----------------------------------------------------------------------------------------
@icon('house-plus')
def _(): return cat(house_small(), mod('plus'))

@icon('house-lock')
def _(): return cat(house_small(), mod_lock())

@icon('house-circle-check')
def _(): return cat(house_small(), mod('check'))

@icon('house-circle-xmark')
def _(): return cat(house_small(), mod('xmark'))

@icon('house-circle-exclamation')
def _(): return cat(house_small(), mod('alert'))

@icon('house-medical')
def _(): return house_with(cross(12, 14.6))


def house_medical_small():
    return scaled(house_with(cross(11.4, 13.6, 2.3)), 0.8, 10, 10.5)


@icon('house-medical-circle-check')
def _(): return cat(house_medical_small(), mod('check'))

@icon('house-medical-circle-xmark')
def _(): return cat(house_medical_small(), mod('xmark'))

@icon('house-medical-circle-exclamation')
def _(): return cat(house_medical_small(), mod('alert'))

@icon('house-medical-flag')
def _(): return cat(scaled(house_with(cross(12, 14.6)), 0.8, 9.5, 12.5), mini_flag(18.5, 11, 1.0))

@icon('house-flag')
def _(): return cat(scaled(cat(b(house_poly()), door()), 0.8, 9.5, 12.5), mini_flag(18.5, 11, 1.0))

@icon('house-heart')
def _():
    hh = mini_heart(12, 14.8, 0.36)
    return house_with(o(hh), h(hh))

@icon('house-user')
def _():
    head = C(12, 11.6, 2)
    body = P((8, 20.5), bez((8, 20.5), (8, 17), (9.8, 15), (12, 15)), bez((12, 15), (14.2, 15), (16, 17), (16, 20.5)))
    return house_with(o(head, body), h(head, body))

@icon('house-chimney-user')
def _():
    head = C(12, 11.6, 2)
    body = P((8, 20.5), bez((8, 20.5), (8, 17), (9.8, 15), (12, 15)), bez((12, 15), (14.2, 15), (16, 17), (16, 20.5)))
    return house_with(o(head, body), h(head, body), chim=True)

@icon('house-chimney-medical')
def _(): return house_with(cross(12, 14.6), chim=True)

@icon('house-chimney-window')
def _(): return house_with(c(R(9, 11.5, 6, 6, 0.6).boundary, L((12, 11.5), (12, 17.5)), L((9, 14.5), (15, 14.5))), chim=True)

@icon('house-chimney-crack')
def _(): return house_with(door(), c(L((12.4, 5.5), (10.8, 8.6), (13, 10.6), (11.4, 13.4))), chim=True)

@icon('house-crack')
def _(): return house_with(door(), c(L((12.4, 5.5), (10.8, 8.6), (13, 10.6), (11.4, 13.4))))

@icon('house-wifi')
def _(): return house_with(c(L(arc(12, 18.4, 5.4, 230, 310))), dc(12, 17.6, 1.3))

@icon('house-laptop')
def _(): return cat(scaled(cat(b(house_poly()), door()), 0.82, 10, 10.2), k(R(12, 12.5, 9.5, 6.5, 1)), ks(R(10.5, 19.6, 12.5, 2, 0.8)))

@icon('house-signal')
def _(): return cat(scaled(cat(b(house_poly()), door()), 0.75, 9.5, 13.6),
                    l(L(arc(14, 10, 8.5, 270, 360)), L(arc(14, 10, 5, 270, 360))), d(14, 10, 1.3))

@icon('house-fire')
def _():
    flame = affinity.translate(affinity.scale(base('fire')[0][1], 0.46, 0.46, origin=(12, 12)), 5.6, 4.2)
    return cat(scaled(cat(b(house_poly()), door()), 0.82, 10, 10.2), k(flame))

@icon('house-flood-water')
def _(): return cat(scaled(b(house_poly()), 0.72, 12, 8.4), waves(17), waves(21))

@icon('house-flood-water-circle-arrow-right')
def _(): return cat(scaled(b(house_poly()), 0.6, 9.5, 6.8), l(L(bez((2, 15.5), (4, 13.8), (6, 17.2), (8, 15.5)), bez((8, 15.5), (10, 13.8), (11.5, 16.4), (12.5, 15.8))),
                                                          L(bez((2, 19.5), (4, 17.8), (6, 21.2), (8, 19.5)), bez((8, 19.5), (10, 17.8), (11.5, 20.4), (12.5, 19.8)))),
                    arrow_mod())

@icon('house-tsunami')
def _(): return cat(l(L(bez((2.5, 21), (2.5, 10), (7.5, 3.5), (13.5, 4.2)), bez((13.5, 4.2), (10.4, 5.4), (9, 8.6), (10.6, 11)))),
                    scaled(cat(b(house_poly()), door()), 0.5, 17, 15.4), l(L((1.5, 21.5), (22.5, 21.5))))


# ---- furniture & rooms ---------------------------------------------------------------------------------------
@icon('bed')
def _(): return cat(l(L((2.5, 4.5), (2.5, 20.5)), L((21.5, 12.5), (21.5, 20.5))), b(R(2.5, 12.5, 19, 4.5, 1)), ks(R(5, 8.4, 5.4, 3.2, 1.4)))

@icon('mattress-pillow')
def _(): return cat(b(R(2, 9.5, 20, 10, 2)), c(L((2, 14.5), (22, 14.5))), ks(R(4.4, 4, 7, 4.2, 1.8)))

@icon('chair')
def _(): return cat(b(R(5.5, 2.5, 3.2, 11, 1)), ks(R(5.5, 12, 13, 3.2, 1)), l(L((7, 15.2), (7, 21.5)), L((17, 15.2), (17, 21.5))))

@icon('couch')
def _(): return cat(b(R(5, 4.5, 14, 8, 2)), ks(R(2, 9.5, 4, 9.5, 1.5)), ks(R(18, 9.5, 4, 9.5, 1.5)), ks(R(6.6, 13, 10.8, 5.2, 1)),
                    l(L((4, 19), (4, 21)), L((20, 19), (20, 21))))

@icon('sofa')
def _(): return cat(b(U(R(4.5, 5, 15, 10, 2.5), R(2, 10, 5, 9, 2), R(17, 10, 5, 9, 2), R(2, 14, 20, 5, 1.5))),
                    c(L((7, 14), (17, 14))), l(L((4, 19), (4, 21)), L((20, 19), (20, 21))))

@icon('lamp')
def _(): return cat(b(P((7.5, 2.5), (16.5, 2.5), (20, 10.5), (4, 10.5))), l(L((12, 10.5), (12, 19))), ks(R(7, 19, 10, 2.5, 1)))

@icon('lamp-desk')
def _(): return cat(ks(R(2.5, 19, 10, 2.5, 1)), l(L((7.5, 19), (4.8, 12), (10.6, 6.8))),
                    b(P((9.6, 5), (14.2, 2.2), (20.6, 8.4), (16.2, 11.2))), d(4.8, 12, 1.4))

@icon('rug')
def _(): return cat(b(R(5, 3.5, 14, 17, 1)), c(R(7.6, 6.1, 8.8, 11.8, 0.6).boundary),
                    l(*[L((x, 3.5), (x, 1.5)) for x in (7, 10, 14, 17)], *[L((x, 20.5), (x, 22.5)) for x in (7, 10, 14, 17)]))

@icon('stairs')
def _(): return b(P((2, 21.5), (2, 17), (7, 17), (7, 12), (12, 12), (12, 7), (17, 7), (17, 2.5), (22, 2.5), (22, 21.5)))

@icon('door-closed')
def _(): return cat(b(R(5, 2.5, 14, 19, 1)), dc(15.5, 12.5, 1.1), l(L((2, 21.5), (22, 21.5))))

@icon('door-open')
def _(): return cat(l(L((2, 21.5), (22, 21.5)), L((9, 21.5), (9, 2.5), (19, 2.5), (19, 21.5))),
                    b(P((9, 2.5), (14.5, 4.6), (14.5, 19.6), (9, 21.5))), dc(13, 12.4, 0.9, fixed=True))

@icon('elevator')
def _(): return cat(b(R(3, 2.5, 18, 19, 2)), c(L((3, 9), (21, 9)), L((12, 9), (12, 21.5))),
                    c(P((7.6, 7.2), (9.4, 4.6), (11.2, 7.2)).boundary, P((12.8, 4.6), (14.6, 7.2), (16.4, 4.6)).boundary))

@icon('fan')
def _():
    blade = E(12, 6.4, 2.7, 4.8)
    blades = U(blade, affinity.rotate(blade, 120, origin=(12, 12)), affinity.rotate(blade, 240, origin=(12, 12)))
    return cat(b(blades), k(C(12, 12, 2.4)))

@icon('air-vent')
def _(): return cat(b(R(2.5, 3, 19, 8, 1.5)), c(L((5.5, 7), (18.5, 7))),
                    l(*[L(bez((x, 13.5), (x - 1.2, 15.5), (x + 1.2, 17.5), (x, 20.5))) for x in (7.5, 12, 16.5)]))

@icon('thermostat')
def _(): return cat(b(C(12, 12, 9.5)), c(C(12, 12, 5.5).boundary), c(L((12, 12), (15.2, 8.8))), dc(12, 12, 1.2))

@icon('life-ring')
def _(): return cat(b(C(12, 12, 9.5)), o(C(12, 12, 4.6).boundary), h(C(12, 12, 4.6)),
                    c(*[L(pt(12, 12, 4.6, a), pt(12, 12, 9.6, a)) for a in (45, 135, 225, 315)]))


# ---- kitchen & laundry ----------------------------------------------------------------------------------------------
@icon('refrigerator')
def _(): return cat(b(R(5, 2, 14, 20, 2)), c(L((5, 9), (19, 9)), L((8, 4.5), (8, 7)), L((8, 11.5), (8, 15))))

@icon('oven')
def _(): return cat(b(R(3, 2.5, 18, 19, 2)), c(L((3, 7.5), (21, 7.5)), R(6.5, 10.5, 11, 7.5, 1).boundary),
                    dc(7, 5, 0.9, fixed=True), dc(12, 5, 0.9, fixed=True), dc(17, 5, 0.9, fixed=True))

@icon('microwave')
def _(): return cat(b(R(2, 4, 20, 15, 2)), c(R(4.6, 7, 10.8, 9, 1).boundary), dc(18.6, 9, 0.9, fixed=True), dc(18.6, 13, 0.9, fixed=True),
                    ks(R(4, 19, 3, 2, 0.5)), ks(R(17, 19, 3, 2, 0.5)))

@icon('washing-machine')
def _(): return cat(b(R(3, 2, 18, 20, 2)), c(L((3, 6.5), (21, 6.5)), C(12, 14.2, 4.6).boundary),
                    dc(6.4, 4.3, 0.8, fixed=True), dc(9.2, 4.3, 0.8, fixed=True))

@icon('faucet')
def _(): return cat(b(P((3, 8), (15, 8), bez((15, 8), (18.5, 8), (20, 10), (20, 13)), (20, 14.5), (16.5, 14.5), (16.5, 13),
                        bez((16.5, 13), (16.5, 12), (16, 11.5), (15, 11.5)), (3, 11.5))),
                    l(L((9, 8), (9, 4.5)), L((6, 4.5), (12, 4.5))))

@icon('faucet-drip')
def _():
    drop = U(C(18.25, 19.6, 1.6), P((16.7, 19.2), (18.25, 16.6), (19.8, 19.2)))
    return cat(ICONS['faucet'](), k(drop))

@icon('sink')
def _(): return cat(b(P((2.5, 11), (21.5, 11), (19.5, 15.5), bez((19.5, 15.5), (18.5, 17.5), (16, 18), (14, 18)), (10, 18),
                        bez((10, 18), (8, 18), (5.5, 17.5), (4.5, 15.5)))),
                    l(L((12, 11), (12, 4.5), (16, 4.5), (16, 6.5)), L((12, 18), (12, 21.5))))

@icon('pump-soap')
def _(): return cat(b(R(6, 10, 12, 11.5, 2.5)), ks(R(10, 7.2, 4, 2.8, 0.5)), l(L((12, 7.2), (12, 4), (17, 4), (17, 5.6)), L((8.5, 4), (12, 4))))

@icon('soap')
def _(): return cat(b(R(3.5, 12.5, 17, 8.5, 3)), ks(C(8.4, 5.6, 2.3)), ks(C(13.8, 3.6, 1.5)), ks(C(17.2, 7.4, 1.9)))


# ---- bathroom ------------------------------------------------------------------------------------------------------
@icon('bathtub')
def _(): return cat(b(P((2, 11), (22, 11), (22, 13), bez((22, 13), (22, 17), (19, 19), (15.5, 19)), (8.5, 19),
                        bez((8.5, 19), (5, 19), (2, 17), (2, 13)))),
                    l(L((6, 19), (5, 21.5)), L((18, 19), (19, 21.5)), L((5, 11), (5, 5), arc(7, 5, 2, 180, 360), (9, 6.4))))

@icon('shower')
def _(): return cat(l(L((19.5, 21.5), (19.5, 6), bez((19.5, 6), (19.5, 3.4), (17.4, 2.4), (15, 3.6)), (13.6, 4.6))),
                    b(P(arc(12.4, 9.2, 4.4, 180, 360))),
                    d(9.2, 13.4, 1), d(12.4, 14.2, 1), d(15.6, 13.4, 1), d(10.6, 17.4, 1), d(14.2, 17.4, 1))

@icon('toilet')
def _(): return cat(ks(R(4, 2.5, 7.5, 8, 1)),
                    b(P((3, 11), (21, 11), bez((21, 11), (21, 15), (18, 17), (14.5, 17)), (15, 21.5), (8, 21.5), (8.5, 16.8),
                        bez((8.5, 16.8), (5, 16.2), (3, 14), (3, 11)))))

@icon('toilet-paper-blank')
def _():
    end = E(7, 9, 4.5, 6.5)
    body = U(end, R(7, 2.5, 11, 13), R(13, 9, 5, 12.5))
    return cat(b(body), c(end.boundary), o(E(7, 9, 1.5, 2.3).boundary), h(E(7, 9, 1.5, 2.3)))

@icon('toilet-paper-slash')
def _(): return cat(ICONS['toilet-paper-blank'](), cl(SLASH))

@icon('restroom')
def _(): return cat(l(L((12, 2), (12, 22))),
                    b(C(6.5, 4.6, 2)), ks(R(4, 8, 5, 8.5, 1.5)), l(L((5.4, 16.5), (5.4, 21.5)), L((7.6, 16.5), (7.6, 21.5))),
                    b(C(17.5, 4.6, 2)), ks(P((14.2, 17), (16.2, 8), (18.8, 8), (20.8, 17))), l(L((16.4, 17), (16.4, 21.5)), L((18.6, 17), (18.6, 21.5))))


def portable_toilet(s=1.0, cx=12, cy=12):
    return scaled(cat(ks(R(4, 2.5, 16, 3, 1)), b(R(5, 5.5, 14, 16, 1)), c(R(7.6, 8.5, 8.8, 13, 0.6).boundary), dc(14.2, 15, 0.8, fixed=True)), s, cx, cy)


@icon('toilet-portable')
def _(): return portable_toilet()

@icon('toilets-portable')
def _():
    def unit(x):
        return cat(ks(R(x, 2.5, 9.4, 2.8, 0.8)), b(R(x + 0.6, 5.3, 8.2, 16.2, 0.8)), c(R(x + 2.2, 8.2, 5, 13.3, 0.5).boundary))
    return cat(unit(1.8), unit(12.8))


# ---- waste & recycling ----------------------------------------------------------------------------------------------
def trash_can():
    return cat(ks(R(3, 4.5, 18, 2.6, 1)), l(L((9.5, 4.5), (9.5, 2.5), (14.5, 2.5), (14.5, 4.5))),
               b(P((5, 8.5), (19, 8.5), (18, 21.5), (6, 21.5))))


@icon('trash-can')
def _(): return cat(trash_can(), c(L((9.6, 11.5), (9.6, 18.5)), L((14.4, 11.5), (14.4, 18.5))))

@icon('trash-can-arrow-up')
def _(): return cat(trash_can(), c(L((12, 19), (12, 11.6)), L((9.4, 14.2), (12, 11.6), (14.6, 14.2))))

@icon('trash-arrow-up')
def _(): return cat(b(P((5.5, 6.5), (18.5, 6.5), (17.3, 21), (6.7, 21))), l(L((3.5, 6.5), (20.5, 6.5)), L((9, 6.5), (9, 3.5), (15, 3.5), (15, 6.5))),
                    c(L((12, 18.4), (12, 10.6)), L((9.4, 13.2), (12, 10.6), (14.6, 13.2))))

@icon('recycle')
def _():
    t = (12, 3), (21.5, 19.5), (2.5, 19.5)
    def seg(a, bb, f0, f1):
        return ((a[0] + (bb[0] - a[0]) * f0, a[1] + (bb[1] - a[1]) * f0), (a[0] + (bb[0] - a[0]) * f1, a[1] + (bb[1] - a[1]) * f1))
    out = []
    for i in range(3):
        a, bb = t[i], t[(i + 1) % 3]
        p0, p1 = seg(a, bb, 0.16, 0.74)
        ang = math.degrees(math.atan2(bb[1] - a[1], bb[0] - a[0]))
        out += l(L(p0, p1)) + l(head(seg(a, bb, 0, 0.8)[1], ang, 2.6))
    return out


# ---- clothing & accessories -------------------------------------------------------------------------------------------
@icon('t-shirt')
def _(): return b(P((8, 3), bez((8, 3), (9, 5), (15, 5), (16, 3)), (21.5, 6.5), (19.5, 11), (17, 10), (17, 21), (7, 21), (7, 10), (4.5, 11), (2.5, 6.5)))


def vest_poly():
    return P((7, 2.5), (10, 2.5), (12, 7), (14, 2.5), (17, 2.5), (17, 6), bez((17, 6), (17, 9), (20, 10), (20, 12)), (20, 21), (4, 21), (4, 12),
             bez((4, 12), (4, 10), (7, 9), (7, 6)))


@icon('vest')
def _(): return cat(b(vest_poly()), c(L((12, 7), (12, 21))))

@icon('vest-patches')
def _():
    patch = R(6, 13.5, 3.6, 3.6, 0.5)
    badge = C(16, 15.4, 1.9)
    return cat(b(vest_poly()), c(L((12, 7), (12, 21))), o(patch, badge), h(patch, badge))

@icon('socks')
def _(): return cat(b(P((8, 2.5), (15, 2.5), (15, 12.5), (20, 16), bez((20, 16), (22, 17.5), (21, 21.5), (18, 21.5)), (13, 21.5),
                        bez((13, 21.5), (9.5, 21.5), (8, 19.5), (8, 16.5)))), c(L((8, 6.2), (15, 6.2))))

@icon('mitten')
def _(): return cat(b(P((7.5, 21), (6.8, 12.6), bez((6.8, 12.6), (4.4, 11.6), (3.4, 8.6), (4.8, 7)), bez((4.8, 7), (6.2, 5.6), (7.6, 6.8), (8.2, 8.8)),
                        (8.2, 6.4), bez((8.2, 6.4), (8.2, 2), (17.2, 2), (17.2, 6.4)), (17.2, 21))),
                    c(L((7.4, 17.2), (17.2, 17.2))))

@icon('hard-hat')
def _(): return cat(b(P(arc(12, 15.5, 7.5, 180, 360))), ks(R(2, 15.5, 20, 3, 1)), c(L((12, 8), (12, 15.5))))

@icon('hat-cowboy')
def _(): return cat(b(P((7, 13), (8, 5.5), bez((8, 5.5), (10, 6.8), (14, 6.8), (16, 5.5)), (17, 13))),
                    ks(P(bez((2, 11), (4.5, 15), (19.5, 15), (22, 11)), bez((22, 11), (20.5, 18.5), (3.5, 18.5), (2, 11)))))

@icon('hat-cowboy-side')
def _(): return cat(b(P((8.4, 13), (9.6, 5), bez((9.6, 5), (12.4, 6.2), (14, 5.2), (16.2, 5.6)), (16.8, 13))),
                    ks(P(bez((2, 12.5), (6, 15.5), (18, 15.5), (22, 9.5)), bez((22, 9.5), (20.4, 17.8), (6, 18.4), (2, 12.5)))))

@icon('hat-wizard')
def _(): return cat(b(P((6, 18), bez((6, 18), (8, 12), (10, 6), (15.5, 2.5)), bez((15.5, 2.5), (14, 8), (16, 13), (18, 18)))),
                    ks(R(2.5, 18, 19, 3, 1.2)), dc(11.5, 13.2, 1, fixed=True))

@icon('gem')
def _(): return cat(b(P((7, 4), (17, 4), (21, 9), (12, 20.5), (3, 9))), c(L((3, 9), (21, 9)), L((9.4, 4), (8, 9), (12, 20.5)), L((14.6, 4), (16, 9))))

@icon('gem-slash')
def _(): return cat(ICONS['gem'](), cl(SLASH))

@icon('ring')
def _(): return cat(b(C(12, 14.5, 7.5)), o(C(12, 14.5, 5.3).boundary), h(C(12, 14.5, 5.3)),
                    kf(P((8.6, 2.5), (15.4, 2.5), (17, 4.6), (12, 9), (7, 4.6))))

@icon('umbrella-beach')
def _():
    canopy = P(arc(12, 12, 9, 180, 360)).difference(U(C(6, 12, 3), C(12, 12, 3), C(18, 12, 3)))
    canopy = affinity.rotate(canopy, -24, origin=(12, 12))
    top = pt(12, 12, 9, 246)
    return cat(b(canopy), l(L(pt(12, 12, 3.2, 66), (15.6, 20.4)), L((2, 21.5), (22, 21.5))))


# ---- broom & sport ---------------------------------------------------------------------------------------------------
def broom():
    return cat(l(L((20.5, 3.5), (12.6, 11.4))),
               b(P((11, 9.8), (14.2, 13), (9, 21), (3, 15))), c(L((6, 15.6), (9.6, 19.2)), L((8.4, 13.4), (11.4, 16.4))))


@icon('broom')
def _(): return broom()

@icon('quidditch-broom-ball')
def _(): return cat(scaled(broom(), 0.84, 10.4, 10.2), k(C(18.6, 18.6, 3.2)))


# ---- windows (app windows) -----------------------------------------------------------------------------------------
@icon('window-maximize')
def _(): return cat(b(R(3, 3.5, 18, 17, 2)), c(L((3, 8.5), (21, 8.5))))

@icon('window-minimize')
def _(): return l(L((5, 19.5), (19, 19.5)))

@icon('window-restore')
def _(): return cat(l(L((8, 7), (8, 4.5), bez((8, 4.5), (8, 3.5), (8.5, 3), (9.5, 3)), (19.5, 3), bez((19.5, 3), (20.5, 3), (21, 3.5), (21, 4.5)),
                        (21, 14.5), bez((21, 14.5), (21, 15.5), (20.5, 16), (19.5, 16)), (17, 16))),
                    b(R(3, 7.5, 13.5, 13, 1.8)), c(L((3, 11.5), (16.5, 11.5))))

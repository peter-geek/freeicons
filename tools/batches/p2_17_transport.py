"""Phase 2 - batch 17: Maps & Travel, part 1 (vehicles, transport, luggage)."""
from icon_designs import *
from p1_10_files import mod_lock
from p2_13_ui_misc import mod, scaled

SLASH = L((3, 3), (21, 21))


def wheel(x, y, r=2.3):
    return k(C(x, y, r))


# ---- cars --------------------------------------------------------------------------------------------
def car_front():
    return cat(b(P((3, 12.5), (5.2, 6.5), (18.8, 6.5), (21, 12.5), (21, 18), (3, 18))), c(L((4.2, 11.2), (19.8, 11.2))),
               dc(6.8, 14.6, 1.2), dc(17.2, 14.6, 1.2), ks(R(4, 18, 3.6, 3.2, 0.8)), ks(R(16.4, 18, 3.6, 3.2, 0.8)))


@icon('car')
def _(): return car_front()

@icon('car-rear')
def _(): return cat(b(P((3, 12.5), (5.2, 6.5), (18.8, 6.5), (21, 12.5), (21, 18), (3, 18))), c(L((4.2, 11.2), (19.8, 11.2))),
                    c(L((5.6, 14.6), (8.2, 14.6)), L((15.8, 14.6), (18.4, 14.6))), ks(R(4, 18, 3.6, 3.2, 0.8)), ks(R(16.4, 18, 3.6, 3.2, 0.8)))

@icon('car-side')
def _(): return cat(b(P((2, 15.5), (2, 11.8), (6.2, 11), (9.2, 6.5), (16, 6.5), (19.4, 11), (22, 12), (22, 15.5))),
                    c(L((8.2, 11), (18.6, 11)), L((13, 6.5), (13, 11))), wheel(7, 16.5), wheel(17, 16.5))

@icon('taxi')
def _(): return cat(ks(R(9, 2.3, 6, 3, 0.8)), car_front())

@icon('car-burst')
def _():
    burst = [L(pt(5, 5, 1.5, a), pt(5, 5, 4, a)) for a in (200, 250, 300, 340, 160)]
    return cat(scaled(car_front(), 0.8, 13.5, 13.5), l(*burst))

@icon('car-on')
def _(): return cat(scaled(car_front(), 0.78, 12, 14.5), l(L(bez((8, 6.5), (7, 5), (9, 4), (8, 2))), L(bez((12, 6.5), (11, 5), (13, 4), (12, 2))), L(bez((16, 6.5), (15, 5), (17, 4), (16, 2)))))

@icon('car-tunnel')
def _(): return cat(l(L((2, 22), (2, 11), arc(12, 11, 10, 180, 360), (22, 22))), scaled(car_front(), 0.58, 12, 15.5))


# ---- buses, vans, trucks ---------------------------------------------------------------------------------
@icon('bus')
def _(): return cat(b(R(4, 2.5, 16, 16.5, 3)), c(R(6.5, 5.5, 11, 6, 1).boundary), dc(7.6, 15.2, 1.1), dc(16.4, 15.2, 1.1),
                    ks(R(5, 19, 3.5, 2.8, 0.7)), ks(R(15.5, 19, 3.5, 2.8, 0.7)))

@icon('bus-simple')
def _(): return cat(b(R(4, 2.5, 16, 16.5, 3)), c(L((4, 11), (20, 11))), dc(7.6, 15, 1.1), dc(16.4, 15, 1.1),
                    ks(R(5, 19, 3.5, 2.8, 0.7)), ks(R(15.5, 19, 3.5, 2.8, 0.7)))

@icon('bus-side')
def _(): return cat(b(R(2, 5, 20, 12, 2)), c(L((2, 10.5), (22, 10.5)), L((8, 5), (8, 10.5)), L((14, 5), (14, 10.5))), wheel(6.5, 17.5), wheel(17.5, 17.5))

@icon('shuttle-van')
def _(): return cat(b(P((2, 6), (15, 6), (19.5, 10.5), (22, 11.5), (22, 16.5), (2, 16.5))), c(L((2, 10.8), (19.2, 10.8)), L((9, 6), (9, 10.8))),
                    wheel(6.5, 17), wheel(17.5, 17))

@icon('truck-pickup')
def _(): return cat(b(P((2, 11), (9, 11), (10.5, 6.5), (16, 6.5), (18, 11), (22, 11.5), (22, 16.5), (2, 16.5))), c(L((13, 6.5), (13, 11))),
                    wheel(6.5, 17), wheel(17.5, 17))

@icon('caravan')
def _(): return cat(b(R(2, 5, 17, 12, 2)), c(R(5, 8, 5.5, 4, 0.8).boundary), c(L((13.5, 17), (13.5, 9), (16.5, 9), (16.5, 17))),
                    l(L((19, 15), (22, 15))), wheel(8, 17.5))


# ---- two wheels -----------------------------------------------------------------------------------------------
@icon('bicycle')
def _(): return l(C(5.8, 15.5, 4).boundary, C(18.2, 15.5, 4).boundary,
                  L((5.8, 15.5), (10, 8.5), (15.5, 8.5), (18.2, 15.5)), L((10, 8.5), (12.6, 15.5), (5.8, 15.5)), L((12.6, 15.5), (15.5, 8.5)),
                  L((8.4, 6), (11.4, 6)), L((10, 6), (10, 8.5)), L((15.5, 8.5), (14.8, 5.5), (17.5, 5.5)))

@icon('motorcycle')
def _(): return cat(l(C(5, 16, 3.6).boundary, C(19, 16, 3.6).boundary, L((5, 16), (9, 12)), L((16.5, 12), (19, 16)), L((16, 9), (17.3, 5.5), (19.5, 5.5))),
                    b(P((8, 12), (11, 9), (16, 9), (18, 12), (13, 15), (9, 15))))

@icon('scooter')
def _(): return cat(l(L((4.5, 18), (17, 18), (18.8, 4.5), (21.5, 4.5))), wheel(5, 18.2), wheel(18.5, 18.2))


# ---- rail ------------------------------------------------------------------------------------------------------
def legs():
    return l(L((8, 18.5), (5.5, 21.5)), L((16, 18.5), (18.5, 21.5)))


@icon('train')
def _(): return cat(b(R(5, 2.5, 14, 16, 3.5)), c(R(7.5, 5.5, 9, 5, 1).boundary), dc(8.6, 14.6, 1.1), dc(15.4, 14.6, 1.1), legs())

@icon('train-subway')
def _(): return cat(b(R(5, 2.5, 14, 16, 2)), c(R(7.2, 5, 4.3, 5.5, 0.6).boundary, R(12.5, 5, 4.3, 5.5, 0.6).boundary),
                    dc(8.6, 14.6, 1.1), dc(15.4, 14.6, 1.1), legs())

@icon('train-tram')
def _(): return cat(l(L((8, 1.8), (12, 4.8), (16, 1.8))), b(R(5, 4.8, 14, 13.7, 2.5)), c(R(7.5, 7.5, 9, 4.5, 1).boundary),
                    dc(8.6, 15, 1.1), dc(15.4, 15, 1.1), legs())

@icon('cable-car')
def _(): return cat(l(L((2, 4.5), (22, 2)), L((12, 3.3), (12, 7))), b(R(5, 7, 14, 13.5, 2.5)), c(L((5, 12.5), (19, 12.5)), L((12, 7), (12, 12.5))))


# ---- air ----------------------------------------------------------------------------------------------------------
def plane_shape():
    body = LineString([(3.2, 12), (20.6, 12)]).buffer(1.7, quad_segs=12)
    wing = P((9.2, 12), (13.6, 12), (8.6, 3.2), (6.4, 3.2))
    tail = P((3, 12), (6, 12), (4, 7.2), (2.4, 7.2))
    return U(body, wing, affinity.scale(wing, 1, -1, origin=(12, 12)), tail, affinity.scale(tail, 1, -1, origin=(12, 12)))


@icon('plane')
def _(): return b(plane_shape())

@icon('plane-up')
def _(): return rot(ICONS['plane'](), -90)

@icon('plane-departure')
def _(): return cat(b(affinity.translate(affinity.scale(affinity.rotate(plane_shape(), -22, origin=(12, 12)), 0.8, 0.8, origin=(12, 12)), 0, -2.2)), l(L((2.5, 21.5), (21.5, 21.5))))

@icon('plane-arrival')
def _(): return cat(b(affinity.translate(affinity.scale(affinity.rotate(plane_shape(), 22, origin=(12, 12)), 0.8, 0.8, origin=(12, 12)), 0, -2.2)), l(L((2.5, 21.5), (21.5, 21.5))))

@icon('plane-slash')
def _(): return cat(ICONS['plane'](), cl(SLASH))


def plane_small():
    return scaled(ICONS['plane'](), 0.8, 10, 10)


ICONS['plane-lock'] = lambda: cat(plane_small(), mod_lock())
ICONS['plane-circle-check'] = lambda: cat(plane_small(), mod('check'))
ICONS['plane-circle-xmark'] = lambda: cat(plane_small(), mod('xmark'))
ICONS['plane-circle-exclamation'] = lambda: cat(plane_small(), mod('alert'))

@icon('helicopter')
def _(): return cat(l(L((3, 4.5), (19, 4.5)), L((11, 4.5), (11, 7))),
                    b(U(E(10.5, 11.5, 6, 4.3), P((15.5, 10.2), (22, 8.6), (22, 11), (15.5, 13)))),
                    c(L(arc(10.5, 11.5, 3.2, 180, 270), (10.5, 8.3))),
                    l(L((5.5, 19.5), (17, 19.5)), L((8, 15.6), (8, 19.5)), L((13.5, 15.6), (13.5, 19.5))))

@icon('helicopter-symbol')
def _(): return cat(b(C(12, 12, 9.5)), c(L((8.5, 7.5), (8.5, 16.5)), L((15.5, 7.5), (15.5, 16.5)), L((8.5, 12), (15.5, 12))))


# ---- water --------------------------------------------------------------------------------------------------------
def waves(y):
    return l(L(bez((2, y), (4.5, y - 1.8), (7, y + 1.8), (9.5, y)), bez((9.5, y), (12, y - 1.8), (14.5, y + 1.8), (17, y)),
               bez((17, y), (19, y - 1.4), (20.5, y + 1), (22, y))))


@icon('ship')
def _(): return cat(ks(R(10, 2.5, 4, 4, 0.6)), ks(R(6.5, 7.5, 11, 5.5, 1)), b(P((2, 13.5), (22, 13.5), (19, 20.5), (5, 20.5))))

@icon('ferry')
def _(): return cat(ks(R(6.5, 3, 11, 5, 1)), b(P((2.5, 9.5), (21.5, 9.5), (19, 16.5), (5, 16.5))), c(L((8, 12.5), (10, 12.5)), L((14, 12.5), (16, 12.5))), waves(20.5))

@icon('sailboat')
def _(): return cat(l(L((12, 2.5), (12, 16))), b(P((11, 3.5), (11, 14), (3.5, 14))), ks(P((13.2, 5.5), (13.2, 14), (19.8, 14))),
                    ks(P((3, 16.5), (21, 16.5), (18.5, 20.5), (5.5, 20.5))))


def anchor_():
    return cat(l(C(12, 4.8, 2.2).boundary, L((12, 7), (12, 20.5)), L((8, 10), (16, 10)), L(arc(12, 12.5, 8, 25, 155))),
               l(L((2.8, 13.4), (4.8, 15.8), (7.2, 14.4)), L((21.2, 13.4), (19.2, 15.8), (16.8, 14.4))))


@icon('anchor')
def _(): return anchor_()


def anchor_small():
    return scaled(anchor_(), 0.8, 10, 10)


ICONS['anchor-lock'] = lambda: cat(anchor_small(), mod_lock())
ICONS['anchor-circle-check'] = lambda: cat(anchor_small(), mod('check'))
ICONS['anchor-circle-xmark'] = lambda: cat(anchor_small(), mod('xmark'))
ICONS['anchor-circle-exclamation'] = lambda: cat(anchor_small(), mod('alert'))


# ---- stations & luggage --------------------------------------------------------------------------------------------
def pump_body():
    return cat(b(R(3, 3, 11, 18, 2)), l(L((14, 9), (17, 9), (17, 17), (19.5, 17), (19.5, 7.5), (17.8, 5))), l(L((1.5, 21.5), (15.5, 21.5))))


@icon('gas-pump')
def _(): return cat(pump_body(), c(R(5.5, 5.5, 6, 4.5, 0.8).boundary))

@icon('charging-station')
def _(): return cat(pump_body(), c(P((9.4, 6), (6.2, 12.3), (8.6, 12.3), (7.6, 17), (11, 10.5), (8.6, 10.5)).boundary))

@icon('traffic-light')
def _(): return cat(b(R(7, 2, 10, 20, 3)), c(C(12, 6.6, 1.8).boundary, C(12, 12, 1.8).boundary, C(12, 17.4, 1.8).boundary))

@icon('suitcase')
def _(): return cat(l(L((8.5, 7), (8.5, 4), (15.5, 4), (15.5, 7))), b(R(2.5, 7, 19, 13.5, 2)), c(L((7, 7), (7, 20.5)), L((17, 7), (17, 20.5))))

@icon('suitcase-medical')
def _(): return cat(l(L((8.5, 7), (8.5, 4), (15.5, 4), (15.5, 7))), b(R(2.5, 7, 19, 13.5, 2)), c(L((12, 10.5), (12, 17)), L((8.75, 13.75), (15.25, 13.75))))

@icon('suitcase-rolling')
def _(): return cat(l(L((9.5, 6), (9.5, 2.5), (14.5, 2.5), (14.5, 6))), b(R(5, 6, 14, 13.5, 2)), c(L((9.5, 9), (9.5, 16.5)), L((14.5, 9), (14.5, 16.5))),
                    k(C(8.5, 21, 1.3)), k(C(15.5, 21, 1.3)))

@icon('passport')
def _(): return cat(b(R(4.5, 2.5, 15, 19, 2)), c(C(12, 10.5, 3.6).boundary, L((8.4, 10.5), (15.6, 10.5))), c(L((8.5, 17), (15.5, 17))))


# generated names for tools/compare.py:
# @icon('plane-lock') @icon('plane-circle-check') @icon('plane-circle-xmark') @icon('plane-circle-exclamation')
# @icon('anchor-lock') @icon('anchor-circle-check') @icon('anchor-circle-xmark') @icon('anchor-circle-exclamation')

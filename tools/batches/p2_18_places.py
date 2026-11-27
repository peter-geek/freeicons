"""Phase 2 - batch 18: Maps & Travel, part 2 (places, pins, roads, bridges, tents, trees, earth)."""
from icon_designs import *
from p1_10_files import mod_lock
from p2_13_ui_misc import mod, scaled
from p2_17_transport import waves

SLASH = L((3, 3), (21, 21))


def pin_poly():
    return P((12, 21.5), bez((12, 21.5), (7, 15.5), (4.5, 12.3), (4.5, 9.5)),
             bez((4.5, 9.5), (4.5, 5.4), (7.9, 2.5), (12, 2.5)),
             bez((12, 2.5), (16.1, 2.5), (19.5, 5.4), (19.5, 9.5)),
             bez((19.5, 9.5), (19.5, 12.3), (17, 15.5), (12, 21.5)))


def small(elems, s=0.8, cx=10, cy=10):
    return scaled(elems, s, cx, cy)


def badged(base, kind):
    return cat(small(base), mod_lock() if kind == 'lock' else mod(kind))


# ---- pins & navigation ----------------------------------------------------------------------------------
@icon('location-pin')
def _(): return b(pin_poly())

@icon('location-pin-lock')
def _(): return badged(ICONS['location-pin'](), 'lock')

@icon('location-arrow')
def _(): return b(P((20.5, 3.5), (13, 20.5), (11.2, 12.8), (3.5, 11)))


def map_pin():
    return cat(b(C(12, 7.5, 5)), l(L((12, 12.5), (12, 21.5))))


@icon('map-pin')
def _(): return map_pin()

@icon('map-pin-check')
def _(): return cat(small(map_pin()), mod('check'))

@icon('map-pin-plus')
def _(): return cat(small(map_pin()), mod('plus'))

@icon('map-pin-slash')
def _(): return cat(map_pin(), cl(SLASH))


def map_perspective():
    return cat(b(P((2, 21.5), (5, 14), (19, 14), (22, 21.5))), c(L((9, 14), (8, 21.5)), L((15, 14), (16, 21.5))))


def pin_over_map(dot):
    pin = affinity.scale(pin_poly(), 0.62, 0.62, origin=(12, 2.5))
    out = cat(map_perspective(), k(pin))
    if dot:
        out += dc(12, 7.4, 1.5)
    return out


@icon('map-location')
def _(): return pin_over_map(False)

@icon('map-location-dot')
def _(): return pin_over_map(True)

@icon('route')
def _(): return cat(k(C(5.5, 18.5, 2.6)), k(C(18.5, 5.5, 2.6)),
                    l(L((8.1, 18.5), (15.5, 18.5), bez((15.5, 18.5), (19.5, 18.5), (19.5, 12), (15.5, 12)), (8.5, 12),
                        bez((8.5, 12), (4.5, 12), (4.5, 5.5), (8.5, 5.5)), (15.9, 5.5))))

@icon('compass-rose')
def _():
    star = P([pt(12, 12, 10 if i % 2 == 0 else 2.8, -90 + i * 45) for i in range(8)])
    return cat(b(star), dc(12, 12, 1.3))

@icon('signs-post')
def _(): return cat(l(L((12, 2), (12, 4.5)), L((12, 9.5), (12, 11.5)), L((12, 16.5), (12, 21.5))),
                    b(P((4, 4.5), (17.5, 4.5), (20.5, 7), (17.5, 9.5), (4, 9.5))),
                    ks(P((20, 11.5), (6.5, 11.5), (3.5, 14), (6.5, 16.5), (20, 16.5))))

@icon('milestone')
def _(): return cat(l(L((9, 2), (9, 4)), L((9, 13), (9, 21.5))), b(P((3.5, 4), (16.5, 4), (20.5, 8.5), (16.5, 13), (3.5, 13))))

@icon('square-parking')
def _(): return cat(b(R(3, 3, 18, 18, 3.5)), c(L((9.5, 17), (9.5, 7), (12.8, 7)), L(arc(12.8, 9.8, 2.8, -90, 90)), L((12.8, 12.6), (9.5, 12.6))))


# ---- globes & earth ------------------------------------------------------------------------------------------
def globe_small():
    return small(ICONS['globe']())


@icon('globe-lock')
def _(): return cat(globe_small(), mod_lock())

@icon('globe-pin')
def _():
    pin = affinity.translate(affinity.scale(pin_poly(), 0.42, 0.42, origin=(12, 12)), 5.5, 4.6)
    return cat(globe_small(), k(pin), dc(17.5, 14.6, 0.9, fixed=True))


def earth(*lands):
    disc = C(12, 12, 7.9)
    shapes = [g.intersection(disc) for g in lands]
    return cat(l(C(12, 12, 9.5).boundary), kf(*shapes))


@icon('earth-americas')
def _(): return earth(P((4.5, 6), (9, 3.8), (13, 4.8), (12.6, 8.4), (10.4, 10.6), (8.6, 10), (7.6, 12.2), (5.4, 10.6), (3.5, 8.5)),
                      P((11, 12.6), (14.4, 12.4), (16.2, 14.6), (14.6, 18), (12.8, 21.5), (12, 17.2), (10.4, 14.6)))

@icon('earth-europe')
def _(): return earth(P((6, 9), (8.5, 5), (11, 3.5), (13.5, 4.5), (13, 7), (16.5, 6.5), (19, 9.5), (16.5, 12), (14, 11.8), (13.8, 14),
                        (12, 12.6), (10, 13.6), (8.6, 12), (6.5, 11.5)),
                      P((6, 16.6), (11, 15.6), (17, 16), (18.5, 19.5), (12, 22), (6, 20)))

@icon('earth-africa')
def _(): return earth(P((6.6, 7), (11, 5.2), (15.8, 6.2), (17.8, 9.8), (15.6, 12.4), (14.2, 17.4), (12, 19.4), (10.8, 14.6),
                        (7.8, 12.6), (6, 10)))

@icon('earth-asia')
def _(): return earth(P((5.6, 7), (10, 4.4), (16, 3.8), (19.8, 7.4), (19.2, 11), (16, 12.6), (15, 15.2), (12.6, 13), (10, 14.2), (7.8, 11)),
                      P((14, 16.6), (18, 15.8), (18.8, 18.6), (15.4, 19.8)))

@icon('earth-oceania')
def _(): return earth(P((5.4, 10), (9.6, 8.4), (11.8, 6.4), (14.6, 8), (17.6, 8.4), (18.8, 12), (17.2, 16), (13, 16.6), (11, 15),
                        (7, 15.6), (5, 13)),
                      P((18.6, 17.4), (20.6, 16.4), (19.2, 19.8), (17.6, 20)))


# ---- flags ------------------------------------------------------------------------------------------------
def flag_poly():
    return P((5, 4), bez((5, 4), (9, 2), (12, 6), (19, 4)), (19, 14), bez((19, 14), (12, 16), (9, 12), (5, 14)))


@icon('flag-checkered')
def _():
    fl = flag_poly()
    cell = lambda cx, cy: R(5 + cx * 3.5, 1 + cy * 5.2, 3.5, 5.2).intersection(fl)
    a = [cell(0, 0), cell(2, 0), cell(1, 1), cell(3, 1), cell(0, 2), cell(2, 2)]
    bb = [cell(1, 0), cell(3, 0), cell(0, 1), cell(2, 1), cell(1, 2), cell(3, 2)]
    return cat(l(L((5, 21.5), (5, 3))), b(fl), f(*a), h(*bb))

@icon('flag-usa')
def _():
    fl = flag_poly()
    stripe = lambda t: L(bez((5, 4 + t), (9, 2 + t), (12, 6 + t), (19, 4 + t)))
    canton = R(5, 3, 6, 6.2).intersection(fl)
    return cat(l(L((5, 21.5), (5, 3))), b(fl), c(stripe(3.4), stripe(6.6)), kf(canton))


# ---- buildings & landmarks --------------------------------------------------------------------------------------
@icon('archway')
def _():
    opening = P((7.5, 22), (7.5, 13.5), arc(12, 13.5, 4.5, 180, 360), (16.5, 13.5), (16.5, 22))
    return cat(ks(R(1.5, 2.5, 21, 3, 0.8)), b(R(3, 5.5, 18, 16, 0.8).difference(opening)))

@icon('monument')
def _(): return cat(b(P((9, 19), (10, 5.2), (12, 2), (14, 5.2), (15, 19))), ks(R(4.5, 19, 15, 2.8, 0.8)))

@icon('hotel')
def _(): return cat(b(R(4, 2.5, 16, 19, 1.8)), c(L((9, 6.5), (9, 12.5)), L((15, 6.5), (15, 12.5)), L((9, 9.5), (15, 9.5))),
                    o(L((9.5, 21.5), (9.5, 16.5), (14.5, 16.5), (14.5, 21.5))), h(R(9.5, 16.5, 5, 6, 0.5)))

@icon('place-of-worship')
def _():
    door = P((10.4, 21), (10.4, 17.6), arc(12, 17.6, 1.6, 180, 360), (13.6, 17.6), (13.6, 21))
    return cat(b(P((8.5, 21), (8.5, 9), (12, 2.5), (15.5, 9), (15.5, 21)).difference(door)),
               ks(R(2.5, 12.5, 5.5, 8.5, 1)), ks(R(16, 12.5, 5.5, 8.5, 1)))

@icon('bed-pulse')
def _(): return cat(l(L((2.5, 10), (2.5, 21)), L((21.5, 15), (21.5, 21))), b(R(2.5, 14.5, 19, 3.5, 1)),
                    l(L((5.5, 8), (8.5, 8), (10.2, 3.5), (12.8, 11.2), (14.5, 8), (21, 8))))


# ---- mountains & nature -----------------------------------------------------------------------------------------
def mountain_poly():
    return P((1.5, 20.5), (9, 6), (13, 13), (15.5, 9.8), (22.5, 20.5))


@icon('mountain')
def _(): return cat(b(mountain_poly()), c(L((6.4, 11), (8, 12.6), (9.6, 11), (11.2, 12.6))))

@icon('mountain-sun')
def _(): return cat(b(P((1.5, 20.5), (8.5, 8.5), (12.6, 14.6), (15, 11.6), (22.5, 20.5))), k(C(17.5, 5.5, 2.8)))

@icon('mountain-city')
def _(): return cat(b(P((1.5, 21), (7.5, 9), (11.5, 16), (11.5, 21))),
                    ks(R(12.5, 5, 4.6, 16, 0.8)), ks(R(18, 10, 4, 11, 0.8)),
                    dc(14.8, 9, 0.8, fixed=True), dc(14.8, 12.5, 0.8, fixed=True), dc(14.8, 16, 0.8, fixed=True), dc(20, 14, 0.8, fixed=True))


def pine_poly():
    return P((12, 2), (17, 8), (15, 8), (19.5, 13.5), (16.8, 13.5), (21, 19), (3, 19), (7.2, 13.5), (4.5, 13.5), (9, 8), (7, 8))


def pine(s=1.0, cx=12, cy=12):
    return scaled(cat(b(pine_poly()), ks(R(10.5, 19, 3, 3, 0.4))), s, cx, cy)


@icon('tree')
def _(): return pine()

@icon('trees')
def _():
    front = affinity.translate(affinity.scale(U(pine_poly(), R(10.5, 19, 3, 3, 0.4)), 0.86, 0.86, origin=(12, 12)), -3, 1.6)
    return cat(pine(0.68, 16.4, 10.2), k(front))

@icon('tree-city')
def _(): return cat(pine(0.7, 7, 14.3), ks(R(13, 4, 4.6, 17.5, 0.8)), ks(R(18.4, 9.5, 3.8, 12, 0.8)),
                    dc(15.3, 8, 0.8, fixed=True), dc(15.3, 11.5, 0.8, fixed=True), dc(15.3, 15, 0.8, fixed=True), dc(20.3, 13.5, 0.8, fixed=True))


# ---- tents ------------------------------------------------------------------------------------------------------
def tent_poly():
    door = P((9.2, 21), (12, 14.2), (14.8, 21))
    return P((2, 20.5), (12, 3.5), (22, 20.5)).difference(door)


def tent(s=1.0, cx=12, cy=12):
    return scaled(b(tent_poly()), s, cx, cy)


@icon('tent')
def _(): return tent()

@icon('campground')
def _(): return cat(b(P((3, 19.5), (12, 5.5), (21, 19.5)).difference(P((9.6, 20), (12, 14), (14.4, 20)))),
                    l(L((9.8, 2.5), (13.2, 7)), L((14.2, 2.5), (10.8, 7)), L((1.5, 20.5), (22.5, 20.5))))

@icon('tent-arrow-down-to-line')
def _(): return cat(tent(0.68, 15.5, 14.6), l(L((5, 3), (5, 13.2))), l(head((5, 14), 90, 2.4)), l(L((1.5, 21.5), (22.5, 21.5))))

@icon('tent-arrow-left-right')
def _(): return cat(tent(0.7, 12, 15.4), l(L((3, 4.5), (21, 4.5))), l(head((2.5, 4.5), 180, 2.4)), l(head((21.5, 4.5), 0, 2.4)))

@icon('tent-arrow-turn-left')
def _(): return cat(tent(0.7, 12, 15.4), l(L((19.5, 10.5), (19.5, 7.5), bez((19.5, 7.5), (19.5, 5.4), (18.4, 4.5), (16.5, 4.5)), (5, 4.5))),
                    l(head((4.4, 4.5), 180, 2.4)))

@icon('tent-arrows-down')
def _(): return cat(tent(0.7, 12, 15.4), l(L((3.5, 2.5), (3.5, 8.6)), L((20.5, 2.5), (20.5, 8.6))),
                    l(head((3.5, 9.4), 90, 2.2)), l(head((20.5, 9.4), 90, 2.2)))


# ---- roads ---------------------------------------------------------------------------------------------------------
def road():
    return cat(l(L((8, 3), (3, 21)), L((16, 3), (21, 21))), l(L((12, 3), (12, 6)), L((12, 9.5), (12, 13.5)), L((12, 17), (12, 21))))


@icon('road')
def _(): return road()

@icon('road-barrier')
def _():
    board = R(2, 7, 20, 6, 1)
    stripes = [L((x, 13.5), (x + 5, 6.5)).intersection(board) for x in (3, 9, 15)]
    return cat(b(board), c(*stripes), l(L((5, 13), (5, 21.5)), L((19, 13), (19, 21.5))), d(5, 4.2, 1.2), d(19, 4.2, 1.2))

@icon('road-bridge')
def _():
    arch = P((6.5, 22), (6.5, 17), arc(12, 17, 5.5, 180, 360), (17.5, 17), (17.5, 22))
    return cat(l(L((2, 4.5), (22, 4.5)), L((6, 4.5), (6, 9)), L((12, 4.5), (12, 9)), L((18, 4.5), (18, 9))),
               b(R(2, 9, 20, 12.5, 1).difference(arch)))

@icon('road-spikes')
def _(): return b(P((2, 20.5), (2, 17), (4, 10), (6, 17), (8, 10), (10, 17), (12, 10), (14, 17), (16, 10), (18, 17), (20, 10), (22, 17), (22, 20.5)))

@icon('road-lock')
def _(): return badged(road(), 'lock')

@icon('road-circle-check')
def _(): return badged(road(), 'check')

@icon('road-circle-xmark')
def _(): return badged(road(), 'xmark')

@icon('road-circle-exclamation')
def _(): return badged(road(), 'alert')


# ---- bridges -------------------------------------------------------------------------------------------------------
def bridge():
    hangers = [L((x, 14 - math.sqrt(64 - (x - 12) ** 2)), (x, 14)) for x in (8, 12, 16)]
    return cat(l(L((1.5, 14), (22.5, 14)), L(arc(12, 14, 8, 180, 360)), L((4, 14), (4, 20.5)), L((20, 14), (20, 20.5)), *hangers))


@icon('bridge')
def _(): return bridge()

@icon('bridge-water')
def _(): return cat(scaled(bridge(), 0.86, 12, 9.4), waves(20.5))

@icon('bridge-lock')
def _(): return badged(bridge(), 'lock')

@icon('bridge-circle-check')
def _(): return badged(bridge(), 'check')

@icon('bridge-circle-xmark')
def _(): return badged(bridge(), 'xmark')

@icon('bridge-circle-exclamation')
def _(): return badged(bridge(), 'alert')

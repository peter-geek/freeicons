"""Phase 3 - batch 34: people & poses (figures: solid head + stroked limbs, like the sports set)."""
from icon_designs import *
from p2_13_ui_misc import mod, scaled
from p2_17_transport import waves
from p3_29_sports import figure


def stand(cx=12):
    return figure((cx, 3.6), ((cx, 7), (cx, 14)), ((cx, 8.4), (cx - 3.8, 13.2)), ((cx, 8.4), (cx + 3.8, 13.2)), ((cx, 14), (cx - 2.8, 21.4)), ((cx, 14), (cx + 2.8, 21.4)))


def walk(dx=0.0):
    return figure((12.6 + dx, 3.4), ((12 + dx, 7), (11 + dx, 13.6)), ((11.8 + dx, 8.4), (14.6 + dx, 11.4), (16 + dx, 13.6)),
                  ((11.8 + dx, 8.4), (9.4 + dx, 11), (8.4 + dx, 13.6)), ((11 + dx, 13.6), (13.8 + dx, 17), (14 + dx, 21.4)),
                  ((11 + dx, 13.6), (9 + dx, 17.4), (7.4 + dx, 21.4)))


def dress(cx=12):
    return cat(b(C(cx, 3.6, 2.3)), b(P((cx, 7), (cx + 4.4, 16.2), (cx - 4.4, 16.2))), l(L((cx - 1.6, 9.2), (cx - 4.6, 12.6)), L((cx + 1.6, 9.2), (cx + 4.6, 12.6)),
                                                                                       L((cx - 1.6, 16.2), (cx - 1.6, 21.4)), L((cx + 1.6, 16.2), (cx + 1.6, 21.4))))


def child(cx=12, arms_up=False):
    arms = (((cx, 11), (cx - 3.4, 7.6)), ((cx, 11), (cx + 3.4, 7.6))) if arms_up else (((cx, 11), (cx - 3.4, 14)), ((cx, 11), (cx + 3.4, 14)))
    return cat(b(C(cx, 5.6, 3)), l(L((cx, 9.4), (cx, 15)), *[L(*a) for a in arms], L((cx, 15), (cx - 2.4, 20.6)), L((cx, 15), (cx + 2.4, 20.6))))


def burst(x, y):
    return l(L((x, y - 3), (x, y - 1.2)), L((x + 2.6, y - 2), (x + 1.4, y - 0.8)), L((x + 3, y + 0.6), (x + 1.4, y + 0.4)))


def rifle(x0, y0, x1, y1):
    return l(L((x0, y0), (x1, y1)))


def helmet(cx, cy):
    return ks(P(arc(cx, cy, 3, 180, 360)))


# ---- standing & walking --------------------------------------------------------------------------------------------------
@icon('person')
def _(): return stand()

@icon('person-dress')
def _(): return dress()

@icon('person-half-dress')
def _(): return cat(b(C(12, 3.6, 2.3)), b(P((12, 7), (12, 16.2), (7.6, 16.2))), l(L((12, 7), (12, 14)), L((12, 14), (14.8, 21.4)), L((12, 8.6), (16, 13)),
                                                                                    L((10.4, 9.2), (7.4, 12.6)), L((10.4, 16.2), (10.4, 21.4))))

@icon('person-walking')
def _(): return walk()

@icon('person-walking-arrow-right')
def _(): return cat(walk(-3.4), l(L((14.6, 8.4), (21.6, 8.4)), L((19, 5.8), (21.6, 8.4), (19, 11))))

@icon('person-walking-dashed-line-arrow-right')
def _(): return cat(walk(-3.6), l(L((15.4, 4.4), (16.8, 4.4)), L((18.4, 4.4), (19.8, 4.4)), L((15.4, 12), (21.6, 12)), L((19, 9.4), (21.6, 12), (19, 14.6))))

@icon('person-walking-arrow-loop-left')
def _(): return cat(walk(-3.6), l(L((15, 13.4), (19.4, 13.4), bez((19.4, 13.4), (22.4, 13.4), (22.4, 7), (19.4, 7)), (15.4, 7)), L((17.6, 4.8), (15.4, 7), (17.6, 9.2))))

@icon('person-walking-luggage')
def _(): return cat(walk(-2.6), ks(R(15.4, 12, 5.6, 8, 1)), l(L((16.6, 12), (16.6, 10), (19.8, 10), (19.8, 12)), L((13.4, 11), (15.4, 12.6))), k(C(16.6, 21, 1)), k(C(19.8, 21, 1)))

@icon('person-walking-with-cane')
def _(): return cat(walk(-1.6), l(L((14.4, 13.6), (16.4, 21.4)), L(arc(13.6, 13.6, 0.9, 180, 360))))

@icon('person-hiking')
def _(): return cat(walk(0.4), ks(R(6.6, 6.8, 4, 6.4, 1.2)), l(L((16.4, 13.6), (18.6, 21.6))))

@icon('person-skating')
def _(): return cat(figure((13.4, 3.4), ((12.6, 7), (11.4, 13)), ((12.4, 8.4), (16.4, 9.6)), ((12.4, 8.4), (8.4, 10.6)), ((11.4, 13), (14.6, 16), (13.4, 19.6)), ((11.4, 13), (7.4, 15.4))),
                    l(L((10.4, 21), (17, 21)), L((13.4, 19.6), (13.4, 21))))


# ---- emotion & situations -----------------------------------------------------------------------------------------------
@icon('person-burst')
def _(): return cat(scaled(stand(), 0.86, 10.4, 12.6), burst(19, 5))

@icon('person-dress-burst')
def _(): return cat(scaled(dress(), 0.86, 10.4, 12.6), burst(19, 5))

@icon('person-rays')
def _(): return cat(scaled(stand(), 0.72, 12, 12.4), l(*[L(pt(12, 12, 8.6, a), pt(12, 12, 10.6, a)) for a in (-135, -90, -45, 180, 0, 135, 45)]))

@icon('person-falling')
def _(): return cat(figure((6.4, 4.4), ((8.4, 7.4), (12.6, 12.4)), ((9.4, 8.6), (5, 11.6)), ((9.6, 8.6), (13.6, 4.6)),
                           ((12.6, 12.4), (17.6, 13.6), (20.4, 18.6)), ((12.6, 12.4), (13.6, 18), (11.4, 21.6))),
                    l(L((16.6, 4), (18.4, 2.4)), L((18.6, 7), (21, 6.4))))

@icon('person-falling-burst')
def _(): return cat(scaled(ICONS['person-falling'](), 0.84, 12, 10.6), l(L((2, 21.6), (22, 21.6)), L((8.4, 19.6), (7, 18.2)), L((14.4, 19.8), (15.8, 18.4))))

@icon('person-drowning')
def _(): return cat(b(C(12, 11.6, 2.3)), l(L((9.6, 13.4), (6.4, 6)), L((14.4, 13.4), (17.6, 6))), waves(16.4), waves(20.6))

@icon('person-praying')
def _(): return cat(b(C(9.4, 3.6, 2.3)), l(L((9.6, 7), (10.6, 14)), L((10.6, 14), (16, 14), (16.6, 21)), L((10.6, 14), (8.6, 21)), L((9.8, 8.4), (13.4, 10.4), (13.8, 6.6))))

@icon('person-pregnant')
def _(): return cat(b(C(11, 3.6, 2.3)), l(L((11, 7), (11, 13)), L(arc(11, 11.6, 3.8, -70, 70)), L((11, 15.4), (9.6, 21.4)), L((11, 15.4), (13, 21.4)), L((11, 8.6), (8.4, 12.6))))

@icon('person-breastfeeding')
def _(): return cat(b(C(10, 3.6, 2.3)), l(L((10, 7), (10, 14)), L((10, 14), (15, 14), (15.4, 21.4)), L((10, 8.6), (13.6, 13))), k(C(14.6, 10.4, 2.2)))

@icon('person-digging')
def _(): return cat(figure((8.4, 4.4), ((9, 7.8), (11.6, 13)), ((9.6, 9), (13.4, 10.6), (15.4, 13)), ((11.6, 13), (9.6, 17), (10.4, 21.4)), ((11.6, 13), (14.4, 16.4), (13.6, 21.4))),
                    l(L((13.4, 9.4), (19.6, 18.4))), ks(P((17.6, 17.6), (21.6, 17), (21, 20.6))), b(P(arc(19, 21.6, 3.6, 180, 360))))

@icon('person-dots-from-line')
def _(): return cat(scaled(stand(), 0.86, 10.4, 12.6), d(18, 4.4, 1), d(20.4, 7.6, 1), d(17.6, 9.6, 1), l(L((2, 22.2), (22, 22.2))))

@icon('person-harassing')
def _(): return cat(figure((7, 3.6), ((7, 7), (7, 14)), ((7, 8.4), (11, 9.6)), ((7, 8.4), (4.4, 12.6)), ((7, 14), (5, 21.4)), ((7, 14), (9, 21.4))),
                    l(L((12, 4.4), (14, 3.4)), L((12, 7), (14.4, 7))),
                    figure((18, 9.6), ((18, 12.6), (17, 17)), ((17.6, 13.6), (15.4, 11.6)), ((17, 17), (15, 21.4)), ((17, 17), (19.6, 21.4))))

@icon('person-through-window')
def _(): return cat(l(R(2, 2.5, 20, 13, 1).boundary, L((12, 2.5), (12, 15.5))),
                    figure((7.4, 8.6), ((8.6, 11.4), (13, 14.6)), ((9.4, 12), (11, 9.6)), ((13, 14.6), (17, 19.6)), ((13, 14.6), (13.4, 21.4))))

@icon('square-person-confined')
def _(): return cat(l(R(2.5, 2.5, 19, 19, 2.5).boundary), scaled(stand(), 0.62, 12, 12.4))


# ---- people with things -----------------------------------------------------------------------------------------------------
@icon('person-booth')
def _(): return cat(scaled(stand(), 0.8, 6, 12.6), l(L((11.6, 2.4), (21.6, 2.4), (21.6, 21.6)), L((11.6, 2.4), (11.6, 21.6))),
                    c(L((14.6, 2.4), bez((14.6, 2.4), (13.4, 8), (15.8, 14), (14.6, 21.6)))))

@icon('person-chalkboard')
def _(): return cat(l(R(10, 2.5, 12, 9, 1).boundary), figure((5.4, 6), ((5.4, 9.4), (5.4, 15)), ((5.4, 10.6), (10.6, 8.6)), ((5.4, 10.6), (2.6, 14)),
                                                         ((5.4, 15), (3.4, 21.4)), ((5.4, 15), (7.4, 21.4))))

@icon('person-arrow-up-from-line')
def _(): return cat(scaled(stand(), 0.82, 8.6, 11.4), l(L((18.6, 18.6), (18.6, 4)), L((15.8, 6.8), (18.6, 4), (21.4, 6.8)), L((2, 21.6), (22, 21.6))))

@icon('person-arrow-down-to-line')
def _(): return cat(scaled(stand(), 0.82, 8.6, 11.4), l(L((18.6, 3.4), (18.6, 18)), L((15.8, 15.2), (18.6, 18), (21.4, 15.2)), L((2, 21.6), (22, 21.6))))

@icon('hot-tub-person')
def _(): return cat(b(C(9, 7.6, 2.4)), l(L((9, 10.6), (9, 13.4)), L((9, 11.4), (5, 13.4)), L((9, 11.4), (13, 13.4))), b(R(2.4, 13.4, 19.2, 8.2, 2)),
                    l(L(bez((15.4, 9.6), (14.4, 7.6), (16.4, 6), (15.4, 3.6))), L(bez((19, 9.6), (18, 7.6), (20, 6), (19, 3.6)))))

@icon('person-rifle')
def _(): return cat(stand(), rifle(16.4, 15.6, 20.4, 3))

@icon('person-military-rifle')
def _(): return cat(stand(), helmet(12, 3), rifle(16.4, 15.6, 20.4, 3))

@icon('person-military-pointing')
def _(): return cat(figure((9, 3.6), ((9, 7), (9, 14)), ((9, 8.4), (16, 8.4), (21.4, 8.4)), ((9, 8.4), (6, 13)), ((9, 14), (6.4, 21.4)), ((9, 14), (11.6, 21.4))), helmet(9, 3))

@icon('person-military-to-person')
def _(): return cat(scaled(cat(stand(), helmet(12, 3)), 0.78, 6.4, 12.8), scaled(stand(), 0.78, 17.6, 12.8), l(L((10.4, 9.6), (13.6, 9.6))))


# ---- circles ------------------------------------------------------------------------------------------------------------------
def person_small():
    return scaled(stand(), 0.82, 9.6, 11)


@icon('person-circle-check')
def _(): return cat(person_small(), mod('check'))

@icon('person-circle-xmark')
def _(): return cat(person_small(), mod('xmark'))

@icon('person-circle-plus')
def _(): return cat(person_small(), mod('plus'))

@icon('person-circle-minus')
def _(): return cat(person_small(), mod('minus'))

@icon('person-circle-exclamation')
def _(): return cat(person_small(), mod('alert'))

@icon('person-circle-question')
def _():
    cx, cy = 17.5, 17.5
    return cat(person_small(), k(C(cx, cy, 4.4)), c(L(arc(cx, cy - 0.8, 1.6, 180, 400), (cx, cy + 0.6))), dc(cx, cy + 2.4, 0.6, fixed=True))


# ---- children ----------------------------------------------------------------------------------------------------------------
@icon('child')
def _(): return child()

@icon('child-reaching')
def _(): return child(arms_up=True)

@icon('child-dress')
def _(): return cat(b(C(12, 5.6, 3)), b(P((12, 9.4), (15.6, 16.4), (8.4, 16.4))), l(L((10.8, 11.4), (8.4, 14)), L((13.2, 11.4), (15.6, 14)),
                                                                                    L((10.6, 16.4), (10.6, 20.6)), L((13.4, 16.4), (13.4, 20.6))))

@icon('child-combatant')
def _(): return cat(child(), rifle(15.6, 18.4, 19.6, 6))

@icon('children')
def _(): return cat(scaled(child(), 0.8, 7, 13), scaled(child(arms_up=True), 0.8, 17, 13))


# ---- groups ------------------------------------------------------------------------------------------------------------------
@icon('people-group')
def _(): return cat(b(C(12, 6.6, 3)), b(P((6.6, 20), bez((6.6, 20), (6.6, 14.6), (9, 12.4), (12, 12.4)), bez((12, 12.4), (15, 12.4), (17.4, 14.6), (17.4, 20)))),
                    ks(C(4.6, 8.4, 2.2)), ks(C(19.4, 8.4, 2.2)), l(L((1.6, 18.4), bez((1.6, 18.4), (1.6, 14.6), (2.6, 13), (4.6, 13)))),
                    l(L((22.4, 18.4), bez((22.4, 18.4), (22.4, 14.6), (21.4, 13), (19.4, 13)))))

@icon('people-line')
def _(): return cat(*[scaled(stand(), 0.56, x, 10.6) for x in (4.8, 12, 19.2)], l(L((2, 21.4), (22, 21.4))))

@icon('people-arrows-left-right')
def _(): return cat(scaled(stand(), 0.7, 4.6, 12), scaled(stand(), 0.7, 19.4, 12), l(L((8.4, 12), (15.6, 12)), L((10, 10.4), (8.4, 12), (10, 13.6)), L((14, 10.4), (15.6, 12), (14, 13.6))))

@icon('people-carry-box')
def _(): return cat(figure((4, 3.6), ((4, 7), (4, 14)), ((4, 8.4), (8.4, 8.4)), ((4, 14), (2.4, 21.4)), ((4, 14), (6, 21.4))),
                    figure((20, 3.6), ((20, 7), (20, 14)), ((20, 8.4), (15.6, 8.4)), ((20, 14), (18.4, 21.4)), ((20, 14), (21.6, 21.4))),
                    ks(R(8.4, 5.4, 7.2, 7.2, 0.8)))

@icon('people-pulling')
def _(): return cat(figure((4.6, 4.6), ((5.4, 8), (6.6, 14)), ((5.6, 9.4), (11.4, 10.6)), ((6.6, 14), (3.6, 21.4)), ((6.6, 14), (8.6, 21.4))),
                    figure((19.4, 4.6), ((18.6, 8), (17.4, 14)), ((18.4, 9.4), (12.6, 10.6)), ((17.4, 14), (20.4, 21.4)), ((17.4, 14), (15.4, 21.4))),
                    l(L((11.4, 10.6), (12.6, 10.6))))

@icon('people-robbery')
def _(): return cat(figure((5, 3.6), ((5, 7), (5, 14)), ((5, 8.4), (11, 8.4)), ((5, 14), (3, 21.4)), ((5, 14), (7, 21.4))), ks(R(10.4, 7, 2.4, 3, 0.4)),
                    figure((18.4, 6.4), ((18.4, 9.8), (18.4, 15.4)), ((18.4, 11), (15.4, 8)), ((18.4, 11), (21.4, 8)), ((18.4, 15.4), (16.4, 21.4)), ((18.4, 15.4), (20.4, 21.4))))

@icon('people-roof')
def _(): return cat(l(L((1.6, 9), (12, 2), (22.4, 9))), scaled(stand(), 0.6, 8, 15), scaled(stand(), 0.6, 16, 15))

"""Phase 2 - batch 23: Education & Office (books, buildings, schools, office & study tools)."""
from icon_designs import *
from p1_10_files import mod_lock
from p1_06_security import shield
from p2_13_ui_misc import mod, scaled
from p2_19_weather import wheat_geoms
from p2_20_home import arrow_mod, mini_flag, mini_heart


# ---- books ------------------------------------------------------------------------------------------------------
def book(*inner):
    return cat(b(R(4, 2.5, 16, 19, 2)), c(L((4, 17.5), (20, 17.5))), *inner)


BC = (12, 10)


@icon('book-check')
def _(): return book(c(L((8.8, 10.2), (11, 12.4), (15.4, 7.8))))

@icon('book-plus')
def _(): return book(c(L((12, 6.6), (12, 13.4)), L((8.6, 10), (15.4, 10))))

@icon('book-medical')
def _():
    cr = U(R(10.5, 5.6, 3, 8.8, 0.4), R(7.6, 8.5, 8.8, 3, 0.4))
    return book(o(cr), h(cr))

@icon('book-heart')
def _():
    hh = mini_heart(12, 10.6, 0.36)
    return book(o(hh), h(hh))

@icon('book-bible')
def _(): return book(c(L((12, 5.6), (12, 14.4)), L((8.8, 8.6), (15.2, 8.6))))

@icon('book-tanakh')
def _():
    t1 = P([pt(12, 10, 4.2, -90 + i * 120) for i in range(3)])
    t2 = P([pt(12, 10, 4.2, 90 + i * 120) for i in range(3)])
    return book(c(t1.boundary, t2.boundary))

@icon('book-quran')
def _():
    moon = C(11.2, 10, 3.8).difference(C(12.8, 9, 3.4))
    star = P([pt(15.2, 8.6, 1.7 if i % 2 == 0 else 0.7, -90 + i * 36) for i in range(10)])
    return book(o(moon, star), h(moon, star))

@icon('book-atlas')
def _(): return book(c(C(12, 10, 4.4).boundary, E(12, 10, 1.9, 4.4).boundary))

@icon('book-journal-whills')
def _():
    emblem = P((12, 6), (15, 10), (12, 14), (9, 10))
    return cat(book(o(emblem), h(emblem)), l(L((20, 8), (21.6, 8), (21.6, 12), (20, 12))))

@icon('book-skull')
def _():
    sk = U(C(12, 9.2, 3.4), R(9.8, 10.6, 4.4, 3.6, 0.8))
    return book(o(sk), h(sk), d(10.7, 9.4, 0.7, fixed=True), d(13.3, 9.4, 0.7, fixed=True))

@icon('book-bookmark')
def _():
    rib = P((12.6, 2.5), (16.8, 2.5), (16.8, 11), (14.7, 9.2), (12.6, 11))
    return book(o(rib), h(rib))

@icon('book-lock')
def _(): return cat(scaled(book(), 0.82, 10, 10.6), mod_lock())

@icon('book-open-reader')
def _(): return cat(scaled(ICONS['book-open'](), 0.74, 12, 15.6), k(C(12, 5.4, 3)))

@icon('library-books')
def _(): return cat(ks(R(2.5, 4, 4.2, 16, 0.8)), b(R(7.6, 6.5, 4.2, 13.5, 0.8)), c(L((7.6, 9.4), (11.8, 9.4))),
                    ks(affinity.rotate(R(14, 5, 4.2, 15, 0.8), 18, origin=(16.1, 20))), l(L((1.5, 21.5), (22.5, 21.5))))


# ---- notebooks, pens, rulers ---------------------------------------------------------------------------------------
def notebook_parts():
    return cat(b(R(5.5, 2.5, 15, 19, 1.5)), c(L((9.5, 2.5), (9.5, 21.5))),
               l(L((3.5, 6.5), (7.5, 6.5)), L((3.5, 12), (7.5, 12)), L((3.5, 17.5), (7.5, 17.5))))


@icon('notebook')
def _(): return notebook_parts()

@icon('notebook-pen')
def _():
    pen = affinity.rotate(U(R(16.6, 4, 3.4, 13, 0.8), P((16.6, 17), (20, 17), (18.3, 20.6))), 28, origin=(18.3, 12))
    return cat(scaled(notebook_parts(), 0.86, 10, 12), k(pen))

@icon('pen-nib')
def _(): return rot(cat(b(P((12, 22), (5.6, 11.4), (8.6, 5.6), (15.4, 5.6), (18.4, 11.4))), ks(R(8.4, 2, 7.2, 2.8, 0.6)),
                        c(L((12, 21.6), (12, 14))), dc(12, 12.2, 1.4)), 45)


def ruler_h():
    ticks = [L((x, 7.5), (x, 10.5 if i % 2 else 12.4)) for i, x in enumerate((5.5, 8.25, 11, 13.75, 16.5, 19.25))]
    return cat(b(R(2, 7.5, 20, 9, 1.2)), c(*ticks))


@icon('ruler-horizontal')
def _(): return ruler_h()

@icon('ruler-vertical')
def _(): return rot(ruler_h(), 90)

@icon('ruler')
def _(): return rot(scaled(ruler_h(), 1.08, 12, 12), -45)

@icon('ruler-combined')
def _():
    ticks = [L((2.5, y), (5.6 if i % 2 else 6.8, y)) for i, y in enumerate((5.5, 8.5, 11.5))]
    ticks += [L((x, 21.5), (x, 18.4 if i % 2 else 17.2)) for i, x in enumerate((12.5, 15.5, 18.5))]
    return cat(b(P((2.5, 2.5), (9.5, 2.5), (9.5, 14.5), (21.5, 14.5), (21.5, 21.5), (2.5, 21.5))), c(*ticks))

@icon('compass-drafting')
def _(): return cat(l(L((12, 1.5), (12, 2.6)), L((10.9, 6.4), (5.2, 21.5)), L((13.1, 6.4), (18.8, 21.5)), L((8, 14.2), (16, 14.2))), k(C(12, 4.6, 2.1)))

@icon('stamp')
def _(): return cat(b(U(C(12, 6, 3.6), R(10.2, 8, 3.6, 6, 0.6))), ks(R(3, 13.6, 18, 4.6, 1.2)), l(L((4, 21), (20, 21))))

@icon('glasses')
def _(): return cat(b(E(6.4, 14.4, 4, 3.4)), ks(E(17.6, 14.4, 4, 3.4)), l(L(arc(12, 14.8, 1.9, 200, 340))),
                    l(L((2.6, 13.2), (2.6, 9.4), (4.4, 7.4)), L((21.4, 13.2), (21.4, 9.4), (19.6, 7.4))))

@icon('apple-whole')
def _():
    body = U(C(8.8, 13.6, 6.2), C(15.2, 13.6, 6.2)).difference(C(12, 6.6, 1.5))
    leaf = affinity.rotate(E(16.2, 4.6, 2.6, 1.2), -30, origin=(16.2, 4.6))
    return cat(b(body), l(L((12, 7.6), (12.8, 3))), ks(leaf))

@icon('backpack')
def _(): return cat(l(L(arc(12, 5.6, 3, 180, 360))), b(R(4.5, 5.6, 15, 16, 4)), c(L((7.6, 10.4), (16.4, 10.4)), R(7.6, 13.4, 8.8, 5.4, 1).boundary))


# ---- boards & presenting ---------------------------------------------------------------------------------------------
@icon('chalkboard')
def _(): return cat(b(R(2, 3, 20, 13.5, 1.5)), c(L(bez((5.5, 10.5), (7, 7.5), (9, 13), (11, 9)))), l(L((7, 16.5), (5, 21.5)), L((17, 16.5), (19, 21.5))))

@icon('chalkboard-teacher')
def _(): return cat(l(R(9.5, 2.5, 12.5, 10, 1.2).boundary), l(L((9, 13.2), (13.6, 9))),
                    b(C(6, 9.6, 2.7)), b(P((1.5, 21.5), bez((1.5, 21.5), (1.5, 16.6), (3.4, 14.4), (6, 14.4)), bez((6, 14.4), (8.6, 14.4), (10.5, 16.6), (10.5, 21.5)))))

@icon('presentation')
def _(): return cat(ks(R(2, 2.5, 20, 2.8, 1)), b(R(3.5, 5.3, 17, 11, 1)), c(L((7, 13), (10, 10), (12.6, 12), (16.6, 8.4))),
                    l(L((12, 16.3), (12, 19)), L((12, 19), (8.4, 22)), L((12, 19), (15.6, 22))))


# ---- briefcases ---------------------------------------------------------------------------------------------------------
def briefcase():
    return cat(b(R(2.5, 7, 19, 13, 2)), l(L((8.5, 7), (8.5, 4), (15.5, 4), (15.5, 7))))


@icon('briefcase-medical')
def _(): return cat(briefcase(), c(L((12, 10), (12, 17)), L((8.5, 13.5), (15.5, 13.5))))

@icon('briefcase-clock')
def _(): return cat(scaled(cat(briefcase(), c(L((2.5, 12.5), (21.5, 12.5)))), 0.82, 10, 10.4), mod('clock'))


# ---- buildings --------------------------------------------------------------------------------------------------------
def building():
    win = []
    for y in (6, 10, 14):
        for x in (7.5, 14):
            win += dc(x + 1.25, y + 1.25, 1.25, fixed=True)
    return cat(b(R(4, 2.5, 16, 19, 1.5)), win, c(L((10, 21.5), (10, 18), (14, 18), (14, 21.5))))


def building_small():
    return scaled(building(), 0.8, 10, 10.6)


@icon('building-circle-check')
def _(): return cat(building_small(), mod('check'))

@icon('building-circle-xmark')
def _(): return cat(building_small(), mod('xmark'))

@icon('building-circle-exclamation')
def _(): return cat(building_small(), mod('alert'))

@icon('building-circle-arrow-right')
def _(): return cat(building_small(), arrow_mod())

@icon('building-lock')
def _(): return cat(building_small(), mod_lock())

@icon('building-shield')
def _():
    sh = affinity.translate(affinity.scale(shield(), 0.46, 0.46, origin=(12, 12)), 5.6, 5.2)
    return cat(building_small(), k(sh))

@icon('building-user')
def _(): return cat(building_small(), k(C(17.6, 13.4, 2.2)), k(P((13.4, 21.8), bez((13.4, 21.8), (13.4, 18.2), (15.2, 16.6), (17.6, 16.6)),
                                                                bez((17.6, 16.6), (20, 16.6), (21.8, 18.2), (21.8, 21.8)))))

@icon('building-flag')
def _(): return cat(scaled(building(), 0.8, 9, 12.2), mini_flag(18.5, 12, 1.0))

@icon('building-ngo')
def _():
    hh = mini_heart(17.5, 17.6, 0.32)
    return cat(building_small(), k(C(17.5, 17.5, 4.4)), c(hh.boundary))

@icon('building-un')
def _():
    tw = text_width('UN', 0.86)
    return cat(b(R(3, 2.5, 18, 19, 1.5)), w(text_geom('UN', 12 - tw / 2, 5, 0.86)),
               *[dc(x, 13, 1.1, fixed=True) for x in (7, 12, 17)], c(L((10, 21.5), (10, 17.4), (14, 17.4), (14, 21.5))))

@icon('building-wheat')
def _():
    stalk, grains = wheat_geoms()
    wheat = scaled(cat(l(stalk), b(*grains)), 0.62, 17.4, 14.6)
    return cat(scaled(building(), 0.76, 8.4, 11.6), wheat)

@icon('building-columns')
def _(): return cat(b(P((12, 2.5), (21.5, 7), (21.5, 9), (2.5, 9), (2.5, 7))),
                    l(L((5.5, 11.5), (5.5, 17)), L((10, 11.5), (10, 17)), L((14, 11.5), (14, 17)), L((18.5, 11.5), (18.5, 17))),
                    ks(R(2.5, 18.5, 19, 3, 0.6)))

@icon('city')
def _(): return cat(ks(R(2, 9, 6, 12.5, 0.8)), b(R(8.8, 3, 6.4, 18.5, 0.8)), ks(R(16, 7, 6, 14.5, 0.8)),
                    dc(5, 12.6, 0.8, fixed=True), dc(5, 16.4, 0.8, fixed=True), dc(12, 7, 0.8, fixed=True), dc(12, 11, 0.8, fixed=True),
                    dc(12, 15, 0.8, fixed=True), dc(19, 11, 0.8, fixed=True), dc(19, 15, 0.8, fixed=True))

@icon('industry')
def _(): return cat(b(P((2, 21.5), (2, 10), (8, 13.8), (8, 10), (14, 13.8), (14, 3), (18.5, 3), (18.5, 13.8), (22, 13.8), (22, 21.5))),
                    dc(6, 17.6, 1, fixed=True), dc(10.5, 17.6, 1, fixed=True), dc(15, 17.6, 1, fixed=True), dc(19, 17.6, 1, fixed=True))


# ---- schools ------------------------------------------------------------------------------------------------------------
def school():
    door = R(10, 16, 4, 6, 0.6)
    return cat(l(L((12, 5.6), (12, 1.8))), f(P((12, 1.8), (15.4, 2.8), (12, 3.8))),
               b(U(R(2.5, 11, 19, 10.5, 1), P((7, 11.2), (12, 5.6), (17, 11.2)))), c(C(12, 9.4, 1.4).boundary),
               o(door), h(door), dc(5.8, 14.8, 1, fixed=True), dc(18.2, 14.8, 1, fixed=True))


def school_small():
    return scaled(school(), 0.8, 10, 10.6)


@icon('school')
def _(): return school()

@icon('school-circle-check')
def _(): return cat(school_small(), mod('check'))

@icon('school-circle-xmark')
def _(): return cat(school_small(), mod('xmark'))

@icon('school-circle-exclamation')
def _(): return cat(school_small(), mod('alert'))

@icon('school-lock')
def _(): return cat(school_small(), mod_lock())

@icon('school-flag')
def _():
    door = R(10, 16, 4, 6, 0.6)
    body = cat(b(U(R(2.5, 11, 19, 10.5, 1), P((7, 11.2), (12, 5.6), (17, 11.2)))), o(door), h(door))
    return cat(scaled(body, 0.82, 9.6, 12.4), mini_flag(19, 12.6, 1.05))


# ---- people -------------------------------------------------------------------------------------------------------------
@icon('user-graduate')
def _(): return cat(b(C(12, 10, 3.6)), b(P((4, 21.5), bez((4, 21.5), (4, 17.4), (7.6, 15.4), (12, 15.4)), bez((12, 15.4), (16.4, 15.4), (20, 17.4), (20, 21.5)))),
                    kf(P((12, 1.5), (19.5, 4.6), (12, 7.7), (4.5, 4.6))), l(L((19.5, 4.6), (19.5, 8.6))))

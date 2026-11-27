"""Phase 2 - batch 15: Arrows."""
from icon_designs import *
from p1_10_files import file_, mod_lock

DIRS = {'right': 0, 'down': 90, 'left': 180, 'up': 270}


def thin_arrow(x0, y0, x1, y1, hs=3.2):
    a = math.degrees(math.atan2(y1 - y0, x1 - x0))
    return cat(l(L((x0, y0), (x1, y1))), l(head((x1, y1), a, hs)))


def fat_arrow_poly(length=20, shaft=4.6, headw=13, headl=8):
    """Fat arrow pointing right, centred on (12,12)."""
    x0, x1 = 12 - length / 2, 12 + length / 2
    xh = x1 - headl
    return P((x0, 12 - shaft / 2), (xh, 12 - shaft / 2), (xh, 12 - headw / 2), (x1, 12), (xh, 12 + headw / 2), (xh, 12 + shaft / 2), (x0, 12 + shaft / 2))


# ---- convention fixes: fat vs thin double arrows / brackets -------------------------------------------
def fat_double():
    return b(P((2, 12), (7.5, 6.5), (7.5, 9.7), (16.5, 9.7), (16.5, 6.5), (22, 12), (16.5, 17.5), (16.5, 14.3), (7.5, 14.3), (7.5, 17.5)))


ICONS['left-right'] = fat_double
ICONS['up-down'] = lambda: rot(fat_double(), 90)
ICONS['arrows-left-right'] = lambda: l(L((3, 12), (21, 12)), L((7, 8), (3, 12), (7, 16)), L((17, 8), (21, 12), (17, 16)))
ICONS['arrows-up-down'] = lambda: rot(ICONS['arrows-left-right'](), 90)


def bracket_left():
    return l(L((10, 3.5), (6, 3.5), arc(6, 6.5, 3, 270, 180), (3, 17.5), arc(6, 17.5, 3, 180, 90), (10, 20.5)))


def fat_right(x0, x1):
    return P((x0, 9.8), (x1 - 5.5, 9.8), (x1 - 5.5, 6), (x1, 12), (x1 - 5.5, 18), (x1 - 5.5, 14.2), (x0, 14.2))


ICONS['right-from-bracket'] = lambda: cat(bracket_left(), b(fat_right(8.5, 21.5)))
ICONS['right-to-bracket'] = lambda: cat(mirror_x(bracket_left()), b(fat_right(2.5, 15.5)))
ICONS['arrow-right-from-bracket'] = lambda: cat(bracket_left(), thin_arrow(9.5, 12, 21, 12))
ICONS['arrow-right-to-bracket'] = lambda: cat(mirror_x(bracket_left()), thin_arrow(3, 12, 14.5, 12))
ICONS['arrow-up-from-bracket'] = lambda: cat(l(L((3.5, 13), (3.5, 17.5), arc(6.5, 17.5, 3, 180, 90), (17.5, 20.5), arc(17.5, 17.5, 3, 90, 0), (20.5, 13))),
                                             thin_arrow(12, 15.5, 12, 3))


# ---- long thin arrows ---------------------------------------------------------------------------------------
for _nm, _deg in DIRS.items():
    ICONS[f'arrow-{_nm}-long'] = (lambda deg=_deg: rot(thin_arrow(2, 12, 22, 12, 4), deg))

@icon('arrow-trend-up')
def _(): return l(L((2.5, 18), (9, 11.5), (13, 15.5), (21, 7.5)), L((15.5, 7.5), (21, 7.5), (21, 13)))

@icon('arrow-trend-down')
def _(): return mirror_y(ICONS['arrow-trend-up']())

@icon('arrow-turn-down')
def _(): return l(L((4, 4), (17, 4), (17, 20)), L((13, 16), (17, 20), (21, 16)))

@icon('arrow-turn-up')
def _(): return mirror_y(ICONS['arrow-turn-down']())

@icon('arrow-left-rotate')
def _(): return cat(l(L(arc(12.5, 12.5, 8.5, 200, 480))), l(head(pt(12.5, 12.5, 8.5, 197), 110, 3.8)))

@icon('arrow-right-rotate')
def _(): return mirror_x(ICONS['arrow-left-rotate']())


# ---- sorting --------------------------------------------------------------------------------------------------
def sort_arrow(down=True):
    return thin_arrow(6, 3.5, 6, 20.5, 3) if down else thin_arrow(6, 20.5, 6, 3.5, 3)


def sort_labels(top, bottom):
    sc = 1.15
    return f(text_geom(top, 17 - text_width(top, sc) / 2, 3.3, sc, 0.95), text_geom(bottom, 17 - text_width(bottom, sc) / 2, 15.6, sc, 0.95))


for _a, _b_ in (('A', 'Z'), ('Z', 'A'), ('1', '9'), ('9', '1')):
    _key = f"{_a.lower()}-{_b_.lower()}"
    ICONS[f'arrow-down-{_key}'] = (lambda a=_a, b2=_b_: cat(sort_arrow(True), sort_labels(a, b2)))
    ICONS[f'arrow-up-{_key}'] = (lambda a=_a, b2=_b_: cat(sort_arrow(False), sort_labels(a, b2)))


def bars(widths):
    return l(*[L((11.5, y), (11.5 + w_, y)) for y, w_ in zip((5, 12, 19), widths)])


ICONS['arrow-down-short-wide'] = lambda: cat(sort_arrow(True), bars((4, 6.5, 9.5)))
ICONS['arrow-down-wide-short'] = lambda: cat(sort_arrow(True), bars((9.5, 6.5, 4)))
ICONS['arrow-up-short-wide'] = lambda: cat(sort_arrow(False), bars((4, 6.5, 9.5)))
ICONS['arrow-up-wide-short'] = lambda: cat(sort_arrow(False), bars((9.5, 6.5, 4)))


# ---- arrows with objects ---------------------------------------------------------------------------------------
@icon('arrow-down-up-across-line')
def _(): return cat(l(L((2.5, 12), (21.5, 12))), thin_arrow(8, 3, 8, 21, 3), thin_arrow(16, 21, 16, 3, 3))

@icon('arrow-down-up-lock')
def _(): return cat(thin_arrow(5, 3, 5, 20, 2.8), thin_arrow(11.5, 20, 11.5, 3, 2.8), mod_lock(18, 17.5))

@icon('arrow-right-from-file')
def _(): return cat(file_(3, 15, 2.5, 21.5, 4), cl(L((8.5, 13.5), (21, 13.5))), l(head((21.5, 13.5), 0, 3.2)))

@icon('arrow-right-to-file')
def _(): return cat(file_(9, 21, 2.5, 21.5, 4), cl(L((2.5, 13.5), (15, 13.5))), l(head((15.5, 13.5), 0, 3.2)))

@icon('arrow-right-to-city')
def _(): return cat(thin_arrow(2, 15, 10.5, 15, 3), b(R(12.5, 9, 4.5, 12.5, 0.8)), ks(R(17, 3.5, 5, 18, 0.8)),
                    dc(14.75, 12.5, 0.75, fixed=True), dc(14.75, 16, 0.75, fixed=True), dc(19.5, 7.5, 0.75, fixed=True), dc(19.5, 11, 0.75, fixed=True))

@icon('arrow-up-from-ground-water')
def _(): return cat(thin_arrow(12, 14, 12, 3, 3.2), l(L((2.5, 16), (21.5, 16))),
                    l(L(bez((2.5, 20.5), (5, 18.5), (7, 22.5), (9.5, 20.5)), bez((9.5, 20.5), (12, 18.5), (14, 22.5), (16.5, 20.5)), bez((16.5, 20.5), (18.5, 19), (20, 21.5), (21.5, 20.5)))))

@icon('arrow-up-from-water-pump')
def _(): return cat(b(R(3, 12, 9.5, 9.5, 1.5)), l(L((12.5, 14.5), (16, 14.5), (16, 17))), thin_arrow(18.5, 11, 18.5, 2.5, 3),
                    l(L((5.5, 12), (5.5, 8.5), (10, 8.5), (10, 12))))

@icon('arrow-up-right-dots')
def _(): return cat(l(L((3, 21), (17, 7))), l(L((10.5, 5.5), (18.5, 5.5), (18.5, 13.5))), d(14.5, 20.5, 1.5), d(20.5, 20.5, 1.5), d(20.5, 16.5, 1.5))

@icon('arrows-down-to-line')
def _(): return cat(thin_arrow(7, 3, 7, 16, 3), thin_arrow(17, 3, 17, 16, 3), l(L((2.5, 20.5), (21.5, 20.5))))

@icon('arrows-up-to-line')
def _(): return mirror_y(ICONS['arrows-down-to-line']())

@icon('arrows-left-right-to-line')
def _(): return cat(l(L((2.5, 4), (2.5, 20)), L((21.5, 4), (21.5, 20))), thin_arrow(12, 12, 6.5, 12, 3), thin_arrow(12, 12, 17.5, 12, 3))

@icon('arrows-split-up-and-left')
def _(): return cat(l(L((15, 21.5), (15, 12), bez((15, 12), (15, 9), (11, 8), (5, 8)))), l(head((4.5, 8), 180, 3.2)), thin_arrow(15, 12, 15, 2.5, 3.2))

@icon('arrows-to-circle')
def _():
    out = [b(C(12, 12, 3))]
    for a in (45, 135, 225, 315):
        p0, p1 = pt(12, 12, 13.5, a), pt(12, 12, 5.8, a)
        out.append(thin_arrow(p0[0], p0[1], p1[0], p1[1], 2.6))
    return cat(*out)

@icon('arrows-to-dot')
def _():
    out = [d(12, 12, 2)]
    for a in (0, 90, 180, 270):
        p0, p1 = pt(12, 12, 10, a), pt(12, 12, 5, a + 0)
        out.append(thin_arrow(p0[0], p0[1], p1[0], p1[1], 2.6))
    return cat(*out)

@icon('arrows-to-eye')
def _():
    eye = tf(ICONS['eye'](), lambda g: affinity.scale(g, 0.5, 0.5, origin=(12, 12)))
    out = [eye]
    for a in (45, 135, 225, 315):
        p0, p1 = pt(12, 12, 14, a), pt(12, 12, 8.4, a)
        out.append(thin_arrow(p0[0], p0[1], p1[0], p1[1], 2.4))
    return cat(*out)

@icon('arrows-turn-right')
def _(): return cat(l(L((4, 21), (4, 14), (18, 14))), l(head((18.5, 14), 0, 3.2)), l(L((4, 10.5), (4, 5.5), (18, 5.5))), l(head((18.5, 5.5), 0, 3.2)))

@icon('arrows-turn-to-dots')
def _(): return cat(l(L((3, 4), (15, 4), (15, 13))), l(head((15, 13.5), 90, 3)), *[d(x, 19.5, 1.5) for x in (4, 9.3, 14.7, 20)])

@icon('arrows-up-down-left-right')
def _():
    out = [l(L((2.5, 12), (21.5, 12)), L((12, 2.5), (12, 21.5)))]
    for a in (0, 90, 180, 270):
        out.append(l(head(pt(12, 12, 9.5, a), a, 3)))
    return cat(*out)

@icon('up-down-left-right')
def _():
    arm = P((10.5, 12), (10.5, 6.2), (8.4, 6.2), (12, 1.5), (15.6, 6.2), (13.5, 6.2), (13.5, 12))
    return b(U(*[affinity.rotate(arm, a, origin=(12, 12)) for a in (0, 90, 180, 270)], box(10.5, 10.5, 13.5, 13.5)))

@icon('down-left-and-up-right-to-center')
def _(): return cat(thin_arrow(21, 3, 13.5, 10.5, 3.2), thin_arrow(3, 21, 10.5, 13.5, 3.2))

@icon('up-right-and-down-left-from-center')
def _(): return cat(thin_arrow(13.5, 10.5, 21, 3, 3.2), thin_arrow(10.5, 13.5, 3, 21, 3.2))

@icon('group-arrows-rotate')
def _(): return cat(ICONS['arrows-rotate'](), d(12, 9.8, 1.4), d(9.8, 13.6, 1.4), d(14.2, 13.6, 1.4))


# ---- circles & squares -------------------------------------------------------------------------------------------
def circ():
    return b(C(12, 12, 9.5))


for _nm, _deg in DIRS.items():
    ICONS[f'circle-arrow-{_nm}'] = (lambda deg=_deg: cat(circ(), rot(c(L((7, 12), (17, 12)), L((12.8, 7.8), (17, 12), (12.8, 16.2))), deg)))
    ICONS[f'circle-chevron-{_nm}'] = (lambda deg=_deg: cat(circ(), rot(c(L((10, 7.5), (14.5, 12), (10, 16.5))), deg)))
    ICONS[f'square-caret-{_nm}'] = (lambda deg=_deg: cat(b(R(3, 3, 18, 18, 3)), rot(cat(o(P((9.5, 7.5), (15, 12), (9.5, 16.5))), h(P((9.5, 7.5), (15, 12), (9.5, 16.5)))), deg)))

@icon('square-arrow-up-right')
def _(): return cat(b(R(3, 3, 18, 18, 3)), c(L((8.5, 15.5), (15.5, 8.5)), L((10, 8.5), (15.5, 8.5), (15.5, 14))))

@icon('square-up-right')
def _():
    a = affinity.rotate(fat_arrow_poly(12, 3.6, 9, 5), -45, origin=(12, 12))
    return cat(b(R(3, 3, 18, 18, 3)), o(a), h(a))

@icon('up-right-from-square')
def _():
    a = affinity.rotate(fat_arrow_poly(12, 3.6, 9, 5), -45, origin=(12, 12))
    a = affinity.translate(a, 4, -4)
    return cat(l(L((11, 4.5), (4.5, 4.5), (4.5, 19.5), (19.5, 19.5), (19.5, 13))), b(a))

@icon('share-from-square')
def _(): return cat(l(L((11, 4.5), (3.5, 4.5), (3.5, 20.5), (19.5, 20.5), (19.5, 15))),
                    l(L(bez((9, 15.5), (9, 10), (13, 7.5), (20.5, 7.5)))), l(head((21, 7.5), 0, 3.4)))

@icon('square-share-nodes')
def _(): return cat(b(R(3, 3, 18, 18, 3)), c(L((9.5, 12), (14.5, 8.5)), L((9.5, 12), (14.5, 15.5))),
                    dc(15, 8.2, 1.7), dc(9, 12, 1.7), dc(15, 15.8, 1.7))


# ---- P3 arrows that live in this category ----------------------------------------------------------------------------
@icon('arrows-down-to-people')
def _():
    ppl = tf(ICONS['users'](), lambda g: affinity.translate(affinity.scale(g, 0.55, 0.55, origin=(12, 12)), 0, 5.5))
    return cat(thin_arrow(4, 2.5, 4, 10, 2.6), thin_arrow(20, 2.5, 20, 10, 2.6), ppl)

@icon('jet-fighter-up')
def _(): return cat(b(P((12, 2), (13.3, 6), (13.3, 9), (21, 14.5), (21, 16.5), (13.3, 14.5), (13.3, 18.5), (16, 20.5), (16, 22),
                        (12, 21), (8, 22), (8, 20.5), (10.7, 18.5), (10.7, 14.5), (3, 16.5), (3, 14.5), (10.7, 9), (10.7, 6))))


# generated names for tools/compare.py:
# @icon('left-right') @icon('up-down') @icon('arrows-left-right') @icon('arrows-up-down') @icon('right-from-bracket')
# @icon('right-to-bracket') @icon('arrow-right-from-bracket') @icon('arrow-right-to-bracket') @icon('arrow-up-from-bracket')
# @icon('arrow-right-long') @icon('arrow-down-long') @icon('arrow-left-long') @icon('arrow-up-long')
# @icon('arrow-down-a-z') @icon('arrow-up-z-a') @icon('arrow-down-1-9') @icon('arrow-up-9-1')
# @icon('arrow-down-short-wide') @icon('arrow-down-wide-short') @icon('arrow-up-short-wide') @icon('arrow-up-wide-short')
# @icon('circle-arrow-right') @icon('circle-arrow-down') @icon('circle-chevron-left') @icon('circle-chevron-up')
# @icon('square-caret-right') @icon('square-caret-down') @icon('square-caret-left') @icon('square-caret-up')

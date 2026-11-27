"""Phase 1 - batch 03: Arrows & Navigation."""
from icon_designs import *

DIRS = {'right': 0, 'down': 90, 'left': 180, 'up': 270}


def four(prefix, proto, suffix=''):
    for nm, deg in DIRS.items():
        ICONS[f'{prefix}{nm}{suffix}'] = (lambda deg=deg: rot(proto(), deg))


# -- chevron-like families ------------------------------------------------------------
four('angle-', lambda: l(L((10, 6.5), (15.5, 12), (10, 17.5))))
four('angles-', lambda: l(L((5.5, 6.5), (11, 12), (5.5, 17.5)), L((12.5, 6.5), (18, 12), (12.5, 17.5))))
four('caret-', lambda: b(P((8.5, 6), (15.5, 12), (8.5, 18))))


def fat_arrow():
    return P((6.5, 10.2), (11.5, 10.2), (11.5, 6.8), (17, 12), (11.5, 17.2), (11.5, 13.8), (6.5, 13.8))


def circle_dir():
    a = fat_arrow()
    return cat(b(C(12, 12, 9.5)), o(a), h(a))


four('circle-', circle_dir)


def long_arrow():
    return b(P((2, 9.6), (14, 9.6), (14, 5.5), (22, 12), (14, 18.5), (14, 14.4), (2, 14.4)))


for nm, deg in DIRS.items():
    ICONS[f'{nm}-long'] = (lambda deg=deg: rot(long_arrow(), deg))


@icon('left-right')
def _(): return l(L((3, 12), (21, 12)), L((7, 8), (3, 12), (7, 16)), L((17, 8), (21, 12), (17, 16)))

@icon('up-down')
def _(): return rot(ICONS['left-right'](), 90)

@icon('right-left')
def _(): return cat(b(P((3, 5.7), (14.5, 5.7), (14.5, 3), (20.5, 7.5), (14.5, 12), (14.5, 9.3), (3, 9.3))),
                    ks(P((21, 14.7), (9.5, 14.7), (9.5, 12), (3.5, 16.5), (9.5, 21), (9.5, 18.3), (21, 18.3))))

@icon('maximize')
def _():
    corner = l(L((14, 3.5), (20.5, 3.5), (20.5, 10)), L((20.5, 3.5), (14.5, 9.5)))
    return cat(corner, rot(corner, 90), rot(corner, 180), rot(corner, 270))

@icon('minimize')
def _():
    corner = l(L((15, 3.5), (15, 9), (20.5, 9)), L((15, 9), (20.5, 3.5)))
    return cat(corner, rot(corner, 90), rot(corner, 180), rot(corner, 270))

@icon('resize')
def _(): return l(L((5, 19), (19, 5)), L((12, 5), (19, 5), (19, 12)), L((5, 12), (5, 19), (12, 19)))

@icon('arrows-spin')
def _():
    out = []
    for k_ in range(3):
        a0 = -80 + k_ * 120
        a1 = a0 + 85
        out += rot(cat(l(L(arc(12, 12, 8.5, -80, 5))), l(head(pt(12, 12, 8.5, 5), 95, 3.6))), k_ * 120)
    return out

@icon('currency-exchange')
def _():
    a0, a1 = 200, 335
    tip = pt(12, 12, 9, a1)
    half = cat(l(L(arc(12, 12, 9, a0, a1))), l(head(tip, a1 + 90, 3.6)))
    s_ = 0.42
    dollar = tf(ICONS['dollar-sign'](), lambda g: affinity.scale(g, s_, s_, origin=(12, 12)))
    return cat(half, rot(half, 180), dollar)

@icon('delete-left')
def _(): return cat(b(P((8.5, 4.5), (21.5, 4.5), (21.5, 19.5), (8.5, 19.5), (2.5, 12))),
                    c(L((12.5, 9.5), (17.5, 14.5)), L((17.5, 9.5), (12.5, 14.5))))

@icon('eject')
def _(): return cat(b(P((12, 3.5), (20.5, 13), (3.5, 13))), ks(R(3.5, 16.5, 17, 3.5, 1)))


def repeat_half():
    return cat(l(L((4, 12.5), arc(7.5, 10, 3.5, 180, 270), (20, 6.5))), l(L((16.5, 3), (20, 6.5), (16.5, 10))))


@icon('repeat')
def _(): return cat(repeat_half(), rot(repeat_half(), 180))

@icon('repeat-one')
def _(): return cat(repeat_half(), rot(repeat_half(), 180), l(L((10.6, 10.6), (12.2, 9.6), (12.2, 14.6))))

@icon('reply')
def _(): return l(L((9, 4.5), (3.5, 10), (9, 15.5)), L((3.5, 10), (13, 10), bez((13, 10), (18, 10), (21, 13), (21, 19.5))))

@icon('reply-all')
def _(): return l(L((7, 5), (2, 10), (7, 15)), L((12.5, 5), (7.5, 10), (12.5, 15)),
                  L((7.5, 10), (14, 10), bez((14, 10), (18.5, 10), (21.5, 13), (21.5, 19.5))))

@icon('share')
def _(): return mirror_x(ICONS['reply']())

@icon('retweet')
def _(): return l(L((16, 6.5), (5, 6.5), (5, 16.5)), L((2, 13.5), (5, 16.5), (8, 13.5)),
                  L((8, 17.5), (19, 17.5), (19, 7.5)), L((16, 10.5), (19, 7.5), (22, 10.5)))


def rotate_half(direction=1):
    a0, a1 = 195, 340
    tip = pt(12, 12, 8, a1)
    tri_c = pt(12, 12, 8, a1)
    d_ = math.radians(a1 + 90)
    n_ = (math.cos(d_), math.sin(d_))
    pr = (-n_[1], n_[0])
    tri = P((tri_c[0] + n_[0] * 3, tri_c[1] + n_[1] * 3),
            (tri_c[0] - n_[0] * 1 + pr[0] * 3.2, tri_c[1] - n_[1] * 1 + pr[1] * 3.2),
            (tri_c[0] - n_[0] * 1 - pr[0] * 3.2, tri_c[1] - n_[1] * 1 - pr[1] * 3.2))
    return cat(l(L(arc(12, 12, 8, a0, a1 - 6))), b(tri))


@icon('rotate')
def _(): return cat(rotate_half(), rot(rotate_half(), 180))

@icon('rotate-left')
def _(): return mirror_x(ICONS['rotate-right']())

@icon('shuffle')
def _(): return l(L((3, 7), (7, 7), (15, 17), (20.5, 17)), L((3, 17), (7, 17), (9.4, 14)), L((12.6, 10), (15, 7), (20.5, 7)),
                  L((17.5, 4), (20.5, 7), (17.5, 10)), L((17.5, 14), (20.5, 17), (17.5, 20)))

@icon('sort-up')
def _(): return b(P((12, 4), (18.5, 11), (5.5, 11)))

@icon('sort-down')
def _(): return b(P((12, 20), (18.5, 13), (5.5, 13)))

@icon('turn-down')
def _(): return l(L((4, 5), (12.5, 5), bez((12.5, 5), (15, 5), (17, 7), (17, 9.5)), (17, 20)), L((13, 16), (17, 20), (21, 16)))

@icon('turn-up')
def _(): return mirror_y(ICONS['turn-down']())

# generated families (listed for tools/compare.py): @icon('angle-right') @icon('angle-down') @icon('angle-left') @icon('angle-up') @icon('angles-right') @icon('angles-down') @icon('angles-left') @icon('angles-up') @icon('caret-right') @icon('caret-down') @icon('caret-left') @icon('caret-up') @icon('circle-right') @icon('circle-down') @icon('circle-left') @icon('circle-up') @icon('right-long') @icon('down-long') @icon('left-long') @icon('up-long')

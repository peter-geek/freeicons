"""Phase 1 - batch 02: Alerts & Status."""
from icon_designs import *


def badge_shape(lobes=12, ro=9.8, ri=8.2):
    p = [pt(12, 12, ro if i % 2 == 0 else ri, -90 + i * 180 / lobes) for i in range(lobes * 2)]
    return P(p).buffer(-0.9, quad_segs=8).buffer(0.9, quad_segs=8)


def octagon_shape(r=9.8):
    return P([pt(12, 12, r, 22.5 + i * 45) for i in range(8)])


def xmark_lines(s=3.2):
    return L((12 - s, 12 - s), (12 + s, 12 + s)), L((12 + s, 12 - s), (12 - s, 12 + s))


def plus_lines(s=4):
    return L((12, 12 - s), (12, 12 + s)), L((12 - s, 12), (12 + s, 12))


@icon('badge')
def _(): return b(badge_shape())

@icon('badge-check')
def _(): return cat(b(badge_shape()), c(L((8, 12.3), (10.8, 15), (16, 9.3))))

@icon('badge-alert')
def _(): return cat(b(badge_shape()), c(L((12, 7.3), (12, 12.6))), dc(12, 16.2, 1.25))

@icon('badge-info')
def _(): return cat(b(badge_shape()), dc(12, 7.9, 1.25), c(L((12, 11), (12, 16.6))))

@icon('badge-plus')
def _(): return cat(b(badge_shape()), c(*plus_lines(3.8)))

@icon('badge-minus')
def _(): return cat(b(badge_shape()), c(L((8.2, 12), (15.8, 12))))

@icon('badge-xmark')
def _(): return cat(b(badge_shape()), c(*xmark_lines(3)))

@icon('badge-percent')
def _(): return cat(b(badge_shape()), c(L((8.8, 15.2), (15.2, 8.8))), dc(9, 9, 1.2), dc(15, 15, 1.2))

@icon('ban')
def _(): return l(C(12, 12, 9.5).boundary, L(pt(12, 12, 9.5, 225), pt(12, 12, 9.5, 45)))

@icon('ban-smoking')
def _(): return cat(l(C(12, 12, 9.5).boundary), f(R(5.5, 10.8, 9.2, 2.7, 0.3), R(15.6, 10.8, 2.9, 2.7, 0.3)),
                    cl(L(pt(12, 12, 9.5, 225), pt(12, 12, 9.5, 45))))

@icon('check-double')
def _(): return l(L((2.5, 12.5), (7, 17), (15, 7.5)), L((11.2, 15.7), (12.5, 17), (21.5, 7.5)))

@icon('circle-nodes')
def _():
    a, b_, c_ = (12, 5), (5, 17.5), (19, 17.5)
    return cat(l(L(a, b_), L(b_, c_), L(c_, a)), k(C(*a, 2.8)), k(C(*b_, 2.8)), k(C(*c_, 2.8)))

@icon('exclamation')
def _(): return cat(l(L((12, 3.5), (12, 14.5))), d(12, 19.8, 1.6))

@icon('info')
def _(): return cat(d(12, 4.6, 1.6), l(L((9.5, 9.5), (12, 9.5), (12, 20)), L((9, 20), (15, 20))))

@icon('question')
def _(): return cat(l(L(arc(12, 8, 4.5, 180, 400), (12, 13.2), (12, 15))), d(12, 19.8, 1.5))

@icon('octagon')
def _(): return b(octagon_shape())

@icon('octagon-alert')
def _(): return cat(b(octagon_shape()), c(L((12, 7.3), (12, 12.8))), dc(12, 16.3, 1.25))

@icon('octagon-xmark')
def _(): return cat(b(octagon_shape()), c(*xmark_lines()))

@icon('square-minus')
def _(): return cat(b(R(3, 3, 18, 18, 3)), c(L((7.5, 12), (16.5, 12))))

@icon('square-xmark')
def _(): return cat(b(R(3, 3, 18, 18, 3)), c(*xmark_lines()))

@icon('id-badge')
def _(): return cat(b(R(5, 2.5, 14, 19.5, 2.5)), c(L((10, 6), (14, 6))), c(C(12, 11.8, 2.3).boundary),
                    c(L(bez((8, 18.5), (8.4, 15.6), (15.6, 15.6), (16, 18.5)))))

"""Phase 1 - batch 04: Time & Calendar."""
from icon_designs import *


def cal(x=3.5, y=5, w=17, h=16, header=10, rings=(8, 16), ring_top=2.5):
    return cat(b(R(x, y, w, h, 2.5)), c(L((x, header), (x + w, header))),
               l(L((rings[0], ring_top), (rings[0], y + 2)), L((rings[1], ring_top), (rings[1], y + 2))))


def small_cal():
    return cal(2.5, 4, 15, 15, 9, (6.5, 13.5), 2)


def heart_at(cx, cy, s):
    h_ = ICONS['heart']()[0][1]
    return affinity.translate(affinity.scale(h_, s, s, origin=(12, 12)), cx - 12, cy - 12)


def star_at(cx, cy, ro, ri=None):
    ri = ri or ro * 0.45
    return P([pt(cx, cy + 0.4, ro if i % 2 == 0 else ri, -90 + i * 36) for i in range(10)])


def badge_mod(kind, cx=17.5, cy=17.5, r=4.6):
    """A small modifier disc in the bottom-right corner (clock, plus, check, alert...)."""
    out = k(C(cx, cy, r))
    s = r * 0.48
    if kind == 'clock':
        out += c(L((cx, cy - s), (cx, cy), (cx + s * 0.8, cy + s * 0.5)))
    elif kind == 'plus':
        out += c(L((cx, cy - s), (cx, cy + s)), L((cx - s, cy), (cx + s, cy)))
    elif kind == 'check':
        out += c(L((cx - s, cy + 0.1), (cx - s * 0.25, cy + s * 0.8), (cx + s, cy - s * 0.7)))
    elif kind == 'alert':
        out += c(L((cx, cy - s), (cx, cy + s * 0.25))) + dc(cx, cy + s * 0.95, 0.75)
    return out


CENTER = (12, 15.5)


@icon('calendar')
def _(): return cal()

@icon('calendar-days')
def _(): return cat(cal(), dc(8, 14, 1), dc(12, 14, 1), dc(16, 14, 1), dc(8, 17.5, 1), dc(12, 17.5, 1), dc(16, 17.5, 1))

@icon('calendar-day')
def _(): return cat(cal(), kf(R(7, 13, 4.5, 4.5, 0.8)))

@icon('calendar-week')
def _(): return cat(cal(), kf(R(7, 13.5, 10, 3.5, 0.8)))

@icon('calendar-dot')
def _(): return cat(cal(), dc(12, 15.5, 2.2))

@icon('calendar-check')
def _(): return cat(cal(), c(L((8.7, 15.5), (11, 17.8), (15.5, 13.2))))

@icon('calendar-plus')
def _(): return cat(cal(), c(L((12, 12.7), (12, 18.3)), L((9.2, 15.5), (14.8, 15.5))))

@icon('calendar-minus')
def _(): return cat(cal(), c(L((9.2, 15.5), (14.8, 15.5))))

@icon('calendar-xmark')
def _(): return cat(cal(), c(L((9.7, 13.2), (14.3, 17.8)), L((14.3, 13.2), (9.7, 17.8))))

@icon('calendar-heart')
def _():
    hs = heart_at(12, 15.6, 0.34)
    return cat(cal(), o(hs), h(hs))

@icon('calendar-star')
def _():
    st = star_at(12, 15.3, 3.6)
    return cat(cal(), o(st), h(st))

@icon('calendar-range')
def _(): return cat(cal(), c(L((7.5, 14), (16.5, 14)), L((7.5, 17.5), (12.5, 17.5))))

@icon('calendar-clock')
def _(): return cat(small_cal(), badge_mod('clock'))

@icon('calendar-search')
def _(): return cat(small_cal(), k(C(16.5, 16.5, 3.6)), l(L((19.2, 19.2), (21.7, 21.7))))

@icon('clock-plus')
def _(): return cat(b(C(11, 11, 8.5)), c(L((11, 6.5), (11, 11), (13.5, 12.5))), badge_mod('plus'))

@icon('clock-check')
def _(): return cat(b(C(11, 11, 8.5)), c(L((11, 6.5), (11, 11), (13.5, 12.5))), badge_mod('check'))

@icon('clock-alert')
def _(): return cat(b(C(11, 11, 8.5)), c(L((11, 6.5), (11, 11), (13.5, 12.5))), badge_mod('alert'))


def alarm_frame():
    return cat(l(L((2.5, 6.5), (6.5, 2.5)), L((17.5, 2.5), (21.5, 6.5)), L((6.7, 19.3), (5, 21)), L((17.3, 19.3), (19, 21))))


@icon('alarm-clock')
def _(): return cat(b(C(12, 13, 8)), c(L((12, 9), (12, 13), (14.5, 15))), alarm_frame())

@icon('alarm-plus')
def _(): return cat(b(C(12, 13, 8)), c(L((12, 9.5), (12, 16.5)), L((8.5, 13), (15.5, 13))), alarm_frame())

@icon('alarm-check')
def _(): return cat(b(C(12, 13, 8)), c(L((8.8, 13.2), (11, 15.4), (15.3, 10.8))), alarm_frame())


def hourglass_frame():
    glass = P((6.5, 3), (17.5, 3), (17.5, 6), (12.6, 12), (17.5, 18), (17.5, 21), (6.5, 21), (6.5, 18), (11.4, 12), (6.5, 6))
    return cat(b(glass), h(glass.buffer(-0.9)), l(L((4.5, 3), (19.5, 3)), L((4.5, 21), (19.5, 21))))


@icon('hourglass-start')
def _(): return cat(hourglass_frame(), kf(P((9.2, 6.6), (14.8, 6.6), (12, 10))))

@icon('hourglass-half')
def _(): return cat(hourglass_frame(), kf(P((10.3, 8.3), (13.7, 8.3), (12, 10.2))), kf(P((12, 15.6), (14.6, 18.2), (9.4, 18.2))))

@icon('hourglass-end')
def _(): return cat(hourglass_frame(), kf(P((12, 14), (14.8, 17.5), (9.2, 17.5))))

"""Phase 1 - batch 01: Interface."""
from icon_designs import *


def base(name):
    return ICONS[name]()


def heart_shape():
    return base('heart')[0][1]


def bookmark_shape():
    return P((6, 3), (18, 3), (18, 21), (12, 16.5), (6, 21))


def frame(r=2.5):
    return R(3, 3, 18, 18, r)


def gear_shape(cx, cy, ro, ri, n=8, two=10, twi=16):
    p = []
    for i in range(n):
        a = i * 360 / n
        p += arc(cx, cy, ri, a - twi - 1, a - twi)
        p += arc(cx, cy, ro, a - two, a + two)
        p += arc(cx, cy, ri, a + twi, a + 360 / n - twi)
    return P(p)


SLASH = L((3, 3), (21, 21))


@icon('app-window')
def _(): return cat(b(R(2.5, 4, 19, 16, 2.5)), c(L((2.5, 8.5), (21.5, 8.5))),
                    dc(5.6, 6.25, 0.8, fixed=True), dc(8.1, 6.25, 0.8, fixed=True), dc(10.6, 6.25, 0.8, fixed=True))

@icon('bars-progress')
def _(): return cat(b(R(2.5, 4, 19, 6, 3)), kf(R(4.75, 6, 9, 2, 1)),
                    b(R(2.5, 14, 19, 6, 3)), kf(R(4.75, 16, 13.5, 2, 1)))

@icon('bookmark-check')
def _(): return cat(b(bookmark_shape()), c(L((9, 9.5), (11.2, 11.7), (15, 7.6))))

@icon('bookmark-plus')
def _(): return cat(b(bookmark_shape()), c(L((12, 6.5), (12, 12.5)), L((9, 9.5), (15, 9.5))))

@icon('bookmark-minus')
def _(): return cat(b(bookmark_shape()), c(L((9, 9.5), (15, 9.5))))

@icon('bookmark-slash')
def _(): return cat(b(bookmark_shape()), cl(SLASH))

@icon('border-all')
def _(): return cat(b(frame(2)), c(L((12, 3), (12, 21)), L((3, 12), (21, 12))))

@icon('border-none')
def _():
    pts_ = [(x, y) for x in (3, 7.5, 12, 16.5, 21) for y in (3, 7.5, 12, 16.5, 21) if x in (3, 21) or y in (3, 21)]
    return cat(*[d(x, y, 1.15) for x, y in pts_])

@icon('bot')
def _(): return cat(b(R(4, 8, 16, 12, 3.5)), l(L((12, 8), (12, 5))), d(12, 3.6, 1.4),
                    dc(9, 13.2, 1.4), dc(15, 13.2, 1.4), c(L((10, 16.8), (14, 16.8))),
                    l(L((2, 12.5), (2, 15.5)), L((22, 12.5), (22, 15.5))))

@icon('columns-2')
def _(): return cat(b(R(3, 4, 18, 16, 2)), c(L((12, 4), (12, 20))))

@icon('columns-3')
def _(): return cat(b(R(3, 4, 18, 16, 2)), c(L((9, 4), (9, 20)), L((15, 4), (15, 20))))

@icon('rows-2')
def _(): return cat(b(R(3, 3, 18, 18, 2)), c(L((3, 12), (21, 12))))

@icon('rows-3')
def _(): return cat(b(R(3, 3, 18, 18, 2)), c(L((3, 9), (21, 9)), L((3, 15), (21, 15))))

@icon('command')
def _():
    loop = l(L(arc(6.5, 6.5, 2.5, 90, 360)))
    return cat(loop, rot(loop, 90), rot(loop, 180), rot(loop, 270),
               l(L((9, 6.5), (9, 17.5)), L((15, 6.5), (15, 17.5)), L((6.5, 9), (17.5, 9)), L((6.5, 15), (17.5, 15))))

@icon('computer-mouse')
def _(): return cat(b(R(5.5, 2.5, 13, 19, 6.5)), c(L((12, 2.5), (12, 9.5)), L((5.5, 9.5), (18.5, 9.5))))

@icon('crosshairs')
def _(): return cat(l(C(12, 12, 7.5).boundary),
                    l(L((12, 1.5), (12, 7)), L((12, 17), (12, 22.5)), L((1.5, 12), (7, 12)), L((17, 12), (22.5, 12))),
                    d(12, 12, 1.3))

@icon('enter-key')
def _(): return l(L((19.5, 4.5), (19.5, 13), (4.5, 13)), L((9, 8.5), (4.5, 13), (9, 17.5)))

@icon('escape-key')
def _(): return l(L(arc(13, 13, 8, 255, 555)), L((3.5, 3.5), (10.5, 10.5)), L((3.5, 9), (3.5, 3.5), (9, 3.5)))

@icon('option-key')
def _(): return l(L((3, 6), (8.5, 6), (15.5, 18), (21, 18)), L((14, 6), (21, 6)))

@icon('shift-key')
def _(): return b(P((12, 3), (21, 12), (16, 12), (16, 20.5), (8, 20.5), (8, 12), (3, 12)))

@icon('space-key')
def _(): return l(L((3, 9.5), (3, 15), (21, 15), (21, 9.5)))

@icon('tab-key')
def _(): return l(L((3, 12), (18, 12)), L((13, 7), (18, 12), (13, 17)), L((21.5, 5), (21.5, 19)))

@icon('gears')
def _(): return cat(b(gear_shape(8.5, 8.5, 6.8, 5.1)), o(C(8.5, 8.5, 2.1).boundary), h(C(8.5, 8.5, 2.3)),
                    k(gear_shape(18, 18, 4.4, 3.3, n=6, two=13, twi=21)), o(C(18, 18, 1.2).boundary),
                    h(C(18, 18, 1.3)))

@icon('grip-lines')
def _(): return l(L((4, 9), (20, 9)), L((4, 15), (20, 15)))

@icon('heart-crack')
def _(): return cat(b(heart_shape()), cl(L((12, 5.6), (10, 9.8), (13.6, 12.6), (11.2, 18.5))))

@icon('heart-plus')
def _(): return cat(b(heart_shape()), c(L((12, 8), (12, 15)), L((8.5, 11.5), (15.5, 11.5))))

@icon('heart-minus')
def _(): return cat(b(heart_shape()), c(L((8.5, 11.5), (15.5, 11.5))))

@icon('heart-slash')
def _(): return cat(b(heart_shape()), cl(SLASH))

@icon('kanban')
def _(): return cat(b(R(3, 3.5, 4.4, 13, 1.4)), ks(R(9.8, 3.5, 4.4, 8, 1.4)), ks(R(16.6, 3.5, 4.4, 17, 1.4)))

@icon('layout-dashboard')
def _(): return cat(b(R(3, 3, 7.5, 9.5, 1.5)), ks(R(13.5, 3, 7.5, 5.5, 1.5)), ks(R(13.5, 11.5, 7.5, 9.5, 1.5)), ks(R(3, 15.5, 7.5, 5.5, 1.5)))

@icon('layout-grid')
def _(): return cat(*[(b if (x, y) == (3, 3) else ks)(R(x, y, 3.6, 3.6, 0.9)) for x in (3, 10.2, 17.4) for y in (3, 10.2, 17.4)])

@icon('layout-list')
def _(): return cat(b(R(3, 4, 5.5, 5.5, 1.3), R(3, 14.5, 5.5, 5.5, 1.3)),
                    l(L((11.5, 5.5), (21, 5.5)), L((11.5, 8.5), (17.5, 8.5)), L((11.5, 16), (21, 16)), L((11.5, 19), (17.5, 19))))

@icon('link-plus')
def _(): return cat(move(scale(base('link'), 0.8), -1.8, -1.8), cl(L((18.5, 14.5), (18.5, 22.5)), L((14.5, 18.5), (22.5, 18.5))))

@icon('link-slash')
def _(): return cat(base('link'), cl(SLASH))

@icon('menu-fold')
def _(): return l(L((3, 5), (21, 5)), L((11, 10), (21, 10)), L((11, 14), (21, 14)), L((3, 19), (21, 19)),
                  L((7, 9), (3.5, 12), (7, 15)))

@icon('menu-unfold')
def _(): return l(L((3, 5), (21, 5)), L((11, 10), (21, 10)), L((11, 14), (21, 14)), L((3, 19), (21, 19)),
                  L((3.5, 9), (7, 12), (3.5, 15)))

@icon('pager')
def _(): return cat(b(R(2, 5, 20, 14, 3)), c(R(5, 8, 14, 4.5, 1).boundary), dc(7, 15.8, 1), dc(10.5, 15.8, 1))

@icon('panel-left')
def _(): return cat(b(frame()), c(L((9.5, 3), (9.5, 21))))

@icon('panel-right')
def _(): return cat(b(frame()), c(L((14.5, 3), (14.5, 21))))

@icon('panel-top')
def _(): return cat(b(frame()), c(L((3, 9.5), (21, 9.5))))

@icon('panel-bottom')
def _(): return cat(b(frame()), c(L((3, 14.5), (21, 14.5))))

@icon('sidebar')
def _(): return cat(b(frame()), c(L((10, 3), (10, 21))),
                    c(L((5.75, 7), (7.25, 7)), L((5.75, 10), (7.25, 10)), L((5.75, 13), (7.25, 13))))

@icon('split-view')
def _(): return cat(b(R(2.5, 4, 8, 16, 2)), ks(R(13.5, 4, 8, 16, 2)))

@icon('solar-panel')
def _(): return cat(b(P((5, 3.5), (19, 3.5), (21.5, 15), (2.5, 15))),
                    c(L((12, 3.5), (12, 15)), L((3.75, 9.25), (20.25, 9.25)), L((9.7, 3.5), (8.8, 15)), L((14.3, 3.5), (15.2, 15))),
                    l(L((12, 15), (12, 20.5)), L((8, 20.5), (16, 20.5))))

@icon('shuttle-space')
def _(): return cat(b(P((3, 9.5), (15, 9.5), bez((15, 9.5), (19, 9.5), (22, 11), (22, 12)),
                        bez((22, 12), (22, 13), (19, 14.5), (15, 14.5)), (3, 14.5))),
                    b(P((6, 9.5), (11.5, 9.5), (8.5, 4), (6, 4)), P((6, 14.5), (11.5, 14.5), (8.5, 20), (6, 20))),
                    c(L((16.5, 11.2), (18.5, 11.2))),
                    l(L((1, 11), (3, 11)), L((1, 13), (3, 13))))

@icon('table-cells')
def _(): return cat(b(R(3, 3, 18, 18, 2)), c(L((9, 3), (9, 21)), L((15, 3), (15, 21)), L((3, 9), (21, 9)), L((3, 15), (21, 15))))

@icon('table-list')
def _(): return cat(b(R(3, 3, 18, 18, 2)), c(L((3, 9), (21, 9)), L((3, 15), (21, 15)), L((8.5, 3), (8.5, 21))))

@icon('thumbtack-slash')
def _(): return cat(base('thumbtack'), cl(SLASH))

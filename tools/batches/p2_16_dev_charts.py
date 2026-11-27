"""Phase 2 - batch 16: Development + Charts & Data."""
from icon_designs import *
from p1_10_files import mod_lock
from p1_05_users import mod_gear
from p2_13_ui_misc import mod, scaled
from p2_15_arrows import thin_arrow

SLASH = L((3, 3), (21, 21))


def axes():
    return l(L((3, 3), (3, 21), (21, 21)))


# ---- renames found by the market comparison --------------------------------------------------------
ICONS['robot'] = ICONS.pop('bot')
ICONS['chart-column'] = ICONS.pop('chart-bar')

@icon('chart-bar')
def _(): return cat(axes(), b(R(6.5, 5, 9, 3, 0.6)), ks(R(6.5, 10.5, 13, 3, 0.6)), ks(R(6.5, 16, 6, 3, 0.6)))


# ---- development ---------------------------------------------------------------------------------------
@icon('api')
def _(): return cat(b(R(2, 6, 20, 12, 3)), w(text_geom('API', 12 - text_width('API', 1.2) / 2, 9.4, 1.2, 0.95)))

@icon('braces')
def _():
    lb = L((9, 3.5), (7.5, 3.5), (6, 5), (6, 10), (4, 12), (6, 14), (6, 19), (7.5, 20.5), (9, 20.5))
    return l(lb, affinity.scale(lb, -1, 1, origin=(12, 12)))

@icon('brackets')
def _():
    lb = L((8.5, 3.5), (4.5, 3.5), (4.5, 20.5), (8.5, 20.5))
    return l(lb, affinity.scale(lb, -1, 1, origin=(12, 12)))

@icon('blocks')
def _(): return cat(b(R(3, 12.5, 8.5, 8.5, 1.2)), ks(R(12.5, 12.5, 8.5, 8.5, 1.2)), ks(R(3, 3, 8.5, 8.5, 1.2)),
                    ks(affinity.rotate(R(13.6, 3.6, 6.4, 6.4, 1), 45, origin=(16.8, 6.8))))

@icon('bug-slash')
def _(): return cat(ICONS['bug'](), cl(SLASH))

@icon('component')
def _():
    dia = lambda x, y: affinity.rotate(R(x - 2.6, y - 2.6, 5.2, 5.2, 0.6), 45, origin=(x, y))
    return cat(b(dia(12, 5)), ks(dia(5, 12)), ks(dia(19, 12)), ks(dia(12, 19)))

@icon('container')
def _(): return cat(b(R(2.5, 6, 19, 12, 1.5)), c(L((7.2, 6), (7.2, 18)), L((12, 6), (12, 18)), L((16.8, 6), (16.8, 18))))


def node(x, y, r=2.3):
    return k(C(x, y, r))


@icon('code-branch')
def _(): return cat(l(L((6, 6), (6, 18)), L((18, 9.3), bez((18, 9.3), (18, 13.5), (13, 14.5), (6, 15.5)))), node(6, 4.7), node(6, 19.3), node(18, 7))

@icon('code-commit')
def _(): return cat(l(L((2, 12), (22, 12))), node(12, 12, 4))

@icon('code-compare')
def _(): return cat(l(L((6, 7), (6, 15), bez((6, 15), (6, 16.8), (7, 17.5), (9, 17.5)), (13, 17.5))), l(head((13.5, 17.5), 0, 2.8)),
                    l(L((18, 17), (18, 9), bez((18, 9), (18, 7.2), (17, 6.5), (15, 6.5)), (11, 6.5))), l(head((10.5, 6.5), 180, 2.8)),
                    node(6, 4.7), node(18, 19.3))

@icon('code-fork')
def _(): return cat(l(L((6, 7), (6, 8.5), bez((6, 8.5), (6, 11), (8, 12), (12, 12)), bez((12, 12), (16, 12), (18, 11), (18, 8.5)), (18, 7)),
                      L((12, 12), (12, 17.2))), node(6, 4.7), node(18, 4.7), node(12, 19.3))

@icon('code-merge')
def _(): return cat(l(L((6, 7), (6, 17)), L(bez((6, 7.5), (6, 11.5), (10, 13), (15.7, 13)))), node(6, 4.7), node(6, 19.3), node(18, 13))

@icon('code-pull-request')
def _(): return cat(l(L((6, 7), (6, 17)), L((18, 17), (18, 9), bez((18, 9), (18, 7), (17, 5.5), (15, 5.5)), (11, 5.5))), l(head((10.5, 5.5), 180, 2.8)),
                    node(6, 4.7), node(6, 19.3), node(18, 19.3))

@icon('git-graph')
def _(): return cat(l(L((6, 7), (6, 17)), L(bez((6, 8.5), (12, 8.5), (18, 9), (18, 13.2)))), node(6, 4.7), node(6, 19.3), node(18, 15.5))

@icon('laptop-code')
def _(): return cat(b(R(4.5, 4, 15, 11, 1.5)), b(R(2, 17.5, 20, 2, 1)), c(L((10, 7.3), (8, 9.5), (10, 11.7)), L((14, 7.3), (16, 9.5), (14, 11.7))))

@icon('memory')
def _():
    pins = [L((x, 16), (x, 18.5)) for x in (4.5, 7.5, 10.5, 13.5, 16.5, 19.5)]
    return cat(b(R(2, 6.5, 20, 9.5, 1)), c(R(4.8, 9, 3.4, 4.5, 0.4).boundary, R(10.3, 9, 3.4, 4.5, 0.4).boundary, R(15.8, 9, 3.4, 4.5, 0.4).boundary), l(*pins))

@icon('microchip')
def _():
    pins = []
    for v in (9, 12, 15):
        pins += [L((v, 2.5), (v, 6)), L((v, 18), (v, 21.5)), L((2.5, v), (6, v)), L((18, v), (21.5, v))]
    return cat(l(*pins), b(R(6, 6, 12, 12, 2)), c(R(9.3, 9.3, 5.4, 5.4, 0.8).boundary))

@icon('network-wired')
def _(): return cat(l(L((12, 7.5), (12, 16.5)), L((4.5, 12), (19.5, 12)), L((4.5, 12), (4.5, 16.5)), L((19.5, 12), (19.5, 16.5))),
                    b(R(6.5, 2.5, 11, 5, 1)), ks(R(2, 16.5, 5, 5, 1)), ks(R(9.5, 16.5, 5, 5, 1)), ks(R(17, 16.5, 5, 5, 1)))

@icon('sitemap')
def _(): return cat(l(L((12, 8), (12, 12)), L((5, 12), (19, 12)), L((5, 12), (5, 15)), L((19, 12), (19, 15))),
                    b(R(8.5, 2.5, 7, 5.5, 1.2)), ks(R(1.5, 15, 7, 6, 1.2)), ks(R(15.5, 15, 7, 6, 1.2)))

@icon('puzzle-piece')
def _(): return b(U(R(3, 7, 13.5, 14, 1.5), C(9.75, 6.2, 2.6), C(17.3, 14, 2.6)))

@icon('terminal-square')
def _(): return cat(b(R(3, 3, 18, 18, 3)), c(L((7.5, 9), (10.5, 12), (7.5, 15)), L((12.5, 15.5), (16.5, 15.5))))

@icon('webhook')
def _(): return cat(l(L(bez((12, 6.2), (8.5, 7.5), (7.5, 11.5), (9, 14.5))), L(bez((7.8, 17.5), (11, 20), (15.5, 19.5), (16.5, 17.5))),
                      L(bez((14, 7.5), (16.5, 9.5), (18, 12.5), (18.5, 15.2)))),
                    node(12, 5.5), node(5.5, 17.5), node(18.5, 17.5))


def db_small():
    return scaled(ICONS['database'](), 0.84, 10, 10.6)


ICONS['database-plus'] = lambda: cat(db_small(), mod('plus'))
ICONS['database-zap'] = lambda: cat(db_small(), mod('bolt'))
ICONS['database-lock'] = lambda: cat(db_small(), mod_lock())

@icon('database-backup')
def _():
    cx, cy = 17.5, 17.5
    return cat(db_small(), k(C(cx, cy, 4.4)), c(L(arc(cx, cy, 2.2, 200, 470))), c(L((cx - 2.6, cy - 2.8), (cx - 2.1, cy - 0.8), (cx - 0.1, cy - 1.2))))


def server_small():
    return scaled(ICONS['server'](), 0.84, 10, 10.6)


ICONS['server-cog'] = lambda: cat(server_small(), mod_gear())
ICONS['server-slash'] = lambda: cat(ICONS['server'](), cl(SLASH))

@icon('server-crash')
def _(): return cat(server_small(), k(C(17.5, 17.5, 4.4)), c(L((18.5, 14.6), (16.4, 17.6), (18.6, 17.6), (16.6, 20.6))))

@icon('server-network')
def _(): return cat(b(R(3, 2.5, 18, 6.5, 2)), ks(R(3, 10.5, 18, 6.5, 2)), dc(7, 5.75, 1), dc(7, 13.75, 1),
                    l(L((12, 17), (12, 19.5)), L((4, 19.5), (20, 19.5))), d(12, 19.5, 1.6))


# ---- charts --------------------------------------------------------------------------------------------------
@icon('activity')
def _(): return l(L((2, 12), (6, 12), (9, 4), (15, 20), (18, 12), (22, 12)))

@icon('chart-area')
def _(): return cat(axes(), b(P((6, 18), (6, 13), (10, 9), (14, 12), (19.5, 6), (19.5, 18))))

@icon('chart-bubble')
def _(): return cat(axes(), b(C(8.5, 15, 2.4)), ks(C(14, 8.5, 3.4)), ks(C(17.8, 16.5, 1.9)))

@icon('chart-scatter')
def _(): return cat(axes(), *[d(x, y, 1.5) for x, y in ((7.5, 16), (10, 11), (12.5, 14.5), (15, 8), (17.5, 12), (19, 5.5))])

@icon('chart-spline')
def _(): return cat(axes(), l(L(bez((6.5, 17), (9.5, 4), (12.5, 18), (15.5, 10)), bez((15.5, 10), (17, 6), (18.5, 6), (20.5, 5)))))

@icon('chart-candlestick')
def _(): return cat(l(L((7, 3), (7, 19)), L((17, 5), (17, 21))), k(R(4.8, 6.5, 4.4, 9, 0.8)), k(R(14.8, 9, 4.4, 7.5, 0.8)))

@icon('chart-simple')
def _(): return cat(b(R(3, 13, 4.5, 8, 1)), ks(R(9.75, 3, 4.5, 18, 1)), ks(R(16.5, 8, 4.5, 13, 1)))

@icon('chart-histogram')
def _(): return cat(l(L((1.5, 20.5), (22.5, 20.5))),
                    b(P((3, 20.5), (3, 13.5), (7.5, 13.5), (7.5, 6), (12, 6), (12, 9.5), (16.5, 9.5), (16.5, 15), (21, 15), (21, 20.5))),
                    c(L((7.5, 13.5), (7.5, 20.5)), L((12, 9.5), (12, 20.5)), L((16.5, 15), (16.5, 20.5))))

@icon('chart-waterfall')
def _(): return cat(l(L((1.5, 21.5), (22.5, 21.5))), b(R(1.6, 4, 4, 15, 0.8)), ks(R(7.2, 4, 4, 5, 0.8)),
                    ks(R(12.8, 9, 4, 5, 0.8)), ks(R(18.4, 14, 4, 5, 0.8)))

@icon('chart-gantt')
def _(): return cat(axes(), b(R(6, 5, 8, 3, 0.8)), ks(R(10, 10.5, 9, 3, 0.8)), ks(R(8, 16, 6, 3, 0.8)))

@icon('chart-funnel')
def _(): return cat(b(R(2.5, 4, 19, 4, 1)), ks(R(5.5, 10, 13, 4, 1)), ks(R(8.5, 16, 7, 4, 1)))

@icon('chart-donut')
def _(): return cat(b(C(12, 12, 9.5)), o(C(12, 12, 4.4)), h(C(12, 12, 4.4)),
                    c(L(pt(12, 12, 4.4, -90), pt(12, 12, 9.6, -90)), L(pt(12, 12, 4.4, 30), pt(12, 12, 9.6, 30)), L(pt(12, 12, 4.4, 150), pt(12, 12, 9.6, 150))))

@icon('chart-radar')
def _():
    hexa = P([pt(12, 12, 10, -90 + i * 60) for i in range(6)])
    data = P([pt(12, 12, r, -90 + i * 60) for i, r in enumerate((7.4, 3, 6.6, 4.4, 6.9, 2.6))])
    return cat(l(hexa.boundary), k(data))

@icon('chart-diagram')
def _(): return cat(l(L((12, 8), (12, 11.5)), L((6, 11.5), (18, 11.5)), L((6, 11.5), (6, 15)), L((18, 11.5), (18, 15))),
                    b(R(8, 2.5, 8, 5.5, 1.2)), k(C(6, 18.5, 3.3)), ks(R(14.5, 15, 7, 7, 1.2)))

@icon('diagram-next')
def _(): return cat(b(R(2.5, 2.5, 19, 7.5, 1.5)), l(L((12, 10), (12, 15))), l(head((12, 15.2), 90, 2.4)), k(R(2.5, 16, 19, 5.5, 1.5)))

@icon('diagram-successor')
def _(): return cat(l(R(2.5, 2.5, 11, 6.5, 1.5).boundary, L((13.5, 5.75), bez((13.5, 5.75), (17, 5.75), (18.5, 7), (18.5, 11.6)))),
                    l(head((18.5, 12), 90, 2.4)), b(R(2.5, 14.5, 19, 7, 1.5)))

@icon('diagram-predecessor')
def _(): return cat(b(R(2.5, 2.5, 11, 6.5, 1.5)), l(L((13.5, 5.75), bez((13.5, 5.75), (17, 5.75), (18.5, 7), (18.5, 11.6)))),
                    l(head((18.5, 12), 90, 2.4)), l(R(2.5, 14.5, 19, 7, 1.5).boundary))

@icon('diagram-project')
def _(): return cat(l(L((6, 8.5), (6, 15.5)), L((9.5, 5.5), (12, 5.5), (12, 12), (14.5, 12))),
                    b(R(2.5, 2.5, 7, 6, 1)), ks(R(14.5, 9, 7, 6, 1)), ks(R(2.5, 15.5, 7, 6, 1)))

@icon('calculator')
def _():
    keys = [dc(x, y, 0.95, fixed=True) for x in (8.5, 12, 15.5) for y in (13, 16.2, 19.2)]
    return cat(b(R(4.5, 2.5, 15, 19.5, 2.5)), c(R(7.5, 5.5, 9, 4, 0.8).boundary), *keys)

@icon('function-square')
def _(): return cat(b(R(3, 3, 18, 18, 3)), c(L(bez((15.5, 7), (14, 5.8), (11.8, 6.2), (11.3, 8.5)), (9.6, 16.2), bez((9.6, 16.2), (9.2, 18), (7.8, 18.3), (6.8, 17.6))),
                                            L((9, 10.8), (14.5, 10.8))))


def gauge_face(full=True):
    return b(C(12, 12, 9.5)) if full else b(P(arc(12, 15.5, 9.5, 180, 360)))


ICONS['gauge'] = lambda: cat(gauge_face(), c(L((12, 12.5), (8.2, 8.7))), dc(12, 12.5, 1.6))
ICONS['gauge-high'] = lambda: cat(gauge_face(), c(L((12, 12.5), (16.2, 8.3))), dc(12, 12.5, 1.6))
ICONS['gauge-simple'] = lambda: cat(gauge_face(False), c(L((12, 15.5), (8.2, 10.5))), dc(12, 15.5, 1.6))
ICONS['gauge-simple-high'] = lambda: cat(gauge_face(False), c(L((12, 15.5), (16.3, 10.8))), dc(12, 15.5, 1.6))

@icon('pi-symbol')
def _(): return l(L((3.5, 6), (20.5, 6)), L((8.8, 6), bez((8.8, 6), (8.8, 13), (7.5, 18), (5.5, 20))), L((15.3, 6), (15.3, 17), bez((15.3, 17), (15.3, 19.5), (17.5, 20.3), (20, 19))))

@icon('sigma')
def _(): return l(L((18.5, 4), (5, 4), (12, 12), (5, 20), (18.5, 20)))

@icon('timeline')
def _(): return cat(l(L((1.5, 12), (22.5, 12)), L((4.5, 10), (4.5, 3.5)), L((12, 14), (12, 20.5)), L((19.5, 10), (19.5, 3.5))),
                    node(4.5, 12, 1.9), node(12, 12, 1.9), node(19.5, 12, 1.9))

@icon('variable')
def _():
    lp = L(bez((6.5, 3.5), (2.5, 8), (2.5, 16), (6.5, 20.5)))
    return l(lp, affinity.scale(lp, -1, 1, origin=(12, 12)), L((9, 8.5), (15, 15.5)), L((15, 8.5), (9, 15.5)))


# generated names for tools/compare.py:
# @icon('robot') @icon('chart-column') @icon('database-plus') @icon('database-zap') @icon('database-lock')
# @icon('server-cog') @icon('server-slash') @icon('gauge') @icon('gauge-high') @icon('gauge-simple') @icon('gauge-simple-high')

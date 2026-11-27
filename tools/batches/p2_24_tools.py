"""Phase 2 - batch 24: Tools & Construction."""
from icon_designs import *
from p2_13_ui_misc import scaled
from p1_12_commerce import truck
from p1_01_interface import base


def wrench_geom():
    head = C(16.4, 7.6, 5.2)
    handle = affinity.rotate(R(10.6, 6.2, 3.6, 18, 1.8), 45, origin=(12.4, 11.6))
    jaw = affinity.rotate(R(14.8, 0, 3.2, 7.4, 0.4), 45, origin=(16.4, 7.6))
    return U(head, handle).difference(jaw)


def screwdriver_parts():
    return cat(b(R(9.5, 1.5, 5, 9.5, 2.3)), ks(R(10.3, 11, 3.4, 2, 0.4)), l(L((12, 13), (12, 20.4))), f(P((10.9, 20.2), (13.1, 20.2), (12, 22.6))))


@icon('wrench')
def _(): return b(wrench_geom())

@icon('screwdriver')
def _(): return rot(screwdriver_parts(), 45)

@icon('screwdriver-wrench')
def _():
    wr = affinity.scale(wrench_geom(), -1, 1, origin=(12, 12))
    return cat(rot(screwdriver_parts(), 45), k(wr))

@icon('hammer')
def _(): return rot(cat(b(P((3.5, 3.4), (7, 3), (19.5, 3), (19.5, 8.6), (7, 8.6), (3.5, 8.2), (5.2, 5.8))), ks(R(10.4, 8.6, 3.2, 13.4, 1.4))), 40)

@icon('gavel')
def _():
    parts = cat(b(R(3, 5, 6.6, 14, 1.5)), ks(R(9.6, 10.6, 12.6, 2.8, 1.4)))
    return cat(tf(parts, lambda g: affinity.translate(affinity.rotate(g, 45, origin=(12, 12)), -1.2, -2.6)), ks(R(2, 19, 10.5, 2.8, 1)))

@icon('magnet')
def _():
    outer = U(R(3, 3, 18, 9), C(12, 12, 9).intersection(box(0, 12, 24, 24)))
    inner = U(R(9, 1, 6, 11), C(12, 12, 3))
    return cat(b(outer.difference(inner)), c(L((3, 7.4), (9, 7.4)), L((15, 7.4), (21, 7.4))))

@icon('toolbox')
def _(): return cat(l(L((8, 8.5), (8, 4.8), (16, 4.8), (16, 8.5))), b(R(2, 8.5, 20, 12.5, 1.5)), c(L((2, 13.2), (22, 13.2))), ks(R(10.4, 11.6, 3.2, 3.2, 0.6)))

@icon('tape')
def _(): return cat(ks(R(10, 16.2, 12.5, 3.4, 0.4)), b(C(10, 11.6, 7.6)), o(C(10, 11.6, 2.6).boundary), h(C(10, 11.6, 2.6)))

@icon('bucket')
def _(): return cat(l(L(arc(12, 8, 8, 180, 360))), b(P((3.5, 8), (20.5, 8), (18.4, 21.5), (5.6, 21.5))), c(L((4.2, 11.6), (19.8, 11.6))))

@icon('trowel')
def _():
    handle = affinity.rotate(R(13, 6.6, 9, 3.4, 1.6), -45, origin=(17.5, 8.3))
    return cat(b(P((2.5, 21.5), (5.2, 11.4), (12.6, 18.8))), l(L((9, 15.1), (13.4, 10.7))), ks(handle))

@icon('trowel-bricks')
def _():
    handle = affinity.rotate(R(13, 6.6, 9, 3.4, 1.6), -45, origin=(17.5, 8.3))
    trowel = scaled(cat(b(P((2.5, 21.5), (5.2, 11.4), (12.6, 18.8))), l(L((9, 15.1), (13.4, 10.7))), ks(handle)), 0.72, 8.6, 8.8)
    return cat(trowel, ks(R(13.6, 13.6, 8.4, 3.6, 0.5)), ks(R(9.4, 18.2, 6.6, 3.6, 0.5)), ks(R(16.6, 18.2, 5.4, 3.6, 0.5)))


# ---- materials & storage ------------------------------------------------------------------------------------------
@icon('cubes-stacked')
def _(): return cat(b(R(7.75, 2.5, 8.5, 8.5, 1)), ks(R(3, 12.5, 8.5, 8.5, 1)), ks(R(12.5, 12.5, 8.5, 8.5, 1)))

@icon('boxes-stacked')
def _(): return cat(b(R(7.25, 2.5, 9.5, 8.5, 0.8)), ks(R(2.5, 12.5, 9.5, 9, 0.8)), ks(R(12, 12.5, 9.5, 9, 0.8)),
                    c(L((12, 2.5), (12, 5.4)), L((7.25, 12.5), (7.25, 15.4)), L((16.75, 12.5), (16.75, 15.4))))

@icon('pallet')
def _(): return cat(b(R(2, 12, 20, 3, 0.6)), ks(R(3, 15, 3.4, 3.4, 0.4)), ks(R(10.3, 15, 3.4, 3.4, 0.4)), ks(R(17.6, 15, 3.4, 3.4, 0.4)),
                    ks(R(2, 18.4, 20, 2.6, 0.6)))

@icon('sheet-plastic')
def _():
    sheet = P((4, 3), (20, 3), (20, 15.5), (14.5, 21), (4, 21))
    stripes = [L((x, 21), (x + 8, 3)).intersection(sheet) for x in (2, 8)]
    return cat(b(sheet), c(L((20, 15.5), (14.5, 15.5), (14.5, 21))), c(*[s_ for s_ in stripes if not s_.is_empty]))

@icon('tarp')
def _(): return cat(b(P((2, 5), (22, 5), (22, 14.5), (15.5, 19), (2, 19))), c(L((22, 14.5), (15.5, 14.5), (15.5, 19))),
                    dc(5, 8, 1, fixed=True), dc(19, 8, 1, fixed=True), dc(5, 16, 1, fixed=True))

@icon('tarp-droplet')
def _():
    drop = U(C(17.6, 18.6, 2.6), P((15.2, 17.8), (17.6, 13.6), (20, 17.8)))
    tarp = scaled(cat(b(P((2, 5), (22, 5), (22, 14.5), (15.5, 19), (2, 19))), dc(5, 8, 1, fixed=True), dc(19, 8, 1, fixed=True)), 0.78, 10.2, 9.2)
    return cat(tarp, k(drop))

@icon('dumpster')
def _(): return cat(ks(P((2, 6.5), (22, 6.5), (21, 9.5), (3, 9.5))), b(P((3, 9.5), (21, 9.5), (19.5, 19), (4.5, 19))),
                    c(L((9, 9.5), (9, 19)), L((15, 9.5), (15, 19))), k(C(7, 20.4, 1.6)), k(C(17, 20.4, 1.6)))

@icon('dumpster-fire')
def _():
    flame = affinity.translate(affinity.scale(base('fire')[0][1], 0.42, 0.42, origin=(12, 12)), 0, -6.6)
    body = cat(ks(P((2, 9.5), (22, 9.5), (21, 12), (3, 12))), b(P((3, 12), (21, 12), (19.5, 19.6), (4.5, 19.6))),
               c(L((9, 12), (9, 19.6)), L((15, 12), (15, 19.6))), k(C(7, 20.8, 1.5)), k(C(17, 20.8, 1.5)))
    return cat(body, k(flame))

@icon('weight-hanging')
def _(): return cat(l(C(12, 4.8, 2.4).boundary), b(P((6, 8.4), (18, 8.4), (21, 21.5), (3, 21.5))))


# ---- scales -------------------------------------------------------------------------------------------------------------
def scale_icon(tilt):
    piv = (12, 6)
    beam = affinity.rotate(L((3.5, 6), (20.5, 6)), tilt, origin=piv)
    lx, ly = beam.coords[0]
    rx, ry = beam.coords[-1]
    def pan(x, y):
        bowl = P(arc(x, y + 7, 3.6, 0, 180))
        return cat(l(L((x, y), (x - 3.2, y + 7)), L((x, y), (x + 3.2, y + 7))), b(bowl))
    return cat(l(beam, L((12, 3), (12, 19.5))), ks(R(7, 19.5, 10, 2.5, 1)), d(12, 3, 1.3), pan(lx, ly), pan(rx, ry))


@icon('scale-balanced')
def _(): return scale_icon(0)

@icon('scale-unbalanced')
def _(): return scale_icon(-12)

@icon('scale-unbalanced-flip')
def _(): return scale_icon(12)


# ---- machines -----------------------------------------------------------------------------------------------------------
@icon('construction')
def _(): return cat(b(P((9.6, 3), (14.4, 3), (18.4, 18.5), (5.6, 18.5))), c(L((8.6, 8.4), (15.4, 8.4)), L((7.4, 13.2), (16.6, 13.2))),
                    ks(R(2.5, 18.5, 19, 3, 1)))

@icon('snowplow')
def _(): return cat(tf(truck(0, 0.78), lambda g: affinity.translate(g, -4.6, 0.4)), k(P((22.5, 9.6), (18.8, 10.6), (18.8, 20.2), (22.5, 21.4))))

@icon('tractor')
def _(): return cat(b(P((4.5, 3.5), (11, 3.5), (12.6, 10.6), (19.6, 10.6), (20.6, 15.6), (4.5, 15.6))), l(L((16.2, 10.6), (16.2, 5.6))),
                    c(L((7, 3.5), (8, 10.6))), k(C(8, 16.6, 5)), k(C(18.6, 18.6, 3)))

@icon('stapler')
def _(): return cat(b(P((3, 9.6), (19, 7), (21.5, 8.4), (21.5, 12), (3, 13.6))), ks(R(2, 13.6, 4.2, 3.6, 0.6)), ks(R(2, 17.4, 20, 3.4, 1.2)))

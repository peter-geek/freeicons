"""Phase 3 - batch 33: hands & gestures."""
from icon_designs import *
from p2_13_ui_misc import scaled
from p2_22_design import sparkle_poly
from p3_32_faces import heart_at, tear_at

SLASH = L((3, 3), (21, 21))


def open_hand_geom():
    fingers = [R(6.2, 4.2, 2.8, 9, 1.4), R(9.3, 2.6, 2.8, 10, 1.4), R(12.4, 3, 2.8, 10, 1.4), R(15.5, 5, 2.8, 8, 1.4)]
    thumb = affinity.rotate(R(2.2, 9.6, 3, 8, 1.5), -35, origin=(4.4, 15))
    return U(R(6.2, 9.6, 12.1, 12, 4), *fingers, thumb)


def finger_gaps():
    return c(L((9.15, 6), (9.15, 10.6)), L((12.25, 6), (12.25, 10.6)), L((15.35, 7), (15.35, 10.6)))


def open_hand():
    return cat(b(open_hand_geom()), finger_gaps())


@icon('hand')
def _(): return open_hand()

@icon('hand-dots')
def _(): return cat(open_hand(), dc(10, 15, 0.8, fixed=True), dc(13.6, 14.4, 0.8, fixed=True), dc(11.6, 18, 0.8, fixed=True), dc(15, 17.4, 0.8, fixed=True))

@icon('hand-sparkles')
def _(): return cat(scaled(open_hand(), 0.86, 11, 12.6), kf(sparkle_poly(20.4, 4.4, 2.6, 0.5)), kf(sparkle_poly(3, 4.4, 2, 0.4)), kf(sparkle_poly(21, 13.4, 1.8, 0.35)))


def fist_geom():
    knuckles = [R(5 + i * 3.5, 5, 3.5, 7, 1.7) for i in range(4)]
    return U(*knuckles, R(5, 8.4, 14, 13.4, 3))


@icon('hand-fist')
def _(): return cat(b(fist_geom()), c(L((8.5, 5.6), (8.5, 11)), L((12, 5.6), (12, 11)), L((15.5, 5.6), (15.5, 11)), L((5, 13.6), (13.6, 13.6), (15, 15.4))))

@icon('hand-back-fist')
def _(): return cat(b(fist_geom()), c(L((8.5, 5.6), (8.5, 9)), L((12, 5.6), (12, 9)), L((15.5, 5.6), (15.5, 9)), L((5, 17.4), (19, 17.4))))

@icon('hand-middle-finger')
def _():
    fingers = [R(5.4, 10, 3.2, 5, 1.6), R(15.4, 10, 3.2, 5, 1.6), R(18, 11, 2.6, 4, 1.3)]
    return cat(b(U(R(10.2, 2, 3.6, 12, 1.8), *fingers, R(5.4, 12, 15.2, 9.6, 3.2))), c(L((8.6, 10.6), (8.6, 14)), L((15.4, 10.6), (15.4, 14))))

@icon('hand-peace')
def _():
    f1 = affinity.rotate(R(7.6, 1.6, 3, 11, 1.5), -12, origin=(9.1, 12))
    f2 = affinity.rotate(R(12.8, 1.6, 3, 11, 1.5), 12, origin=(14.3, 12))
    return cat(b(U(f1, f2, R(6.4, 10.6, 11.6, 11, 4))), c(L((7, 14), (12.6, 14), (14, 15.6))))

@icon('hand-scissors')
def _(): return rot(ICONS['hand-peace'](), -90)

@icon('hand-spock')
def _():
    left = [affinity.rotate(R(6, 2.6, 2.6, 10, 1.3), -14, origin=(7.3, 12)), affinity.rotate(R(8.6, 2, 2.6, 10.6, 1.3), -14, origin=(9.9, 12))]
    right = [affinity.rotate(R(12.8, 2, 2.6, 10.6, 1.3), 14, origin=(14.1, 12)), affinity.rotate(R(15.4, 2.6, 2.6, 10, 1.3), 14, origin=(16.7, 12))]
    thumb = affinity.rotate(R(2.2, 10.6, 3, 7.4, 1.5), -40, origin=(4.4, 15.6))
    return b(U(*left, *right, thumb, R(5.8, 10.6, 12.6, 11, 4)))

@icon('hand-lizard')
def _(): return cat(b(P((2, 21.5), (2, 13), bez((2, 13), (4, 9), (8, 7.2), (14, 7)), (20.6, 7.4), bez((20.6, 7.4), (22.4, 8), (22, 10.4), (20.4, 10.6)),
                        (13.6, 11), (19.6, 12.6), bez((19.6, 12.6), (21, 13.4), (20.4, 15.4), (18.8, 15.4)), (10, 15.4), (8, 21.5))),
                    dc(15.6, 8.8, 0.7, fixed=True))


def pointer_hand():
    return ICONS['hand-pointer']()


@icon('hand-point-up')
def _(): return pointer_hand()

@icon('hand-point-right')
def _(): return rot(pointer_hand(), 90)

@icon('hand-point-down')
def _(): return rot(pointer_hand(), 180)

@icon('hand-point-left')
def _(): return rot(pointer_hand(), -90)


# ---- holding --------------------------------------------------------------------------------------------------------------
def cup_geom():
    return P((6, 15), (12.4, 15), bez((12.4, 15), (14.4, 13.4), (18.6, 12.4), (21.4, 13.6)), (21.6, 15.2),
             bez((21.6, 15.2), (17, 18), (12, 20.4), (6, 20.4)))


def cup():
    return cat(ks(R(1.6, 14.2, 4, 7.4, 1)), b(cup_geom()))


@icon('hand-holding')
def _(): return cup()

@icon('hand-holding-dollar')
def _(): return cat(cup(), k(C(13.4, 7, 4.4)), c(L((13.4, 4), (13.4, 10)), L(bez((15, 5.4), (14.4, 4.6), (12, 4.6), (12, 6.2)), bez((12, 6.2), (12, 7.6), (14.8, 6.6), (14.8, 8.2)),
                                                                                bez((14.8, 8.2), (14.8, 9.6), (12.2, 9.6), (11.6, 8.6)))))

@icon('hand-holding-droplet')
def _(): return cat(cup(), k(tear_at(13.4, 7.2, 2.4)))

@icon('hand-holding-heart')
def _(): return cat(cup(), k(heart_at(13.4, 6.6, 0.42)))

@icon('hand-holding-medical')
def _(): return cat(cup(), k(U(R(11.8, 2.4, 3.4, 9.4, 0.6), R(8.8, 5.4, 9.4, 3.4, 0.6))))

@icon('hand-holding-hand')
def _(): return cat(cup(), scaled(open_hand(), 0.5, 13.6, 7))

@icon('hands-holding')
def _():
    left = P((2.4, 21.6), (2.4, 9.8), bez((2.4, 9.8), (2.4, 8), (5.2, 8), (5.2, 9.8)), (5.2, 12.6), bez((5.2, 12.6), (6.6, 14.8), (8, 15.2), (8.8, 16.2)),
             bez((8.8, 16.2), (9.6, 17.4), (8.6, 19), (7.6, 18.2)), (6.8, 17.2), (6.8, 21.6))
    return cat(b(left), b(affinity.scale(left, -1, 1, origin=(12, 12))))

@icon('hands-holding-circle')
def _(): return cat(ICONS['hands-holding'](), k(C(12, 7.6, 4.4)))

@icon('hands-holding-child')
def _(): return cat(ICONS['hands-holding'](), b(C(12, 3.6, 2)), l(L((12, 6.2), (12, 10.4)), L((9.4, 8), (14.6, 8)), L((12, 10.4), (10.4, 13)), L((12, 10.4), (13.6, 13))))


# ---- two hands ------------------------------------------------------------------------------------------------------------
@icon('hands-praying')
def _(): return cat(b(P((12, 2.4), bez((12, 2.4), (8.6, 6), (7.4, 11), (8, 16.4)), (12, 18.4), (16, 16.4), bez((16, 16.4), (16.6, 11), (15.4, 6), (12, 2.4)))),
                    c(L((12, 4), (12, 17.6))), ks(R(5.6, 17.6, 5.6, 4, 0.8)), ks(R(12.8, 17.6, 5.6, 4, 0.8)))

@icon('hands-clapping')
def _():
    h1 = affinity.rotate(open_hand_geom(), -20, origin=(12, 14))
    h2 = affinity.translate(affinity.rotate(open_hand_geom(), 20, origin=(12, 14)), 3.4, 1.2)
    return cat(b(scaled_geom(h1, 0.78, 10, 13.6)), k(scaled_geom(h2, 0.78, 13.2, 14.4)), l(L((3, 3.4), (4.4, 5.6)), L((7, 1.6), (7.4, 4.2)), L((20.6, 3.6), (19, 5.8))))


def scaled_geom(g, s, cx, cy):
    return affinity.translate(affinity.scale(g, s, s, origin=(12, 12)), cx - 12, cy - 12)


@icon('hands-bubbles')
def _(): return cat(scaled(open_hand(), 0.8, 10, 13.8), k(C(18.6, 5.4, 3)), k(C(20.4, 12, 1.8)), k(C(14.4, 3, 1.6)))

@icon('hands-bound')
def _():
    h1 = scaled_geom(affinity.rotate(open_hand_geom(), 160, origin=(12, 12)), 0.7, 8.4, 9.6)
    h2 = scaled_geom(affinity.rotate(open_hand_geom(), 200, origin=(12, 12)), 0.7, 15.6, 9.6)
    return cat(b(h1), k(h2), ks(R(5.4, 16.6, 13.2, 4.4, 1.2)), c(L((9, 16.6), (11.6, 21)), L((12.4, 16.6), (15, 21))))

@icon('hands-american-sign-language-interpreting')
def _():
    h1 = scaled_geom(affinity.rotate(open_hand_geom(), -40, origin=(12, 12)), 0.6, 7.4, 14.4)
    h2 = scaled_geom(affinity.rotate(open_hand_geom(), 30, origin=(12, 12)), 0.6, 16.6, 10)
    return cat(b(h1), k(h2), l(L(arc(12, 12, 10, 200, 240)), L(arc(12, 12, 10, 20, 60))))


def handshake_geom():
    return U(P((6.4, 9.6), (11, 7.6), (14.6, 9.4), (18.6, 8), (18.6, 15.6), (13.6, 19), (11.4, 18.4), (6.4, 15)))


def handshake():
    return cat(ks(R(1.6, 8.4, 4, 8.6, 1)), ks(R(18.4, 8.4, 4, 8.6, 1)), b(handshake_geom()),
               c(L((9.4, 13.4), (12.4, 16.4)), L((11.4, 12), (14.4, 15)), L((13.4, 10.6), (16.4, 13.6)), L((11, 7.6), (9, 11.4))))


@icon('handshake-simple')
def _(): return handshake()

@icon('handshake-simple-slash')
def _(): return cat(handshake(), cl(SLASH))

@icon('hands-helping')
def _(): return cat(handshake(), scaled(cup(), 0.6, 12, 20))

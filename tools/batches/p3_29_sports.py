"""Phase 3 - batch 29: Sports & Games."""
from icon_designs import *
from p2_13_ui_misc import scaled
from p2_17_transport import waves


def ball():
    return b(C(12, 12, 9.5))


# ---- balls -------------------------------------------------------------------------------------------------------
@icon('baseball-ball')
def _():
    seams = [L(bez((6.4, 4.4), (9.6, 8.6), (9.6, 15.4), (6.4, 19.6))), L(bez((17.6, 4.4), (14.4, 8.6), (14.4, 15.4), (17.6, 19.6)))]
    ticks = [L((x - 1, y), (x + 1.4, y - 0.6)) for x, y in ((8.6, 8), (9.2, 12), (8.6, 16))] + [L((x + 1, y), (x - 1.4, y - 0.6)) for x, y in ((15.4, 8), (14.8, 12), (15.4, 16))]
    return cat(ball(), c(*seams, *ticks))

@icon('tennis-ball')
def _(): return cat(ball(), c(L(bez((5, 5.4), (9.6, 9), (9.6, 15), (5, 18.6))), L(bez((19, 5.4), (14.4, 9), (14.4, 15), (19, 18.6)))))

@icon('basketball-ball')
def _(): return cat(ball(), c(L((12, 2.5), (12, 21.5)), L((2.5, 12), (21.5, 12)), L(bez((5.4, 5), (8.6, 8.6), (8.6, 15.4), (5.4, 19))), L(bez((18.6, 5), (15.4, 8.6), (15.4, 15.4), (18.6, 19)))))

@icon('volleyball-ball')
def _(): return cat(ball(), c(L(bez((12, 12), (12, 7), (9, 4), (5.4, 3.4))), L(bez((12, 12), (16.4, 9.6), (20.4, 10.4), (21.4, 13))),
                              L(bez((12, 12), (8, 15), (7.4, 18.8), (8.6, 21)))))

@icon('futbol-ball')
def _():
    pent = P([pt(12, 12.4, 3.6, -90 + i * 72) for i in range(5)])
    spokes = [L(pt(12, 12.4, 3.6, -90 + i * 72), pt(12, 12.4, 9.6, -90 + i * 72)) for i in range(5)]
    return cat(ball(), o(pent), h(pent), c(*spokes))

@icon('football-ball')
def _():
    lens = affinity.rotate(C(12, 22, 13.5).intersection(C(12, 2, 13.5)), -45, origin=(12, 12))
    laces = [affinity.rotate(L((12 + dx, 10.4), (12 + dx, 13.6)), -45, origin=(12, 12)) for dx in (-2.4, 0, 2.4)]
    spine = affinity.rotate(L((8, 12), (16, 12)), -45, origin=(12, 12))
    return cat(b(lens), c(spine, *laces))

@icon('bowling-ball')
def _(): return cat(ball(), dc(9.6, 7.4, 1.3, fixed=True), dc(13.6, 7, 1.3, fixed=True), dc(11.6, 10.8, 1.3, fixed=True))

@icon('golf-ball-tee')
def _(): return cat(b(C(12, 8.4, 6.6)), dc(10, 6.6, 0.7, fixed=True), dc(13.6, 6.8, 0.7, fixed=True), dc(11.8, 9.8, 0.7, fixed=True),
                    ks(P((8.6, 16.2), (15.4, 16.2), (13, 18.2), (13, 22), (11, 22), (11, 18.2))))

@icon('hockey-puck')
def _():
    top = E(12, 9.4, 9.5, 3.6)
    return cat(b(U(top, R(2.5, 9.4, 19, 5.4), E(12, 14.8, 9.5, 3.6))), c(top.boundary))


# ---- equipment ------------------------------------------------------------------------------------------------------
@icon('baseball-bat-ball')
def _():
    bat = affinity.rotate(P((1.6, 11.2), (9, 11), (21.4, 9.6), (22.4, 12), (21.4, 14.4), (9, 13), (1.6, 12.8)), -45, origin=(12, 12))
    return cat(b(bat), k(C(5.4, 6.4, 3)))

@icon('racket')
def _():
    head = affinity.rotate(E(9.8, 9.4, 6.4, 7.6), -45, origin=(9.8, 9.4))
    strings = [g for g in [L((x, 0), (x, 24)).intersection(head.buffer(-1.4)) for x in (7.4, 9.8, 12.2)] +
               [L((0, y), (24, y)).intersection(head.buffer(-1.4)) for y in (7, 9.4, 11.8)] if not g.is_empty]
    handle = affinity.rotate(R(12.6, 13.4, 9.4, 2.8, 1.2), 45, origin=(14.4, 14.4))
    return cat(b(head), c(*strings), ks(handle))

@icon('table-tennis-paddle-ball')
def _(): return cat(b(C(9.4, 10, 7.4)), ks(affinity.rotate(R(13.6, 13, 8, 3.2, 1.4), 45, origin=(15, 14.6))), k(C(18.6, 4.8, 2.6)))

@icon('dumbbell')
def _(): return cat(l(L((7.2, 12), (16.8, 12))), b(R(4.4, 6, 3, 12, 1)), ks(R(1.6, 8.4, 2.6, 7.2, 0.8)), ks(R(16.6, 6, 3, 12, 1)), ks(R(19.8, 8.4, 2.6, 7.2, 0.8)))

@icon('boxing-glove')
def _():
    glove = U(R(4.6, 2.6, 14, 13, 6), R(5.6, 12, 12, 5))
    return cat(b(glove), c(L(bez((4.8, 10), (8, 9.4), (11, 10.6), (12, 13.4)))), ks(R(6, 17.8, 12, 4, 1)))

@icon('whistle')
def _():
    body = U(C(10, 14.4, 6.4), R(10, 8, 12, 6.2, 1))
    return cat(l(C(4.4, 5.4, 2.4).boundary, L((6, 7), (8.2, 9))), b(body), o(C(10, 14.4, 2.4).boundary), h(C(10, 14.4, 2.4)))

@icon('skateboard')
def _(): return cat(b(P((2, 9), (4, 11.6), (20, 11.6), (22, 9), (22.6, 9.6), (20.6, 13.6), (3.4, 13.6), (1.4, 9.6))),
                    l(L((7, 13.6), (7, 15)), L((17, 13.6), (17, 15))), k(C(7, 17.2, 2.1)), k(C(17, 17.2, 2.1)))

@icon('surfboard')
def _():
    board = affinity.rotate(U(E(12, 12, 4.4, 10.2), C(12, 3.4, 1.6)), 35, origin=(12, 12))
    stringer = affinity.rotate(L((12, 4), (12, 20)), 35, origin=(12, 12))
    return cat(b(board), c(stringer))

@icon('ski')
def _():
    one = P((3, 19.6), (17.4, 5.2), bez((17.4, 5.2), (18.6, 3.6), (20.8, 3.4), (21, 4.6)), (5.2, 21.4))
    return cat(b(one), ks(affinity.translate(one, -3.4, -3.4)))

@icon('sword')
def _(): return rot(cat(b(P((12, 1.6), (13.6, 4), (13.6, 15), (10.4, 15), (10.4, 4))), ks(R(7, 15, 10, 2.4, 1)), l(L((12, 17.4), (12, 20.4))), d(12, 21.6, 1.3)), 45)

@icon('dart')
def _(): return rot(cat(l(L((12, 1.6), (12, 6))), b(R(10.2, 6, 3.6, 8, 1.2)), l(L((12, 14), (12, 17))), ks(P((12, 16.4), (16.4, 22), (12, 20), (7.6, 22)))), 45)

@icon('bullseye')
def _(): return cat(l(C(12, 12, 9.5).boundary, C(12, 12, 6).boundary), kf(C(12, 12, 2.6)))

@icon('target-arrow')
def _(): return cat(l(C(10.6, 13.4, 8.6).boundary, C(10.6, 13.4, 5.2).boundary), kf(C(10.6, 13.4, 2.2)),
                    l(L((10.6, 13.4), (19.6, 4.4)), L((19.6, 4.4), (19.6, 1.6)), L((19.6, 4.4), (22.4, 4.4)), L((17.8, 6.2), (17.8, 3.4)), L((17.8, 6.2), (20.6, 6.2))))


# ---- trophies ------------------------------------------------------------------------------------------------------------
@icon('award')
def _(): return cat(ks(P((7.4, 13.4), (4.6, 21.6), (7.8, 20.6), (9.8, 23)), P((16.6, 13.4), (19.4, 21.6), (16.2, 20.6), (14.2, 23))),
                    b(C(12, 9.4, 7)), c(C(12, 9.4, 3.8).boundary))

@icon('medal')
def _(): return cat(ks(P((6, 2), (10.4, 2), (13.4, 9.2), (9, 9.2))), ks(P((18, 2), (13.6, 2), (10.6, 9.2), (15, 9.2))),
                    b(C(12, 15.4, 6.2)), c(P([pt(12, 15.6, 3.2 if i % 2 == 0 else 1.4, -90 + i * 36) for i in range(10)]).boundary))


# ---- games -----------------------------------------------------------------------------------------------------------------
PIPS = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)],
        5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}


def die(n, x=2.5, y=2.5, s=19, role=b):
    step = s * 0.27
    cx, cy = x + s / 2, y + s / 2
    pip = 1.45 * s / 19
    return cat(role(R(x, y, s, s, s * 0.18)), *[dc(cx + dx * step, cy + dy * step, pip, fixed=True) for dx, dy in PIPS[n]])


for _n, _w in enumerate(('one', 'two', 'three', 'four', 'five', 'six'), 1):
    ICONS[f'dice-{_w}'] = (lambda n=_n: die(n))

@icon('dice')
def _():
    back = affinity.rotate(R(2, 5.4, 12, 12, 2.2), -16, origin=(8, 11.4))
    return cat(b(back), dc(5.6, 9.6, 1, fixed=True), dc(8.6, 14.6, 1, fixed=True), die(5, 10, 8.8, 12.2, k))

@icon('dice-d6')
def _():
    hexa = P([pt(12, 12, 10, -90 + i * 60) for i in range(6)])
    inner = [L((12, 12), pt(12, 12, 10, 210)), L((12, 12), pt(12, 12, 10, -30)), L((12, 12), pt(12, 12, 10, 90))]
    return cat(b(hexa), c(*inner), dc(12, 7, 1.1, fixed=True), dc(7.6, 14.8, 1.1, fixed=True), dc(16.4, 12.6, 1.1, fixed=True), dc(16.4, 17, 1.1, fixed=True))

@icon('dice-d20')
def _():
    hexa = [pt(12, 12, 10, -90 + i * 60) for i in range(6)]
    tri = [pt(12, 13, 5.4, -90 + i * 120) for i in range(3)]
    edges = [L(tri[0], tri[1]), L(tri[1], tri[2]), L(tri[2], tri[0]),
             L(tri[0], hexa[0]), L(tri[0], hexa[1]), L(tri[0], hexa[5]), L(tri[1], hexa[1]), L(tri[1], hexa[2]), L(tri[1], hexa[3]),
             L(tri[2], hexa[3]), L(tri[2], hexa[4]), L(tri[2], hexa[5])]
    return cat(b(P(hexa)), c(*edges))

@icon('playing-cards')
def _():
    back = affinity.rotate(R(3, 4, 11, 15.5, 1.6), -14, origin=(8.5, 11.8))
    return cat(b(back), k(R(9.4, 4.4, 11, 15.5, 1.6)), c(P((14.9, 9.2), (17.4, 12.2), (14.9, 15.2), (12.4, 12.2)).boundary))

@icon('chess-board')
def _():
    cells_a = [R(2.5 + i * 4.75, 2.5 + j * 4.75, 4.75, 4.75) for i in range(4) for j in range(4) if (i + j) % 2 == 0]
    cells_b = [R(2.5 + i * 4.75, 2.5 + j * 4.75, 4.75, 4.75) for i in range(4) for j in range(4) if (i + j) % 2 == 1]
    return cat(b(R(2.5, 2.5, 19, 19)), f(*cells_a), h(*cells_b))

@icon('ghost')
def _():
    body = P(arc(12, 10.4, 7.6, 180, 360), (19.6, 21), (17, 19), (14.4, 21), (12, 19), (9.6, 21), (7, 19), (4.4, 21))
    eyes = [E(9.4, 10.4, 1.4, 2), E(14.6, 10.4, 1.4, 2)]
    return cat(b(body), o(*eyes), h(*eyes))


def chess_base():
    return cat(ks(R(5, 18.6, 14, 3, 1)), ks(R(7.4, 15.6, 9.2, 2.2, 0.6)))


@icon('chess-pawn')
def _(): return cat(b(U(C(12, 6.4, 3.4), P((9.4, 15.6), (10.6, 10.2), (13.4, 10.2), (14.6, 15.6)))), chess_base())

@icon('chess-rook')
def _():
    top = R(6.6, 2.6, 10.8, 4.8, 0.6).difference(U(R(9, 2, 1.8, 2.4), R(13.2, 2, 1.8, 2.4)))
    return cat(b(U(top, P((7.8, 15.6), (8.6, 7.4), (15.4, 7.4), (16.2, 15.6)))), chess_base())

@icon('chess-bishop')
def _(): return cat(d(12, 2.4, 1.3), b(U(E(12, 8.6, 4, 5.4), P((9.4, 15.6), (10.4, 12.8), (13.6, 12.8), (14.6, 15.6)))), c(L((10.6, 9.4), (13.4, 6.6))), chess_base())

@icon('chess-king')
def _(): return cat(l(L((12, 1.6), (12, 6)), L((10, 3.6), (14, 3.6))), b(P((7, 15.6), (6, 9.6), bez((6, 9.6), (6, 6.6), (18, 6.6), (18, 9.6)), (17, 15.6))), chess_base())

@icon('chess-queen')
def _(): return cat(b(P((6.8, 15.6), (5, 6.8), (8.8, 10.4), (12, 4.8), (15.2, 10.4), (19, 6.8), (17.2, 15.6))), d(5, 5.2, 1.3), d(12, 3.2, 1.3), d(19, 5.2, 1.3), chess_base())

@icon('chess-knight')
def _(): return cat(b(P((7.4, 15.6), bez((7.4, 15.6), (7.6, 13), (9.6, 11.6), (10.4, 10.6)), (6.6, 11.6), (5, 9.6), (8.8, 4.6), (10.6, 2.4), (12, 4),
                        bez((12, 4), (16.6, 4.6), (18.6, 9), (17.4, 15.6)))), dc(11.6, 6.8, 0.8, fixed=True), chess_base())

@icon('chess')
def _(): return cat(scaled(ICONS['chess-knight'](), 0.78, 8.2, 12.6), scaled(ICONS['chess-pawn'](), 0.68, 17.6, 14.4))


# ---- people in sport -----------------------------------------------------------------------------------------------------
def figure(head, *limbs):
    return cat(b(C(head[0], head[1], 2.3)), l(*[L(*p) for p in limbs]))


@icon('person-running')
def _(): return figure((14.6, 3.6), ((13.4, 7.2), (10.6, 13)), ((13.2, 8.2), (16.6, 10.6), (19.2, 9.6)), ((13, 8.2), (9.6, 9.2), (7.6, 7.2)),
                       ((10.6, 13), (14, 16), (13, 21.2)), ((10.6, 13), (8.6, 17.4), (4, 18.2)))

@icon('person-biking')
def _(): return cat(l(C(5.4, 17.4, 3.8).boundary, C(18.6, 17.4, 3.8).boundary), figure((14.2, 3.4), ((13.2, 6.8), (10.4, 11.6)), ((12.8, 7.6), (16.4, 10), (18.6, 11)),
                                                                                        ((10.4, 11.6), (14.2, 13.6), (12.6, 17.4)), ((5.4, 17.4), (10.4, 11.6))))

@icon('person-skiing')
def _(): return cat(figure((15.4, 3.4), ((14, 6.8), (11, 11.6)), ((13.6, 7.6), (16.6, 10), (18, 13.4)), ((13.6, 7.6), (9.6, 7.6), (7.6, 10.6)),
                           ((11, 11.6), (14.4, 13.4), (13.2, 16.4)), ((11, 11.6), (8.6, 14.6))),
                    l(L((2.4, 13.4), (21.4, 21.2))))

@icon('person-skiing-nordic')
def _(): return cat(figure((13.6, 3.4), ((12.6, 6.8), (11.4, 12.6)), ((12.4, 7.8), (15.6, 10.4), (18.4, 18.6)), ((12.4, 7.8), (9, 10), (6, 18.6)),
                           ((11.4, 12.6), (14.4, 15.6), (14.4, 19.4)), ((11.4, 12.6), (9.4, 16.4), (7.6, 19.4))),
                    l(L((2, 19.6), (22, 19.6))))

@icon('person-snowboarding')
def _(): return cat(figure((13.6, 3.4), ((12.4, 6.8), (10.6, 11.4)), ((12.2, 7.6), (16.6, 8.4)), ((12.2, 7.6), (8.4, 9.6)),
                           ((10.6, 11.4), (14.4, 13.6), (15.4, 17.4)), ((10.6, 11.4), (8.8, 15.6))),
                    l(L((5, 16.6), (19.6, 19.6))))

@icon('person-swimming')
def _(): return cat(b(C(17.4, 7.4, 2.3)), l(L((3, 11.6), (8.4, 8), (14.4, 11.4))), waves(16.4), waves(20.6))

"""Phase 1 - batch 05: Users & People."""
from icon_designs import *
from p1_04_time import badge_mod, heart_at, star_at


def user_l():
    """User shifted left, leaving the bottom-right corner free for a modifier."""
    return cat(b(C(9.5, 7.5, 3.8)),
               b(P((2.5, 20.5), bez((2.5, 20.5), (2.5, 16), (5.8, 13.5), (9.5, 13.5)),
                   bez((9.5, 13.5), (13.2, 13.5), (16.5, 16), (16.5, 20.5)))))


MX, MY, MR = 18, 17.5, 4.4


def gear_at(cx, cy, ro, n=7):
    ri = ro * 0.74
    p = []
    for i in range(n):
        a = i * 360 / n
        p += arc(cx, cy, ri, a - 20, a - 13)
        p += arc(cx, cy, ro, a - 9, a + 9)
        p += arc(cx, cy, ri, a + 13, a + 360 / n - 20)
    return P(p)


def mod_gear():
    g = gear_at(MX, MY, MR)
    return cat(k(g), o(C(MX, MY, 1.3).boundary), h(C(MX, MY, 1.4)))


def mod_shape(shape):
    return k(shape)


@icon('user-clock')
def _(): return cat(user_l(), badge_mod('clock', MX, MY, MR))

@icon('user-gear')
def _(): return cat(user_l(), mod_gear())

@icon('user-heart')
def _(): return cat(user_l(), k(heart_at(MX, MY + 0.3, 0.42)))

@icon('user-star')
def _(): return cat(user_l(), k(star_at(MX, MY - 0.3, 4.6)))

@icon('user-shield')
def _():
    sh = P((MX, MY - 4.6), (MX + 4, MY - 3), (MX + 4, MY), bez((MX + 4, MY), (MX + 4, MY + 2.6), (MX + 2, MY + 4), (MX, MY + 4.8)),
           bez((MX, MY + 4.8), (MX - 2, MY + 4), (MX - 4, MY + 2.6), (MX - 4, MY)), (MX - 4, MY - 3))
    return cat(user_l(), k(sh))

@icon('user-lock')
def _(): return cat(user_l(), k(R(MX - 3.8, MY - 1, 7.6, 5.8, 1.2)), l(L((MX - 2.2, MY - 1), (MX - 2.2, MY - 2.6), arc(MX, MY - 2.6, 2.2, 180, 360), (MX + 2.2, MY - 1))))

def mod_key(cx=MX, cy=MY):
    """Small key for the bottom-right corner: ring + long shaft + two teeth."""
    ring = C(cx - 2.4, cy - 2.4, 2.4)
    return cat(k(ring), l(L((cx - 0.7, cy - 0.7), (cx + 4.3, cy + 4.3)),
                          L((cx + 2.2, cy + 2.2), (cx + 0.6, cy + 3.8)), L((cx + 3.6, cy + 3.6), (cx + 2.4, cy + 4.8))))


@icon('user-key')
def _(): return cat(user_l(), mod_key())

@icon('user-search')
def _(): return cat(user_l(), k(C(MX - 0.6, MY - 0.6, 3.2)), l(L((MX + 1.8, MY + 1.8), (MX + 4.2, MY + 4.2))))

@icon('user-tag')
def _(): return cat(user_l(), k(P((MX - 4, MY - 4), (MX + 0.5, MY - 4), (MX + 4.5, MY), (MX, MY + 4.5), (MX - 4, MY + 0.5))), dc(MX - 1.8, MY - 1.8, 0.8))

@icon('user-pen')
def _(): return cat(user_l(), k(P((MX - 4, MY + 4.6), (MX - 3.6, MY + 2.2), (MX + 2.2, MY - 3.6), (MX + 4.6, MY - 1.2), (MX - 1.2, MY + 4.6))))

@icon('user-tie')
def _(): return cat(ICONS['user'](), c(P((12, 14.3), (13.3, 15.6), (12.7, 19.6), (12, 20.6), (11.3, 19.6), (10.7, 15.6)).boundary))

@icon('user-ninja')
def _():
    slit = R(7.4, 6.8, 9.2, 2.6, 1.3)
    return cat(b(C(12, 8, 4.8)), o(slit), h(slit), d(10.2, 8.1, 0.6, fixed=True), d(13.8, 8.1, 0.6, fixed=True),
               l(L(bez((16.7, 8.2), (18.6, 8.2), (20, 9.4), (21, 11.4))), L(bez((16.2, 10), (17.4, 10.8), (18, 11.8), (18.2, 12.8)))),
               b(P((4, 21), bez((4, 21), (4, 16.5), (7.6, 14.5), (12, 14.5)), bez((12, 14.5), (16.4, 14.5), (20, 16.5), (20, 21)))))

@icon('user-astronaut')
def _(): return cat(b(C(12, 8.5, 5.6)), c(R(8.4, 6.4, 7.2, 4.6, 2.2).boundary),
                    b(P((4, 21.5), bez((4, 21.5), (4, 17.5), (7, 15.6), (9.5, 15.2)), (14.5, 15.2),
                        bez((14.5, 15.2), (17, 15.6), (20, 17.5), (20, 21.5)))),
                    c(L((9.5, 18.5), (14.5, 18.5))))

@icon('user-injured')
def _(): return cat(ICONS['user'](), cl(L((7.6, 5.2), (16.4, 8.8))))


def side_user(cx, sign):
    return cat(b(C(cx, 8.6, 2.6)),
               l(L(bez((cx - 3.4 * sign * -1 if False else cx, 13.6), (cx + 2.6 * sign, 13.6), (cx + 4.2 * sign, 15.6), (cx + 4.2 * sign, 19.5)))))


@icon('user-group')
def _(): return cat(b(C(5, 9, 2.5)), l(L((1.5, 19.5), bez((1.5, 19.5), (1.5, 15.8), (3, 14.2), (5.5, 14)))),
                    b(C(19, 9, 2.5)), l(L((22.5, 19.5), bez((22.5, 19.5), (22.5, 15.8), (21, 14.2), (18.5, 14)))),
                    k(C(12, 7.5, 3.6)),
                    k(P((5.5, 20.5), bez((5.5, 20.5), (5.5, 16.5), (8.4, 14.3), (12, 14.3)), bez((12, 14.3), (15.6, 14.3), (18.5, 16.5), (18.5, 20.5)))))


def users_base():
    return ICONS['users']()


@icon('users-gear')
def _():
    base = tf(users_base(), lambda g: affinity.translate(affinity.scale(g, 0.9, 0.9, origin=(0, 0)), -0.5, 0))
    return cat(base, mod_gear())

@icon('users-plus')
def _():
    base = tf(users_base(), lambda g: affinity.translate(affinity.scale(g, 0.9, 0.9, origin=(0, 0)), -0.5, 0))
    return cat(base, badge_mod('plus', MX, MY, MR))

@icon('users-slash')
def _(): return cat(users_base(), cl(L((3, 3), (21, 21))))

@icon('users-line')
def _(): return cat(tf(users_base(), lambda g: affinity.translate(affinity.scale(g, 0.85, 0.85, origin=(12, 12)), 0, -1.6)),
                    l(L((2.5, 21.5), (21.5, 21.5))))


def users_small():
    return tf(users_base(), lambda g: affinity.scale(g, 0.56, 0.56, origin=(12, 12.5)))


@icon('users-rays')
def _():
    rays = []
    for a in (45, 135, 225, 315):
        rays += l(L(pt(12, 12, 8, a), pt(12, 12, 10.5, a)))
    for a in (0, 90, 180, 270):
        rays += l(L(pt(12, 12, 9, a), pt(12, 12, 10.5, a)))
    return cat(users_small(), rays)

@icon('users-rectangle')
def _(): return cat(l(R(2.5, 2.5, 19, 19, 3).boundary), users_small())

@icon('users-viewfinder')
def _():
    corner = l(L((3, 8), (3, 3), (8, 3)))
    return cat(corner, rot(corner, 90), rot(corner, 180), rot(corner, 270), users_small())

@icon('baby')
def _(): return cat(b(C(12, 6, 3.6)), b(E(12, 15, 4.4, 5)),
                    l(L((7.8, 12.5), (4.5, 10.2)), L((16.2, 12.5), (19.5, 10.2)), L((9.6, 19.4), (8.6, 21.6)), L((14.4, 19.4), (15.4, 21.6))))

@icon('baby-carriage')
def _(): return cat(b(P(arc(11, 11.5, 7.5, 0, 180))), b(P(arc(10.4, 10.9, 7.5, 180, 270), (10.4, 10.9))),
                    l(L((18.5, 11.5), (18.5, 6.5), (21.5, 4.5))),
                    k(C(6.5, 20.2, 1.8)), k(C(15.5, 20.2, 1.8)))

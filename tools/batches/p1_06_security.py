"""Phase 1 - batch 06: Security."""
from icon_designs import *
from p1_04_time import heart_at
from p1_05_users import user_l


def shield():
    return P((12, 2.5), (20, 5.5), (20, 11), bez((20, 11), (20, 16), (16.5, 19.5), (12, 21.5)),
             bez((12, 21.5), (7.5, 19.5), (4, 16), (4, 11)), (4, 5.5))


def lock_body():
    return b(R(4.5, 10.5, 15, 11, 2.5))


def keyhole():
    return cat(dc(12, 15, 1.6), c(L((12, 15.2), (12, 18.2))))


@icon('lock-keyhole')
def _(): return cat(lock_body(), l(L((8, 10.5), (8, 7.5), arc(12, 7.5, 4, 180, 360), (16, 10.5))), keyhole())

@icon('unlock-keyhole')
def _(): return cat(lock_body(), l(L((8, 10.5), (8, 7), arc(12, 7, 4, 180, 335))), keyhole())

@icon('lock-open')
def _(): return cat(b(R(2.5, 10.5, 13.5, 11, 2.5)), l(L((12, 10.5), (12, 7), arc(16.25, 7, 4.25, 180, 360), (20.5, 9))), dc(9.25, 16, 1.5))

@icon('shield-halved')
def _():
    s_ = shield()
    return cat(b(s_), f(s_.intersection(box(12, 0, 24, 24))), h(s_.buffer(-1.7).intersection(box(0, 0, 11, 24))))

@icon('shield-alert')
def _(): return cat(b(shield()), c(L((12, 7), (12, 12.5))), dc(12, 16, 1.25))

@icon('shield-plus')
def _(): return cat(b(shield()), c(L((12, 7.5), (12, 15.5)), L((8, 11.5), (16, 11.5))))

@icon('shield-xmark')
def _(): return cat(b(shield()), c(L((9, 8.5), (15, 14.5)), L((15, 8.5), (9, 14.5))))

@icon('shield-question')
def _(): return cat(b(shield()), c(L(arc(12, 9.3, 2.5, 180, 410), (12, 13.2))), dc(12, 16.3, 1.15))

@icon('shield-slash')
def _(): return cat(b(shield()), cl(L((3, 3), (21, 21))))

@icon('shield-heart')
def _():
    hs = heart_at(12, 11.6, 0.42)
    return cat(b(shield()), o(hs), h(hs))

@icon('shield-sword')
def _(): return cat(b(shield()), c(L((12, 6), (12, 16.5)), L((9, 13), (15, 13))))

@icon('shield-virus')
def _():
    v = C(12, 11.5, 2.4)
    spikes = [L(pt(12, 11.5, 2.4, a), pt(12, 11.5, 4.2, a)) for a in range(0, 360, 60)]
    return cat(b(shield()), o(v), h(v), c(*spikes))

@icon('shield-cat')
def _():
    cat_ = P((8.6, 7.4), (10.3, 9.6), (13.7, 9.6), (15.4, 7.4), (15.6, 12.4), (12, 15.4), (8.4, 12.4))
    return cat(b(shield()), o(cat_), h(cat_))

@icon('shield-dog')
def _():
    head = R(9.4, 7, 5.2, 7.4, 2.5)
    ear_l = P((9.9, 7.4), bez((9.9, 7.4), (8.2, 7.2), (7, 8.4), (7, 10.6)), (7.4, 12.6), (8.6, 12.8), (9.6, 10.2))
    ear_r = affinity.scale(ear_l, -1, 1, origin=(12, 12))
    return cat(b(shield()), o(head, ear_l, ear_r), h(U(head, ear_l, ear_r)),
               d(10.9, 9.9, 0.5, fixed=True), d(13.1, 9.9, 0.5, fixed=True), d(12, 12.4, 0.85, fixed=True))

@icon('mask')
def _():
    m = P((2.5, 9), bez((2.5, 9), (2.5, 6), (8, 6), (12, 7.5)), bez((12, 7.5), (16, 6), (21.5, 6), (21.5, 9)),
          bez((21.5, 9), (21.5, 15), (18, 17.5), (15.5, 17.5)), bez((15.5, 17.5), (13.5, 17.5), (13, 14.5), (12, 14.5)),
          bez((12, 14.5), (11, 14.5), (10.5, 17.5), (8.5, 17.5)), bez((8.5, 17.5), (6, 17.5), (2.5, 15), (2.5, 9)))
    e1, e2 = E(7.8, 11.2, 2.3, 1.5), E(16.2, 11.2, 2.3, 1.5)
    return cat(b(m), o(e1, e2), h(e1, e2))

@icon('mask-ventilator')
def _(): return cat(b(R(5, 7.5, 14, 10, 3.5)), c(L((8.5, 11), (15.5, 11)), L((8.5, 14), (15.5, 14))),
                    l(L((5, 9), (2, 7)), L((5, 15.5), (2, 17.5)), L((19, 9), (22, 7)), L((19, 15.5), (22, 17.5))))

@icon('otp-code')
def _(): return cat(b(R(2, 6, 20, 12, 3)), dc(6.5, 12, 1.25), dc(10, 12, 1.25), dc(13.5, 12, 1.25), c(L((16.5, 14.2), (18.5, 14.2))))

@icon('passkey')
def _(): return cat(user_l(), k(C(18.2, 10.8, 2.6)), l(L((18.2, 13.4), (18.2, 21.5)), L((18.2, 17.2), (20.4, 17.2)), L((18.2, 19.8), (20.4, 19.8))))

@icon('two-factor')
def _(): return cat(b(R(6, 2, 12, 20, 2.5)), c(L((9.2, 11.6), (11.2, 13.6), (15, 9.6))), c(L((10.5, 18.5), (13.5, 18.5))))

@icon('user-secret')
def _(): return cat(b(P((6.5, 9), (8, 3.5), (16, 3.5), (17.5, 9))), l(L((3, 9.5), (21, 9.5))),
                    k(C(9, 13.2, 2.3)), k(C(15, 13.2, 2.3)), l(L((11.3, 13.2), (12.7, 13.2))),
                    b(P((4.5, 21.5), bez((4.5, 21.5), (4.5, 18.5), (6.5, 17), (9, 16.8)), (12, 19.5), (15, 16.8),
                        bez((15, 16.8), (17.5, 17), (19.5, 18.5), (19.5, 21.5)))))

"""Phase 1 - batch 07: Communication."""
from icon_designs import *
from p1_04_time import badge_mod

SLASH = L((3, 3), (21, 21))


# ---- speech bubbles ------------------------------------------------------------------
def round_bubble():
    return U(E(12, 10.5, 9.5, 7.5), P((5, 14.5), (3, 20.5), (9.5, 17)))


def rect_bubble():
    return U(R(2.5, 3, 19, 15, 3), P((5, 16), (5, 21.5), (10.5, 17)))


def to_role(elems, role):
    return [(role, g, kw) for (_, g, kw) in elems]


def dollar_at(cx, cy, s):
    return tf(ICONS['dollar-sign'](), lambda g: affinity.translate(affinity.scale(g, s, s, origin=(12, 12)), cx - 12, cy - 12))


@icon('comment')
def _(): return b(round_bubble())

@icon('comment-dots')
def _(): return cat(b(round_bubble()), dc(7.8, 10.5, 1.15), dc(12, 10.5, 1.15), dc(16.2, 10.5, 1.15))

@icon('comment-dollar')
def _(): return cat(b(round_bubble()), to_role(dollar_at(12, 10.5, 0.5), 'c'))

@icon('comment-medical')
def _(): return cat(b(round_bubble()), c(L((12, 7), (12, 14)), L((8.5, 10.5), (15.5, 10.5))))

@icon('comment-nodes')
def _(): return cat(b(round_bubble()), c(L((12, 7.2), (8.3, 13.2)), L((8.3, 13.2), (15.7, 13.2)), L((15.7, 13.2), (12, 7.2))),
                    dc(12, 7.2, 1.5), dc(8.3, 13.2, 1.5), dc(15.7, 13.2, 1.5))

@icon('comment-slash')
def _(): return cat(b(round_bubble()), cl(SLASH))

@icon('comment-sms')
def _(): return cat(b(round_bubble()), c(L((7.5, 9), (16.5, 9)), L((7.5, 12.2), (13.5, 12.2))))

@icon('comments-dollar')
def _(): return cat(ICONS['comments'](), to_role(dollar_at(15.5, 14, 0.36), 'c'))

@icon('message')
def _(): return b(rect_bubble())

@icon('message-bot')
def _(): return cat(b(rect_bubble()), dc(8.8, 9.5, 1.3), dc(15.2, 9.5, 1.3), c(L((9.5, 13), (14.5, 13))))


# ---- bells ------------------------------------------------------------------------------
from icon_designs import bell_body


def bell():
    return cat(b(bell_body()), l(L((12, 4.5), (12, 2.5))), l(L(bez((9.8, 19.5), (10.3, 21.2), (13.7, 21.2), (14.2, 19.5)))))


@icon('bell-check')
def _(): return cat(bell(), c(L((9.2, 11.4), (11.2, 13.4), (15, 9.6))))

@icon('bell-plus')
def _(): return cat(bell(), c(L((12, 8.2), (12, 14.2)), L((9, 11.2), (15, 11.2))))

@icon('bell-dot')
def _(): return cat(bell(), kf(C(18.6, 5.4, 3)))

@icon('bell-ring')
def _(): return cat(bell(), l(L(arc(12, 11, 10.2, 200, 232))), l(L(arc(12, 11, 10.2, 308, 340))))

@icon('bell-concierge')
def _(): return cat(b(P(arc(12, 16.5, 8.2, 180, 360))), ks(R(2.5, 17.8, 19, 2.8, 1)), l(L((12, 8.3), (12, 5.8)), L((10, 5.5), (14, 5.5))))


# ---- envelopes ----------------------------------------------------------------------------
def env(x=2, y=4.5, w=17, h=13):
    return cat(b(R(x, y, w, h, 2)), c(L((x + 1, y + 1.5), (x + w / 2, y + h / 2 + 1), (x + w - 1, y + 1.5))))


@icon('envelope-check')
def _(): return cat(env(), badge_mod('check', 18, 17.5, 4.4))

@icon('envelope-plus')
def _(): return cat(env(), badge_mod('plus', 18, 17.5, 4.4))

@icon('envelope-xmark')
def _():
    cx, cy, r = 18, 17.5, 4.4
    s = r * 0.42
    return cat(env(), k(C(cx, cy, r)), c(L((cx - s, cy - s), (cx + s, cy + s)), L((cx + s, cy - s), (cx - s, cy + s))))

@icon('envelope-search')
def _(): return cat(env(), k(C(16.8, 16.3, 3.4)), l(L((19.3, 18.8), (21.8, 21.3))))

@icon('envelope-dot')
def _(): return cat(ICONS['envelope'](), kf(C(19, 5.5, 3.2)))

@icon('spam')
def _(): return cat(env(), badge_mod('alert', 18, 17.5, 4.4))

@icon('envelopes-bulk')
def _(): return cat(b(R(7.5, 2.5, 14, 10, 1.8)), c(L((8.5, 3.8), (14.5, 8), (20.5, 3.8))),
                    k(R(2.5, 10, 14, 10.5, 1.8)), c(L((3.5, 11.3), (9.5, 15.6), (15.5, 11.3))))

@icon('square-envelope')
def _(): return cat(b(R(3, 3, 18, 18, 3)), c(R(6.5, 7.5, 11, 9, 1.2).boundary), c(L((7, 8.5), (12, 12.3), (17, 8.5))))


# ---- phones & devices -----------------------------------------------------------------------
@icon('phone-flip')
def _(): return mirror_x(ICONS['phone']())

@icon('phone-slash')
def _(): return cat(ICONS['phone'](), cl(L((3, 21), (21, 3))))

@icon('square-phone')
def _():
    ph = affinity.scale(ICONS['phone']()[0][1], 0.5, 0.5, origin=(12, 12))
    return cat(b(R(3, 3, 18, 18, 3)), o(ph), h(ph))

@icon('square-rss')
def _(): return cat(b(R(3, 3, 18, 18, 3)), dc(8.3, 15.7, 1.3), c(L(arc(7.6, 16.4, 4.6, 270, 360))), c(L(arc(7.6, 16.4, 8.4, 270, 360))))

@icon('rss')
def _(): return cat(d(5.3, 18.7, 1.9), l(L(arc(4.5, 19.5, 7.5, 270, 360))), l(L(arc(4.5, 19.5, 14.5, 270, 360))))

@icon('fax')
def _():
    keys = [dc(x, y, 0.85, fixed=True) for x in (12.5, 15.5, 18.5) for y in (14.5, 17.8)]
    return cat(l(L((10.5, 9), (10.5, 3), (17.5, 3), (19.5, 5), (19.5, 9))), b(R(8, 9, 13.5, 12.5, 1.8)),
               ks(R(2.5, 7, 4, 14.5, 1.5)), *keys)

@icon('podcast')
def _(): return cat(b(C(12, 9, 2.8)), b(R(10.6, 13.6, 2.8, 8, 1.4)),
                    l(L(arc(12, 10, 6, 140, 400))), l(L(arc(12, 10, 9.7, 135, 405))))

@icon('voicemail')
def _(): return l(C(6.5, 11.5, 4).boundary, C(17.5, 11.5, 4).boundary, L((6.5, 15.5), (17.5, 15.5)))

@icon('walkie-talkie')
def _(): return cat(b(R(6.5, 7, 11, 15, 2.5)), l(L((9.2, 7), (9.2, 2))), c(L((9.5, 11), (14.5, 11)), L((9.5, 13.8), (14.5, 13.8))),
                    dc(12, 18, 1.2))


# ---- contacts ---------------------------------------------------------------------------------
def card_person(cx=8, cy=10.5):
    return cat(c(C(cx, cy, 2).boundary), c(L(bez((cx - 3, cy + 5.5), (cx - 2.5, cy + 3), (cx + 2.5, cy + 3), (cx + 3, cy + 5.5)))))


@icon('address-card')
def _(): return cat(b(R(2, 4.5, 20, 15, 2)), card_person(), c(L((14, 10), (18.5, 10)), L((14, 14), (18.5, 14))))

@icon('id-card')
def _(): return cat(b(R(2, 4, 20, 16, 2)), c(L((2, 8.5), (22, 8.5))), card_person(8, 12.3),
                    c(L((14, 12), (18.5, 12)), L((14, 15.5), (18.5, 15.5))))

@icon('address-book')
def _(): return cat(b(R(5, 2.5, 14.5, 19, 2.5)), c(C(12.25, 9.5, 2.2).boundary),
                    c(L(bez((8.9, 16.5), (9.4, 13.8), (15.1, 13.8), (15.6, 16.5)))),
                    l(L((19.5, 7), (21.5, 7)), L((19.5, 12), (21.5, 12)), L((19.5, 17), (21.5, 17))))

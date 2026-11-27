"""Phase 2 - batch 13: Interface + small leftovers (users, communication, media, text, alerts, time)."""
from icon_designs import *
from p1_04_time import badge_mod, heart_at, star_at
from p1_05_users import user_l
from p1_10_files import mod_lock

SLASH = L((3, 3), (21, 21))


def to_role(elems, role):
    return [(role, g, kw) for (_, g, kw) in elems]


def scaled(elems, s, cx, cy):
    return tf(elems, lambda g: affinity.translate(affinity.scale(g, s, s, origin=(12, 12)), cx - 12, cy - 12))


def mod(kind, cx=17.5, cy=17.5, r=4.4):
    """Corner disc modifier, extending badge_mod with xmark / minus / bolt / dollar."""
    if kind in ('clock', 'plus', 'check', 'alert'):
        return badge_mod(kind, cx, cy, r)
    s = r * 0.45
    out = k(C(cx, cy, r))
    if kind == 'minus':
        out += c(L((cx - s, cy), (cx + s, cy)))
    elif kind == 'xmark':
        q = s * 0.85
        out += c(L((cx - q, cy - q), (cx + q, cy + q)), L((cx + q, cy - q), (cx - q, cy + q)))
    elif kind == 'bolt':
        out += c(P((cx + 0.4, cy - 2.6), (cx - 1.6, cy + 0.4), (cx + 0.2, cy + 0.4), (cx - 0.4, cy + 2.6), (cx + 1.6, cy - 0.4), (cx - 0.2, cy - 0.4)).boundary)
    elif kind == 'dollar':
        out += to_role(scaled(ICONS['dollar-sign'](), 0.32, cx, cy), 'c')
    return out


# ---- grips & borders -------------------------------------------------------------------------
@icon('grip-horizontal')
def _(): return cat(*[d(x, y, 1.6) for x in (6, 12, 18) for y in (9, 15)])

@icon('grip-vertical')
def _(): return cat(*[d(x, y, 1.6) for x in (9, 15) for y in (6, 12, 18)])

@icon('grip-lines-vertical')
def _(): return l(L((9, 4), (9, 20)), L((15, 4), (15, 20)))

@icon('border-top-left')
def _(): return cat(l(L((3, 21), (3, 3), (21, 3))), *[d(x, y, 1.1) for x, y in ((21, 7.5), (21, 12), (21, 16.5), (21, 21), (7.5, 21), (12, 21), (16.5, 21))])


# ---- filters / hearts / magnifiers --------------------------------------------------------------
def filter_small():
    return b(P((2.5, 4), (19, 4), (13, 11.5), (13, 17.5), (9.5, 19.5), (9.5, 11.5)))


ICONS['filter-circle-xmark'] = lambda: cat(filter_small(), mod('xmark'))
ICONS['filter-circle-dollar'] = lambda: cat(filter_small(), mod('dollar'))


def heart():
    return b(heart_at(10.5, 11, 0.9))


for _k in ('check', 'plus', 'minus', 'xmark', 'bolt'):
    ICONS[f'heart-circle-{_k}'] = (lambda kk=_k: cat(heart(), mod(kk)))
ICONS['heart-circle-exclamation'] = lambda: cat(heart(), mod('alert'))

@icon('heart-music-camera-bolt')
def _():
    hrt = scaled(ICONS['heart'](), 0.42, 6.5, 6.5)
    mus = scaled(ICONS['music'](), 0.42, 17.5, 6.5)
    cam = scaled(ICONS['camera'](), 0.42, 6.5, 17.5)
    blt = scaled(ICONS['bolt'](), 0.42, 17.5, 17.5)
    return cat(hrt, mus, cam, blt)


def lens():
    return cat(b(C(10.5, 10.5, 7)), l(L((15.6, 15.6), (20.5, 20.5))))


ICONS['magnifying-glass-plus'] = lambda: cat(lens(), c(L((10.5, 7.5), (10.5, 13.5)), L((7.5, 10.5), (13.5, 10.5))))
ICONS['magnifying-glass-minus'] = lambda: cat(lens(), c(L((7.5, 10.5), (13.5, 10.5))))
ICONS['magnifying-glass-arrow-right'] = lambda: cat(lens(), c(L((7.2, 10.5), (13.8, 10.5)), L((11.3, 8), (13.8, 10.5), (11.3, 13))))
ICONS['magnifying-glass-chart'] = lambda: cat(lens(), c(L((8, 13.2), (8, 11.2)), L((10.5, 13.2), (10.5, 7.8)), L((13, 13.2), (13, 9.6))))
ICONS['magnifying-glass-dollar'] = lambda: cat(lens(), to_role(scaled(ICONS['dollar-sign'](), 0.42, 10.5, 10.5), 'c'))

@icon('magnifying-glass-location')
def _():
    pin = U(C(10.5, 9.2, 2.4), P((8.3, 10.1), (10.5, 14.2), (12.7, 10.1)))
    return cat(lens(), o(pin), h(pin))


def table_small():
    return tf(ICONS['table-cells'](), lambda g: affinity.scale(g, 0.78, 0.78, origin=(3, 3)))


def mod_unlock(cx=17.5, cy=17.5):
    return cat(k(R(cx - 3.8, cy - 1, 7.6, 5.8, 1.2)), l(L((cx - 2.2, cy - 1), (cx - 2.2, cy - 2.8), arc(cx, cy - 2.8, 2.2, 180, 330))))


COL_HI = R(4.3, 4.3, 2.1, 11.4, 0.4)
ROW_HI = R(4.3, 4.3, 11.4, 2.1, 0.4)
ICONS['table-cells-column-lock'] = lambda: cat(table_small(), kf(COL_HI), mod_lock())
ICONS['table-cells-row-lock'] = lambda: cat(table_small(), kf(ROW_HI), mod_lock())
ICONS['table-cells-row-unlock'] = lambda: cat(table_small(), kf(ROW_HI), mod_unlock())


# ---- users ---------------------------------------------------------------------------------------
def circle_user_small():
    return scaled(ICONS['circle-user'](), 0.86, 10.6, 10.6)


for _k in ('check', 'plus', 'minus', 'xmark'):
    ICONS[f'user-circle-{_k}'] = (lambda kk=_k: cat(circle_user_small(), mod(kk)))

@icon('user-large-slash')
def _(): return cat(ICONS['user'](), cl(SLASH))

@icon('users-between-lines')
def _(): return cat(scaled(ICONS['users'](), 0.66, 12, 12), l(L((2.5, 3), (21.5, 3)), L((2.5, 21), (21.5, 21))))

@icon('id-card-clip')
def _(): return cat(b(R(4.5, 5.5, 15, 16.5, 2.5)), k(R(9, 2, 6, 6, 1.2)),
                    c(C(12, 12.6, 2.2).boundary), c(L(bez((8.5, 19), (9, 16.2), (15, 16.2), (15.5, 19)))))


# ---- communication / media / text ------------------------------------------------------------------
ICONS['envelope-circle-check'] = ICONS.pop('envelope-check')

@icon('envelope-open-text')
def _(): return cat(b(P((2.5, 10), (12, 3), (21.5, 10), (21.5, 20.5), (2.5, 20.5))), c(L((3, 10.5), (12, 16), (21, 10.5))),
                    k(R(6.5, 5.5, 11, 7.5, 0.8)), c(L((8.6, 8), (15.4, 8)), L((8.6, 10.5), (13, 10.5))))


def inbox():
    return cat(b(R(2.5, 9, 19, 12, 2)), c(L((2.5, 15), (7.5, 15), (9, 17.5), (15, 17.5), (16.5, 15), (21.5, 15))))


ICONS['inbox-arrow-down'] = lambda: cat(inbox(), l(L((12, 2), (12, 10)), L((9, 7), (12, 10), (15, 7))))
ICONS['inbox-arrow-up'] = lambda: cat(inbox(), l(L((12, 10), (12, 2)), L((9, 5), (12, 2), (15, 5))))

@icon('paper-plane-horizontal')
def _(): return cat(b(P((3, 3.5), (21.5, 12), (3, 20.5), (5.8, 12))), c(L((5.8, 12), (12, 12))))

@icon('square-phone-flip')
def _(): return mirror_x(ICONS['square-phone']())

@icon('closed-captioning-slash')
def _(): return cat(ICONS['closed-captioning'](), cl(SLASH))

@icon('microphone-lines-slash')
def _(): return cat(ICONS['microphone-lines'](), cl(SLASH))

@icon('volume-control-phone')
def _():
    ph = scaled(ICONS['phone'](), 0.7, 9.5, 14.5)
    return cat(ph, l(L(arc(13, 11, 3.2, -95, -5)), L(arc(13, 11, 6.5, -95, -5))))

@icon('single-quote-left')
def _(): return b(affinity.translate(U(C(6.5, 14, 3.5), P((3, 14), (3.5, 9.5), (8, 5), (9.2, 6.2), (6.5, 10.5))), 5.5, 0))

@icon('single-quote-right')
def _(): return rot(ICONS['single-quote-left'](), 180)


# ---- alerts / security / time ---------------------------------------------------------------------------
@icon('check-to-slot')
def _(): return cat(k(R(7, 3, 10, 10.5, 1)), c(L((9.5, 8.3), (11.3, 10.1), (14.6, 6.6))),
                    l(L((2.5, 13.5), (21.5, 13.5))), b(R(4, 13.5, 16, 7.5, 1.5)))

@icon('lock-open-keyhole')
def _(): return cat(ICONS['lock-open'](), c(L((9.25, 16.5), (9.25, 18.5))))

@icon('clock-rotate-left')
def _():
    a0, a1 = 200, 520
    return cat(l(L(arc(12.5, 12, 8.5, a0, a1))), l(L((2.5, 7), (4.6, 9.7), (7.6, 8.3))), l(L((12.5, 7.5), (12.5, 12), (15.5, 14))))


# loop-defined names for tools/compare.py:
# @icon('filter-circle-xmark') @icon('filter-circle-dollar') @icon('heart-circle-check') @icon('heart-circle-plus')
# @icon('heart-circle-minus') @icon('heart-circle-xmark') @icon('heart-circle-bolt') @icon('heart-circle-exclamation')
# @icon('magnifying-glass-plus') @icon('magnifying-glass-minus') @icon('magnifying-glass-arrow-right') @icon('magnifying-glass-chart')
# @icon('magnifying-glass-dollar') @icon('table-cells-column-lock') @icon('table-cells-row-lock') @icon('table-cells-row-unlock')
# @icon('user-circle-check') @icon('user-circle-plus') @icon('user-circle-minus') @icon('user-circle-xmark')
# @icon('envelope-circle-check') @icon('inbox-arrow-down') @icon('inbox-arrow-up')

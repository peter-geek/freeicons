"""Phase 3 - batch 32: emoji faces, composed from eye, mouth and extra parts."""
from icon_designs import *

LX, RX, EY = 8.6, 15.4, 9.6


def heart_at(cx, cy, s):
    hp = P((12, 20), bez((12, 20), (7, 16.5), (3, 13), (3, 8.5)), bez((3, 8.5), (3, 5.5), (5.3, 3.5), (7.8, 3.5)),
           bez((7.8, 3.5), (9.6, 3.5), (11.2, 4.6), (12, 6.2)), bez((12, 6.2), (12.8, 4.6), (14.4, 3.5), (16.2, 3.5)),
           bez((16.2, 3.5), (18.7, 3.5), (21, 5.5), (21, 8.5)), bez((21, 8.5), (21, 13), (17, 16.5), (12, 20)))
    return affinity.translate(affinity.scale(hp, s, s, origin=(12, 12)), cx - 12, cy - 12)


def star_at(cx, cy, r):
    return P([pt(cx, cy, r if i % 2 == 0 else r * 0.45, -90 + i * 36) for i in range(10)])


def tear_at(cx, cy, s=1.0):
    return U(C(cx, cy + 0.9 * s, 1.5 * s), P((cx - 1.4 * s, cy + 0.6 * s), (cx, cy - 1.8 * s), (cx + 1.4 * s, cy + 0.6 * s)))


def eyes(kind):
    if kind == 'dot':
        return dc(LX, EY, 1.3, fixed=True) + dc(RX, EY, 1.3, fixed=True)
    if kind == 'happy':
        return c(L(arc(LX, EY + 1, 1.8, 200, 340)), L(arc(RX, EY + 1, 1.8, 200, 340)))
    if kind == 'squint':
        return c(L((LX - 1.8, EY - 1.4), (LX + 1, EY), (LX - 1.8, EY + 1.4)), L((RX + 1.8, EY - 1.4), (RX - 1, EY), (RX + 1.8, EY + 1.4)))
    if kind == 'wink':
        return dc(LX, EY, 1.3, fixed=True) + c(L(arc(RX, EY + 1, 1.8, 200, 340)))
    if kind == 'wide':
        sh = [C(LX, EY, 2.4), C(RX, EY, 2.4)]
        return o(*sh) + h(*sh) + d(LX, EY, 0.9, fixed=True) + d(RX, EY, 0.9, fixed=True)
    if kind == 'roll':
        sh = [C(LX, EY, 2.4), C(RX, EY, 2.4)]
        return o(*sh) + h(*sh) + d(LX + 0.6, EY - 1.2, 0.9, fixed=True) + d(RX + 0.6, EY - 1.2, 0.9, fixed=True)
    if kind == 'x':
        s = 1.4
        return c(L((LX - s, EY - s), (LX + s, EY + s)), L((LX + s, EY - s), (LX - s, EY + s)), L((RX - s, EY - s), (RX + s, EY + s)), L((RX + s, EY - s), (RX - s, EY + s)))
    if kind == 'hearts':
        sh = [heart_at(LX, EY, 0.2), heart_at(RX, EY, 0.2)]
        return o(*sh) + h(*sh)
    if kind == 'stars':
        sh = [star_at(LX, EY, 2.4), star_at(RX, EY, 2.4)]
        return o(*sh) + h(*sh)
    if kind == 'closed':
        return c(L(arc(LX, EY - 0.6, 1.8, 20, 160)), L(arc(RX, EY - 0.6, 1.8, 20, 160)))
    if kind == 'tired':
        return c(L((LX - 1.8, EY - 0.8), (LX + 1.4, EY + 0.6)), L((RX + 1.8, EY - 0.8), (RX - 1.4, EY + 0.6)))
    return []


def grin_shape(wide=False):
    w = 5.4 if wide else 4.6
    return P((12 - w, 13.4), (12 + w, 13.4), bez((12 + w, 13.4), (12 + w, 17.4), (14.6, 19), (12, 19)), bez((12, 19), (9.4, 19), (12 - w, 17.4), (12 - w, 13.4)))


def mouth(kind):
    if kind == 'smile':
        return c(L(arc(12, 12.6, 4.6, 30, 150)))
    if kind == 'frown':
        return c(L(arc(12, 19.6, 4.4, 220, 320)))
    if kind == 'meh':
        return c(L((8.6, 15.6), (15.4, 15.6)))
    if kind in ('grin', 'grin-wide', 'laugh'):
        sh = grin_shape(kind in ('grin-wide', 'laugh'))
        return o(sh) + h(sh)
    if kind == 'grin-tongue':
        sh = grin_shape()
        return o(sh) + h(sh) + f(C(12, 18, 2.2).intersection(sh.buffer(0.6)))
    if kind == 'open-frown':
        sh = P(arc(12, 18.8, 3.6, 180, 360))
        return o(sh) + h(sh)
    if kind == 'o':
        sh = E(12, 16, 2.2, 2.6)
        return o(sh) + h(sh)
    if kind == 'kiss':
        return c(L(arc(12.4, 14.2, 1.4, -90, 90)), L(arc(12.4, 17, 1.4, -90, 90)))
    if kind == 'grimace':
        sh = R(7, 13.8, 10, 4.4, 1.4)
        return o(sh) + h(sh) + c(L((7, 16), (17, 16)), L((10.4, 13.8), (10.4, 18.2)), L((13.6, 13.8), (13.6, 18.2)))
    if kind == 'small':
        return c(L((10.4, 16), (13.6, 16)))
    return []


def face(eye_kind, mouth_kind, *extra):
    return cat(b(C(12, 12, 9.5)), eyes(eye_kind), mouth(mouth_kind), *extra)


def brows_angry():
    return c(L((6.4, 6.4), (10.4, 7.8)), L((17.6, 6.4), (13.6, 7.8)))


def tears():
    sh = [tear_at(5, 13.6, 0.9), tear_at(19, 13.6, 0.9)]
    return o(*sh) + h(*sh)


SPEC = {
    'face-angry': ('dot', 'frown', brows_angry()),
    'face-dizzy': ('x', 'o'),
    'face-flushed': ('wide', 'small'),
    'face-frown': ('dot', 'frown'),
    'face-frown-open': ('dot', 'open-frown'),
    'face-grimace': ('dot', 'grimace'),
    'face-grin': ('dot', 'grin'),
    'face-grin-beam': ('happy', 'grin'),
    'face-grin-beam-sweat': ('happy', 'grin', kf(tear_at(19.6, 4.6, 1.1))),
    'face-grin-hearts': ('hearts', 'grin'),
    'face-grin-squint': ('squint', 'grin'),
    'face-grin-squint-tears': ('squint', 'grin', tears()),
    'face-grin-stars': ('stars', 'grin'),
    'face-grin-tears': ('happy', 'grin', tears()),
    'face-grin-tongue': ('dot', 'grin-tongue'),
    'face-grin-tongue-squint': ('squint', 'grin-tongue'),
    'face-grin-tongue-wink': ('wink', 'grin-tongue'),
    'face-grin-wide': ('wide', 'grin-wide'),
    'face-grin-wink': ('wink', 'grin'),
    'face-kiss': ('dot', 'kiss'),
    'face-kiss-beam': ('happy', 'kiss'),
    'face-kiss-wink-heart': ('wink', 'kiss', kf(heart_at(19.2, 17.6, 0.28))),
    'face-laugh': ('dot', 'laugh'),
    'face-laugh-beam': ('happy', 'laugh'),
    'face-laugh-squint': ('squint', 'laugh'),
    'face-laugh-wink': ('wink', 'laugh'),
    'face-meh': ('dot', 'meh'),
    'face-meh-blank': ('dot', None),
    'face-rolling-eyes': ('roll', 'small'),
    'face-sad-cry': ('closed', 'open-frown', c(L((LX, EY + 1.6), (LX, 20.6)), L((RX, EY + 1.6), (RX, 20.6)))),
    'face-sad-tear': ('dot', 'frown', o(tear_at(LX - 0.6, 13.6, 0.8)), h(tear_at(LX - 0.6, 13.6, 0.8))),
    'face-smile-beam': ('happy', 'smile'),
    'face-smile-wink': ('wink', 'smile'),
    'face-surprise': ('dot', 'o'),
    'face-tired': ('tired', 'open-frown'),
}

for _n, _s in SPEC.items():
    ICONS[_n] = (lambda s=_s: face(s[0], s[1], *s[2:]))

# generated names for tools/compare.py:
# @icon('face-angry') @icon('face-dizzy') @icon('face-flushed') @icon('face-frown') @icon('face-frown-open') @icon('face-grimace') @icon('face-grin')
# @icon('face-grin-beam') @icon('face-grin-beam-sweat') @icon('face-grin-hearts') @icon('face-grin-squint') @icon('face-grin-squint-tears') @icon('face-grin-stars')
# @icon('face-grin-tears') @icon('face-grin-tongue') @icon('face-grin-tongue-squint') @icon('face-grin-tongue-wink') @icon('face-grin-wide') @icon('face-grin-wink')
# @icon('face-kiss') @icon('face-kiss-beam') @icon('face-kiss-wink-heart') @icon('face-laugh') @icon('face-laugh-beam') @icon('face-laugh-squint') @icon('face-laugh-wink')
# @icon('face-meh') @icon('face-meh-blank') @icon('face-rolling-eyes') @icon('face-sad-cry') @icon('face-sad-tear') @icon('face-smile-beam') @icon('face-smile-wink')
# @icon('face-surprise') @icon('face-tired')

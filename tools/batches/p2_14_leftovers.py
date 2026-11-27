"""Phase 2 - batch 14: Commerce / Devices / Files leftovers + Accessibility."""
from icon_designs import *
from p1_10_files import file_, small_file
from p2_13_ui_misc import mod, scaled, to_role

SLASH = L((3, 3), (21, 21))


def mod_q(cx=17.5, cy=17.5, r=4.4):
    return cat(k(C(cx, cy, r)), c(L(arc(cx, cy - 0.9, 1.4, 180, 410), (cx, cy + 0.8))), dc(cx, cy + 2.4, 0.7))


def dollar_c(cx, cy, s):
    return to_role(scaled(ICONS['dollar-sign'](), s, cx, cy), 'c')


# ---- money -----------------------------------------------------------------------------------------
@icon('indian-rupee-sign')
def _(): return l(L((6.5, 4), (17.5, 4)), L((6.5, 8.5), (17.5, 8.5)), L((8, 4), (10.8, 4), arc(10.8, 8.25, 4.25, 270, 450), (7, 12.5), (16, 20.5)))

@icon('rupee-sign')
def _():
    s_ = [e for e in ICONS['dollar-sign']() if e[0] == 'l'][0][1]
    s_ = affinity.translate(affinity.scale(s_, 0.55, 0.55, origin=(12, 12)), 5, 4)
    return l(L((4, 20), (4, 4), (8.5, 4), arc(8.5, 8, 4, 270, 450), (4, 12)), L((7.5, 12), (11.5, 20)), s_)

@icon('bangladeshi-taka-sign')
def _(): return l(L((6, 6), (8, 4.5), (9.5, 6), (9.5, 16), bez((9.5, 16), (9.5, 19.5), (12, 20.5), (14, 20.5)),
                    bez((14, 20.5), (17, 20.5), (19, 18), (18.5, 15)), (17.5, 14)), L((5, 10), (14, 10)))

@icon('money-bill-1')
def _(): return cat(b(R(2, 5.5, 20, 13, 3)), c(E(12, 12, 3, 3.8).boundary))


def wave_bill():
    return P(bez((2, 6.5), (8, 4), (16, 9), (22, 6.5)), (22, 17.5), bez((22, 17.5), (16, 20), (8, 15), (2, 17.5)))


@icon('money-bill-wave')
def _(): return cat(b(wave_bill()), c(C(12, 12, 2.8).boundary))

@icon('money-bill-1-wave')
def _(): return cat(b(wave_bill()), c(E(12, 12, 2.6, 3.4).boundary))

@icon('money-bill-transfer')
def _(): return cat(b(R(4, 7, 16, 10, 1.5)), c(C(12, 12, 2.4).boundary),
                    l(L((14, 3), (20.5, 3)), L((18, 0.8), (20.5, 3), (18, 5.2)), L((10, 21), (3.5, 21)), L((6, 18.8), (3.5, 21), (6, 23.2))))

@icon('money-bill-trend-up')
def _(): return cat(b(R(2, 9, 15, 11, 1.5)), c(C(9.5, 14.5, 2.4).boundary), l(L((13.5, 8), (19, 2.8)), L((15.5, 2.8), (19.2, 2.8), (19.2, 6.5))))

@icon('money-bill-wheat')
def _(): return cat(b(R(2, 2.5, 20, 10, 1.5)), c(C(12, 7.5, 2.2).boundary),
                    l(L((12, 14), (12, 22)), L((12, 17.2), (9, 15.2)), L((12, 17.2), (15, 15.2)), L((12, 20.2), (9, 18.2)), L((12, 20.2), (15, 18.2))))

@icon('money-check-dollar')
def _(): return cat(b(R(2, 5.5, 20, 13, 2)), dollar_c(6.8, 12, 0.34), c(L((10.5, 10), (18.5, 10)), L((10.5, 14), (16, 14))))

@icon('circle-dollar-to-slot')
def _(): return cat(b(R(3, 15.5, 18, 6, 1.5)), ks(C(12, 8.5, 5.8)), dollar_c(12, 8.5, 0.4))

@icon('credit-card-slash')
def _(): return cat(ICONS['credit-card'](), cl(SLASH))

@icon('qr-code-scan')
def _():
    corner = l(L((3, 8), (3, 3), (8, 3)))
    sq = lambda x, y: l(R(x, y, 3.2, 3.2, 0.5).boundary)
    return cat(corner, rot(corner, 90), rot(corner, 180), rot(corner, 270), sq(7.5, 7.5), sq(13.3, 7.5), sq(7.5, 13.3),
               d(14.9, 14.9, 1.1, fixed=True), d(17.2, 17.2, 1.1, fixed=True))


# ---- carts & trucks -----------------------------------------------------------------------------------
from p1_12_commerce import cart, CX, CY, truck

@icon('cart-arrow-down')
def _(): return cat(cart(), c(L((CX, CY - 2.6), (CX, CY + 2)), L((CX - 2, CY), (CX, CY + 2), (CX + 2, CY))))

@icon('cart-flatbed-suitcase')
def _(): return cat(l(L((2, 3), (4.5, 3), (4.5, 17), (21.5, 17))), k(C(7, 19.8, 1.7)), k(C(18.5, 19.8, 1.7)),
                    l(L((11, 7), (11, 4.5), (16, 4.5), (16, 7))), b(R(7.5, 7, 12, 8, 1.2)))

@icon('truck-arrow-right')
def _(): return cat(ICONS['truck'](), c(L((4.2, 10.2), (11, 10.2)), L((8.6, 7.8), (11, 10.2), (8.6, 12.6))))

@icon('truck-field-un')
def _(): return cat(ICONS['truck-field'](), w(text_geom('UN', 8.7, 11.2, 0.78)))

@icon('truck-ramp-box')
def _(): return cat(b(P((13, 7), (18, 7), (21.5, 10.5), (21.5, 16), (13, 16))), l(L((2, 21), (9, 16), (13, 16))),
                    ks(R(4, 8.5, 6, 6, 1)), k(C(17, 17.8, 2.2)))


# ---- devices -------------------------------------------------------------------------------------------
@icon('battery-three-quarters')
def _(): return cat(b(R(2, 7, 17.5, 10, 2)), l(L((22, 10.5), (22, 13.5))), kf(R(5, 10, 8.8, 4, 0.5)))


def drive_low():
    return cat(b(R(2.5, 12.5, 19, 9, 2)), c(L((6, 17), (11, 17))), dc(17, 17, 1.1))


ICONS['hard-drive-download'] = lambda: cat(drive_low(), l(L((12, 2), (12, 9.5)), L((9, 6.5), (12, 9.5), (15, 6.5))))
ICONS['hard-drive-upload'] = lambda: cat(drive_low(), l(L((12, 9.5), (12, 2)), L((9, 5), (12, 2), (15, 5))))

@icon('mobile-screen-button')
def _(): return cat(b(R(6, 2, 12, 20, 2.5)), c(L((6, 16), (18, 16))), dc(12, 19, 1.1))

@icon('tablet-screen-button')
def _(): return cat(b(R(3.5, 2, 17, 20, 2.5)), c(L((3.5, 16), (20.5, 16))), dc(12, 19, 1.1))

@icon('screen-share-slash')
def _(): return cat(ICONS['screen-share'](), cl(SLASH))


def plug_small():
    return scaled(ICONS['plug'](), 0.85, 10, 10.5)


for _k in ('check', 'plus', 'minus', 'xmark', 'bolt'):
    ICONS[f'plug-circle-{_k}'] = (lambda kk=_k: cat(plug_small(), mod(kk)))
ICONS['plug-circle-exclamation'] = lambda: cat(plug_small(), mod('alert'))


# ---- files -----------------------------------------------------------------------------------------------
ICONS['file-arrow-down'] = lambda: cat(file_(), c(L((12, 10.5), (12, 18)), L((9.2, 15.2), (12, 18), (14.8, 15.2))))
ICONS['file-arrow-up'] = lambda: cat(file_(), c(L((12, 18), (12, 10.5)), L((9.2, 13.3), (12, 10.5), (14.8, 13.3))))
for _k in ('check', 'plus', 'minus', 'xmark'):
    ICONS[f'file-circle-{_k}'] = (lambda kk=_k: cat(small_file(), mod(kk)))
ICONS['file-circle-exclamation'] = lambda: cat(small_file(), mod('alert'))
ICONS['file-circle-question'] = lambda: cat(small_file(), mod_q())

@icon('file-half-dashed')
def _():
    top = P((5, 2.5), (14, 2.5), (19, 7.5), (19, 12), (5, 12))
    dashes = l(L((5, 14.5), (5, 16.5)), L((5, 19), (5, 21.5), (7, 21.5)), L((10, 21.5), (14, 21.5)), L((17, 21.5), (19, 21.5), (19, 19)), L((19, 16.5), (19, 14.5)))
    return cat(l(L((5, 12), (5, 2.5), (14, 2.5), (19, 7.5), (19, 12))), c(L((14, 2.5), (14, 7.5), (19, 7.5))), s(top.buffer(1)), dashes)

@icon('file-invoice-dollar')
def _(): return cat(file_(), c(L((8, 6.5), (11.5, 6.5)), L((8, 9.5), (11.5, 9.5))), dollar_c(12, 15.2, 0.4))


# ---- accessibility ---------------------------------------------------------------------------------------
def ear():
    return cat(l(L(bez((6.5, 9), (6.5, 5), (9.5, 2.5), (12.8, 2.5)), bez((12.8, 2.5), (16.3, 2.5), (19, 5.2), (19, 9)),
                   bez((19, 9), (19, 12.5), (16, 13.5), (15, 15.5)), bez((15, 15.5), (14, 18), (13.5, 21.5), (10, 21.5)),
                   bez((10, 21.5), (8, 21.5), (6.8, 20.2), (6.8, 18.6)))),
               l(L(bez((10, 9), (10, 6.8), (11.4, 5.8), (12.8, 5.8)), bez((12.8, 5.8), (14.8, 5.8), (15.8, 7.2), (15.8, 9)),
                   bez((15.8, 9), (15.8, 10.5), (14.3, 11), (13.4, 12.6)))))


@icon('ear')
def _(): return ear()

@icon('ear-slash')
def _(): return cat(ear(), cl(SLASH))

@icon('hard-of-hearing')
def _(): return cat(ear(), cl(L((3, 21), (21, 3))))

@icon('assistive-listening-systems')
def _(): return cat(tf(ear(), lambda g: affinity.translate(g, 2.5, 0)), l(L(arc(6.5, 13, 3.5, 130, 230)), L(arc(6.5, 13, 6.5, 140, 220))))

@icon('audio-description')
def _(): return cat(b(R(2, 5, 20, 14, 3)), w(text_geom('AD', 12 - text_width('AD', 1.25) / 2, 9.25, 1.25, 0.95)))

@icon('braille')
def _():
    pts_ = [(4, 5), (4, 12), (8.5, 12), (8.5, 19), (15.5, 5), (20, 5), (15.5, 12), (20, 19)]
    ghost = [(8.5, 5), (4, 19), (20, 12), (15.5, 19)]
    return cat(*[d(x, y, 1.9, fixed=True) for x, y in pts_], *[l(C(x, y, 1.2).boundary) for x, y in ghost])

@icon('eye-low-vision')
def _(): return cat(ICONS['eye'](), cl(SLASH), cl(L((2.5, 8), (6, 11.5))))

@icon('sign-language')
def _(): return cat(b(R(6.5, 10, 10.5, 11.5, 3)), l(L((9, 10), (9, 4)), L((12, 10), (12, 2.8)), L((15, 10), (15, 4.5)), L((6.5, 14), (3.5, 10.5))))

@icon('universal-access')
def _(): return cat(l(C(12, 12, 9.5).boundary), d(12, 6.8, 1.7), l(L((7, 9.8), (17, 9.8)), L((12, 9.8), (12, 13.8)), L((12, 13.8), (9.6, 18.4)), L((12, 13.8), (14.4, 18.4))))

@icon('wheelchair-move')
def _(): return cat(d(9, 3.8, 1.9), l(L((9, 7), (9, 13), (15, 13), (17, 18.5), (19.5, 18.5)), L((9, 9.5), (13.5, 10.5))),
                    l(L(arc(9.5, 16, 5.3, 120, 400))), l(L((15.5, 5), (20.5, 5)), L((17, 8), (21.5, 8))))


# loop-defined names for tools/compare.py:
# @icon('hard-drive-download') @icon('hard-drive-upload') @icon('plug-circle-check') @icon('plug-circle-plus')
# @icon('plug-circle-minus') @icon('plug-circle-xmark') @icon('plug-circle-bolt') @icon('plug-circle-exclamation')
# @icon('file-arrow-down') @icon('file-arrow-up') @icon('file-circle-check') @icon('file-circle-plus')
# @icon('file-circle-minus') @icon('file-circle-xmark') @icon('file-circle-exclamation') @icon('file-circle-question')

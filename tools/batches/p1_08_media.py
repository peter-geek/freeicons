"""Phase 1 - batch 08: Media."""
from icon_designs import *
from p1_04_time import badge_mod

SLASH = L((3, 3), (21, 21))


# ---- transport controls -----------------------------------------------------------------
@icon('forward')
def _(): return cat(b(P((2.5, 6), (11, 12), (2.5, 18))), ks(P((12, 6), (20.5, 12), (12, 18))))

@icon('backward')
def _(): return mirror_x(ICONS['forward']())

@icon('forward-step')
def _(): return cat(b(P((5, 5.5), (15, 12), (5, 18.5))), ks(R(17, 5.5, 2.6, 13, 1)))

@icon('backward-step')
def _(): return mirror_x(ICONS['forward-step']())

@icon('fast-forward')
def _(): return cat(b(P((2, 6), (9.5, 12), (2, 18))), ks(P((10.2, 6), (17.7, 12), (10.2, 18))), ks(R(19.3, 6, 2.6, 12, 1)))

@icon('backward-fast')
def _(): return mirror_x(ICONS['fast-forward']())

@icon('circle-pause')
def _(): return cat(b(C(12, 12, 9.5)), c(L((10, 8.5), (10, 15.5)), L((14, 8.5), (14, 15.5))))

@icon('circle-stop')
def _():
    sq = R(8.8, 8.8, 6.4, 6.4, 1)
    return cat(b(C(12, 12, 9.5)), o(sq), h(sq))


# ---- audio ---------------------------------------------------------------------------------
@icon('audio-waveform')
def _():
    hs = [(4, 6), (8, 13), (12, 18), (16, 10), (20, 5)]
    return l(*[L((x, 12 - hh / 2), (x, 12 + hh / 2)) for x, hh in hs])

@icon('volume-off')
def _(): return b(P((3, 9.5), (7, 9.5), (12, 5), (12, 19), (7, 14.5), (3, 14.5)))

@icon('volume-medium')
def _(): return cat(ICONS['volume-off'](), l(L(arc(13, 12, 3.5, -50, 50))), l(L(arc(13, 12, 6.5, -38, 38))))

@icon('speaker')
def _(): return cat(b(R(5, 2.5, 14, 19, 2.5)), c(C(12, 14.5, 3.6).boundary), dc(12, 7.2, 1.3))

@icon('radio')
def _(): return cat(l(L((5, 8.5), (18, 3))), b(R(2.5, 8.5, 19, 12.5, 2)), c(C(15.5, 14.75, 3).boundary),
                    c(L((5.8, 12.5), (10, 12.5)), L((5.8, 16.5), (10, 16.5))))

@icon('playlist')
def _(): return cat(l(L((3, 5.5), (15, 5.5)), L((3, 10.5), (15, 10.5)), L((3, 15.5), (10, 15.5))),
                    l(L((19.5, 17), (19.5, 4), (22, 5.5))), b(C(17, 17.5, 2.5)))

@icon('microphone-lines')
def _(): return cat(ICONS['microphone'](), c(L((9, 6.5), (11.2, 6.5)), L((9, 9.5), (11.2, 9.5))))

@icon('microphone-slash')
def _(): return cat(ICONS['microphone'](), cl(SLASH))

@icon('music-slash')
def _(): return cat(ICONS['music'](), cl(SLASH))

@icon('record-vinyl')
def _(): return cat(b(C(12, 12, 9.5)), c(C(12, 12, 4.2).boundary), dc(12, 12, 1.3))

@icon('compact-disc')
def _(): return cat(b(C(12, 12, 9.5)), c(C(12, 12, 2.6).boundary), c(L(arc(12, 12, 6.2, 200, 250))))

@icon('cassette-tape')
def _(): return cat(b(R(2, 5, 20, 14, 2)), c(C(8, 10.8, 2).boundary, C(16, 10.8, 2).boundary),
                    c(L((6, 19), (7.6, 15.5), (16.4, 15.5), (18, 19))))

@icon('drum')
def _():
    body = U(E(12, 10, 8.5, 3.5), box(3.5, 10, 20.5, 17.5), E(12, 17.5, 8.5, 3.5))
    return cat(l(L((9, 7.5), (4.5, 2.5)), L((15, 7.5), (19.5, 2.5))), b(body), c(L(arc(12, 10, 8.5, 0, 180, ry=3.5))),
               c(L((7.5, 13.2), (7.5, 20.4)), L((12, 13.5), (12, 21)), L((16.5, 13.2), (16.5, 20.4))))

@icon('drum-steelpan')
def _():
    body = U(E(12, 10, 9.5, 5), box(2.5, 10, 21.5, 14), E(12, 14, 9.5, 5))
    return cat(b(body), c(L(arc(12, 10, 9.5, 0, 180, ry=5))),
               c(C(8, 9.3, 1.6).boundary, C(15.6, 8.6, 1.8).boundary, C(11.8, 12, 1.3).boundary))

@icon('guitar')
def _():
    body = U(C(8.5, 15.5, 5.2), C(12.2, 11.8, 3.6))
    return cat(b(body), c(C(8.8, 15.2, 1.6).boundary), c(L((6, 18.2), (8, 20.2))),
               l(L((11.5, 12.5), (19.5, 4.5))), l(L((18.2, 2.8), (21.2, 5.8))))


# ---- cameras / images / video ---------------------------------------------------------------
@icon('camera-retro')
def _(): return cat(l(L((5, 6), (5, 4.2), (8.5, 4.2), (8.5, 6))), b(R(2, 6, 20, 14, 2)), c(L((2, 9.5), (7.5, 9.5))),
                    c(C(13, 13, 4).boundary), dc(19, 9, 0.9))

@icon('camera-rotate')
def _():
    a0, a1 = 200, 320
    tip = pt(12, 13.5, 3.8, a1)
    half = cat(c(L(arc(12, 13.5, 3.8, a0, a1))), [('c', g, kw) for (_, g, kw) in l(head(tip, a1 + 90, 1.8))])
    base = [e for e in ICONS['camera']() if e[0] == 'b']
    return cat(base, half, rot(half, 180) if False else [(r, affinity.rotate(g, 180, origin=(12, 13.5)), kw) for (r, g, kw) in half])

@icon('camera-slash')
def _(): return cat(ICONS['camera'](), cl(SLASH))

@icon('image-plus')
def _(): return cat(ICONS['image'](), badge_mod('plus', 18.5, 18, 4.3))

@icon('image-minus')
def _():
    cx, cy, r = 18.5, 18, 4.3
    return cat(ICONS['image'](), k(C(cx, cy, r)), c(L((cx - 2, cy), (cx + 2, cy))))

@icon('image-check')
def _(): return cat(ICONS['image'](), badge_mod('check', 18.5, 18, 4.3))

@icon('image-slash')
def _(): return cat(ICONS['image'](), cl(SLASH))

@icon('image-portrait')
def _(): return cat(b(R(5, 2.5, 14, 19, 2.5)), c(C(12, 9.5, 2.6).boundary),
                    c(L(bez((8, 17.5), (8.5, 14.3), (15.5, 14.3), (16, 17.5)))))

@icon('images')
def _(): return cat(l(L((2.5, 15.5), (2.5, 4.5), (16, 4.5))), b(R(6, 7.5, 16, 13.5, 2)),
                    c(L((6, 18.5), (11, 13.5), (14.5, 17), (16.5, 15), (22, 20))), c(C(17.5, 11.3, 1.4).boundary))

@icon('photo-video')
def _(): return cat(b(R(2, 2.5, 13, 10, 1.5)), c(L((2, 10.5), (6, 6.5), (9, 9.5), (10.5, 8), (13.5, 11))),
                    k(U(R(8, 12.5, 9.5, 8.5, 1.5), P((17.5, 15), (22, 12.8), (22, 20.7), (17.5, 18.5)))))

@icon('video-plus')
def _(): return cat(ICONS['video'](), c(L((8.5, 9), (8.5, 15)), L((5.5, 12), (11.5, 12))))

@icon('video-slash')
def _(): return cat(ICONS['video'](), cl(SLASH))

@icon('film-simple')
def _():
    holes = [dc(x, y, 0.75, fixed=True) for x in (5.25, 18.75) for y in (7, 12, 17)]
    return cat(b(R(3, 3, 18, 18, 2)), c(L((7.5, 3), (7.5, 21)), L((16.5, 3), (16.5, 21))), *holes)

@icon('film-slash')
def _(): return cat(ICONS['film-simple'](), cl(SLASH))

@icon('clapperboard')
def _(): return cat(b(R(2.5, 3.5, 19, 4.5, 1)), c(L((7.5, 3.5), (5.8, 8)), L((12.5, 3.5), (10.8, 8)), L((17.5, 3.5), (15.8, 8))),
                    ks(R(2.5, 9.5, 19, 11, 1.5)))

@icon('closed-captioning')
def _(): return cat(b(R(2, 5, 20, 14, 3)), c(L(arc(8.6, 12, 2.8, 45, 315))), c(L(arc(15.4, 12, 2.8, 45, 315))))

@icon('projector')
def _(): return cat(b(R(2, 8, 20, 9, 2.5)), c(C(16.5, 12.5, 2.5).boundary), dc(6, 12.5, 1.1),
                    l(L((5, 17), (4, 19.5)), L((19, 17), (20, 19.5))))

@icon('aperture')
def _():
    blades = [L(pt(12, 12, 9.5, a), pt(12, 12, 4.2, a + 100)) for a in range(0, 360, 60)]
    return cat(b(C(12, 12, 9.5)), c(*blades))

@icon('focus')
def _():
    corner = l(L((3, 8), (3, 3), (8, 3)))
    return cat(corner, rot(corner, 90), rot(corner, 180), rot(corner, 270), b(C(12, 12, 3.6)))

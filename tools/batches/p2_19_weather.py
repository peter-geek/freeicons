"""Phase 2 - batch 19: Weather & Nature (clouds, precipitation, sun & moon, fire, plants, stars, water)."""
from icon_designs import *
from p1_10_files import mod_lock
from p1_05_users import gear_at
from p2_13_ui_misc import mod, scaled
from p2_17_transport import waves

SLASH = L((3, 3), (21, 21))


def cloud_geom(s=1.0, dx=0.0, dy=0.0):
    return affinity.translate(affinity.scale(cloud_body(), s, s, origin=(12, 12)), dx, dy)


def hi_cloud():
    return cloud_geom(0.88, 0, -3.4)


def star_poly(cx=12, cy=12.8, ro=9.5, ri=4.3):
    return P([pt(cx, cy, ro if i % 2 == 0 else ri, -90 + i * 36) for i in range(10)])


def sun_rays(cx, cy, r0, r1, angles):
    return l(*[L(pt(cx, cy, r0, a), pt(cx, cy, r1, a)) for a in angles])


# ---- clouds ----------------------------------------------------------------------------------------------
@icon('cloud-check')
def _(): return cat(b(cloud_body()), c(L((8.8, 13.6), (11.2, 16), (15.6, 11.6))))

@icon('cloud-slash')
def _(): return cat(b(cloud_body()), cl(SLASH))

@icon('cloud-lock')
def _(): return cat(scaled(b(cloud_body()), 0.82, 10, 9.5), mod_lock())

@icon('cloud-cog')
def _():
    g = gear_at(17.5, 17.5, 4.6)
    return cat(scaled(b(cloud_body()), 0.82, 10, 9.5), k(g), o(C(17.5, 17.5, 1.4).boundary), h(C(17.5, 17.5, 1.5)))

@icon('cloud-sync')
def _(): return cat(b(cloud_body()),
                    c(L(arc(12, 13.8, 3.8, 200, 320)), L(arc(12, 13.8, 3.8, 20, 140))),
                    c(head(pt(12, 13.8, 3.8, 326), 60, 2), head(pt(12, 13.8, 3.8, 146), 240, 2)))


def precip(*marks):
    return cat(b(hi_cloud()), *marks)


@icon('cloud-drizzle')
def _(): return precip(l(L((8, 16.8), (7.4, 18.2)), L((12, 16.8), (11.4, 18.2)), L((16, 16.8), (15.4, 18.2)),
                         L((10, 20.2), (9.4, 21.6)), L((14, 20.2), (13.4, 21.6))))

@icon('cloud-rain')
def _(): return precip(l(L((8, 16.8), (6.6, 21.4)), L((12, 16.8), (10.6, 21.4)), L((16, 16.8), (14.6, 21.4))))

@icon('cloud-hail')
def _(): return precip(d(7.6, 18.2, 1.25), d(12, 20.6, 1.25), d(16.4, 18.2, 1.25))


def flake(cx, cy, r=1.5):
    return l(*[L(pt(cx, cy, r, a), pt(cx, cy, r, a + 180)) for a in (90, 30, 150)])


@icon('cloud-snow')
def _(): return precip(flake(8, 19.2, 2.2), flake(16, 19.2, 2.2))

@icon('cloud-fog')
def _(): return precip(l(L((3, 18), (21, 18)), L((6, 21.5), (18, 21.5))))

@icon('cloud-meatball')
def _(): return cat(b(hi_cloud()), k(C(12, 18.4, 3.4)), dc(10.8, 17.6, 0.6, fixed=True), dc(13.2, 19.2, 0.6, fixed=True))

@icon('cloud-bolt')
def _(): return cat(b(hi_cloud()), k(P((13, 12.5), (9, 18), (11.6, 18), (10.6, 22.5), (15.4, 16.2), (12.6, 16.2), (14.4, 12.5))))


def sky_cloud(s=0.78, dx=-2.4, dy=2.6):
    return cloud_geom(s, dx, dy)


def sun_behind(cx=16, cy=8, r=3.4):
    return cat(b(C(cx, cy, r)), sun_rays(cx, cy, r + 1.8, r + 3.4, (-90, -45, 0, 45, 180, 225)))


def moon_behind(cx=16.4, cy=7.6, r=5):
    return b(C(cx, cy, r).difference(C(cx - 2.4, cy + 1.4, 4)))


@icon('cloud-sun')
def _(): return cat(sun_behind(), k(sky_cloud()))

@icon('cloud-moon')
def _(): return cat(moon_behind(), k(sky_cloud()))


def rain_short(x0=7.6):
    return l(L((x0, 19), (x0 - 0.9, 21.6)), L((x0 + 4, 19), (x0 + 3.1, 21.6)), L((x0 + 8, 19), (x0 + 7.1, 21.6)))


@icon('cloud-sun-rain')
def _(): return cat(sun_behind(16.4, 6.6, 3), k(cloud_geom(0.7, -2.8, -0.6)), rain_short())

@icon('cloud-moon-rain')
def _(): return cat(moon_behind(16.6, 6.4, 4.4), k(cloud_geom(0.7, -2.8, -0.6)), rain_short())


# ---- sun, moon, sky ------------------------------------------------------------------------------------------------
def horizon_sun(arrow_up):
    cx, cy = 12, 16.5
    arrow = [L((12, 2.5), (12, 9.6))]
    tip = head((12, 2.2), -90, 2.4) if arrow_up else head((12, 9.9), 90, 2.4)
    return cat(b(P(arc(cx, cy, 4.6, 180, 360))), sun_rays(cx, cy, 6.4, 8.4, (180, 225, 315, 360)),
               l(L((2, 16.5), (22, 16.5)), L((6, 20.5), (18, 20.5)), *arrow), l(tip))


@icon('sunrise')
def _(): return horizon_sun(True)

@icon('sunset')
def _(): return horizon_sun(False)

@icon('eclipse')
def _(): return cat(l(C(12, 12, 6.2).boundary), sun_rays(12, 12, 8.4, 10.2, range(0, 360, 45)), kf(C(13.6, 10.6, 4.6)))

@icon('moon-star')
def _(): return cat(b(C(11, 13, 8.5).difference(C(16.5, 8, 7))), b(P([pt(18.5, 5, 3.6 if i % 2 == 0 else 1.2, -90 + i * 45) for i in range(8)])))

@icon('uv-index')
def _():
    tw = text_width('UV', 0.72)
    return cat(b(C(12, 12, 6.4)), w(text_geom('UV', 12 - tw / 2, 12 - 1.6, 0.72)), sun_rays(12, 12, 8.4, 10.2, range(0, 360, 45)))

@icon('rainbow')
def _(): return l(L(arc(12, 19.5, 10, 180, 360)), L(arc(12, 19.5, 6.7, 180, 360)), L(arc(12, 19.5, 3.4, 180, 360)))

@icon('meteor')
def _(): return cat(l(L((11.6, 10.2), (20.5, 1.5)), L((8.2, 9.6), (14.5, 3.4)), L((14.4, 13.6), (20.6, 7.4))), k(C(8, 16, 5.2)))


# ---- stars ------------------------------------------------------------------------------------------------------------
@icon('star-half')
def _(): return b(star_poly().intersection(box(0, 0, 12, 24)))

@icon('star-slash')
def _(): return cat(b(star_poly()), cl(SLASH))

@icon('star-plus')
def _(): return cat(scaled(b(star_poly()), 0.82, 10, 10), mod('plus'))

@icon('stars')
def _(): return cat(b(star_poly(9.5, 14, 7.6, 3.4)), ks(star_poly(18.6, 5.2, 3.6, 1.6)), ks(star_poly(19.6, 15.4, 2.8, 1.25)))

@icon('star-of-life')
def _():
    bar = R(9.8, 2.5, 4.4, 19, 1)
    return b(U(bar, affinity.rotate(bar, 60, origin=(12, 12)), affinity.rotate(bar, -60, origin=(12, 12))))

@icon('ranking-star')
def _(): return cat(b(P((2, 21.5), (2, 15.5), (8, 15.5), (8, 11.5), (16, 11.5), (16, 17.5), (22, 17.5), (22, 21.5))),
                    c(L((8, 15.5), (8, 21.5)), L((16, 17.5), (16, 21.5))), ks(star_poly(12, 5.4, 4, 1.8)))


# ---- weather events ---------------------------------------------------------------------------------------------------
@icon('bolt-lightning')
def _(): return b(P((14.5, 2), (7, 13.2), (11.4, 13.2), (9.2, 22), (17.2, 10.2), (12.6, 10.2), (16.2, 2)))

@icon('snowflake')
def _():
    arms = []
    for a in range(-90, 270, 60):
        arms.append(L((12, 12), pt(12, 12, 10, a)))
        base = pt(12, 12, 6, a)
        arms.append(L(pt(12, 12, 8.4, a - 20), base, pt(12, 12, 8.4, a + 20)))
    return l(*arms)

@icon('snowman')
def _(): return cat(b(C(12, 16.2, 5.4)), ks(C(12, 6.9, 3.7)), l(L((6.9, 13.4), (2.8, 10.6)), L((17.1, 13.4), (21.2, 10.6))),
                    dc(12, 14.4, 0.8, fixed=True), dc(12, 17.8, 0.8, fixed=True))

@icon('tornado')
def _(): return l(L((2.5, 4), (21.5, 4)), L((5, 8), (20.5, 8)), L((8.5, 12), (18.5, 12)), L((10, 16), (15.5, 16)), L((12.5, 20), (14.5, 20)))

@icon('hurricane')
def _(): return cat(l(L(bez((9.2, 12), (9.2, 6.2), (13.6, 3.2), (19.5, 3.6))), L(bez((14.8, 12), (14.8, 17.8), (10.4, 20.8), (4.5, 20.4)))),
                    k(C(12, 12, 2.8)))

@icon('wind')
def _(): return l(L((2.5, 9.5), (15.5, 9.5), arc(15.5, 6.75, 2.75, 90, -160)), L((2.5, 13.5), (19.5, 13.5)),
                  L((2.5, 17.5), (13.5, 17.5), arc(13.5, 20.25, 2.75, -90, 160)))

@icon('smog')
def _(): return cat(scaled(b(cloud_body()), 0.62, 9, 7.6), l(L((7, 15), (21.5, 15)), L((2.5, 19), (16.5, 19)), L((19.5, 19), (21.5, 19))))

@icon('umbrella')
def _():
    canopy = P(arc(12, 12, 10, 180, 360)).difference(U(C(5.33, 12, 3.33), C(12, 12, 3.33), C(18.67, 12, 3.33)))
    return cat(b(canopy), l(L((12, 8.9), (12, 19.5), arc(10, 19.5, 2, 0, 180))))

@icon('icicles')
def _(): return b(P((2, 2.5), (22, 2.5), (22, 5.2), (20.6, 5.2), (19, 12), (17.4, 5.2), (16.4, 5.2), (14.4, 19.5), (12.4, 5.2), (11.4, 5.2),
                    (9.8, 11.5), (8.2, 5.2), (7.2, 5.2), (5.2, 15.5), (3.2, 5.2), (2, 5.2)))

@icon('volcano')
def _(): return cat(b(P((2, 21.5), (8.6, 10), (10.6, 11.4), (13.4, 11.4), (15.4, 10), (22, 21.5))),
                    c(L((12, 11.4), (12, 14.5))),
                    k(U(C(9.6, 6, 1.9), C(12.6, 4.4, 2.4), C(15.6, 6, 1.7))))


# ---- fire ---------------------------------------------------------------------------------------------------------------
def flame_simple():
    return P((12, 21.5), bez((12, 21.5), (7.5, 21.5), (5, 18.4), (5, 15)), bez((5, 15), (5, 11), (8, 9.5), (9.5, 6.5)),
             bez((9.5, 6.5), (10.2, 9), (11.2, 10.2), (12, 10.5)), bez((12, 10.5), (12, 7), (13.5, 4), (16, 2)),
             bez((16, 2), (16, 6), (19, 9.5), (19, 14.5)), bez((19, 14.5), (19, 18.6), (16.4, 21.5), (12, 21.5)))


@icon('fire-flame-simple')
def _(): return cat(b(flame_simple()), c(L(bez((9.6, 17.2), (9.6, 19.4), (14.4, 19.4), (14.4, 16.8)))))

@icon('fire-flame-curved')
def _(): return cat(b(P((12, 21.5), bez((12, 21.5), (7.4, 21.5), (5, 18.2), (5, 15)), bez((5, 15), (5, 11.6), (7.6, 9.6), (9.2, 7.2)),
                        bez((9.2, 7.2), (10.2, 5.6), (9.8, 3.8), (8.4, 2.2)), bez((8.4, 2.2), (14.6, 4.4), (19, 9.6), (19, 15)),
                        bez((19, 15), (19, 18.6), (16.4, 21.5), (12, 21.5)))),
                    c(L(bez((10, 18.6), (9.2, 16.2), (11.2, 14.2), (12.4, 12.4)))))

@icon('fire-burner')
def _(): return cat(scaled(b(flame_simple()), 0.58, 12, 8.4), l(L((2.5, 16.5), (21.5, 16.5)), L((5.5, 16.5), (5.5, 21)), L((18.5, 16.5), (18.5, 21))))

@icon('fire-extinguisher')
def _(): return cat(b(R(6.5, 9.5, 8.5, 12, 3)), ks(R(9.2, 6.4, 3.1, 3.1, 0.5)), l(L((7.6, 5.6), (14.4, 3.6))),
                    l(L((12.3, 7.6), bez((12.3, 7.6), (17.6, 7.2), (19.6, 9.6), (19.6, 14.4)))), ks(R(18.4, 14.4, 2.4, 3.4, 0.5)))


# ---- plants -------------------------------------------------------------------------------------------------------------
@icon('leaf')
def _(): return cat(b(P(bez((4.5, 19.5), (4.5, 9), (9, 4), (20.5, 3.5)), bez((20.5, 3.5), (20.5, 15), (15, 19.5), (4.5, 19.5)))),
                    c(L((6, 18), (15.5, 8.5))), l(L((4.5, 19.5), (2.5, 21.5))))

@icon('seedling')
def _(): return cat(l(L((12, 21.5), (12, 11))),
                    b(P(bez((12, 13.5), (7, 13.5), (3.5, 10.5), (3.5, 5.5)), bez((3.5, 5.5), (8.5, 5.5), (12, 8.5), (12, 13.5)))),
                    ks(P(bez((12, 11), (12, 6), (15.5, 3), (20.5, 3)), bez((20.5, 3), (20.5, 8), (17, 11), (12, 11)))))

@icon('clover')
def _():
    leaves = U(C(12, 7.6, 3.3), C(16.4, 12, 3.3), C(12, 16.4, 3.3), C(7.6, 12, 3.3), C(12, 12, 2.6))
    return cat(b(leaves), l(L((15.4, 15.4), (21, 21.5))))

@icon('flower')
def _():
    petals = U(*[C(*pt(12, 8.6, 4.2, -90 + i * 72), 2.9) for i in range(5)])
    leaf = affinity.rotate(E(15.4, 17.6, 3, 1.3), -30, origin=(15.4, 17.6))
    return cat(b(petals), o(C(12, 8.6, 1.9).boundary), h(C(12, 8.6, 1.9)), l(L((12, 14.2), (12, 22))), ks(leaf))

@icon('flower-tulip')
def _(): return cat(b(P((6.5, 3.5), (9.4, 6.4), (12, 2.5), (14.6, 6.4), (17.5, 3.5), (17.5, 8.5), bez((17.5, 8.5), (17.5, 12), (15, 14), (12, 14)),
                        bez((12, 14), (9, 14), (6.5, 12), (6.5, 8.5)))),
                    l(L((12, 14), (12, 22))), ks(P(bez((12, 21), (8, 21), (5.5, 18.5), (5, 15.5)), bez((5, 15.5), (9, 16), (12, 18), (12, 21)))))


def wheat_geoms():
    sx, sy, ex, ey = 3.5, 20.5, 18.5, 5.5
    dx, dy = (ex - sx), (ey - sy)
    ln = math.hypot(dx, dy)
    ux, uy = dx / ln, dy / ln
    px, py = -uy, ux
    grains = []
    for t in (0.42, 0.62, 0.82):
        bx, by = sx + dx * t, sy + dy * t
        for side, tilt in ((1, 35), (-1, -35)):
            cx, cy = bx + px * 1.8 * side, by + py * 1.8 * side
            e = affinity.rotate(E(cx, cy, 1.2, 2.5), math.degrees(math.atan2(uy, ux)) + 90 + tilt, origin=(cx, cy))
            grains.append(e)
    tip = affinity.rotate(E(ex + ux * 1.2, ey + uy * 1.2, 1.2, 2.4), math.degrees(math.atan2(uy, ux)) + 90, origin=(ex + ux * 1.2, ey + uy * 1.2))
    return L((sx, sy), (sx + dx * 0.95, sy + dy * 0.95)), grains + [tip]


@icon('wheat-awn')
def _():
    stalk, grains = wheat_geoms()
    return cat(l(stalk), b(*grains))

@icon('wheat-awn-circle-exclamation')
def _():
    stalk, grains = wheat_geoms()
    return cat(scaled(cat(l(stalk), b(*grains)), 0.82, 10, 10), mod('alert'))


# ---- water --------------------------------------------------------------------------------------------------------------
def drop_poly():
    return P((12, 2.5), bez((12, 2.5), (9, 7), (5.5, 10.5), (5.5, 14.5)), bez((5.5, 14.5), (5.5, 18.6), (8.4, 21.5), (12, 21.5)),
             bez((12, 21.5), (15.6, 21.5), (18.5, 18.6), (18.5, 14.5)), bez((18.5, 14.5), (18.5, 10.5), (15, 7), (12, 2.5)))


@icon('droplet')
def _(): return cat(b(drop_poly()), c(L(arc(12, 14.5, 3.6, 100, 170))))

@icon('droplet-slash')
def _(): return cat(b(drop_poly()), cl(SLASH))

@icon('water')
def _(): return cat(waves(6.5), waves(12), waves(17.5))

@icon('water-ladder')
def _(): return cat(l(L((7, 15.5), (7, 6), bez((7, 6), (7, 4), (8.5, 3), (10, 3.4))), L((15, 15.5), (15, 6), bez((15, 6), (15, 4), (16.5, 3), (18, 3.4))),
                      L((7, 8.5), (15, 8.5)), L((7, 12), (15, 12))), waves(19.5))

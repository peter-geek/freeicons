"""Phase 3 - batch 27: Health & Medical."""
from icon_designs import *
from p2_13_ui_misc import mod, scaled
from p1_12_commerce import truck
from p2_19_weather import drop_poly
from p2_25_letters import GLYPHS

SLASH = L((3, 3), (21, 21))


# ---- viruses & microbes ----------------------------------------------------------------------------------------
def virus(cx=12, cy=12, s=1.0, body='b', covid=False):
    r, r1, r2 = 5.8 * s, 7.8 * s, 9.2 * s
    spokes = [L(pt(cx, cy, r, a), pt(cx, cy, r1, a)) for a in range(0, 360, 45)]
    out = (b(C(cx, cy, r)) if body == 'b' else k(C(cx, cy, r))) + l(*spokes)
    if covid:
        out += l(*[L(pt(*pt(cx, cy, r1, a), 1.4 * s, a + 90), pt(*pt(cx, cy, r1, a), 1.4 * s, a - 90)) for a in range(0, 360, 45)])
    else:
        out += [x for a in range(0, 360, 45) for x in d(*pt(cx, cy, r2, a), 1.2 * s)]
    out += dc(cx - 1.8 * s, cy - 1.4 * s, 1.1 * s, fixed=True) + dc(cx + 1.8 * s, cy + 1.6 * s, 0.9 * s, fixed=True)
    return out


@icon('virus')
def _(): return virus()

@icon('virus-slash')
def _(): return cat(virus(), cl(SLASH))

@icon('virus-covid')
def _(): return virus(covid=True)

@icon('virus-covid-slash')
def _(): return cat(virus(covid=True), cl(SLASH))

@icon('viruses')
def _(): return cat(virus(9.4, 9.4, 0.78), virus(18, 18, 0.5, body='k'))

@icon('square-virus')
def _(): return cat(b(R(2.5, 2.5, 19, 19, 3.5)), o(C(12, 12, 3.4).boundary), h(C(12, 12, 3.4)),
                    c(*[L(pt(12, 12, 3.4, a), pt(12, 12, 5.6, a)) for a in range(0, 360, 45)]))


def capsule_geom(cx, cy, w, ln, ang):
    return affinity.rotate(R(cx - w / 2, cy - ln / 2, w, ln, w / 2), ang, origin=(cx, cy))


@icon('bacterium')
def _():
    body = capsule_geom(10.5, 13.5, 7, 15, 40)
    return cat(b(body), dc(9.2, 12.6, 1, fixed=True), dc(12, 15.2, 1, fixed=True),
               l(L(bez((15.6, 7.4), (16.6, 5.4), (18.6, 6.6), (19.6, 4.4))), L(bez((17.4, 9.4), (19.4, 9), (20, 11.4), (22, 10.8)))))

@icon('bacteria')
def _(): return cat(b(capsule_geom(8.4, 13.4, 6, 14, 30)), ks(capsule_geom(16.8, 9.6, 5, 12, -30)),
                    dc(8, 12.8, 0.9, fixed=True), dc(9.4, 16, 0.9, fixed=True), l(L(bez((19.8, 14.4), (20.6, 16.4), (19, 17.6), (20.6, 19.8)))))

@icon('disease')
def _():
    pts_ = []
    for i in range(72):
        a = math.radians(i * 5)
        r = 8.6 + 1.2 * math.sin(4 * a + 1) + 0.8 * math.cos(3 * a)
        pts_.append((12 + r * math.cos(a), 12 + r * 0.92 * math.sin(a)))
    return cat(b(P(pts_)), dc(9, 9.6, 1.8, fixed=True), dc(15, 11.6, 1.4, fixed=True), dc(10.8, 15.4, 1.2, fixed=True))

@icon('dna')
def _():
    a, b_ = [], []
    for i in range(61):
        t = i / 60
        y = 2.5 + 19 * t
        x = 6 * math.sin(t * 2 * math.pi)
        a.append((12 + x, y))
        b_.append((12 - x, y))
    rungs = []
    for t in (0.07, 0.17, 0.33, 0.43, 0.57, 0.67, 0.83, 0.93):
        y = 2.5 + 19 * t
        x = abs(6 * math.sin(t * 2 * math.pi)) - 1.1
        if x > 1:
            rungs.append(L((12 - x, y), (12 + x, y)))
    return l(L(a), L(b_), *rungs)


# ---- body ------------------------------------------------------------------------------------------------------------
def head_side():
    return P((5.5, 21.5), (5.5, 16.5), bez((5.5, 16.5), (3, 14.5), (2.5, 11), (3, 8)), bez((3, 8), (4, 3.5), (8, 2), (11.5, 2)),
             bez((11.5, 2), (16.5, 2), (19.5, 5.5), (19.5, 10)), (21.5, 13.5), (19.5, 14.5), (19.5, 17),
             bez((19.5, 17), (19.5, 18.5), (18.5, 19), (17, 19)), (15, 19), (15, 21.5))


@icon('head-side-cough')
def _(): return cat(scaled(b(head_side()), 0.86, 10, 12), d(20.4, 15.6, 0.9), d(22.2, 17.4, 0.9), d(20.4, 19.2, 0.9), d(22.4, 13.8, 0.9))

@icon('head-side-cough-slash')
def _(): return cat(ICONS['head-side-cough'](), cl(SLASH))

@icon('head-side-mask')
def _():
    mask = P((11.6, 11.2), (21.8, 12.6), (21, 19.6), (12.6, 19.6))
    return cat(b(head_side()), kf(mask), l(L((11.8, 13.2), (5.8, 10.8))))

@icon('head-side-virus')
def _(): return cat(b(head_side()), o(C(11, 9.6, 2.6).boundary), h(C(11, 9.6, 2.6)),
                    c(*[L(pt(11, 9.6, 2.6, a), pt(11, 9.6, 4.2, a)) for a in range(0, 360, 60)]))

@icon('brain')
def _():
    lobes = U(C(8.2, 7.6, 4), C(12, 5.8, 3.6), C(15.8, 7.6, 4), C(6.2, 12.6, 4), C(17.8, 12.6, 4), C(8.6, 16.6, 4), C(15.4, 16.6, 4), C(12, 12, 5.6))
    return cat(b(lobes), c(L((12, 3), (12, 20)), L(arc(8.4, 11.4, 2.4, 180, 330)), L(arc(15.6, 11.4, 2.4, 210, 360)),
                           L(arc(8.8, 16.6, 2, 200, 340)), L(arc(15.2, 16.6, 2, 200, 340))))

@icon('lungs')
def _():
    left = P((10.4, 6.2), bez((10.4, 6.2), (7, 5.6), (3, 10), (2.5, 17)), bez((2.5, 17), (2.3, 20.6), (6, 21.6), (10.4, 19.6)))
    return cat(b(left), b(affinity.scale(left, -1, 1, origin=(12, 12))), l(L((12, 2), (12, 10.4)), L((12, 10.4), (9.6, 12.8)), L((12, 10.4), (14.4, 12.8))))

@icon('lungs-virus')
def _(): return cat(scaled(ICONS['lungs'](), 0.82, 10, 10.4), virus(18, 18, 0.5, body='k'))

@icon('bone')
def _():
    shaft = affinity.rotate(R(6, 10.3, 12, 3.4, 1), -45, origin=(12, 12))
    ends = [C(*pt(*p, 2.2, a), 3) for p, ang in (((6.4, 17.6), 135), ((17.6, 6.4), -45)) for a in (ang - 52, ang + 52)]
    return b(U(shaft, *ends))

@icon('tooth')
def _(): return b(P((5, 6), bez((5, 6), (5, 3), (9, 2.5), (12, 4.2)), bez((12, 4.2), (15, 2.5), (19, 3), (19, 6)), bez((19, 6), (19, 10), (17.5, 13), (17, 16)),
                    (16, 21), bez((16, 21), (15, 22), (13.5, 21.5), (13.5, 20)), (12.8, 15), (11.2, 15), (10.5, 20),
                    bez((10.5, 20), (10.5, 21.5), (9, 22), (8, 21)), (7, 16), bez((7, 16), (6.5, 13), (5, 10), (5, 6))))

@icon('teeth')
def _():
    teeth = [R(4.4 + i * 3.9, y, 3.3, 4, 1.1) for i in range(4) for y in (7.4, 12.6)]
    return cat(b(R(2.5, 5.5, 19, 13, 5.5)), o(*teeth), h(*teeth))

@icon('teeth-open')
def _():
    top = [R(4.4 + i * 3.9, 4.4, 3.3, 3.8, 1.1) for i in range(4)]
    bot = [R(4.4 + i * 3.9, 15.8, 3.3, 3.8, 1.1) for i in range(4)]
    return cat(b(R(2.5, 2.5, 19, 7.5, 3.5)), ks(R(2.5, 14, 19, 7.5, 3.5)), o(*top, *bot), h(*top, *bot))

@icon('heart-pulse')
def _(): return cat(b(base_heart()), c(L((2.8, 11.6), (7.6, 11.6), (9.2, 8.6), (11.8, 14.6), (13.8, 10), (15.4, 11.6), (21.2, 11.6))))


def base_heart():
    return P((12, 20), bez((12, 20), (7, 16.5), (3, 13), (3, 8.5)), bez((3, 8.5), (3, 5.5), (5.3, 3.5), (7.8, 3.5)),
             bez((7.8, 3.5), (9.6, 3.5), (11.2, 4.6), (12, 6.2)), bez((12, 6.2), (12.8, 4.6), (14.4, 3.5), (16.2, 3.5)),
             bez((16.2, 3.5), (18.7, 3.5), (21, 5.5), (21, 8.5)), bez((21, 8.5), (21, 13), (17, 16.5), (12, 20)))


@icon('blood-drop')
def _(): return cat(b(drop_poly()), c(L((12, 11.4), (12, 18)), L((8.7, 14.7), (15.3, 14.7))))


# ---- medicine ---------------------------------------------------------------------------------------------------------
@icon('pill')
def _():
    cap = capsule_geom(12, 12, 8.4, 19.5, 45)
    return cat(b(cap), c(L(pt(12, 12, 4.4, 45), pt(12, 12, 4.4, 225))))

@icon('capsules')
def _(): return cat(b(capsule_geom(8.6, 12, 6.4, 16, 25)), c(L(pt(8.6, 12, 3.4, 25), pt(8.6, 12, 3.4, 205))),
                    ks(capsule_geom(17, 13.6, 5.4, 13, -25)), c(L(pt(17, 13.6, 2.9, -25), pt(17, 13.6, 2.9, 155))))

@icon('pills')
def _(): return cat(b(capsule_geom(8.4, 10.4, 6.4, 15.5, 40)), c(L(pt(8.4, 10.4, 3.4, 40), pt(8.4, 10.4, 3.4, 220))),
                    ks(C(17, 16.4, 5)), c(L(pt(17, 16.4, 5, 135), pt(17, 16.4, 5, -45))))

@icon('tablets')
def _(): return cat(b(C(8.4, 9.4, 6)), c(L(pt(8.4, 9.4, 6, 135), pt(8.4, 9.4, 6, -45))), ks(C(17, 16.6, 4.8)), c(L(pt(17, 16.6, 4.8, 45), pt(17, 16.6, 4.8, 225))))


def bottle(cross=False, rx=False):
    parts = cat(ks(R(4, 2.5, 16, 4.2, 1)), b(R(5, 7.6, 14, 14, 2)))
    if not (cross or rx):
        parts += c(R(7.4, 11, 9.2, 7.4, 0.6).boundary)
    if cross:
        parts += c(L((12, 12.4), (12, 17)), L((9.7, 14.7), (14.3, 14.7)))
    if rx:
        parts += c(*[affinity.translate(affinity.scale(g, 0.3, 0.3, origin=(12, 12)), 0, 2.7) for g in GLYPHS['r']()])
    return parts


@icon('pill-bottle')
def _(): return bottle()

@icon('prescription-bottle')
def _(): return bottle(rx=True)

@icon('prescription-bottle-medical')
def _(): return bottle(cross=True)

@icon('prescription')
def _(): return l(*[affinity.translate(affinity.scale(g, 0.78, 0.78, origin=(12, 12)), -1.6, -1.6) for g in GLYPHS['r']()],
                  L((12.6, 15), (19.6, 22)), L((19.6, 15), (12.6, 22)))

@icon('pump-medical')
def _(): return cat(b(R(6, 10, 12, 11.5, 2.5)), ks(R(10, 7.2, 4, 2.8, 0.5)), l(L((12, 7.2), (12, 4), (17, 4), (17, 5.6)), L((8.5, 4), (12, 4))),
                    c(L((12, 13), (12, 18.6)), L((9.2, 15.8), (14.8, 15.8))))


def syringe_parts():
    return cat(l(L((12, 6.4), (12, 2.6)), L((9, 2.6), (15, 2.6)), L((7.8, 6.4), (16.2, 6.4)), L((12, 17.2), (12, 22.4))),
               b(R(9.6, 6.4, 4.8, 10.8, 0.8)), c(L((9.6, 10), (11.6, 10)), L((9.6, 13.4), (11.6, 13.4))))


@icon('syringe')
def _(): return rot(syringe_parts(), 45)

@icon('vaccine')
def _():
    drop = U(C(18.4, 18.6, 2.4), P((16.2, 17.8), (18.4, 14), (20.6, 17.8)))
    return cat(scaled(rot(syringe_parts(), 45), 0.82, 10, 10), k(drop))


def vial_parts():
    return cat(ks(R(8.4, 2, 7.2, 2.6, 0.8)), b(R(9.4, 4.6, 5.2, 17, 2.6)), c(L((9.4, 12), (14.6, 12))))


@icon('vial')
def _(): return rot(vial_parts(), 45)

@icon('vial-circle-check')
def _(): return cat(scaled(rot(vial_parts(), 45), 0.84, 10, 10), mod('check'))

@icon('vial-virus')
def _(): return cat(scaled(rot(vial_parts(), 45), 0.84, 10, 10), virus(18, 18, 0.5, body='k'))

@icon('vials')
def _(): return cat(*[b(R(x, 3, 4.2, 13.5, 2.1)) + c(L((x, 9.4), (x + 4.2, 9.4))) for x in (3.4, 9.9, 16.4)], ks(R(2, 14.4, 20, 2.8, 0.8)),
                    l(L((3.4, 17.2), (3.4, 21.5)), L((20.6, 17.2), (20.6, 21.5))))

@icon('flask-vial')
def _(): return cat(scaled(ICONS['flask'](), 0.84, 9.6, 12.6), k(R(16, 6.4, 4.8, 15, 2.4)), ks(R(15, 4, 6.8, 2.4, 0.6)))


# ---- equipment & places -----------------------------------------------------------------------------------------------
@icon('stethoscope')
def _(): return cat(l(L((6, 2.6), (6, 8.6), bez((6, 8.6), (6, 13.6), (14, 13.6), (14, 8.6)), (14, 2.6)),
                      L((10, 12.4), (10, 16.4), bez((10, 16.4), (10, 21.2), (18, 21.2), (18, 16.4)), (18, 14))),
                    k(C(18, 11.4, 2.6)), d(6, 2.6, 1.1), d(14, 2.6, 1.1))

@icon('microscope')
def _():
    tube = affinity.rotate(R(8.4, 1.6, 4.4, 11, 1), -28, origin=(10.6, 7))
    return cat(b(tube), l(L((13.4, 12.6), bez((13.4, 12.6), (17.6, 12.6), (19, 17.6), (14.6, 19.6))), L((5, 15.4), (13, 15.4))), ks(R(3.5, 19.4, 17, 2.6, 1)))

@icon('x-ray')
def _():
    ribs = []
    for y in (7, 10.6, 14.2):
        ribs += [L(bez((11.2, y), (8, y), (6.6, y + 1), (6.4, y + 2.6))), L(bez((12.8, y), (16, y), (17.4, y + 1), (17.6, y + 2.6)))]
    return cat(b(R(2, 3, 20, 18, 2)), c(L((12, 5.4), (12, 18.6)), *ribs))

@icon('weight-scale')
def _(): return cat(b(R(2.5, 3, 19, 18.5, 3.5)), c(L(arc(12, 11, 4.8, 200, 340)), L((12, 11), (14.2, 7.2))))

@icon('notes-medical')
def _(): return cat(b(R(4, 4, 16, 18, 2)), ks(R(8.4, 2, 7.2, 4, 1)), c(L((12, 9.6), (12, 17.4)), L((8.1, 13.5), (15.9, 13.5))))

@icon('kit-medical')
def _(): return cat(l(L((8.6, 6), (8.6, 3.4), (15.4, 3.4), (15.4, 6))), b(R(2, 6, 20, 15, 2)), c(L((12, 9.6), (12, 17.4)), L((8.1, 13.5), (15.9, 13.5))))

@icon('medical-cross')
def _(): return b(U(R(8.8, 2.5, 6.4, 19, 1.2), R(2.5, 8.8, 19, 6.4, 1.2)))

@icon('bandage')
def _(): return rot(cat(b(R(1.6, 8, 20.8, 8, 4)), c(R(8.4, 8, 7.2, 8, 0.4).boundary), dc(10.6, 10.6, 0.7, fixed=True), dc(13.4, 10.6, 0.7, fixed=True),
                        dc(10.6, 13.4, 0.7, fixed=True), dc(13.4, 13.4, 0.7, fixed=True)), -45)

@icon('bandage-cross')
def _(): return cat(rot(b(R(1.6, 8.6, 20.8, 6.8, 3.4)), -45), k(affinity.rotate(R(1.6, 8.6, 20.8, 6.8, 3.4), 45, origin=(12, 12))))

@icon('crutch')
def _(): return rot(cat(ks(R(7.4, 1.6, 9.2, 2.8, 1.4)), l(L((9, 4.4), (10.6, 16.6), (13.4, 16.6), (15, 4.4)), L((9.6, 10.4), (14.4, 10.4)), L((12, 16.6), (12, 22.4)))), -35)

@icon('hospital-bed')
def _(): return cat(l(L((2.5, 5), (2.5, 19))), b(R(2.5, 11.4, 19, 4, 1)), ks(R(4.8, 7.6, 5.4, 3, 1.3)),
                    l(L((14, 8.2), (21.5, 8.2), (21.5, 11.4)), L((5.4, 15.4), (5.4, 18.4)), L((18.6, 15.4), (18.6, 18.4))), k(C(5.4, 20, 1.6)), k(C(18.6, 20, 1.6)))

@icon('hospital-symbol')
def _(): return cat(b(C(12, 12, 9.5)), c(L((8.6, 7), (8.6, 17)), L((15.4, 7), (15.4, 17)), L((8.6, 12), (15.4, 12))))


def hospital_wide():
    door = R(10, 16.4, 4, 5.1, 0.5)
    return cat(b(U(R(2, 9.4, 20, 12.1, 1), R(7, 2.5, 10, 7.4, 1))), c(L((12, 3.8), (12, 8.6)), L((9.6, 6.2), (14.4, 6.2))),
               dc(5.4, 13, 1, fixed=True), dc(18.6, 13, 1, fixed=True), dc(5.4, 17.4, 1, fixed=True), dc(18.6, 17.4, 1, fixed=True), o(door), h(door))


@icon('hospital-wide')
def _(): return hospital_wide()

@icon('hospital-user')
def _(): return cat(scaled(hospital_wide(), 0.78, 9.6, 10), k(C(17.6, 13.4, 2.2)),
                    k(P((13.4, 21.8), bez((13.4, 21.8), (13.4, 18.2), (15.2, 16.6), (17.6, 16.6)), bez((17.6, 16.6), (20, 16.6), (21.8, 18.2), (21.8, 21.8)))))

@icon('truck-medical')
def _(): return cat(truck(), c(L((8, 7.4), (8, 13.2)), L((5.1, 10.3), (10.9, 10.3))))

@icon('wheelchair')
def _(): return cat(d(9, 3.4, 1.9), l(L((9, 7), (9, 13.4), (15.4, 13.4), (17.6, 19.8), (20.6, 19.8)), L((9, 10), (14, 10)),
                                        L(arc(10, 15.4, 6, 20, 250))))

@icon('user-doctor')
def _(): return cat(user_parts(), c(L((9.4, 14.4), (9.4, 16.6), bez((9.4, 16.6), (9.4, 19), (12.6, 19), (12.6, 16.6)))), dc(15.2, 17.4, 1.1, fixed=True))

@icon('user-nurse')
def _(): return cat(user_parts(head_y=9, head_r=3.5), kf(P((8.2, 5.8), (15.8, 5.8), (14.8, 2.2), (9.2, 2.2))), c(L((12, 15.6), (12, 19.4)), L((10.1, 17.5), (13.9, 17.5))))

@icon('first-aid-cross')
def _():
    cr = U(R(9.6, 5.4, 4.8, 13.2, 0.8), R(5.4, 9.6, 13.2, 4.8, 0.8))
    return cat(b(R(2.5, 2.5, 19, 19, 4)), o(cr), h(cr))

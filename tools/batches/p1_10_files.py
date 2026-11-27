"""Phase 1 - batch 10: Files & Folders."""
from icon_designs import *
from p1_04_time import badge_mod, heart_at, star_at
from p1_05_users import mod_key

SLASH = L((3, 3), (21, 21))
FC = (12, 14.5)          # centre of the free area inside a file


# ---- shapes ---------------------------------------------------------------------------------
def file_(x0=5, x1=19, y0=2.5, y1=21.5, fold=5):
    return cat(b(P((x0, y0), (x1 - fold, y0), (x1, y0 + fold), (x1, y1), (x0, y1))),
               c(L((x1 - fold, y0), (x1 - fold, y0 + fold), (x1, y0 + fold))))


def small_file():
    return file_(4, 17, 2.5, 21.5, 4.5)


def folder_shape():
    return P((2.5, 4.5), (9, 4.5), (11, 7), (21.5, 7), (21.5, 19.5), (2.5, 19.5))


def folder():
    return b(folder_shape())


def mod_pen(cx=17.5, cy=17.5):
    return k(P((cx - 4, cy + 4.6), (cx - 3.6, cy + 2.2), (cx + 2.2, cy - 3.6), (cx + 4.6, cy - 1.2), (cx - 1.2, cy + 4.6)))


def mod_lock(cx=17.5, cy=17.5):
    return cat(k(R(cx - 3.8, cy - 1, 7.6, 5.8, 1.2)), l(L((cx - 2.2, cy - 1), (cx - 2.2, cy - 2.6), arc(cx, cy - 2.6, 2.2, 180, 360), (cx + 2.2, cy - 1))))


def mod_search(cx=16.8, cy=16.8):
    return cat(k(C(cx, cy, 3.3)), l(L((cx + 2.4, cy + 2.4), (cx + 4.8, cy + 4.8))))


def mod_shield(cx=17.5, cy=17.5):
    return k(P((cx, cy - 4.6), (cx + 4, cy - 3), (cx + 4, cy), bez((cx + 4, cy), (cx + 4, cy + 2.6), (cx + 2, cy + 4), (cx, cy + 4.8)),
               bez((cx, cy + 4.8), (cx - 2, cy + 4), (cx - 4, cy + 2.6), (cx - 4, cy)), (cx - 4, cy - 3)))


def label(txt, band=True):
    """File with a lettering band across its lower-left (PDF, CSV...)."""
    tw = text_width(txt, 0.95)
    if band:
        bx, by, bw, bh = 2.5, 11.5, max(tw + 3.4, 12), 7.5
        g = text_geom(txt, bx + (bw - tw) / 2, by + (bh - 4.4 * 0.95) / 2, 0.95)
        return cat(file_(), k(R(bx, by, bw, bh, 1.3)), w(g))
    g = text_geom(txt, 12 - tw / 2 * 1.45 / 0.95, 11.6, 1.45, 0.9)
    return cat(file_(), w(g))


def sym(name, cx=12, cy=14.5, s=3):
    if name == 'check':
        return c(L((cx - s, cy), (cx - s * 0.3, cy + s * 0.7), (cx + s, cy - s * 0.7)))
    if name == 'plus':
        return c(L((cx, cy - s), (cx, cy + s)), L((cx - s, cy), (cx + s, cy)))
    if name == 'minus':
        return c(L((cx - s, cy), (cx + s, cy)))
    if name == 'xmark':
        q = s * 0.8
        return c(L((cx - q, cy - q), (cx + q, cy + q)), L((cx + q, cy - q), (cx - q, cy + q)))
    if name == 'question':
        return cat(c(L(arc(cx, cy - 1.6, 2.2, 180, 410), (cx, cy + 1.2))), dc(cx, cy + 3.6, 1.05))
    if name == 'alert':
        return cat(c(L((cx, cy - 3.2), (cx, cy + 0.8))), dc(cx, cy + 3.4, 1.05))
    if name == 'up':
        return c(L((cx, cy + s), (cx, cy - s)), L((cx - s * 0.8, cy - s * 0.2), (cx, cy - s), (cx + s * 0.8, cy - s * 0.2)))
    if name == 'down':
        return c(L((cx, cy - s), (cx, cy + s)), L((cx - s * 0.8, cy + s * 0.2), (cx, cy + s), (cx + s * 0.8, cy + s * 0.2)))
    raise KeyError(name)


def hole(shape):
    return cat(o(shape), h(shape))


# ---- files with a symbol ------------------------------------------------------------------------
for _n in ('check', 'plus', 'minus', 'xmark', 'question'):
    ICONS[f'file-{_n}'] = (lambda n=_n: cat(file_(), sym(n)))
ICONS['file-warning'] = lambda: cat(file_(), sym('alert'))

@icon('file-medical')
def _(): return cat(file_(), sym('plus', s=3.2))

@icon('file-heart')
def _(): return cat(file_(), hole(heart_at(12, 14.8, 0.38)))

@icon('file-star')
def _(): return cat(file_(), hole(star_at(12, 14.3, 4)))

@icon('file-code')
def _(): return cat(file_(), c(L((10, 11.5), (7.6, 14.5), (10, 17.5)), L((14, 11.5), (16.4, 14.5), (14, 17.5))))

@icon('file-json')
def _():
    lb = L((10, 11), (9.2, 11), (8.6, 11.6), (8.6, 13.8), (7.6, 14.5), (8.6, 15.2), (8.6, 17.4), (9.2, 18), (10, 18))
    return cat(file_(), c(lb, affinity.scale(lb, -1, 1, origin=(12, 12))))

@icon('file-terminal')
def _(): return cat(file_(), c(L((8, 12), (10.6, 14.5), (8, 17)), L((12, 17.2), (16, 17.2))))

@icon('file-diff')
def _(): return cat(file_(), c(L((12, 10.2), (12, 14.4)), L((9.9, 12.3), (14.1, 12.3)), L((9.9, 17.2), (14.1, 17.2))))

@icon('file-symlink')
def _(): return cat(file_(), c(L((8.2, 18.5), (8.2, 16), bez((8.2, 16), (8.2, 14), (10, 13), (12, 13)), (15.5, 13)), L((13.3, 10.8), (15.5, 13), (13.3, 15.2))))

@icon('file-chart')
def _(): return cat(file_(), c(L((8.6, 18), (8.6, 15)), L((12, 18), (12, 11.5)), L((15.4, 18), (15.4, 13.8))))

@icon('file-audio')
def _(): return cat(file_(), c(L((13.6, 16.8), (13.6, 10.8), (16, 11.8))), dc(12, 17, 1.7))

@icon('file-video')
def _(): return cat(file_(), hole(P((10, 11.3), (15.2, 14.6), (10, 17.9))))

@icon('file-image')
def _(): return cat(file_(), c(L((5, 19), (9.5, 14.5), (12.5, 17.5), (14.5, 15.5), (19, 20))), c(C(14.5, 11.3, 1.3).boundary))

@icon('file-invoice')
def _(): return cat(file_(), c(L((8, 7), (11.5, 7)), L((8, 10), (11.5, 10))), c(R(8, 13, 8, 5, 0.6).boundary))

@icon('file-contract')
def _(): return cat(file_(), c(L((8, 10), (12, 10)), L((8, 13), (16, 13))),
                    c(L(bez((8, 18), (8.8, 15.2), (10.4, 19.2), (11.6, 16.6)), bez((11.6, 16.6), (12.4, 15.4), (13, 18.2), (16, 18)))))

@icon('file-prescription')
def _(): return cat(file_(), c(L((8.6, 18.5), (8.6, 10.5), (11, 10.5), arc(11, 12.5, 2, 270, 450), (8.6, 14.5)),
                               L((10.4, 14.5), (15.4, 19)), L((15.4, 15), (12.6, 19))))

@icon('file-fragment')
def _(): return cat(file_(), kf(R(7.5, 12.5, 6, 6, 0.8)))

@icon('file-archive')
def _(): return cat(file_(), c(L((11, 2.5), (11, 4.5)), L((11, 6.5), (11, 8.5)), L((11, 10.5), (11, 12.2))), c(R(9.3, 13.5, 3.4, 4.6, 0.8).boundary))

for _txt, _nm in (('PDF', 'file-pdf'), ('CSV', 'file-csv')):
    ICONS[_nm] = (lambda t=_txt: label(t))
ICONS['file-word'] = lambda: label('W', band=False)
ICONS['file-excel'] = lambda: label('X', band=False)
ICONS['file-powerpoint'] = lambda: label('P', band=False)

# ---- files with a corner modifier ------------------------------------------------------------------
ICONS['file-clock'] = lambda: cat(small_file(), badge_mod('clock'))
ICONS['file-pen'] = lambda: cat(small_file(), mod_pen())
ICONS['file-lock'] = lambda: cat(small_file(), mod_lock())
ICONS['file-search'] = lambda: cat(small_file(), mod_search())
ICONS['file-shield'] = lambda: cat(small_file(), mod_shield())
ICONS['file-key'] = lambda: cat(small_file(), mod_key(17.5, 17.5))

@icon('file-signature')
def _(): return cat(small_file(), c(L((6.5, 16.5), (8.5, 18.5)), L((8.5, 16.5), (6.5, 18.5))), mod_pen())

@icon('file-clipboard')
def _(): return cat(b(R(3, 4, 13, 17, 2)), ks(R(6.5, 2.2, 6, 3.2, 0.8)), k(P((10, 8.5), (16.5, 8.5), (20, 12), (20, 22), (10, 22))))

@icon('files')
def _(): return cat(l(L((5, 17), (2.8, 17), (2.8, 2.5), (11.5, 2.5))), file_(7, 21, 5, 22, 4.5))

# ---- folders -------------------------------------------------------------------------------------------
FOC = (12, 13.5)
for _n in ('check', 'plus', 'minus', 'xmark', 'up', 'down'):
    ICONS[f'folder-{_n}'] = (lambda n=_n: cat(folder(), sym(n, 12, 13.4, 2.8)))

@icon('folder-closed')
def _(): return cat(folder(), c(L((2.5, 10.5), (21.5, 10.5))))

@icon('folder-heart')
def _(): return cat(folder(), hole(heart_at(12, 13.6, 0.36)))

@icon('folder-star')
def _(): return cat(folder(), hole(star_at(12, 13.2, 3.8)))

@icon('folder-lock')
def _(): return cat(b(P((2, 4), (8.5, 4), (10.5, 6.5), (19.5, 6.5), (19.5, 12), (13, 12), (13, 18.5), (2, 18.5))), mod_lock(17.5, 17.5))

@icon('folder-search')
def _(): return cat(folder(), mod_search(16.8, 16.8))

@icon('folder-git')
def _(): return cat(folder(), c(L((9, 10.5), (9, 17)), L(bez((15, 11.8), (15, 14.5), (11, 14), (9, 16)))), dc(9, 10.4, 1.35), dc(15, 11, 1.35), dc(9, 17, 1.35))

@icon('folder-tree')
def _(): return cat(l(L((4, 3), (4, 17.5), (8.5, 17.5)), L((4, 9), (8.5, 9))),
                    b(P((10, 5.5), (13, 5.5), (14, 6.8), (21, 6.8), (21, 12), (10, 12))),
                    ks(P((10, 14.5), (13, 14.5), (14, 15.8), (21, 15.8), (21, 21), (10, 21))))

@icon('folders')
def _(): return cat(l(L((2.5, 15.5), (2.5, 6))), b(P((5.5, 3), (11, 3), (13, 5.5), (21.5, 5.5), (21.5, 16.5), (5.5, 16.5))),
                    l(L((2.5, 15.5), (2.5, 19.5), (18.5, 19.5))))

# ---- clipboards / misc ------------------------------------------------------------------------------------
def clipboard():
    return cat(b(R(4, 4, 16, 18, 2.5)), k(R(8, 2, 8, 4, 1.2)))


ICONS['clipboard-check'] = lambda: cat(clipboard(), sym('check', 12, 13.8, 3.2))
ICONS['clipboard-question'] = lambda: cat(clipboard(), sym('question', 12, 13.6))

@icon('clipboard-list')
def _(): return cat(clipboard(), dc(8.3, 10, 1), dc(8.3, 13.5, 1), dc(8.3, 17, 1), c(L((11, 10), (16, 10)), L((11, 13.5), (16, 13.5)), L((11, 17), (16, 17))))

@icon('clipboard-user')
def _(): return cat(clipboard(), c(C(12, 11.2, 2.3).boundary), c(L(bez((8, 18.5), (8.5, 15.5), (15.5, 15.5), (16, 18.5)))))

@icon('clone')
def _(): return cat(b(R(3, 3, 13, 13, 2)), kf(R(8, 8, 13, 13, 2)))

@icon('note-sticky')
def _(): return cat(b(P((3.5, 3.5), (20.5, 3.5), (20.5, 14), (14, 20.5), (3.5, 20.5))), c(L((20.5, 14), (14, 14), (14, 20.5))))

@icon('box-archive')
def _(): return cat(b(R(2.5, 4, 19, 5, 1)), ks(R(4, 10.5, 16, 10.5, 1.5)), c(L((10, 14), (14, 14))))


# names generated in loops above, listed for tools/compare.py:
# @icon('file-check') @icon('file-plus') @icon('file-minus') @icon('file-xmark') @icon('file-question') @icon('file-warning')
# @icon('file-pdf') @icon('file-csv') @icon('file-word') @icon('file-excel') @icon('file-powerpoint')
# @icon('file-clock') @icon('file-pen') @icon('file-lock') @icon('file-search') @icon('file-shield') @icon('file-key')
# @icon('folder-check') @icon('folder-plus') @icon('folder-minus') @icon('folder-xmark') @icon('folder-up') @icon('folder-down')
# @icon('clipboard-check') @icon('clipboard-question')

"""
Quality check: renders our icons next to the market reference (Font Awesome Free, local copy)
so proportions / weight / recognisability can be compared by eye. The reference artwork is
only rasterised into a PNG for review - none of its path data is used in our icons.

  python tools/compare.py name1 name2 ...      -> tools/previews/compare.png
  python tools/compare.py --batch file.py      -> every icon defined in tools/batches/file.py
"""
import os, re, sys, math, csv
from PIL import Image, ImageDraw, ImageFont, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
# Optional local copy of Font Awesome Free SVGs, rendered only as a visual reference column.
# Set FREEICONS_REFERENCE_SVGS to its folder (with solid/ and regular/ inside); otherwise the column is empty.
FA = os.environ.get('FREEICONS_REFERENCE_SVGS', '')

# ------------------------------------------------------------- minimal SVG path flattener
_TOK = re.compile(r'[MmLlHhVvCcSsQqTtAaZz]|-?(?:\d+\.?\d*|\.\d+)(?:e-?\d+)?')


def _arc(x1, y1, rx, ry, phi, fa, fs, x2, y2, n=16):
    if rx == 0 or ry == 0:
        return [(x2, y2)]
    phi = math.radians(phi)
    cp, sp = math.cos(phi), math.sin(phi)
    dx, dy = (x1 - x2) / 2, (y1 - y2) / 2
    x1p, y1p = cp * dx + sp * dy, -sp * dx + cp * dy
    rx, ry = abs(rx), abs(ry)
    lam = x1p ** 2 / rx ** 2 + y1p ** 2 / ry ** 2
    if lam > 1:
        rx, ry = rx * math.sqrt(lam), ry * math.sqrt(lam)
    num = rx ** 2 * ry ** 2 - rx ** 2 * y1p ** 2 - ry ** 2 * x1p ** 2
    den = rx ** 2 * y1p ** 2 + ry ** 2 * x1p ** 2
    co = math.sqrt(max(0, num / den)) if den else 0
    if fa == fs:
        co = -co
    cxp, cyp = co * rx * y1p / ry, -co * ry * x1p / rx
    cx, cy = cp * cxp - sp * cyp + (x1 + x2) / 2, sp * cxp + cp * cyp + (y1 + y2) / 2
    def ang(u, v):
        return math.atan2(u[0] * v[1] - u[1] * v[0], u[0] * v[0] + u[1] * v[1])
    t1 = ang((1, 0), ((x1p - cxp) / rx, (y1p - cyp) / ry))
    dt = ang(((x1p - cxp) / rx, (y1p - cyp) / ry), ((-x1p - cxp) / rx, (-y1p - cyp) / ry))
    if not fs and dt > 0:
        dt -= 2 * math.pi
    elif fs and dt < 0:
        dt += 2 * math.pi
    out = []
    for i in range(1, n + 1):
        t = t1 + dt * i / n
        out.append((cx + rx * math.cos(t) * cp - ry * math.sin(t) * sp, cy + rx * math.cos(t) * sp + ry * math.sin(t) * cp))
    return out


def path_to_rings(d):
    toks = _TOK.findall(d)
    rings, cur = [], []
    x = y = sx = sy = 0.0
    lc = None  # last control point
    cmd = None
    i = 0
    def num():
        nonlocal i
        v = float(toks[i]); i += 1
        return v
    def bez(p0, p1, p2, p3, n=12):
        return [((1-t)**3*p0[0]+3*(1-t)**2*t*p1[0]+3*(1-t)*t*t*p2[0]+t**3*p3[0],
                 (1-t)**3*p0[1]+3*(1-t)**2*t*p1[1]+3*(1-t)*t*t*p2[1]+t**3*p3[1]) for t in [k/n for k in range(1, n+1)]]
    while i < len(toks):
        if re.match(r'[A-Za-z]', toks[i]):
            cmd = toks[i]; i += 1
            if cmd in 'Zz':
                if cur:
                    rings.append(cur)
                cur = []; x, y = sx, sy; lc = None
                continue
        rel = cmd.islower()
        C = cmd.upper()
        ox, oy = (x, y) if rel else (0, 0)
        if C == 'M':
            if cur:
                rings.append(cur)
            x, y = ox + num(), oy + num(); sx, sy = x, y; cur = [(x, y)]
            cmd = 'l' if rel else 'L'; lc = None
        elif C == 'L':
            x, y = ox + num(), oy + num(); cur.append((x, y)); lc = None
        elif C == 'H':
            x = (x if rel else 0) + num(); cur.append((x, y)); lc = None
        elif C == 'V':
            y = (y if rel else 0) + num(); cur.append((x, y)); lc = None
        elif C == 'C':
            p1 = (ox + num(), oy + num()); p2 = (ox + num(), oy + num()); p3 = (ox + num(), oy + num())
            cur += bez((x, y), p1, p2, p3); lc = p2; x, y = p3
        elif C == 'S':
            p1 = (2 * x - lc[0], 2 * y - lc[1]) if lc else (x, y)
            p2 = (ox + num(), oy + num()); p3 = (ox + num(), oy + num())
            cur += bez((x, y), p1, p2, p3); lc = p2; x, y = p3
        elif C == 'Q':
            q = (ox + num(), oy + num()); p3 = (ox + num(), oy + num())
            cur += bez((x, y), ((x + 2 * q[0]) / 3, (y + 2 * q[1]) / 3), ((p3[0] + 2 * q[0]) / 3, (p3[1] + 2 * q[1]) / 3), p3)
            lc = None; x, y = p3
        elif C == 'T':
            p3 = (ox + num(), oy + num()); cur.append(p3); x, y = p3; lc = None
        elif C == 'A':
            rx, ry, phi, fa, fs = num(), num(), num(), num(), num()
            x2, y2 = ox + num(), oy + num()
            cur += _arc(x, y, rx, ry, phi, int(fa), int(fs), x2, y2); x, y = x2, y2; lc = None
    if cur:
        rings.append(cur)
    return rings


def draw_svg_file(path, size):
    txt = open(path, encoding='utf-8').read()
    vb = list(map(float, re.search(r'viewBox="([^"]+)"', txt).group(1).split()))
    w, h = vb[2], vb[3]
    f = size / max(w, h)
    img = Image.new('L', (size, size), 0)
    for m in re.finditer(r'<path([^>]*)/>', txt):
        attrs = m.group(1)
        m2 = re.search(r' d="([^"]+)"', attrs)
        if not m2:
            continue
        d = m2.group(1)
        op = re.search(r'opacity="([\d.]+)"', attrs)
        val = int(255 * float(op.group(1))) if op else 255
        mask = Image.new('1', (size, size), 0)
        for ring in path_to_rings(d):
            if len(ring) < 3:
                continue
            r = Image.new('1', (size, size), 0)
            ImageDraw.Draw(r).polygon([((px - vb[0]) * f + (size - w * f) / 2, (py - vb[1]) * f + (size - h * f) / 2) for px, py in ring], fill=1)
            mask = ImageChops.logical_xor(mask, r)
        layer = Image.new('L', (size, size), 0)
        layer.paste(val, mask=mask)
        img = ImageChops.lighter(img, layer)
    return Image.eval(img, lambda v: 255 - v)


# ------------------------------------------------------------- comparison sheet
def reference_for(name):
    if not FA or not os.path.isdir(FA):
        return None
    rows = {r['name']: r for r in csv.DictReader(open(os.path.join(ROOT, 'catalog', 'icon-catalog.csv'), encoding='utf-8'))}
    cands = [name] + (rows[name]['aliases'].split() if name in rows else [])
    for st in ('solid', 'regular'):
        for c in cands:
            p = os.path.join(FA, st, c + '.svg')
            if os.path.exists(p):
                return p
    return None


COLS = [('market ref', None), ('extra-thin', 'extra-thin'), ('thin', 'thin'), ('regular', 'regular'),
        ('bold', 'bold'), ('solid', 'solid'), ('duotone', 'duotone')]


def sheet(names, out):
    cell, lab = 84, 120
    img = Image.new('RGB', (lab + cell * len(COLS), 24 + cell * len(names)), 'white')
    dr = ImageDraw.Draw(img)
    for j, (title, _) in enumerate(COLS):
        dr.text((lab + j * cell + 6, 6), title, fill=(120, 120, 120))
    for i, n in enumerate(names):
        y = 24 + i * cell
        dr.line([(0, y), (img.width, y)], fill=(235, 235, 235))
        dr.text((4, y + cell // 2 - 6), n[:19], fill=(0, 0, 0))
        for j, (_, st) in enumerate(COLS):
            p = reference_for(n) if st is None else os.path.join(ROOT, 'SVGs', st, f'{n}-{st}.svg')
            x = lab + j * cell
            if j == 0:
                dr.rectangle([x, y, x + cell - 1, y + cell - 1], fill=(246, 246, 250))
            if p and os.path.exists(p):
                g = draw_svg_file(p, cell - 24)
                tile = Image.new('RGB', g.size, (246, 246, 250) if j == 0 else (255, 255, 255))
                tile.paste((0, 0, 0), mask=Image.eval(g, lambda v: 255 - v))
                img.paste(tile, (x + 12, y + 12))
            elif j == 0:
                dr.text((x + 20, y + cell // 2 - 6), 'none', fill=(170, 170, 170))
    img.save(out)
    print('wrote', out)


if __name__ == '__main__':
    args = sys.argv[1:]
    out = os.path.join(HERE, 'previews', 'compare.png')
    if args and args[0] == '--batch':
        src = open(os.path.join(HERE, 'batches', args[1]), encoding='utf-8').read()
        names = re.findall(r"@icon\('([^']+)'\)", src)
        if len(args) > 2:
            out = args[2]
        chunk = 12
        for k in range(0, len(names), chunk):
            sheet(names[k:k + chunk], out.replace('.png', f'-{k // chunk + 1}.png'))
    else:
        sheet(args, out)

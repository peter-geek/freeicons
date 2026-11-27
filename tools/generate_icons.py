"""
Builds the icon library from tools/icon_designs.py.

  python tools/generate_icons.py             -> SVGs/ + site/icons-data.js
  python tools/generate_icons.py --preview   -> also PNG contact sheets in tools/previews/

Output:
  SVGs/<style>/<icon>-<style>.svg     e.g. SVGs/thin/clock-thin.svg

Every SVG:
  * has a viewBox cropped tight to the glyph (longest side = 512), so it fills
    whatever box it is placed in, exactly like Font Awesome's files;
  * uses fill="currentColor": black on its own / in Photoshop, and it inherits
    the CSS `color` (or React `color` prop) wherever it is used.
"""
import os, sys, json, shutil
from shapely.geometry import Polygon, MultiPolygon, GeometryCollection
from shapely.geometry.polygon import orient
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from icon_designs import ICONS, CATEGORIES

ROOT = os.path.dirname(HERE)
OUT_SVG = os.path.join(ROOT, 'SVGs')
OUT_SITE = os.path.join(ROOT, 'site')

LINE_STYLES = {'extra-thin': 0.3, 'thin': 0.6, 'light': 1.2, 'regular': 1.9, 'bold': 2.7}
STYLES = ['extra-thin', 'thin', 'light', 'regular', 'bold', 'solid', 'extra-thin-duotone', 'thin-duotone', 'light-duotone', 'duotone']
DUOTONE_STYLES = {'extra-thin-duotone': 'extra-thin', 'thin-duotone': 'thin', 'light-duotone': 'light', 'duotone': 'regular'}
SOLID_LINE = 2.3
SOLID_CUT = 1.9
GAP = 1.1
SIZE = 512
EMPTY = Polygon()


def stroke(g, w):
    if g.geom_type in ('Polygon', 'MultiPolygon'):
        g = g.boundary
    return g.buffer(w / 2, quad_segs=12, cap_style='round', join_style='round')


def dot(g, kw, w):
    r = kw['r'] * min(1.0, 0.6 + w / 5) if kw.get('fixed') else kw['r'] * (0.45 + w / 3.6)
    return g.buffer(r, quad_segs=16)


def render_line(elems, w):
    res = EMPTY
    for role, g, kw in elems:
        if role in ('b', 'l', 'c', 'o', 'ks'):
            res = res.union(stroke(g, w))
        elif role == 'k':
            res = res.difference(g.buffer(w / 2 + GAP)).union(stroke(g, w))
        elif role == 'kf':
            res = res.difference(g.buffer(GAP)).union(g)
        elif role in ('f', 'w'):
            res = res.union(g)
        elif role == 'cl':
            res = res.difference(g.buffer(w / 2 + GAP)).union(stroke(g, w))
        elif role in ('d', 'dc'):
            res = res.union(dot(g, kw, w))
    return res


def render_solid(elems):
    """Bodies are filled first; every other element is then applied in drawing order,
    so a cut listed after a knockout disc cuts into that disc."""
    base = unary_union([g.buffer(1, quad_segs=12) for r, g, kw in elems if r == 'b'] +
                       [g for r, g, kw in elems if r == 's'] or [EMPTY])
    for role, g, kw in elems:
        if role == 'c':
            base = base.difference(stroke(g, SOLID_CUT))
        elif role == 'h':
            base = base.difference(g)
        elif role == 'dc':
            base = base.difference(dot(g, kw, 2.0))
        elif role == 'l':
            base = base.union(stroke(g, SOLID_LINE))
        elif role == 'd':
            base = base.union(dot(g, kw, 2.0))
        elif role == 'f':
            base = base.union(g)
        elif role == 'w':
            base = base.difference(g)
        elif role in ('k', 'ks'):
            base = base.difference(g.buffer(1 + GAP)).union(g.buffer(1, quad_segs=12))
        elif role == 'kf':
            base = base.difference(g.buffer(GAP)).union(g)
        elif role == 'cl':
            base = base.difference(stroke(g, SOLID_LINE + 2 * GAP)).union(stroke(g, SOLID_LINE))
    return base


def render_duotone(elems, weight='regular'):
    primary = render_line(elems, LINE_STYLES[weight])
    fill = unary_union([g for r, g, kw in elems if r in ('b', 'k', 'ks', 's')] or [EMPTY])
    holes = [g for r, g, kw in elems if r == 'h'] + [dot(g, kw, 2.0) for r, g, kw in elems if r == 'dc']
    if holes:
        fill = fill.difference(unary_union(holes))
    secondary = fill.difference(primary.buffer(0.02))
    return [(secondary, 0.4), (primary, 1.0)]


def polys(g):
    if g.is_empty:
        return []
    if isinstance(g, Polygon):
        return [g]
    if isinstance(g, (MultiPolygon, GeometryCollection)):
        out = []
        for x in g.geoms:
            out += polys(x)
        return out
    return []


def num(v):
    s = f"{v:.1f}"
    if s.endswith('.0'):
        s = s[:-2]
    if s == '-0':
        s = '0'
    if s.startswith('0.'):
        s = s[1:]
    elif s.startswith('-0.'):
        s = '-' + s[2:]
    return s


def join_nums(vals):
    """SVG-compact join: no separator before '-' or before '.' when the previous number already has a '.'."""
    out = ''
    for s in vals:
        if not out:
            out = s
        elif s.startswith('-') or (s.startswith('.') and '.' in out.rsplit(' ', 1)[-1].rsplit('-', 1)[-1]):
            out += s
        else:
            out += ' ' + s
    return out


def to_d(g, ox, oy, k):
    g = g.simplify(0.02, preserve_topology=True)
    parts = []
    for p in polys(g):
        if p.area < 0.01:
            continue
        p = orient(p, 1.0)
        for ring in [p.exterior] + list(p.interiors):
            cs = list(ring.coords)[:-1]
            if len(cs) < 3:
                continue
            Q = [(round((x - ox) * k * 10), round((y - oy) * k * 10)) for x, y in cs]   # tenths of a unit
            if len(set(Q)) < 3:   # ring collapsed to a point or line after rounding: would emit an invalid "lz"
                continue
            nums = [num(Q[0][0] / 10), num(Q[0][1] / 10)]
            head = 'M' + join_nums(nums) + 'l'
            prev = Q[0]
            rel = []
            for q in Q[1:]:
                dx, dy = q[0] - prev[0], q[1] - prev[1]
                if dx or dy:
                    rel += [num(dx / 10), num(dy / 10)]
                prev = q
            parts.append(head + join_nums(rel) + 'z')
    return ''.join(parts)


def layout(layers):
    """Tight crop: longest side of the glyph becomes SIZE units."""
    minx, miny, maxx, maxy = unary_union([g for g, _ in layers]).bounds
    k = SIZE / max(maxx - minx, maxy - miny)
    w, h = round((maxx - minx) * k), round((maxy - miny) * k)
    return [(to_d(g, minx, miny, k), op) for g, op in layers], w, h


def svg_text(paths, w, h):
    body = ''
    for d, op in paths:
        if not d:
            continue
        if op < 1:
            body += f'<path fill="currentColor" opacity="{op}" d="{d}"/>'
        else:
            body += f'<path fill="currentColor" d="{d}"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">{body}</svg>\n'


def build(preview=False):
    if os.path.isdir(OUT_SVG):
        shutil.rmtree(OUT_SVG)
    data = {}
    raw = {}
    for name in sorted(ICONS):
        elems = ICONS[name]()
        layers_by_style = {st: [(render_line(elems, w), 1.0)] for st, w in LINE_STYLES.items()}
        layers_by_style['solid'] = [(render_solid(elems), 1.0)]
        for st, weight in DUOTONE_STYLES.items():
            layers_by_style[st] = render_duotone(elems, weight)
        raw[name] = layers_by_style
        data[name] = {}
        for st in STYLES:
            paths, w, h = layout(layers_by_style[st])
            folder = os.path.join(OUT_SVG, st)
            os.makedirs(folder, exist_ok=True)
            with open(os.path.join(folder, f'{name}-{st}.svg'), 'w', encoding='utf-8', newline='\n') as f:
                f.write(svg_text(paths, w, h))
            data[name][st] = {'w': w, 'h': h, 'p': [[d, op] for d, op in paths if d]}

    write_site_data(data)
    print(f'{len(data)} icons x {len(STYLES)} styles = {len(data) * len(STYLES)} SVG files')
    if preview:
        make_previews(raw)


CHROME_ICONS = ['house', 'bell', 'heart', 'gear', 'star', 'cube', 'download', 'copy', 'magnifying-glass', 'moon', 'sun',
                'code', 'image', 'palette', 'xmark']


def write_site_data(data):
    """site/data/index.js = names + categories (+ all styles of the few icons the page chrome uses);
    site/data/<style>.js = that style's paths, loaded on demand by the page."""
    import csv
    cats = {}
    for cat, names in CATEGORIES.items():
        for n in names:
            cats.setdefault(n, cat)
    cat_csv = os.path.join(ROOT, 'catalog', 'icon-catalog.csv')
    if os.path.exists(cat_csv):
        for r in csv.DictReader(open(cat_csv, encoding='utf-8')):
            cats[r['name']] = r['category']
    ddir = os.path.join(OUT_SITE, 'data')
    if os.path.isdir(ddir):
        shutil.rmtree(ddir)
    os.makedirs(ddir)
    old = os.path.join(OUT_SITE, 'icons-data.js')
    if os.path.exists(old):
        os.remove(old)
    index = {'styles': STYLES,
             'icons': [{'name': n, 'category': cats.get(n, 'Other')} for n in sorted(data)],
             'chrome': {n: data[n] for n in CHROME_ICONS if n in data}}
    with open(os.path.join(ddir, 'index.js'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('window.ICONS_INDEX=' + json.dumps(index, separators=(',', ':')) + ';\n')
    for st in STYLES:
        payload = {n: data[n][st] for n in sorted(data)}
        with open(os.path.join(ddir, f'{st}.js'), 'w', encoding='utf-8', newline='\n') as f:
            f.write('(window.ICONS_STYLES=window.ICONS_STYLES||{})[' + json.dumps(st) + ']=' +
                    json.dumps(payload, separators=(',', ':')) + ';\n')
    missing = sorted(n for n in data if n not in cats)
    if missing:
        print('uncategorised:', ', '.join(missing))


def make_previews(raw):
    from PIL import Image, ImageDraw
    pdir = os.path.join(HERE, 'previews')
    os.makedirs(pdir, exist_ok=True)
    names = sorted(raw)
    cell, pad, cols = 72, 8, 12
    for st in STYLES:
        rows = (len(names) + cols - 1) // cols
        img = Image.new('RGB', (cols * cell, rows * cell), 'white')
        dr = ImageDraw.Draw(img)
        for i, name in enumerate(names):
            layers = raw[name][st]
            minx, miny, maxx, maxy = unary_union([g for g, _ in layers]).bounds
            f = (cell - 2 * pad) / max(maxx - minx, maxy - miny)
            cx, cy = (i % cols) * cell + cell / 2, (i // cols) * cell + cell / 2
            ox = cx - (maxx - minx) * f / 2
            oy = cy - (maxy - miny) * f / 2
            dr.rectangle([(i % cols) * cell, (i // cols) * cell, (i % cols + 1) * cell - 1, (i // cols + 1) * cell - 1], outline=(230, 230, 230))
            for g, op in layers:
                col = (150, 150, 150) if op < 1 else (0, 0, 0)
                mask = Image.new('L', img.size, 0)
                md = ImageDraw.Draw(mask)
                for p in polys(g):
                    md.polygon([(ox + (x - minx) * f, oy + (y - miny) * f) for x, y in p.exterior.coords], fill=255)
                    for hole in p.interiors:
                        md.polygon([(ox + (x - minx) * f, oy + (y - miny) * f) for x, y in hole.coords], fill=0)
                img.paste(col, mask=mask)
        img.save(os.path.join(pdir, f'{st}.png'))
    with open(os.path.join(pdir, 'order.txt'), 'w') as fh:
        for i, n in enumerate(names):
            fh.write(f"row {i // cols} col {i % cols}: {n}\n")


if __name__ == '__main__':
    build(preview='--preview' in sys.argv)

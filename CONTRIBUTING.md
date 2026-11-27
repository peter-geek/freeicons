# Contributing to freeicons

Thanks for helping! freeicons is an AI-generated icon library, shared as a gift to developers and designers.

## Ground rules

- **Original artwork only.** Every icon is drawn from scratch on the 24 × 24 grid in `tools/`. Never copy path data from another icon set (Font Awesome, Material, Lucide, Heroicons…). Comparing against them for proportions is fine.
- **No brand logos** and no franchise or political-party marks.
- **Clear names:** kebab-case, object first (`file-arrow-down`, not `download-file`), `-slash` for "off", `circle-*` / `square-*` for badges.
- **The website code (`site/`) has no code comments.** Explain things in this file or the README instead.

## Repository layout

```
tools/icon_designs.py        drawing helpers + the first icons (24x24 grid)
tools/batches/*.py           every other icon, grouped by batch/category
tools/generate_icons.py      renders all 10 styles -> SVGs/ and site/data/
tools/build_catalog.py       rebuilds catalog/ (what is drawn and what is still to do)
tools/compare.py             preview sheet next to a market reference (compare only, never copy)
SVGs/<style>/<name>-<style>.svg
site/                        the PHP website (freeicons)
packages/react/              @freeicons/react
```

## Adding or changing an icon

1. Draw it in a file in `tools/batches/` with `@icon('name')`. Shapes use roles: `b` body, `l` line, `c` cut, `k` knockout, `ks` separate tile, `kf` filled knockout, `o`/`h` outline/hole, `d`/`dc` dots, `cl` slash line. See the top of `tools/icon_designs.py`.
2. Render and check every style:
   ```bash
   pip install shapely pillow
   python tools/generate_icons.py
   python tools/compare.py your-icon-name        # -> tools/previews/compare.png
   ```
   Look at extra-thin, regular, bold and solid. Fix anything that clogs in bold or disappears in thin.
   Optional: to show a market reference column, point `FREEICONS_REFERENCE_SVGS` at a local folder of reference SVGs
   (with `solid/` and `regular/` inside). It is only rendered for comparison and never copied.
3. `python tools/build_catalog.py` to update the catalog.
4. If the website describes it oddly, add an entry to the glossary in `site/inc/content.php`
   (`'name' => ['what it shows', 'what it usually means']`, no apostrophes inside the strings).
5. Rebuild and test the React package:
   ```bash
   cd packages/react && npm run build && npm test
   ```

## Licence of contributions

By contributing you agree that icons you add are released under CC BY 4.0 and code under MIT, the same as the rest of the project (see LICENSE).

## Pull requests

One batch or theme per PR, with a screenshot of the `compare.png` sheet for new or changed icons.

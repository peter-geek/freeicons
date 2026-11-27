# freeicons

An AI-generated icon library, hosted by an individual as a gift to the developer and designer community. *"It's a gift... please take it."*

1,787 icons in 10 styles (17,870 SVG files), across 28 categories. Every icon in the catalog is drawn.

| Style | Look |
|---|---|
| `extra-thin` | hairline outline |
| `thin` | fine outline |
| `light` | light outline |
| `regular` | standard outline |
| `bold` | heavy outline |
| `solid` | filled |
| `extra-thin-duotone` | hairline outline + 40% tinted fill |
| `thin-duotone` | fine outline + 40% tinted fill |
| `light-duotone` | light outline + 40% tinted fill |
| `duotone` | regular outline + 40% tinted fill |

## Folder layout

```
SVGs/<style>/<icon>-<style>.svg     e.g. SVGs/thin/clock-thin.svg
site/                               the PHP website (see below)
packages/react/                     freeicons-react, the React component package
tools/icon_designs.py               drawing helpers + first icons (24x24 grid)
tools/batches/*.py                  all other icons, one file per batch
tools/generate_icons.py             builds SVGs/ and site/data/
tools/build_catalog.py              rebuilds catalog/ (progress, names, aliases)
```

See CONTRIBUTING.md for how to add or change an icon.

## React package

```
cd packages/react
npm run build    # dist/ from site/data (run after generate_icons.py)
npm test         # zero-dependency smoke test of all 17,870 components
```

`import { House } from "freeicons-react/regular"`. Not published to npm yet.

## Licence

Icons: CC BY 4.0 (free for personal and commercial use, credit "Icons by freeicons"). Code: MIT. See LICENSE.

## The files

- `viewBox` is cropped tight to the glyph (longest side = 512), so an icon fills whatever box you give it.
- Every path uses `fill="currentColor"`: black by default, inherits CSS `color` when inline.
- Pure filled paths (no strokes, masks or CSS), so they open cleanly in Photoshop / Illustrator / Figma.

## Rebuilding / adding icons

```
pip install shapely pillow
python tools/generate_icons.py            # rebuild everything
python tools/generate_icons.py --preview  # also writes PNG contact sheets to tools/previews/
```

Add a new icon in `tools/icon_designs.py` with `@icon('name')`, list it in `CATEGORIES`, then re-run.
Stroke weights per style are in `LINE_STYLES` in `generate_icons.py`.

## The website (PHP)

`site/` is a PHP 8.1+ site. Every icon has its own crawlable page with a colour/background customiser and SVG/PNG export.

| URL | File | What |
|---|---|---|
| `/` | `index.php` | hero, searchable grid, zip downloads |
| `/icon/<name>[?style=bold]` | `icon.php` | icon page: customiser, samples, description, code, specs, FAQ, related |
| `/category/<slug>`, `/categories` | `category.php`, `categories.php` | category pages |
| `/svg/<style>/<name>.svg[?color=hex]` | `svg.php` | raw SVG file (hotlinkable) |
| `/sitemap.xml`, `/robots.txt` | `sitemap.php`, `robots.php` | SEO |

- Pretty URLs come from `site/.htaccess` (Apache, needs `AllowOverride All` + mod_rewrite).
- Settings (site name, author, licence, gift note, npm package name): `site/inc/config.php`. The public URL comes from the `FREEICONS_SITE_URL` environment variable.
- Data comes from `site/data/*.js` (written by `generate_icons.py`) and aliases from `catalog/icon-catalog.csv`.
  On the first request after they change, the site rebuilds `site/cache/` (~20 s for 911 icons). Warm it after deploys:
  `php -r "require 'site/inc/bootstrap.php'; nn_index();"`
- Page copy is generated from the icon name, category and aliases (`site/inc/content.php`).
  Hand-written copy in `site/content/icons.json` overrides it per icon (`summary`, `meaning`, `uses`, `aria`).
- Local dev without Apache: `php -S localhost:8080 -t site site/router.php`

> Locally under XAMPP: http://localhost/freeicons/site/ . (Never name the folder `icons`: XAMPP's `Alias /icons/` hijacks that URL.)
- The site code has no comments, by project rule. Keep it that way.

## SEO: launch checklist

What the site already does: one indexable page per icon (1,787), per category (28) and per style (10), unique titles and
descriptions within Google's limits, canonical URLs (trailing-slash and `?style=` variants point to one URL), JSON-LD
(WebSite, Organization, BreadcrumbList, ImageObject, CollectionPage, FAQPage), a 1200x630 social image for every page
(`/og/...png`, generated with GD and cached), `<img>` tags with alt text for image search, an image sitemap, real favicon
files and a web manifest.

Before and after going live:

1. Set the real domain (https) in the `FREEICONS_SITE_URL` environment variable, e.g. `https://icons.example.com/`.
   It drives canonical URLs, social images and the sitemap. In the container the sitemap is generated live from it.
2. Make sure the host has `mod_rewrite`, `mod_deflate`, `mod_expires` and `mod_headers` enabled (compression and caching
   are configured in `site/.htaccess`; the home page is ~500 KB uncompressed).
3. Add the site to Google Search Console and Bing Webmaster Tools and submit `/sitemap.xml`.
4. Link to the site from the GitHub README, the npm package page and anywhere you share it; links are what get new sites
   crawled and ranked.

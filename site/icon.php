<?php
require __DIR__ . '/inc/bootstrap.php';

$name = (string)($_GET['name'] ?? '');
$icon = preg_match('/^[a-z0-9-]+$/', $name) ? nn_icon($name) : null;
if (!$icon) nn_not_found();

$styles = nn_styles();
$style = nn_valid_style($_GET['style'] ?? null) ? $_GET['style'] : DEFAULT_STYLE;
$glyphs = [];
foreach ($styles as $st) if ($g = nn_glyph($name, $st)) $glyphs[$st] = $g;
if (!isset($glyphs[$style])) $style = array_key_first($glyphs);

$label = nn_label($name);
$d = nn_describe($name);
$cat = $icon['category'];
$catSlug = nn_slug($cat);
$catIcons = nn_categories()[$catSlug]['icons'] ?? [];
$pos = array_search($name, $catIcons, true);
$prev = $pos > 0 ? $catIcons[$pos - 1] : null;
$next = $pos !== false && $pos < count($catIcons) - 1 ? $catIcons[$pos + 1] : null;
$related = nn_related($name, 24);
$notes = nn_style_notes();
$stats = $icon['stats'];
$pascal = nn_pascal($name);
$svgDefault = nn_svg_from_glyph($glyphs[$style]);
$svgAbs = abs_url("svg/" . DEFAULT_STYLE . "/$name.svg");

$use = fn(string $st, string $attrs = ' aria-hidden="true"') =>
    '<svg viewBox="0 0 ' . $glyphs[$st]['w'] . ' ' . $glyphs[$st]['h'] . '"' . $attrs . '><use href="#gl-' . $st . '"/></svg>';

$title = "$label Icon – Free SVG & PNG in " . count($styles) . " Styles | " . SITE_NAME;
if (mb_strlen($title) > 65) $title = "$label Icon – Free SVG & PNG | " . SITE_NAME;
if (mb_strlen($title) > 65) $title = "$label Icon | " . SITE_NAME;
$metaDesc = "Free $label icon in " . count($styles) . " styles, from thin to solid and duotone. Pick a colour and background, then download SVG or PNG at any size, or copy the code.";
if (mb_strlen($metaDesc) > 158) $metaDesc = "Free $label icon in " . count($styles) . " styles. Download SVG or PNG in any colour and size, or copy the code.";
if (mb_strlen($metaDesc) > 158) $metaDesc = "Free $label icon in " . count($styles) . " styles. Download SVG or PNG in any colour and size.";

$faq = [
    ["Is the $label icon free to use?", "Yes. The $label icon is part of " . SITE_NAME . ', an AI-generated icon library shared as a gift to developers and designers. It is ' . strtolower(SITE_LICENSE_NAME) . '. No sign-up is needed. The licence only asks you to credit freeicons somewhere sensible, for example "Icons by freeicons".'],
    ["How do I change the colour of the $label icon?", "Download it with \"Inherit colour\" selected. The SVG then uses fill=\"currentColor\", so it takes the CSS color of whatever it sits in. Or choose a fixed colour before downloading and it is baked into the SVG or PNG."],
    ["Can I download the $label icon as a PNG?", 'Yes. Choose PNG, pick a size from 16px to 2048px (or type any size), choose a transparent or filled background, and download. The PNG is drawn from the vector, so it is sharp at every size.'],
    ["What size is the $label SVG?", 'With "Natural" size the SVG has only a viewBox (' . $stats[$style]['w'] . ' × ' . $stats[$style]['h'] . ' in the ' . $style . ' style) and no width or height, so it scales to fill whatever box you put it in. Pick a pixel size to add fixed width and height attributes.'],
    ["Which style of the $label icon should I use?", 'Use regular for most UI at 16–24px, bold or solid for small sizes and active states, thin and extra-thin for large display sizes, and the duotone styles (extra thin, thin, light or regular weight) for feature lists, empty states and illustrations.'],
];

$jsonld = [
    nn_breadcrumb_ld([['Icons', ''], [$cat, 'category/' . $catSlug], [$label, 'icon/' . $name]]),
    array_filter([
        '@context' => 'https://schema.org',
        '@type' => 'ImageObject',
        'name' => "$label icon",
        'description' => $d['summary'],
        'contentUrl' => $svgAbs,
        'thumbnailUrl' => abs_url('og/icon/' . $name . '.png'),
        'url' => abs_url('icon/' . $name),
        'encodingFormat' => 'image/svg+xml',
        'width' => $stats[DEFAULT_STYLE]['w'] ?? null,
        'height' => $stats[DEFAULT_STYLE]['h'] ?? null,
        'keywords' => implode(', ', $d['keywords']),
        'creator' => SITE_AUTHOR !== '' ? array_filter(['@type' => 'Person', 'name' => SITE_AUTHOR, 'url' => SITE_AUTHOR_URL ?: null]) : null,
        'creditText' => SITE_NAME,
        'license' => SITE_LICENSE_URL !== '' ? SITE_LICENSE_URL : abs_url('#license'),
        'acquireLicensePage' => abs_url('icon/' . $name),
        'isAccessibleForFree' => true,
    ], fn($v) => $v !== null),
    [
        '@context' => 'https://schema.org',
        '@type' => 'FAQPage',
        'mainEntity' => array_map(fn($q) => ['@type' => 'Question', 'name' => $q[0], 'acceptedAnswer' => ['@type' => 'Answer', 'text' => $q[1]]], $faq),
    ],
];

$fillSwatches = ['#111827', '#ffffff', '#ea580c', '#f97316', '#2563eb', '#0891b2', '#16a34a', '#ca8a04', '#dc2626', '#db2777', '#7c3aed'];
$bgSwatches = ['#ffffff', '#f3f4f6', '#111827', '#000000', '#ea580c', '#fff1e6', '#fef3c7', '#dcfce7', '#fee2e2', '#e0f2fe'];
$svgSizes = [16, 24, 32, 48, 64, 128, 256, 512];
$pngSizes = [16, 24, 32, 48, 64, 96, 128, 256, 512, 1024, 2048];

nn_header([
    'title' => $title,
    'description' => $metaDesc,
    'canonical' => 'icon/' . $name,
    'og_type' => 'article',
    'image' => 'og/icon/' . $name . '.png',
    'image_alt' => "$label icon from " . SITE_NAME,
    'jsonld' => $jsonld,
    'body_class' => 'page-icon',
    'nav' => 'icons',
]);
?>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<?php foreach ($glyphs as $st => $g): ?><symbol id="gl-<?= e($st) ?>" viewBox="0 0 <?= $g['w'] ?> <?= $g['h'] ?>"><?php foreach ($g['p'] as [$pd, $op]) echo '<path fill="currentColor"' . ($op < 1 ? ' opacity="' . $op . '"' : '') . ' d="' . $pd . '"/>'; ?></symbol>
<?php endforeach ?></defs></svg>
<main id="main" class="wrap icon-page">
  <?= nn_breadcrumb_html([['Icons', ''], [$cat, 'category/' . $catSlug], [$label, null]]) ?>

  <section class="ip-hero">
    <div class="ip-visual">
      <div class="stage" id="stage" data-bg="transparent">
        <div class="stage-art" id="stageArt"><?= $svgDefault ?></div>
      </div>
      <noscript><img src="<?= e(svg_url($name, $style)) ?>" alt="<?= e($label) ?> icon, <?= e($style) ?> style" width="160" height="160"></noscript>
      <div class="style-pick" role="radiogroup" aria-label="Icon style" id="stylePick">
        <?php foreach ($glyphs as $st => $g): ?>
          <a href="<?= e(icon_url($name, $st)) ?>" role="radio" data-style="<?= e($st) ?>" aria-checked="<?= $st === $style ? 'true' : 'false' ?>">
            <span class="g"><?= $use($st) ?></span><span class="l"><?= e(nn_style_label($st)) ?></span>
          </a>
        <?php endforeach ?>
      </div>
    </div>

    <div class="ip-panel">
      <p class="eyebrow-sm"><a href="<?= e(category_url($catSlug)) ?>"><?= e($cat) ?></a></p>
      <h1><?= e($label) ?> icon</h1>
      <p class="ip-lead"><?= e($d['summary']) ?></p>

      <div class="panel" id="customizer">
        <div class="ctl">
          <div class="ctl-head"><span>Icon colour</span><code id="fillHex">currentColor</code></div>
          <div class="seg" role="radiogroup" aria-label="Icon colour mode" data-key="fillMode">
            <button type="button" role="radio" data-val="inherit" aria-checked="true">Inherit colour</button>
            <button type="button" role="radio" data-val="custom" aria-checked="false">Fixed colour</button>
          </div>
          <div class="swatches" data-key="fill" aria-label="Icon colour">
            <?php foreach ($fillSwatches as $c): ?><button type="button" class="sw" style="--c:<?= $c ?>" data-val="<?= $c ?>" title="<?= $c ?>" aria-label="Colour <?= $c ?>"></button><?php endforeach ?>
            <label class="sw sw-pick" title="Pick any colour"><input type="color" id="fillPick" value="#ea580c" aria-label="Pick icon colour"></label>
          </div>
          <p class="hint" id="fillHint">Uses <code>fill="currentColor"</code>: the icon takes the text colour of wherever you place it.</p>
        </div>

        <div class="ctl">
          <div class="ctl-head"><span>Background</span><code id="bgHex">transparent</code></div>
          <div class="seg" role="radiogroup" aria-label="Background" data-key="bgMode">
            <button type="button" role="radio" data-val="transparent" aria-checked="true">Transparent</button>
            <button type="button" role="radio" data-val="fill" aria-checked="false">Filled</button>
          </div>
          <div class="bg-opts" id="bgOpts" hidden>
            <div class="swatches" data-key="bg" aria-label="Background colour">
              <?php foreach ($bgSwatches as $c): ?><button type="button" class="sw" style="--c:<?= $c ?>" data-val="<?= $c ?>" title="<?= $c ?>" aria-label="Background <?= $c ?>"></button><?php endforeach ?>
              <label class="sw sw-pick" title="Pick any colour"><input type="color" id="bgPick" value="#ffffff" aria-label="Pick background colour"></label>
            </div>
            <div class="seg seg-sm" role="radiogroup" aria-label="Background shape" data-key="shape">
              <button type="button" role="radio" data-val="square" aria-checked="false">Square</button>
              <button type="button" role="radio" data-val="rounded" aria-checked="true">Rounded</button>
              <button type="button" role="radio" data-val="circle" aria-checked="false">Circle</button>
            </div>
          </div>
          <label class="range"><span>Padding</span><input type="range" id="pad" min="0" max="40" value="0"><output id="padOut">0%</output></label>
        </div>

        <div class="ctl">
          <div class="ctl-head"><span>Download</span><code id="dims"></code></div>
          <div class="seg" role="radiogroup" aria-label="File format" data-key="format">
            <button type="button" role="radio" data-val="svg" aria-checked="true">SVG</button>
            <button type="button" role="radio" data-val="png" aria-checked="false">PNG</button>
          </div>
          <div class="size-row">
            <label class="select" id="svgSizeWrap"><span>Size</span>
              <select id="svgSize">
                <option value="natural" selected>Natural (viewBox only)</option>
                <?php foreach ($svgSizes as $s): ?><option value="<?= $s ?>"><?= $s ?> px</option><?php endforeach ?>
                <option value="custom">Custom…</option>
              </select>
            </label>
            <label class="select" id="pngSizeWrap" hidden><span>Size</span>
              <select id="pngSize">
                <?php foreach ($pngSizes as $s): ?><option value="<?= $s ?>"<?= $s === 512 ? ' selected' : '' ?>><?= $s ?> × <?= $s ?> px</option><?php endforeach ?>
                <option value="custom">Custom…</option>
              </select>
            </label>
            <label class="num" id="customWrap" hidden><span>px</span><input type="number" id="customSize" min="8" max="4096" step="1" value="200" inputmode="numeric"></label>
          </div>
          <p class="hint" id="sizeHint">Natural size has no width or height, so the SVG scales to fill its container.</p>
          <div class="dl-actions">
            <button type="button" class="btn primary big" id="dlBtn"><?= nn_svg('download', 'bold', ' aria-hidden="true"') ?><span>Download SVG</span></button>
            <button type="button" class="btn" id="copySvg"><?= nn_svg('copy', 'bold', ' aria-hidden="true"') ?>Copy SVG</button>
            <button type="button" class="btn" id="copyJsx"><?= nn_svg('code', 'bold', ' aria-hidden="true"') ?>Copy JSX</button>
          </div>
          <p class="filename">File: <code id="fname"><?= e("$name-$style.svg") ?></code></p>
        </div>
      </div>
    </div>
  </section>

  <section class="ip-sec" id="samples">
    <h2>Samples</h2>
    <p class="sub">The <?= e(strtolower($label)) ?> icon in every style, at common sizes and in real interface settings. Samples follow the style and colour you pick above.</p>

    <h3 class="h3">All <?= count($glyphs) ?> styles</h3>
    <div class="styles-grid">
      <?php foreach ($glyphs as $st => $g): ?>
        <a class="style-card" href="<?= e(icon_url($name, $st)) ?>" data-style="<?= e($st) ?>">
          <span class="g"><img src="<?= e(svg_url($name, $st)) ?>" alt="<?= e("$label icon, " . nn_style_label($st) . ' style') ?>" width="40" height="40" loading="lazy" decoding="async"></span>
          <strong><?= e(nn_style_label($st)) ?></strong>
          <small><?= e($notes[$st] ?? '') ?></small>
        </a>
      <?php endforeach ?>
    </div>

    <h3 class="h3">Sizes</h3>
    <div class="sizes">
      <?php foreach ([12, 16, 20, 24, 32, 48, 64, 96] as $px): ?>
        <figure><span class="g" style="width:<?= $px ?>px;height:<?= $px ?>px" data-sample><?= $svgDefault ?></span><figcaption><?= $px ?>px</figcaption></figure>
      <?php endforeach ?>
    </div>

    <h3 class="h3">In context</h3>
    <div class="contexts">
      <div class="ctx ctx-light">
        <span class="ctx-label">Light UI</span>
        <button type="button" class="demo-btn primary"><span class="g" data-sample><?= $svgDefault ?></span><?= e($label) ?></button>
        <button type="button" class="demo-btn"><span class="g" data-sample><?= $svgDefault ?></span><?= e($label) ?></button>
        <span class="demo-icon-btn" aria-hidden="true"><span class="g" data-sample><?= $svgDefault ?></span></span>
      </div>
      <div class="ctx ctx-dark">
        <span class="ctx-label">Dark UI</span>
        <nav class="demo-nav" aria-hidden="true">
          <span class="on"><span class="g" data-sample><?= $svgDefault ?></span><?= e($label) ?></span>
          <span><span class="g"><?= nn_svg('gear', $style) ?></span>Settings</span>
        </nav>
      </div>
      <div class="ctx ctx-brand">
        <span class="ctx-label">App icon</span>
        <span class="demo-app" data-app><span class="g" data-sample><?= $svgDefault ?></span></span>
        <span class="demo-app round" data-app><span class="g" data-sample><?= $svgDefault ?></span></span>
      </div>
      <div class="ctx ctx-inherit">
        <span class="ctx-label">Same file, inherited colour</span>
        <span class="inh" style="color:var(--text)"><span class="g" data-sample-inherit><?= $svgDefault ?></span></span>
        <span class="inh" style="color:#ea580c"><span class="g" data-sample-inherit><?= $svgDefault ?></span></span>
        <span class="inh" style="color:#16a34a"><span class="g" data-sample-inherit><?= $svgDefault ?></span></span>
        <span class="inh" style="color:#dc2626"><span class="g" data-sample-inherit><?= $svgDefault ?></span></span>
      </div>
    </div>
  </section>

  <section class="ip-sec ip-cols" id="about">
    <div>
      <h2>About the <?= e(strtolower($label)) ?> icon</h2>
      <p><?= e($d['summary']) ?></p>
      <p><?= e($d['meaning']) ?></p>
      <p><?= e($d['category_intro']) ?> Browse all <a href="<?= e(category_url($catSlug)) ?>"><?= count($catIcons) ?> <?= e($cat) ?> icons</a>.</p>

      <h3 class="h3">When to use it</h3>
      <ul class="ticks">
        <?php foreach ($d['uses'] as $u): ?><li><?= e(ucfirst($u)) ?></li><?php endforeach ?>
      </ul>

      <h3 class="h3">Accessibility</h3>
      <p>If the icon sits next to a text label, hide it from screen readers with <code>aria-hidden="true"</code>. If it is the only content of a button or link, give it a name:</p>
      <pre class="code-block"><code>&lt;button aria-label="<?= e($d['aria']) ?>"&gt;
  &lt;svg aria-hidden="true" focusable="false" …&gt;…&lt;/svg&gt;
&lt;/button&gt;</code></pre>
      <p>Keep icon-only targets at least 24 × 24px (44 × 44px on touch screens) and make sure the icon colour has at least 3:1 contrast with its background.</p>
    </div>
    <aside>
      <h2>Choosing a style</h2>
      <dl class="style-notes">
        <?php foreach ($notes as $st => $n): if (!isset($glyphs[$st])) continue; ?>
          <div><dt><span class="g"><?= $use($st) ?></span><a href="<?= e(url('style/' . $st)) ?>"><?= e(nn_style_label($st)) ?></a></dt><dd><?= e($n) ?></dd></div>
        <?php endforeach ?>
      </dl>
      <?php if ($d['keywords']): ?>
        <h3 class="h3">Also known as</h3>
        <p class="kw"><?php foreach ($d['keywords'] as $k): ?><span><?= e($k) ?></span><?php endforeach ?></p>
      <?php endif ?>
    </aside>
  </section>

  <section class="ip-sec" id="code">
    <h2>Use the <?= e(strtolower($label)) ?> icon in code</h2>
    <div class="tabs" role="tablist" aria-label="Code examples">
      <button type="button" role="tab" aria-selected="true" aria-controls="t-html" id="tb-html">Inline SVG</button>
      <button type="button" role="tab" aria-selected="false" aria-controls="t-img" id="tb-img">&lt;img&gt;</button>
      <button type="button" role="tab" aria-selected="false" aria-controls="t-css" id="tb-css">CSS mask</button>
      <button type="button" role="tab" aria-selected="false" aria-controls="t-react" id="tb-react">React</button>
    </div>
    <div class="tab-panel" role="tabpanel" id="t-html" aria-labelledby="tb-html">
      <p>Paste the markup straight into HTML. It inherits the CSS <code>color</code> of its parent; size it with CSS.</p>
      <pre class="code-block scroll"><code id="codeInline"><?= e($svgDefault) ?></code></pre>
      <button type="button" class="btn sm" data-copy="#codeInline">Copy</button>
    </div>
    <div class="tab-panel" role="tabpanel" id="t-img" aria-labelledby="tb-img" hidden>
      <p>Link the file as an image. Images can't inherit colour, so it shows in its default black unless you download a coloured version.</p>
      <pre class="code-block"><code id="codeImg">&lt;img src="<?= e(abs_url("svg/$style/$name.svg")) ?>" width="24" height="24" alt="<?= e($d['aria']) ?>"&gt;</code></pre>
      <button type="button" class="btn sm" data-copy="#codeImg">Copy</button>
    </div>
    <div class="tab-panel" role="tabpanel" id="t-css" aria-labelledby="tb-css" hidden>
      <p>Use the SVG as a mask so the icon takes <code>background-color</code>, which you can change on hover.</p>
      <pre class="code-block"><code id="codeCss">.icon-<?= e($name) ?> {
  display: inline-block;
  width: 24px;
  height: 24px;
  background-color: currentColor;
  -webkit-mask: url("<?= e(abs_url("svg/$style/$name.svg")) ?>") center / contain no-repeat;
          mask: url("<?= e(abs_url("svg/$style/$name.svg")) ?>") center / contain no-repeat;
}</code></pre>
      <button type="button" class="btn sm" data-copy="#codeCss">Copy</button>
    </div>
    <div class="tab-panel" role="tabpanel" id="t-react" aria-labelledby="tb-react" hidden>
      <p>An npm package for React is on the way. Until then, <strong>Copy JSX</strong> above gives you a ready-made component.</p>
      <pre class="code-block"><code id="codeReact">import { <?= e($pascal) ?> } from "<?= e(PACKAGE_NAME) ?>/<?= e($style) ?>";

&lt;<?= e($pascal) ?> size={24} color="#ea580c" aria-label="<?= e($d['aria']) ?>" /&gt;</code></pre>
    </div>
  </section>

  <section class="ip-sec" id="specs">
    <h2>Specifications</h2>
    <div class="table-wrap">
      <table class="specs">
        <thead><tr><th>Style</th><th>File</th><th>viewBox</th><th>Paths</th><th>File size</th><th></th></tr></thead>
        <tbody>
          <?php foreach ($stats as $st => $s): ?>
            <tr>
              <td><span class="g"><?= $use($st) ?></span><?= e(nn_style_label($st)) ?></td>
              <td><code><?= e("$name-$st.svg") ?></code></td>
              <td><code>0 0 <?= $s['w'] ?> <?= $s['h'] ?></code></td>
              <td><?= $s['paths'] ?></td>
              <td><?= number_format($s['bytes'] / 1024, 1) ?> KB</td>
              <td><a href="<?= e(svg_url($name, $st)) ?>" download="<?= e("$name-$st.svg") ?>">SVG</a></td>
            </tr>
          <?php endforeach ?>
        </tbody>
      </table>
    </div>
    <p class="sub small">Every file is a flattened, filled vector path with <code>fill="currentColor"</code>: no strokes, masks or embedded styles. It opens cleanly in Figma, Illustrator, Photoshop and Sketch. Longest side is 512 units.</p>
  </section>

  <section class="ip-sec" id="faq">
    <h2>FAQ</h2>
    <div class="faq">
      <?php foreach ($faq as [$q, $a]): ?>
        <details><summary><?= e($q) ?></summary><p><?= e($a) ?></p></details>
      <?php endforeach ?>
    </div>
  </section>

  <?php if ($related): ?>
  <section class="ip-sec" id="related">
    <h2>Related icons</h2>
    <div class="grid grid-sm">
      <?php foreach ($related as $r) echo nn_tile($r, DEFAULT_STYLE); ?>
    </div>
    <nav class="pager" aria-label="More <?= e($cat) ?> icons">
      <?php if ($prev): ?><a href="<?= e(icon_url($prev)) ?>" rel="prev">← <?= e(nn_label($prev)) ?></a><?php else: ?><span></span><?php endif ?>
      <a href="<?= e(category_url($catSlug)) ?>">All <?= e($cat) ?> icons</a>
      <?php if ($next): ?><a href="<?= e(icon_url($next)) ?>" rel="next"><?= e(nn_label($next)) ?> →</a><?php else: ?><span></span><?php endif ?>
    </nav>
  </section>
  <?php endif ?>
</main>

<script type="application/json" id="icon-data"><?= json_encode([
    'name' => $name,
    'label' => $label,
    'pascal' => $pascal,
    'style' => $style,
    'defaultStyle' => DEFAULT_STYLE,
    'glyphs' => $glyphs,
    'svgBase' => abs_url('svg/'),
    'pkg' => PACKAGE_NAME,
], JSON_UNESCAPED_SLASHES | JSON_HEX_TAG) ?></script>
<?php nn_footer(['scripts' => ['icon.js']]);

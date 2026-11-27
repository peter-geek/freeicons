<?php
require __DIR__ . '/inc/bootstrap.php';

$icons = nn_icons();
$styles = nn_styles();
$cats = nn_categories();
$count = count($icons);

$jsonld = [[
    '@context' => 'https://schema.org',
    '@type' => 'WebSite',
    'name' => SITE_NAME,
    'url' => abs_url(),
    'description' => SITE_TAGLINE,
    'potentialAction' => [
        '@type' => 'SearchAction',
        'target' => ['@type' => 'EntryPoint', 'urlTemplate' => abs_url('?q={search_term_string}')],
        'query-input' => 'required name=search_term_string',
    ],
]];

$homeFaq = [
    ['Are these icons really free?', 'Yes. All ' . number_format($count) . ' icons are free for personal and commercial projects under the CC BY 4.0 licence. There is no sign-up and no paid tier. Please credit freeicons, for example with "Icons by freeicons".'],
    ['Can I use the icons in commercial projects?', 'Yes. You can use them in client work, apps, websites, products, print and merchandise. CC BY 4.0 allows commercial use as long as you give credit.'],
    ['What formats can I download?', 'Every icon downloads as SVG or PNG. SVGs can keep fill="currentColor" so they inherit your text colour, or you can bake in any colour and background. PNGs can be any size from 16 to 2048 pixels, transparent or on a background.'],
    ['How do I use the icons in React?', 'Install the ' . PACKAGE_NAME . ' package and import icons by name from the style you want, for example import { House } from "' . PACKAGE_NAME . '/regular". Only the icons you import are bundled.'],
    ['Which icon style should I use?', 'Regular is the best default for interfaces at 16 to 24 pixels. Use bold or solid for small sizes and active states, thin and extra thin for large display sizes, and the duotone styles for feature lists and illustrations.'],
    ['Who made these icons?', 'freeicons is an AI-generated icon library, hosted by an individual as a way of giving back to the developer community and to designers. Every icon is original artwork drawn for this library.'],
];
$jsonld[] = [
    '@context' => 'https://schema.org',
    '@type' => 'Organization',
    'name' => SITE_NAME,
    'url' => abs_url(),
    'logo' => abs_url('assets/icon-512.png'),
    'sameAs' => ['https://github.com/peter-geek/freeicons', 'https://www.npmjs.com/package/' . PACKAGE_NAME],
];
$jsonld[] = [
    '@context' => 'https://schema.org',
    '@type' => 'FAQPage',
    'mainEntity' => array_map(fn($q) => ['@type' => 'Question', 'name' => $q[0], 'acceptedAnswer' => ['@type' => 'Answer', 'text' => $q[1]]], $homeFaq),
];

nn_header([
    'title' => SITE_NAME . ' – ' . number_format($count) . ' Free SVG & PNG Icons in ' . count($styles) . ' Styles',
    'description' => number_format($count) . ' free, original icons in ' . count($styles) . ' styles, from thin to solid and duotone. Download SVG or PNG in any colour and size, or use them in React.',
    'canonical' => '',
    'noindex' => trim((string)($_GET['q'] ?? '')) !== '',
    'jsonld' => $jsonld,
    'body_class' => 'page-home',
    'nav' => 'icons',
]);
?>
<section class="hero">
  <div class="wrap hero-inner">
    <p class="eyebrow">Free AI-generated SVG icon library</p>
    <h1>Crisp icons in <span class="accent"><?= count($styles) ?> styles</span>,<br>ready for code and design.</h1>
    <p class="lead">Every icon comes in <?= e(nn_style_list()) ?>. Pick one to choose a colour and background, then download it as an SVG or a PNG at any size.</p>
    <div class="hero-actions">
      <a class="btn primary" href="#icons"><?= nn_svg('magnifying-glass', 'bold', ' aria-hidden="true"') ?>Browse icons</a>
      <a class="btn" href="#download"><?= nn_svg('download', 'bold', ' aria-hidden="true"') ?>Download all</a>
    </div>
    <div class="hero-stats">
      <div><strong><?= number_format($count) ?></strong><span>icons</span></div>
      <div><strong><?= count($styles) ?></strong><span>styles</span></div>
      <div><strong><?= number_format($count * count($styles)) ?></strong><span>SVG files</span></div>
    </div>
    <div class="hero-showcase">
      <?php foreach ($styles as $s): ?>
        <div class="showcase-col"><small><?= e(nn_style_label($s)) ?></small>
          <?php foreach (['house', 'bell', 'heart', 'gear'] as $n): ?>
            <a class="ic" href="<?= e(icon_url($n, $s)) ?>" title="<?= e(nn_label($n) . " ($s)") ?>"><?= nn_svg($n, $s, ' aria-hidden="true"') ?></a>
          <?php endforeach ?>
        </div>
      <?php endforeach ?>
    </div>
  </div>
</section>

<section class="gift" aria-label="About <?= e(SITE_NAME) ?>">
  <div class="wrap">
    <div class="gift-card">
      <span class="gift-icon"><?= nn_svg('gift', 'duotone', ' aria-hidden="true"') ?></span>
      <div>
        <p class="gift-quote"><?= e(GIFT_QUOTE) ?></p>
        <p><?= e(GIFT_NOTE) ?> Every icon is free to use in personal and commercial work, with no sign-up. Just credit freeicons.</p>
      </div>
    </div>
  </div>
</section>

<main id="main" class="wrap">
  <div id="icons" class="toolbar">
    <label class="search">
      <?= nn_svg('magnifying-glass', 'regular', ' aria-hidden="true"') ?>
      <input id="search" type="search" placeholder="Search <?= number_format($count) ?> icons… (press / )" autocomplete="off" aria-label="Search icons" value="<?= e($_GET['q'] ?? '') ?>">
    </label>
    <div class="styles glyph-tabs" id="styleTabs" role="tablist" aria-label="Style">
      <?php foreach ($styles as $s): ?>
        <button type="button" role="tab" data-style="<?= e($s) ?>" aria-selected="<?= $s === DEFAULT_STYLE ? 'true' : 'false' ?>" title="<?= e(nn_style_label($s)) ?>" aria-label="<?= e(nn_style_label($s)) ?>"><?= nn_svg('house', $s, ' aria-hidden="true"') ?><span class="lbl"><?= e(nn_style_label($s)) ?></span></button>
      <?php endforeach ?>
    </div>
    <div class="tweaks">
      <label class="tweak" title="Preview colour"><input type="color" id="color" value="#111827" aria-label="Preview colour"></label>
      <label class="tweak size" title="Preview size"><input type="range" id="size" min="16" max="48" value="28" aria-label="Preview size"></label>
    </div>
  </div>
  <nav class="cats" id="cats" aria-label="Categories">
    <a href="<?= e(url()) ?>#icons" data-cat="" class="on">All <small><?= number_format($count) ?></small></a>
    <?php foreach ($cats as $c): ?>
      <a href="<?= e(category_url($c['slug'])) ?>" data-cat="<?= e($c['name']) ?>"><?= e($c['name']) ?> <small><?= count($c['icons']) ?></small></a>
    <?php endforeach ?>
  </nav>
  <p class="count" id="count"><?= number_format($count) ?> icons</p>
  <div class="grid" id="grid">
    <?php foreach ($icons as $n => $i): ?>
      <div class="tile" data-name="<?= e($n) ?>" data-cat="<?= e($i['category']) ?>" data-k="<?= e(implode(' ', $i['aliases'])) ?>"><div class="glyph"></div><a class="name" href="<?= e(icon_url($n)) ?>"><?= e($n) ?></a></div>
    <?php endforeach ?>
  </div>
  <p class="empty" id="empty" hidden>No icons match that search.</p>
</main>

<section id="about" class="section">
  <div class="wrap prose">
    <h2>Free SVG icons for websites, apps and design</h2>
    <p><?= e(SITE_NAME) ?> is a library of <?= number_format($count) ?> free icons, each drawn in <?= count($styles) ?> styles: <?= e(nn_style_list()) ?>. That is <?= number_format($count * count($styles)) ?> SVG files covering interface controls, arrows, files, devices, commerce, maps, weather, health, food, sports, animals, people and more, sorted into <?= count($cats) ?> categories.</p>
    <p>Every icon is a clean vector with a tight viewBox, so it fills the box you give it and scales without blurring. Download any icon as an SVG or a PNG in the colour, background and size you need, copy the markup into your HTML, or use the <a href="https://www.npmjs.com/package/<?= e(PACKAGE_NAME) ?>"><?= e(PACKAGE_NAME) ?></a> package in React. The icons are free for personal and commercial use under CC BY 4.0.</p>
  </div>
</section>

<section id="styles" class="section alt">
  <div class="wrap">
    <h2>Find the right style</h2>
    <p class="sub">Each style has its own page listing every icon in it.</p>
    <div class="style-cards">
      <?php foreach ($styles as $st): [$heading, $intro] = nn_style_info($st); ?>
        <a class="style-card-l" href="<?= e(url('style/' . $st)) ?>">
          <span class="row"><?php foreach (['house', 'bell', 'heart', 'gear', 'user', 'star'] as $n) echo '<span class="g"><img src="' . e(svg_url($n, $st)) . '" alt="' . e(nn_label($n) . ' icon, ' . nn_style_label($st) . ' style') . '" width="26" height="26" loading="lazy" decoding="async"></span>'; ?></span>
          <strong><?= e($heading) ?></strong>
          <p><?= e($intro) ?></p>
        </a>
      <?php endforeach ?>
    </div>
  </div>
</section>

<section id="usage" class="section">
  <div class="wrap">
    <h2>Using the icons</h2>
    <p class="sub">Each file is a plain SVG with <code>fill="currentColor"</code>. On its own an icon is black; placed inline, it takes the CSS <code>color</code> of its parent. Open any icon to download it in a fixed colour, on a background, or as a PNG.</p>
    <div class="cards">
      <article class="card">
        <h3><?= nn_svg('code', 'regular', ' aria-hidden="true"') ?>Inline HTML</h3>
        <pre><code>&lt;span style="color:#ea580c; width:24px; display:inline-flex"&gt;
  &lt;!-- paste the SVG here --&gt;
&lt;/span&gt;

svg { width: 1em; height: 1em; }</code></pre>
      </article>
      <article class="card">
        <h3><?= nn_svg('image', 'regular', ' aria-hidden="true"') ?>As an image</h3>
        <pre><code>&lt;img src="<?= e(abs_url('svg/regular/house.svg')) ?>"
     width="24" height="24" alt="Home"&gt;</code></pre>
        <p>Images keep their default black. For another colour, download a coloured copy from the icon page or use a CSS <code>mask</code>.</p>
      </article>
      <article class="card">
        <h3><?= nn_svg('palette', 'regular', ' aria-hidden="true"') ?>Photoshop &amp; Illustrator</h3>
        <p>Open or place any <code>.svg</code> file. Each icon is filled paths with no strokes to expand, so it scales cleanly. Recolour it with a Color Overlay or the fill swatch.</p>
      </article>
      <article class="card">
        <h3><?= nn_svg('cube', 'regular', ' aria-hidden="true"') ?>React <em class="tag">coming soon</em></h3>
        <pre><code>import { House } from "<?= e(PACKAGE_NAME) ?>/regular";

&lt;House size={24} color="#ea580c" /&gt;</code></pre>
      </article>
    </div>
    <p class="sub small" id="license"><strong>Licence:</strong> every icon is AI-generated for <?= e(SITE_NAME) ?> and free for personal and commercial use under <a href="<?= e(SITE_LICENSE_URL) ?>">CC BY 4.0</a>. Please credit freeicons, for example &ldquo;Icons by freeicons&rdquo;. The code, including the React package, is MIT licensed.</p>
  </div>
</section>

<section id="download" class="section alt">
  <div class="wrap">
    <h2>Download</h2>
    <p class="sub">Get every icon, or just one style. Files are named <code>icon-name-style.svg</code>, for example <code>clock-thin.svg</code>.</p>
    <div class="dl-grid" id="dlGrid">
      <div class="dl all">
        <div class="dl-head"><?= nn_svg('cube', 'duotone', ' aria-hidden="true"') ?><div><strong>Everything</strong><small><?= number_format($count * count($styles)) ?> files · <?= count($styles) ?> styles</small></div></div>
        <button type="button" class="btn primary" data-zip="all"><?= nn_svg('download', 'bold', ' aria-hidden="true"') ?>Download all</button>
      </div>
      <?php foreach ($styles as $s): ?>
        <div class="dl">
          <div class="dl-head"><?= nn_svg('star', $s, ' aria-hidden="true"') ?><div><strong><?= e(nn_style_label($s)) ?></strong><small><?= number_format($count) ?> icons</small></div></div>
          <button type="button" class="btn" data-zip="<?= e($s) ?>"><?= nn_svg('download', 'bold', ' aria-hidden="true"') ?><?= e($s) ?>.zip</button>
        </div>
      <?php endforeach ?>
    </div>
  </div>
</section>

<section id="faq" class="section">
  <div class="wrap">
    <h2>Frequently asked questions</h2>
    <div class="faq faq-home">
      <?php foreach ($homeFaq as [$q, $ans]): ?>
        <details><summary><?= e($q) ?></summary><p><?= e($ans) ?></p></details>
      <?php endforeach ?>
    </div>
  </div>
</section>

<script>window.NN_CONF = <?= json_encode(['styles' => $styles, 'defaultStyle' => DEFAULT_STYLE, 'data' => url('data/'), 'iconBase' => url('icon/'), 'icons' => nn_svg('copy', 'regular', ' aria-hidden="true"') . '|' . nn_svg('download', 'regular', ' aria-hidden="true"')], JSON_UNESCAPED_SLASHES | JSON_HEX_TAG) ?>;</script>
<?php nn_footer(['scripts' => ['https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/jszip.min.js', 'app.js']]);

<?php
function nn_header(array $m): void
{
    $title = $m['title'] ?? SITE_NAME;
    $desc = $m['description'] ?? SITE_TAGLINE;
    $canonical = abs_url($m['canonical'] ?? '');
    $ogType = $m['og_type'] ?? 'website';
    $styleVer = @filemtime(__DIR__ . '/../styles.css') ?: 1;
    $nav = $m['nav'] ?? '';
    ?><!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title><?= e($title) ?></title>
  <meta name="description" content="<?= e($desc) ?>">
  <link rel="canonical" href="<?= e($canonical) ?>">
<?php if (!empty($m['noindex'])): ?>
  <meta name="robots" content="noindex,follow">
<?php endif ?>
  <meta property="og:site_name" content="<?= e(SITE_NAME) ?>">
  <meta property="og:type" content="<?= e($ogType) ?>">
  <meta property="og:title" content="<?= e($title) ?>">
  <meta property="og:description" content="<?= e($desc) ?>">
  <meta property="og:url" content="<?= e($canonical) ?>">
  <meta name="twitter:card" content="summary">
  <meta name="twitter:title" content="<?= e($title) ?>">
  <meta name="twitter:description" content="<?= e($desc) ?>">
  <meta name="theme-color" content="#c2410c">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="<?= e(url('styles.css')) ?>?v=<?= $styleVer ?>">
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Crect width='24' height='24' rx='6' fill='%23ea580c'/%3E%3Cpath d='M7 12.5l3 3 7-7' stroke='white' stroke-width='2.4' fill='none' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E">
  <link rel="sitemap" type="application/xml" href="<?= e(url('sitemap.xml')) ?>">
  <script>try{var t=localStorage.getItem('csi:theme');if(t)document.documentElement.setAttribute('data-theme',t)}catch(e){}</script>
<?php foreach (($m['jsonld'] ?? []) as $ld) echo '  ', nn_json_ld($ld); ?>
</head>
<body class="<?= e($m['body_class'] ?? '') ?>">
  <a class="skip" href="#main">Skip to content</a>
  <header class="topbar">
    <div class="wrap topbar-inner">
      <a class="brand" href="<?= e(url()) ?>">
        <span class="brand-mark"><?= nn_svg('cube', 'solid', ' aria-hidden="true"') ?></span>
        <span class="brand-name"><?= e(SITE_NAME) ?></span>
      </a>
      <nav class="topnav" aria-label="Main">
        <a href="<?= e(url()) ?>#icons"<?= $nav === 'icons' ? ' aria-current="page"' : '' ?>>Icons</a>
        <a href="<?= e(url('categories')) ?>"<?= $nav === 'categories' ? ' aria-current="page"' : '' ?>>Categories</a>
        <a href="<?= e(url()) ?>#usage">Usage</a>
        <a href="<?= e(url()) ?>#download">Download</a>
        <button class="theme-btn" id="themeBtn" type="button" aria-label="Toggle dark mode">
          <span class="i-moon"><?= nn_svg('moon', 'regular', ' aria-hidden="true"') ?></span>
          <span class="i-sun"><?= nn_svg('sun', 'regular', ' aria-hidden="true"') ?></span>
        </button>
      </nav>
    </div>
  </header>
<?php
}

function nn_footer(array $m = []): void
{
    $cats = nn_categories();
    ?>
  <footer class="footer">
    <div class="wrap footer-inner">
      <div class="footer-brand">
        <a class="brand" href="<?= e(url()) ?>">
          <span class="brand-mark"><?= nn_svg('cube', 'solid', ' aria-hidden="true"') ?></span>
          <span class="brand-name"><?= e(SITE_NAME) ?></span>
        </a>
        <p><?= number_format(count(nn_icons())) ?> icons in <?= count(nn_styles()) ?> styles. <?= e(SITE_LICENSE_NAME) ?>.</p>
        <p class="gift-mini"><?= nn_svg('gift', 'duotone', ' aria-hidden="true"') ?><span><?= e(GIFT_NOTE) ?> <strong><?= e(GIFT_QUOTE) ?></strong></span></p>
      </div>
      <nav class="footer-cats" aria-label="Icon categories">
        <?php foreach ($cats as $c): ?>
          <a href="<?= e(category_url($c['slug'])) ?>"><?= e($c['name']) ?> <small><?= count($c['icons']) ?></small></a>
        <?php endforeach ?>
      </nav>
    </div>
  </footer>
  <div class="toast" id="toast" role="status" aria-live="polite"></div>
  <script src="<?= e(url('common.js')) ?>?v=<?= @filemtime(__DIR__ . '/../common.js') ?: 1 ?>"></script>
<?php foreach (($m['scripts'] ?? []) as $src): ?>
  <script src="<?= e(preg_match('#^https?://#', $src) ? $src : url($src) . '?v=' . (@filemtime(__DIR__ . '/../' . $src) ?: 1)) ?>"></script>
<?php endforeach ?>
</body>
</html>
<?php
}

function nn_breadcrumb_ld(array $items): array
{
    $list = [];
    foreach ($items as $i => [$label, $path]) {
        $el = ['@type' => 'ListItem', 'position' => $i + 1, 'name' => $label];
        if ($path !== null) $el['item'] = abs_url($path);
        $list[] = $el;
    }
    return ['@context' => 'https://schema.org', '@type' => 'BreadcrumbList', 'itemListElement' => $list];
}

function nn_breadcrumb_html(array $items): string
{
    $out = '<nav class="crumbs" aria-label="Breadcrumb"><ol>';
    $last = count($items) - 1;
    foreach ($items as $i => [$label, $path]) {
        $out .= $i === $last || $path === null
            ? '<li aria-current="page">' . e($label) . '</li>'
            : '<li><a href="' . e(url($path)) . '">' . e($label) . '</a></li>';
    }
    return $out . '</ol></nav>';
}

function nn_tile(string $name, ?string $style = null, bool $quick = false): string
{
    $glyph = $style ? nn_svg($name, $style, ' aria-hidden="true"') : '';
    $q = $quick ? '<div class="quick"><button type="button" data-act="copy" title="Copy SVG" aria-label="Copy ' . e($name) . ' SVG">'
        . nn_svg('copy', 'regular', ' aria-hidden="true"') . '</button><button type="button" data-act="dl" title="Download SVG" aria-label="Download ' . e($name) . ' SVG">'
        . nn_svg('download', 'regular', ' aria-hidden="true"') . '</button></div>' : '';
    return '<div class="tile" data-name="' . e($name) . '">' . $q
        . '<div class="glyph">' . $glyph . '</div>'
        . '<a class="name" href="' . e(icon_url($name, $style)) . '">' . e($name) . '</a></div>';
}

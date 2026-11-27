<?php
require __DIR__ . '/inc/bootstrap.php';

$st = (string)($_GET['style'] ?? '');
if (!nn_valid_style($st)) nn_not_found();

$label = nn_style_label($st);
[$heading, $intro, $uses] = nn_style_info($st);
$notes = nn_style_notes();
$count = count(nn_icons());
$cats = nn_categories();

nn_header([
    'title' => "Free $label Icons – " . number_format($count) . " SVG & PNG $label Icons | " . SITE_NAME,
    'description' => number_format($count) . " free " . strtolower($label) . " icons. Download SVG or PNG in any colour and size, or use them in React. Free for commercial use.",
    'canonical' => 'style/' . $st,
    'image' => 'og/style/' . $st . '.png',
    'image_alt' => "$label icons from " . SITE_NAME,
    'jsonld' => [
        nn_breadcrumb_ld([['Icons', ''], ['Styles', 'styles'], ["$label icons", 'style/' . $st]]),
        [
            '@context' => 'https://schema.org',
            '@type' => 'CollectionPage',
            'name' => "$label icons",
            'url' => abs_url('style/' . $st),
            'description' => $intro,
            'isPartOf' => ['@type' => 'WebSite', 'name' => SITE_NAME, 'url' => abs_url()],
            'numberOfItems' => $count,
        ],
    ],
    'body_class' => 'page-style',
    'nav' => 'styles',
]);
?>
<main id="main" class="wrap cat-page">
  <?= nn_breadcrumb_html([['Icons', ''], ['Styles', 'styles'], ["$label icons", null]]) ?>
  <header class="cat-head">
    <h1>Free <?= e(strtolower($label)) ?> icons</h1>
    <p class="lead-l"><?= e($intro) ?> <?= number_format($count) ?> icons, free for personal and commercial use under CC BY 4.0.</p>
  </header>
  <nav class="style-hero-row" aria-label="Other styles">
    <?php foreach (nn_styles() as $s): ?>
      <a href="<?= e(url('style/' . $s)) ?>"<?= $s === $st ? ' aria-current="page"' : '' ?>><?= e(nn_style_label($s)) ?></a>
    <?php endforeach ?>
  </nav>

  <section class="prose">
    <h2>When to use <?= e(strtolower($label)) ?> icons</h2>
    <p><?= e($notes[$st] ?? '') ?></p>
    <?php if ($uses): ?>
      <ul class="ticks"><?php foreach ($uses as $u): ?><li><?= e(ucfirst($u)) ?></li><?php endforeach ?></ul>
    <?php endif ?>
    <p>Every icon below opens its own page where you can pick a colour and background, then download it as an SVG or as a PNG from 16 to 2048 pixels. In React, import it from <code><?= e(PACKAGE_NAME) ?>/<?= e($st) ?></code>.</p>
  </section>

  <?php foreach ($cats as $c): ?>
    <section class="cat-block" id="<?= e($c['slug']) ?>">
      <h2><a href="<?= e(category_url($c['slug'])) ?>"><?= e($c['name']) ?></a> <small><?= count($c['icons']) ?> <?= e(strtolower($label)) ?> icons</small></h2>
      <div class="img-grid">
        <?php foreach ($c['icons'] as $n): $lab = nn_label($n); ?>
          <a class="img-tile" href="<?= e(icon_url($n, $st)) ?>"><img src="<?= e(svg_url($n, $st)) ?>" alt="<?= e("$lab icon, " . strtolower($label) . ' style') ?>" width="28" height="28" loading="lazy" decoding="async"><span><?= e($n) ?></span></a>
        <?php endforeach ?>
      </div>
    </section>
  <?php endforeach ?>
</main>
<?php nn_footer();

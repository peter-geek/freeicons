<?php
require __DIR__ . '/inc/bootstrap.php';

$cats = nn_categories();
nn_header([
    'title' => 'Icon Categories – Browse ' . number_format(count(nn_icons())) . ' Free Icons | ' . SITE_NAME,
    'description' => 'Browse ' . count($cats) . ' categories of free, original SVG icons: ' . implode(', ', array_slice(array_column($cats, 'name'), 0, 6)) . ' and more.',
    'canonical' => 'categories',
    'jsonld' => [nn_breadcrumb_ld([['Icons', ''], ['Categories', 'categories']])],
    'nav' => 'categories',
]);
?>
<main id="main" class="wrap cat-page">
  <?= nn_breadcrumb_html([['Icons', ''], ['Categories', null]]) ?>
  <header class="cat-head">
    <h1>Icon categories</h1>
    <p class="lead-l"><?= number_format(count(nn_icons())) ?> icons in <?= count($cats) ?> categories.</p>
  </header>
  <div class="cat-cards">
    <?php foreach ($cats as $c): [$intro] = nn_category_info($c['name']); ?>
      <a class="cat-card" href="<?= e(category_url($c['slug'])) ?>">
        <span class="cat-glyphs"><?php foreach (array_slice($c['icons'], 0, 5) as $n) echo '<span class="g">' . nn_svg($n, DEFAULT_STYLE, ' aria-hidden="true"') . '</span>'; ?></span>
        <strong><?= e($c['name']) ?></strong>
        <small><?= count($c['icons']) ?> icons</small>
        <span class="cat-intro"><?= e($intro) ?></span>
      </a>
    <?php endforeach ?>
  </div>
</main>
<?php nn_footer();

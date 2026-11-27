<?php
require __DIR__ . '/inc/bootstrap.php';

$slug = (string)($_GET['slug'] ?? '');
$cats = nn_categories();
$c = $cats[$slug] ?? null;
if (!$c) nn_not_found();

$styles = nn_styles();
$style = nn_valid_style($_GET['style'] ?? null) ? $_GET['style'] : DEFAULT_STYLE;
[$intro, $uses] = nn_category_info($c['name']);
$n = count($c['icons']);
$sample = implode(', ', array_map('nn_label', array_slice($c['icons'], 0, 6)));

nn_header([
    'title' => "{$c['name']} Icons – $n Free SVG & PNG Icons | " . SITE_NAME,
    'description' => "$n free {$c['name']} icons in " . count($styles) . " styles, including $sample. Download SVG or PNG in any colour and size.",
    'canonical' => 'category/' . $slug,
    'image' => 'og/category/' . $slug . '.png',
    'image_alt' => $c['name'] . ' icons from ' . SITE_NAME,
    'jsonld' => [
        nn_breadcrumb_ld([['Icons', ''], [$c['name'], 'category/' . $slug]]),
        [
            '@context' => 'https://schema.org',
            '@type' => 'CollectionPage',
            'name' => $c['name'] . ' icons',
            'url' => abs_url('category/' . $slug),
            'description' => $intro,
            'mainEntity' => [
                '@type' => 'ItemList',
                'numberOfItems' => $n,
                'itemListElement' => array_map(fn($i, $name) => ['@type' => 'ListItem', 'position' => $i + 1, 'url' => abs_url('icon/' . $name), 'name' => nn_label($name) . ' icon'],
                    array_keys($c['icons']), $c['icons']),
            ],
        ],
    ],
    'body_class' => 'page-category',
    'nav' => 'categories',
]);
?>
<main id="main" class="wrap cat-page">
  <?= nn_breadcrumb_html([['Icons', ''], [$c['name'], null]]) ?>
  <header class="cat-head">
    <h1><?= e($c['name']) ?> icons</h1>
    <p class="lead-l"><?= e($intro) ?> <?= $n ?> icons, each in <?= count($styles) ?> styles. Typical uses: <?= e(implode(', ', $uses)) ?>.</p>
  </header>
  <div class="styles" role="tablist" aria-label="Style">
    <?php foreach ($styles as $s): ?>
      <a role="tab" href="<?= e(category_url($slug) . ($s === DEFAULT_STYLE ? '' : '?style=' . $s)) ?>" aria-selected="<?= $s === $style ? 'true' : 'false' ?>"<?= $s !== DEFAULT_STYLE ? ' rel="nofollow"' : '' ?>><?= e(nn_style_label($s)) ?></a>
    <?php endforeach ?>
  </div>
  <div class="grid cat-grid">
    <?php foreach ($c['icons'] as $name) echo nn_tile($name, $style); ?>
  </div>
  <h2 class="h3">Other categories</h2>
  <nav class="cats">
    <?php foreach ($cats as $o): if ($o['slug'] === $slug) continue; ?>
      <a href="<?= e(category_url($o['slug'])) ?>"><?= e($o['name']) ?> <small><?= count($o['icons']) ?></small></a>
    <?php endforeach ?>
  </nav>
</main>
<?php nn_footer();

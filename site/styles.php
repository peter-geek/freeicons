<?php
require __DIR__ . '/inc/bootstrap.php';

$styles = nn_styles();
$count = count(nn_icons());
$sample = ['house', 'bell', 'heart', 'gear', 'user', 'star'];

nn_header([
    'title' => 'Icon Styles – ' . count($styles) . ' Styles from Hairline to Solid & Duotone | ' . SITE_NAME,
    'description' => 'Every ' . SITE_NAME . ' icon comes in ' . count($styles) . ' styles, from hairline and thin to bold, solid and duotone. Compare them and pick the right weight.',
    'canonical' => 'styles',
    'jsonld' => [nn_breadcrumb_ld([['Icons', ''], ['Styles', 'styles']])],
    'nav' => 'styles',
]);
?>
<main id="main" class="wrap cat-page">
  <?= nn_breadcrumb_html([['Icons', ''], ['Styles', null]]) ?>
  <header class="cat-head">
    <h1>Icon styles</h1>
    <p class="lead-l">All <?= number_format($count) ?> icons come in <?= count($styles) ?> styles, from hairline outlines to solid glyphs and two-tone duotone. Pick a style to see every icon in it.</p>
  </header>
  <div class="style-cards">
    <?php foreach ($styles as $st): [$heading, $intro] = nn_style_info($st); ?>
      <a class="style-card-l" href="<?= e(url('style/' . $st)) ?>">
        <span class="row"><?php foreach ($sample as $n) echo '<span class="g"><img src="' . e(svg_url($n, $st)) . '" alt="' . e(nn_label($n) . ' icon, ' . nn_style_label($st) . ' style') . '" width="26" height="26" loading="lazy" decoding="async"></span>'; ?></span>
        <strong><?= e($heading) ?></strong>
        <p><?= e($intro) ?></p>
      </a>
    <?php endforeach ?>
  </div>
</main>
<?php nn_footer();

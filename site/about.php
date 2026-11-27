<?php
require __DIR__ . '/inc/bootstrap.php';

$count = count(nn_icons());
$styles = nn_styles();
$cats = nn_categories();

nn_header([
    'title' => 'About ' . SITE_NAME . ' – A Free, AI-Generated Icon Library | ' . SITE_NAME,
    'description' => 'Who makes ' . SITE_NAME . ', how the ' . number_format($count) . ' icons are drawn, and why they are free: an AI-generated icon library shared as a gift to developers and designers.',
    'canonical' => 'about',
    'jsonld' => [
        nn_breadcrumb_ld([['Icons', ''], ['About', 'about']]),
        [
            '@context' => 'https://schema.org',
            '@type' => 'AboutPage',
            'name' => 'About ' . SITE_NAME,
            'url' => abs_url('about'),
            'description' => GIFT_NOTE,
            'mainEntity' => ['@type' => 'Organization', 'name' => SITE_NAME, 'url' => abs_url(), 'logo' => abs_url('assets/icon-512.png'),
                'sameAs' => ['https://github.com/peter-geek/freeicons', 'https://www.npmjs.com/package/' . PACKAGE_NAME]],
        ],
    ],
    'nav' => 'about',
]);
?>
<main id="main" class="wrap cat-page">
  <?= nn_breadcrumb_html([['Icons', ''], ['About', null]]) ?>
  <header class="cat-head">
    <h1>About <?= e(SITE_NAME) ?></h1>
    <p class="lead-l"><?= e(GIFT_NOTE) ?> <strong><?= e(GIFT_QUOTE) ?></strong></p>
  </header>
  <section class="prose">
    <h2>What it is</h2>
    <p><?= e(SITE_NAME) ?> is a library of <?= number_format($count) ?> icons, each drawn in <?= count($styles) ?> styles: <?= e(nn_style_list()) ?>. That makes <?= number_format($count * count($styles)) ?> SVG files across <?= count($cats) ?> categories, from interface controls and arrows to food, animals, sports and people.</p>
    <p>Every icon has its own page where you can choose a colour and a background and download it as an SVG or as a PNG at any size. Developers can install the <a href="<?= e(url('react')) ?>"><?= e(PACKAGE_NAME) ?></a> package and use the icons as React components.</p>

    <h2>How the icons are made</h2>
    <p>The icons are AI-generated: each one is described as simple vector geometry (lines, circles, curves and cut-outs) on a 24 by 24 grid, then rendered automatically into all <?= count($styles) ?> styles. The thin, regular and bold styles change only the stroke weight, the solid style fills the shapes, and the duotone styles add a 40% tint of the same colour.</p>
    <p>Every icon is original artwork drawn for this library. No icon is copied from another icon set. Each one is checked at several sizes and weights, and redrawn when it does not read clearly at 24 pixels. Brand logos are deliberately not included.</p>

    <h2>Why it is free</h2>
    <p><?= e(SITE_NAME) ?> is hosted by an individual as a way of giving back to the developer community and to designers. There is no paid plan, no account and no tracking of downloads. The icons are free for personal and commercial use under the <a href="<?= e(url('license')) ?>">CC BY 4.0 licence</a>, and the code is MIT licensed.</p>

    <h2>Open source</h2>
    <p>Everything is on GitHub at <a href="https://github.com/peter-geek/freeicons">github.com/peter-geek/freeicons</a>: the icon drawings, the generator, this website and the React package. Suggestions, bug reports and new icons are welcome there as issues and pull requests.</p>
  </section>
</main>
<?php nn_footer();

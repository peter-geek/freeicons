<?php
require __DIR__ . '/inc/bootstrap.php';

header('Content-Type: application/xml; charset=utf-8');
$built = date('Y-m-d', nn_index()['built'] ?? time());
$pageMod = function (string $file) use ($built): string {
    $t = @filemtime(__DIR__ . '/' . $file);
    return $t ? max($built, date('Y-m-d', $t)) : $built;
};
echo '<?xml version="1.0" encoding="UTF-8"?>', "\n";
echo '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">', "\n";

$u = function (string $path, string $prio, string $mod, array $images = []) {
    echo '  <url><loc>', e(abs_url($path)), '</loc><lastmod>', $mod, '</lastmod><priority>', $prio, '</priority>';
    foreach ($images as $img) echo '<image:image><image:loc>', e($img), '</image:loc></image:image>';
    echo "</url>\n";
};
$u('', '1.0', $pageMod('index.php'), [abs_url('og/site.png')]);
$u('categories', '0.7', $pageMod('categories.php'));
$u('styles', '0.7', $pageMod('styles.php'));
$u('react', '0.8', $pageMod('react.php'));
$u('about', '0.5', $pageMod('about.php'));
$u('license', '0.5', $pageMod('license.php'));
foreach (nn_styles() as $st) $u('style/' . $st, '0.8', $pageMod('style.php'), [abs_url('og/style/' . $st . '.png')]);
foreach (nn_categories() as $c) $u('category/' . $c['slug'], '0.8', $pageMod('category.php'), [abs_url('og/category/' . $c['slug'] . '.png')]);
$iconMod = $pageMod('icon.php');
foreach (nn_icons() as $name => $i) {
    $imgs = array_map(fn($st) => abs_url("svg/$st/$name.svg"), array_keys($i['stats']));
    $imgs[] = abs_url('og/icon/' . $name . '.png');
    $u('icon/' . $name, '0.6', $iconMod, $imgs);
}
echo "</urlset>\n";

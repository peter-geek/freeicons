<?php
require __DIR__ . '/inc/bootstrap.php';

header('Content-Type: application/xml; charset=utf-8');
$built = date('Y-m-d', nn_index()['built'] ?? time());
echo '<?xml version="1.0" encoding="UTF-8"?>', "\n";
echo '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">', "\n";

$u = function (string $path, string $prio, array $images = []) use ($built) {
    echo '  <url><loc>', e(abs_url($path)), '</loc><lastmod>', $built, '</lastmod><priority>', $prio, '</priority>';
    foreach ($images as $img) echo '<image:image><image:loc>', e($img), '</image:loc></image:image>';
    echo "</url>\n";
};
$u('', '1.0');
$u('categories', '0.7');
foreach (nn_categories() as $c) $u('category/' . $c['slug'], '0.8');
foreach (nn_icons() as $name => $i) $u('icon/' . $name, '0.6', [abs_url('svg/' . DEFAULT_STYLE . "/$name.svg")]);
echo "</urlset>\n";

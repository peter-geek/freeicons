<?php
require __DIR__ . '/inc/bootstrap.php';
require __DIR__ . '/inc/raster.php';

$kind = (string)($_GET['kind'] ?? 'site');
$key = (string)($_GET['key'] ?? '');
if (!preg_match('/^[a-z0-9-]*$/', $key)) nn_not_found();

$glyph = null;
if ($kind === 'icon') {
    if (!nn_icon($key)) nn_not_found();
    $glyph = nn_glyph($key, DEFAULT_STYLE);
    $title = nn_label($key) . ' icon';
    $subtitle = 'Free SVG & PNG in ' . count(nn_styles()) . ' styles';
} elseif ($kind === 'category') {
    $c = nn_categories()[$key] ?? null;
    if (!$c) nn_not_found();
    $featured = ['animals' => 'paw', 'food-and-drink' => 'utensils', 'health-and-medical' => 'stethoscope', 'sports-and-games' => 'futbol-ball',
        'users-and-people' => 'user', 'weather-and-nature' => 'cloud-sun', 'symbols' => 'yin-yang', 'maps-and-travel' => 'location-dot',
        'home-and-living' => 'house-chimney', 'commerce-and-money' => 'cart-shopping', 'communication' => 'comment', 'files-and-folders' => 'folder',
        'interface' => 'gear', 'media' => 'play', 'security' => 'lock', 'text-and-editing' => 'pen', 'time-and-calendar' => 'calendar',
        'devices-and-hardware' => 'laptop', 'development' => 'code', 'charts-and-data' => 'chart-pie', 'arrows-and-navigation' => 'arrow-right',
        'alerts-and-status' => 'circle-check', 'accessibility' => 'universal-access', 'design-and-shapes' => 'palette', 'education-and-office' => 'graduation-cap',
        'letters-and-numbers' => 'a', 'objects-and-misc' => 'lightbulb', 'tools-and-construction' => 'wrench'];
    $pick = $featured[$key] ?? '';
    $glyph = nn_glyph(nn_icon($pick) ? $pick : $c['icons'][0], DEFAULT_STYLE);
    $title = $c['name'];
    $subtitle = count($c['icons']) . ' free icons in ' . count(nn_styles()) . ' styles';
} elseif ($kind === 'style') {
    if (!nn_valid_style($key)) nn_not_found();
    $glyph = nn_glyph('house', $key);
    $title = nn_style_label($key) . ' icons';
    $subtitle = number_format(count(nn_icons())) . ' free SVG & PNG icons';
} else {
    $kind = 'site';
    $key = 'site';
    $glyph = nn_glyph('gift', 'duotone');
    $title = number_format(count(nn_icons())) . ' free icons';
    $subtitle = count(nn_styles()) . ' styles · SVG & PNG · React';
}

$dir = CACHE_DIR . '/og';
@mkdir($dir, 0775, true);
$file = $dir . '/' . $kind . '-' . ($key ?: 'site') . '-' . substr(nn_source_signature(), 0, 8) . '.png';
if (!is_file($file)) file_put_contents($file, nn_og_png($glyph, $title, $subtitle));

header('Content-Type: image/png');
header('Cache-Control: public, max-age=604800');
header('X-Content-Type-Options: nosniff');
readfile($file);

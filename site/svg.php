<?php
require __DIR__ . '/inc/bootstrap.php';

$name = (string)($_GET['name'] ?? '');
$style = (string)($_GET['style'] ?? '');
$g = nn_glyph($name, $style);
if (!$g) {
    http_response_code(404);
    header('Content-Type: text/plain');
    exit('Not found');
}
$fill = 'currentColor';
if (isset($_GET['color']) && preg_match('/^#?([0-9a-f]{3}|[0-9a-f]{6})$/i', (string)$_GET['color'], $m)) $fill = '#' . strtolower($m[1]);

$svg = nn_svg_from_glyph($g, '', $fill) . "\n";
$etag = '"' . md5($svg) . '"';
header('Content-Type: image/svg+xml; charset=utf-8');
header('Cache-Control: public, max-age=86400');
header('Access-Control-Allow-Origin: *');
header('X-Content-Type-Options: nosniff');
header('ETag: ' . $etag);
if (($_SERVER['HTTP_IF_NONE_MATCH'] ?? '') === $etag) { http_response_code(304); exit; }
echo $svg;

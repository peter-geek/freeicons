<?php
declare(strict_types=1);

require __DIR__ . '/config.php';
require __DIR__ . '/data.php';
require __DIR__ . '/content.php';
require __DIR__ . '/layout.php';

function nn_base(): string
{
    static $b = null;
    if ($b !== null) return $b;
    if (SITE_URL !== '') return $b = (string)(parse_url(SITE_URL, PHP_URL_PATH) ?: '/');
    $dir = str_replace('\\', '/', dirname($_SERVER['SCRIPT_NAME'] ?? '/'));
    return $b = rtrim($dir, '/') . '/';
}

function nn_site_url(): string
{
    if (SITE_URL !== '') return rtrim(SITE_URL, '/') . '/';
    $https = ($_SERVER['HTTPS'] ?? '') === 'on' || ($_SERVER['HTTP_X_FORWARDED_PROTO'] ?? '') === 'https';
    $host = preg_replace('/[^A-Za-z0-9.\-:\[\]]/', '', $_SERVER['HTTP_HOST'] ?? 'localhost');
    return ($https ? 'https' : 'http') . '://' . $host . nn_base();
}

function url(string $path = ''): string { return nn_base() . ltrim($path, '/'); }
function abs_url(string $path = ''): string { return nn_site_url() . ltrim($path, '/'); }
function icon_url(string $name, ?string $style = null): string
{
    return url('icon/' . $name) . ($style && $style !== DEFAULT_STYLE ? '?style=' . $style : '');
}
function category_url(string $slug): string { return url('category/' . $slug); }
function svg_url(string $name, string $style): string { return url("svg/$style/$name.svg"); }

function e(?string $s): string { return htmlspecialchars((string)$s, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8'); }

function nn_json_ld(array $data): string
{
    return '<script type="application/ld+json">' .
        json_encode($data, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE | JSON_HEX_TAG) . "</script>\n";
}

function nn_not_found(): never
{
    http_response_code(404);
    require __DIR__ . '/../404.php';
    exit;
}

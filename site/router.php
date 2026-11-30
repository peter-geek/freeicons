<?php
$path = parse_url($_SERVER['REQUEST_URI'], PHP_URL_PATH);
if (preg_match('#^/(icon|category|style)/[a-z0-9-]+/$#', $path) || preg_match('#^/(categories|styles|about|license|react)/$#', $path)) {
    header('Location: ' . rtrim($path, '/'), true, 301);
    return true;
}
$routes = [
    '#^/(cache|inc|content|storage)(/|$)#' => null,
    '#^/style/([a-z-]+)$#' => ['style.php', ['style']],
    '#^/styles$#' => ['styles.php', []],
    '#^/about$#' => ['about.php', []],
    '#^/license$#' => ['license.php', []],
    '#^/react$#' => ['react.php', []],
    '#^/llms\.txt$#' => ['llms.php', []],
    '#^/api/(hit|stats)$#' => ['api.php', ['a']],
    '#^/([A-Za-z0-9-]{8,128})\.txt$#' => ['indexnow.php', ['key']],
    '#^/og/(icon|category|style)/([a-z0-9-]+)\.png$#' => ['og.php', ['kind', 'key']],
    '#^/og/(site)\.png$#' => ['og.php', ['kind']],
    '#^/icon/([a-z0-9-]+)/?$#' => ['icon.php', ['name']],
    '#^/category/([a-z0-9-]+)/?$#' => ['category.php', ['slug']],
    '#^/categories/?$#' => ['categories.php', []],
    '#^/svg/([a-z-]+)/([a-z0-9-]+)\.svg$#' => ['svg.php', ['style', 'name']],
    '#^/sitemap\.xml$#' => ['sitemap.php', []],
    '#^/robots\.txt$#' => ['robots.php', []],
];
foreach ($routes as $re => $to) {
    if ($path === '/sitemap.xml' && is_file(__DIR__ . '/sitemap.xml')) return false;
    if (!preg_match($re, $path, $m)) continue;
    if ($to === null) { http_response_code(403); exit('Forbidden'); }
    [$file, $keys] = $to;
    foreach ($keys as $i => $k) $_GET[$k] = $m[$i + 1];
    $_SERVER['SCRIPT_NAME'] = '/' . $file;
    require __DIR__ . '/' . $file;
    return true;
}
if ($path === '/' || is_file(__DIR__ . $path)) {
    if (str_ends_with($path, '.php') || $path === '/') {
        $_SERVER['SCRIPT_NAME'] = $path === '/' ? '/index.php' : $path;
        require __DIR__ . ($path === '/' ? '/index.php' : $path);
        return true;
    }
    return false;
}
$_SERVER['SCRIPT_NAME'] = '/404.php';
require __DIR__ . '/404.php';
return true;

<?php
const DATA_DIR = __DIR__ . '/../data';
const CACHE_DIR = __DIR__ . '/../cache';

const CATALOG_CSV = __DIR__ . '/../../catalog/icon-catalog.csv';

function nn_source_files(): array
{
    $files = glob(DATA_DIR . '/*.js') ?: [];
    if (is_file(CATALOG_CSV)) $files[] = CATALOG_CSV;
    sort($files);
    return $files;
}

function nn_source_signature(): string
{
    $sig = [];
    foreach (nn_source_files() as $f) $sig[] = basename($f) . ':' . filemtime($f) . ':' . filesize($f);
    return md5(implode('|', $sig));
}

function nn_decode_js(string $file): array
{
    $s = file_get_contents($file);
    $start = strpos($s, ']={');
    $start = $start !== false ? $start + 2 : strpos($s, '=') + 1;
    $json = rtrim(substr($s, $start), " ;\r\n\t");
    $data = json_decode($json, true, 512, JSON_BIGINT_AS_STRING);
    if (!is_array($data)) throw new RuntimeException('Could not parse ' . basename($file));
    return $data;
}

function nn_read_aliases(): array
{
    $out = [];
    if (!is_file(CATALOG_CSV) || !($fh = fopen(CATALOG_CSV, 'r'))) return $out;
    $head = fgetcsv($fh);
    while (($row = fgetcsv($fh)) !== false) {
        if (count($row) !== count($head)) continue;
        $r = array_combine($head, $row);
        $al = trim($r['aliases'] ?? '');
        if ($al !== '') $out[$r['name']] = preg_split('/[\s,;]+/', $al);
    }
    fclose($fh);
    return $out;
}

function nn_rebuild_cache(string $sig): void
{
    @mkdir(CACHE_DIR . '/g', 0775, true);
    $lock = fopen(CACHE_DIR . '/.lock', 'c');
    flock($lock, LOCK_EX);

    if (@file_get_contents(CACHE_DIR . '/.signature') === $sig) { flock($lock, LOCK_UN); return; }

    @ini_set('memory_limit', '512M');
    $idx = nn_decode_js(DATA_DIR . '/index.js');
    $styles = $idx['styles'];
    $aliases = nn_read_aliases();
    $icons = [];
    foreach ($idx['icons'] as $i) {
        $icons[$i['name']] = ['category' => $i['category'], 'aliases' => $aliases[$i['name']] ?? [], 'stats' => []];
    }
    foreach ($styles as $st) {
        $file = DATA_DIR . "/$st.js";
        if (!is_file($file)) continue;
        $dir = CACHE_DIR . "/g/$st";
        @mkdir($dir, 0775, true);
        $glyphs = nn_decode_js($file);
        foreach ($glyphs as $name => $g) {
            if (!isset($icons[$name])) continue;
            file_put_contents("$dir/$name.json", json_encode($g, JSON_UNESCAPED_SLASHES));
            $icons[$name]['stats'][$st] = [
                'w' => $g['w'], 'h' => $g['h'], 'paths' => count($g['p']),
                'bytes' => strlen(nn_svg_from_glyph($g)) + 1,
            ];
        }
        unset($glyphs);
    }
    $index = ['styles' => $styles, 'icons' => $icons, 'built' => time()];
    $tmp = CACHE_DIR . '/index.php.tmp';
    file_put_contents($tmp, '<?php return ' . var_export($index, true) . ";\n");
    rename($tmp, CACHE_DIR . '/index.php');
    file_put_contents(CACHE_DIR . '/.signature', $sig);
    if (function_exists('opcache_invalidate')) @opcache_invalidate(CACHE_DIR . '/index.php', true);
    flock($lock, LOCK_UN);
}

function nn_index(): array
{
    static $index = null;
    if ($index !== null) return $index;
    $sig = nn_source_signature();
    if (@file_get_contents(CACHE_DIR . '/.signature') !== $sig || !is_file(CACHE_DIR . '/index.php')) {
        nn_rebuild_cache($sig);
    }
    return $index = require CACHE_DIR . '/index.php';
}

function nn_styles(): array { return nn_index()['styles']; }
function nn_icons(): array { return nn_index()['icons']; }
function nn_icon(string $name): ?array { return nn_icons()[$name] ?? null; }
function nn_valid_style(?string $st): bool { return $st !== null && in_array($st, nn_styles(), true); }

function nn_glyph(string $name, string $style): ?array
{
    if (!preg_match('/^[a-z0-9-]+$/', $name) || !nn_valid_style($style)) return null;
    $f = CACHE_DIR . "/g/$style/$name.json";
    if (!is_file($f)) { nn_index(); if (!is_file($f)) return null; }
    return json_decode(file_get_contents($f), true);
}

function nn_svg_from_glyph(array $g, string $attrs = '', string $fill = 'currentColor'): string
{
    $paths = '';
    foreach ($g['p'] as [$d, $op]) {
        if ($d === '') continue;
        $paths .= $op < 1
            ? '<path fill="' . $fill . '" opacity="' . $op . '" d="' . $d . '"/>'
            : '<path fill="' . $fill . '" d="' . $d . '"/>';
    }
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ' . $g['w'] . ' ' . $g['h'] . '"' . $attrs . '>' . $paths . '</svg>';
}

function nn_svg(string $name, string $style, string $attrs = ''): string
{
    $g = nn_glyph($name, $style);
    return $g ? nn_svg_from_glyph($g, $attrs) : '';
}

function nn_label(string $name): string
{
    if (strlen($name) === 1 && ctype_alnum($name)) return (ctype_digit($name) ? 'Number ' : 'Letter ') . strtoupper($name);
    $words = explode('-', $name);
    $map = ['xmark' => 'X-mark', 'id' => 'ID', 'api' => 'API', 'usb' => 'USB', 'sms' => 'SMS', 'nfc' => 'NFC', 'pdf' => 'PDF',
        'csv' => 'CSV', 'json' => 'JSON', 'tv' => 'TV', 'sd' => 'SD', 'sim' => 'SIM', 'hdmi' => 'HDMI', 'qr' => 'QR', 'otp' => 'OTP',
        'rss' => 'RSS', 'ol' => 'OL', 'ul' => 'UL', 'git' => 'Git', 'wifi' => 'Wi-Fi', 'qrcode' => 'QR code', 'a' => 'A', 'z' => 'Z', 'i' => 'I'];
    $out = [];
    foreach ($words as $i => $w) $out[] = $map[$w] ?? ($i === 0 ? ucfirst($w) : $w);
    return implode(' ', $out);
}

function nn_style_label(string $st): string
{
    return ucfirst(str_replace('-', ' ', $st));
}

function nn_style_list(): string
{
    $s = array_map(fn($x) => str_replace('-', ' ', $x), nn_styles());
    return implode(', ', array_slice($s, 0, -1)) . ' and ' . end($s);
}

function nn_slug(string $s): string
{
    return trim(preg_replace('/[^a-z0-9]+/', '-', strtolower(str_replace('&', 'and', $s))), '-');
}

function nn_categories(): array
{
    static $cats = null;
    if ($cats !== null) return $cats;
    $cats = [];
    foreach (nn_icons() as $name => $i) {
        $slug = nn_slug($i['category']);
        $cats[$slug] ??= ['name' => $i['category'], 'slug' => $slug, 'icons' => []];
        $cats[$slug]['icons'][] = $name;
    }
    uasort($cats, fn($a, $b) => strcmp($a['name'], $b['name']));
    return $cats;
}

function nn_pascal(string $name): string
{
    if (strlen($name) === 1 && ctype_alnum($name)) return (ctype_digit($name) ? 'Number' : 'Letter') . strtoupper($name);
    return str_replace(' ', '', ucwords(str_replace('-', ' ', $name)));
}

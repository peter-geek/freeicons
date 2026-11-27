<?php

const OG_FONTS = [
    '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',
    '/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf',
    '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf',
    'C:/Windows/Fonts/segoeuib.ttf',
    'C:/Windows/Fonts/arialbd.ttf',
];

function nn_og_font(): ?string
{
    foreach (OG_FONTS as $f) if (is_file($f)) return $f;
    return null;
}

function nn_hex_rgb(string $hex): array
{
    $hex = ltrim($hex, '#');
    return [hexdec(substr($hex, 0, 2)), hexdec(substr($hex, 2, 2)), hexdec(substr($hex, 4, 2))];
}

function nn_path_rings(string $d): array
{
    $rings = [];
    foreach (preg_split('/(?=M)/', $d, -1, PREG_SPLIT_NO_EMPTY) as $sub) {
        preg_match_all('/-?(?:\d+\.?\d*|\.\d+)/', $sub, $m);
        $n = array_map('floatval', $m[0]);
        if (count($n) < 6) continue;
        $x = $n[0];
        $y = $n[1];
        $pts = [[$x, $y]];
        for ($i = 2; $i + 1 < count($n); $i += 2) {
            $x += $n[$i];
            $y += $n[$i + 1];
            $pts[] = [$x, $y];
        }
        $area = 0;
        $c = count($pts);
        for ($i = 0; $i < $c; $i++) {
            [$x1, $y1] = $pts[$i];
            [$x2, $y2] = $pts[($i + 1) % $c];
            $area += $x1 * $y2 - $x2 * $y1;
        }
        $rings[] = ['pts' => $pts, 'area' => $area / 2];
    }
    return $rings;
}

function nn_draw_glyph($im, array $g, float $ox, float $oy, float $scale, array $fg, array $bg): void
{
    foreach ($g['p'] as [$d, $op]) {
        $col = $op < 1
            ? [(int)round($bg[0] + ($fg[0] - $bg[0]) * $op), (int)round($bg[1] + ($fg[1] - $bg[1]) * $op), (int)round($bg[2] + ($fg[2] - $bg[2]) * $op)]
            : $fg;
        $fill = imagecolorallocate($im, ...$col);
        $hole = imagecolorallocate($im, ...$bg);
        $groups = [];
        foreach (nn_path_rings($d) as $r) {
            if ($r['area'] > 0 || !$groups) $groups[] = ['outer' => $r, 'holes' => []];
            else $groups[count($groups) - 1]['holes'][] = $r;
        }
        usort($groups, fn($a, $b) => abs($b['outer']['area']) <=> abs($a['outer']['area']));
        foreach ($groups as $grp) {
            foreach (array_merge([[$grp['outer'], $fill]], array_map(fn($h) => [$h, $hole], $grp['holes'])) as [$ring, $color]) {
                $flat = [];
                foreach ($ring['pts'] as [$x, $y]) {
                    $flat[] = (int)round($ox + $x * $scale);
                    $flat[] = (int)round($oy + $y * $scale);
                }
                if (count($flat) >= 6) imagefilledpolygon($im, $flat, $color);
            }
        }
    }
}

function nn_render_icon_png(array $g, int $size, string $fgHex, string $bgHex, float $pad = 0.14): string
{
    $ss = 4;
    $big = $size * $ss;
    $im = imagecreatetruecolor($big, $big);
    $bg = nn_hex_rgb($bgHex);
    $fg = nn_hex_rgb($fgHex);
    imagefill($im, 0, 0, imagecolorallocate($im, ...$bg));
    $box = $big * (1 - 2 * $pad);
    $scale = $box / max($g['w'], $g['h']);
    nn_draw_glyph($im, $g, ($big - $g['w'] * $scale) / 2, ($big - $g['h'] * $scale) / 2, $scale, $fg, $bg);
    $out = imagecreatetruecolor($size, $size);
    imagecopyresampled($out, $im, 0, 0, 0, 0, $size, $size, $big, $big);
    ob_start();
    imagepng($out, null, 9);
    return (string)ob_get_clean();
}

function nn_og_png(?array $glyph, string $title, string $subtitle): string
{
    $w = 1200;
    $h = 630;
    $ss = 2;
    $im = imagecreatetruecolor($w * $ss, $h * $ss);
    $bg = [255, 247, 240];
    $accent = [194, 65, 12];
    $ink = [17, 24, 39];
    $muted = [107, 114, 128];
    imagefill($im, 0, 0, imagecolorallocate($im, ...$bg));
    $card = imagecolorallocate($im, 255, 255, 255);
    $border = imagecolorallocate($im, 254, 215, 170);
    $cx = 110 * $ss;
    $cy = 115 * $ss;
    $cs = 400 * $ss;
    imagefilledrectangle($im, $cx, $cy, $cx + $cs, $cy + $cs, $border);
    imagefilledrectangle($im, $cx + 4 * $ss, $cy + 4 * $ss, $cx + $cs - 4 * $ss, $cy + $cs - 4 * $ss, $card);
    if ($glyph) {
        $box = 280 * $ss;
        $scale = $box / max($glyph['w'], $glyph['h']);
        nn_draw_glyph($im, $glyph, $cx + ($cs - $glyph['w'] * $scale) / 2, $cy + ($cs - $glyph['h'] * $scale) / 2, $scale, $accent, [255, 255, 255]);
    }
    $font = nn_og_font();
    if ($font) {
        $tx = 580 * $ss;
        $title = mb_strimwidth($title, 0, 34, '…');
        $fs = mb_strlen($title) > 18 ? 46 : 60;
        imagettftext($im, $fs * $ss, 0, $tx, 300 * $ss, imagecolorallocate($im, ...$ink), $font, $title);
        imagettftext($im, 26 * $ss, 0, $tx, 360 * $ss, imagecolorallocate($im, ...$muted), $font, $subtitle);
        imagettftext($im, 30 * $ss, 0, $tx, 500 * $ss, imagecolorallocate($im, ...$accent), $font, SITE_NAME);
    }
    $out = imagecreatetruecolor($w, $h);
    imagecopyresampled($out, $im, 0, 0, 0, 0, $w, $h, $w * $ss, $h * $ss);
    ob_start();
    imagepng($out, null, 9);
    return (string)ob_get_clean();
}

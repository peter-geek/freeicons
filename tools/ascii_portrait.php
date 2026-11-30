<?php
[$self, $src, $outHtml, $cols, $preview] = $argv + [null, null, null, 124, null];
if (!$src || !$outHtml) {
    fwrite(STDERR, "usage: php ascii_portrait.php <image> <out.html> [columns] [preview.png]\n");
    exit(1);
}
$im = imagecreatefromstring((string)file_get_contents($src));
$W = imagesx($im);
$H = imagesy($im);
$x0 = (int)($W * 0.22); $x1 = (int)($W * 0.84);
$y0 = (int)($H * 0.09); $y1 = (int)($H * 0.74);
$cols = (int)$cols;
$cw = ($x1 - $x0) / $cols;
$ch = $cw * 2.0;
$rows = (int)floor(($y1 - $y0) / $ch);
$ramp = ' :+*#%&8B@M';
$lum = [];
$rgb = [];
for ($r = 0; $r < $rows; $r++) {
    for ($c = 0; $c < $cols; $c++) {
        $sum = 0; $n = 0; $bg = 0; $sr = $sg = $sb = 0;
        for ($sy = 0; $sy < 4; $sy++) for ($sx = 0; $sx < 3; $sx++) {
            $px = min($W - 1, (int)($x0 + ($c + ($sx + .5) / 3) * $cw));
            $py = min($H - 1, (int)($y0 + ($r + ($sy + .5) / 4) * $ch));
            $p = imagecolorat($im, $px, $py);
            $R = ($p >> 16) & 255; $G = ($p >> 8) & 255; $B = $p & 255;
            if ($B > 195 && $B >= $G && $G >= $R - 4 && $B - $R > 4 && $R > 150) $bg++;
            $sum += (0.2126 * $R + 0.7152 * $G + 0.0722 * $B) / 255;
            $sr += $R; $sg += $G; $sb += $B;
            $n++;
        }
        $lum[$r][$c] = $bg >= 8 ? null : $sum / $n;
        $rgb[$r][$c] = [$sr / $n, $sg / $n, $sb / $n];
    }
}
$sharp = [];
foreach ($lum as $r => $row) foreach ($row as $c => $v) {
    if ($v === null) { $sharp[$r][$c] = null; continue; }
    $s = 0; $k = 0; $edge = false;
    for ($dy = -1; $dy <= 1; $dy++) for ($dx = -1; $dx <= 1; $dx++) {
        $w = $lum[$r + $dy][$c + $dx] ?? null;
        if ($w === null) $edge = true; else { $s += $w; $k++; }
    }
    $sharp[$r][$c] = $edge ? $v : $v + 0.8 * ($v - $s / $k);
}
$vals = [];
foreach ($sharp as $row) foreach ($row as $v) if ($v !== null) $vals[] = $v;
sort($vals);
$lo = $vals[(int)(count($vals) * 0.03)];
$hi = $vals[(int)(count($vals) * 0.99)];
$rad = (int)max(3, round($cols / 14));
$tone = [];
foreach ($sharp as $r => $row) foreach ($row as $c => $v) {
    if ($v === null) { $tone[$r][$c] = null; continue; }
    $s = 0; $s2 = 0; $k = 0;
    for ($dy = -$rad; $dy <= $rad; $dy++) for ($dx = -$rad; $dx <= $rad; $dx++) {
        $w = $sharp[$r + $dy][$c + $dx] ?? null;
        if ($w !== null) { $s += $w; $s2 += $w * $w; $k++; }
    }
    $m = $s / $k;
    $sd = sqrt(max(1e-6, $s2 / $k - $m * $m));
    $local = 0.5 + ($v - $m) / (4 * max($sd, 0.04));
    $global = ($v - $lo) / max(1e-6, $hi - $lo);
    $tone[$r][$c] = max(0, min(1, pow(max(0, 0.8 * $global + 0.2 * $local), 0.75)));
}
$grid = [];
foreach ($tone as $r => $row) foreach ($row as $c => $v) {
    if ($v === null) { $grid[$r][$c] = null; continue; }
    $t = $tone[$r][$c];
    $i = 1 + (int)round($t * (strlen($ramp) - 2));
    $grid[$r][$c] = [$ramp[$i], (string)min(9, (int)floor($t * 10))];
}
while ($grid && !array_filter($grid[0])) array_shift($grid);
while ($grid && !array_filter(end($grid))) array_pop($grid);
$minC = $cols; $maxC = 0;
foreach ($grid as $row) foreach ($row as $c => $cell) if ($cell) { $minC = min($minC, $c); $maxC = max($maxC, $c); }
$html = '';
$plain = [];
foreach ($grid as $row) {
    $line = ''; $txt = ''; $cur = null; $buf = '';
    for ($c = $minC; $c <= $maxC; $c++) {
        $cell = $row[$c] ?? null;
        $col = $cell ? $cell[1] : null;
        $chr = $cell ? $cell[0] : ' ';
        $txt .= $chr;
        if ($col !== $cur) {
            if ($buf !== '') $line .= $cur ? '<span class="o' . $cur . '">' . htmlspecialchars($buf) . '</span>' : $buf;
            $buf = ''; $cur = $col;
        }
        $buf .= $chr;
    }
    if ($buf !== '' && $cur) $line .= '<span class="o' . $cur . '">' . htmlspecialchars($buf) . '</span>';
    $html .= rtrim($line) . "\n";
    $plain[] = rtrim($txt);
}
file_put_contents($outHtml, $html);
echo count($grid), ' rows, ', $maxC - $minC + 1, ' columns, ', strlen($html), " bytes\n";
if ($preview) {
    $font = 'C:/Windows/Fonts/consolab.ttf';
    $fw = 6; $fh = 11;
    $img = imagecreatetruecolor(($maxC - $minC + 3) * $fw, (count($grid) + 2) * $fh);
    imagefill($img, 0, 0, imagecolorallocate($img, 15, 19, 30));
    foreach ($grid as $r => $row) for ($c = $minC; $c <= $maxC; $c++) {
        $cell = $row[$c] ?? null;
        if (!$cell) continue;
        $a = 0.16 + 0.84 * ((int)$cell[1] + 0.5) / 10;
        $col = imagecolorallocate($img, (int)(15 + (255 - 15) * $a), (int)(19 + (255 - 19) * $a), (int)(30 + (255 - 30) * $a));
        imagettftext($img, 7.5, 0, ($c - $minC + 1) * $fw, ($r + 2) * $fh - 3, $col, $font, $cell[0]);
    }
    imagepng($img, $preview);
}

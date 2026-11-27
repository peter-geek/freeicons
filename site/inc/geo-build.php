<?php
if (PHP_SAPI !== 'cli') exit(1);
[$self, $csv, $outDir] = $argv + [null, null, null];
if (!$csv || !$outDir) {
    fwrite(STDERR, "usage: php geo-build.php <dbip-country-lite.csv[.gz]> <out-dir>\n");
    exit(1);
}
$fh = str_ends_with($csv, '.gz') ? gzopen($csv, 'rb') : fopen($csv, 'rb');
if (!$fh) exit(1);
$v4 = [];
$v6 = [];
while (($line = fgets($fh)) !== false) {
    $p = str_getcsv(trim($line));
    if (count($p) < 3) continue;
    $a = @inet_pton($p[0]);
    $b = @inet_pton($p[1]);
    $cc = strtoupper(substr($p[2], 0, 2));
    if ($a === false || $b === false || strlen($a) !== strlen($b) || !preg_match('/^[A-Z]{2}$/', $cc)) continue;
    if (strlen($a) === 4) $v4[] = $a . $b . $cc;
    else $v6[] = $a . $b . $cc;
}
fclose($fh);
sort($v4, SORT_STRING);
sort($v6, SORT_STRING);
@mkdir($outDir, 0755, true);
file_put_contents($outDir . '/geo4.bin', implode('', $v4));
file_put_contents($outDir . '/geo6.bin', implode('', $v6));
echo count($v4), ' IPv4 and ', count($v6), " IPv6 ranges\n";

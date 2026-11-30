<?php
if (PHP_SAPI !== 'cli') exit(1);
require __DIR__ . '/config.php';
require __DIR__ . '/geo.php';
[$self, $csv, $outDir] = $argv + [null, null, GEO_DIR];
if (!$csv) {
    @unlink(GEO_DIR . '/.attempt');
    @touch(GEO_DIR . '/geo4.bin', 0);
    nn_geo_maintain();
    clearstatcache();
    echo nn_geo_ready() ? "geo database ready in " . GEO_DIR . "\n" : "geo database download failed, see the PHP error log\n";
    exit(nn_geo_ready() ? 0 : 1);
}
@mkdir($outDir, 0755, true);
$counts = nn_geo_build($csv, $outDir);
if (!$counts) exit(1);
echo $counts[0], ' IPv4 and ', $counts[1], " IPv6 ranges\n";

<?php
const NN_GEO_MAX_AGE = 35 * 86400;
const NN_GEO_RETRY = 6 * 3600;

function nn_geo_ready(): bool
{
    return is_file(GEO_DIR . '/geo4.bin') && filesize(GEO_DIR . '/geo4.bin') > 0;
}

function nn_geo_stale(): bool
{
    return !nn_geo_ready() || time() - (int)filemtime(GEO_DIR . '/geo4.bin') > NN_GEO_MAX_AGE;
}

function nn_geo_maintain(): void
{
    if (!nn_geo_stale()) return;
    if (!is_dir(GEO_DIR) && !@mkdir(GEO_DIR, 0775, true) && !is_dir(GEO_DIR)) return;
    $mark = GEO_DIR . '/.attempt';
    if (is_file($mark) && time() - (int)filemtime($mark) < NN_GEO_RETRY) return;
    $lock = @fopen(GEO_DIR . '/.lock', 'c');
    if (!$lock || !flock($lock, LOCK_EX | LOCK_NB)) return;
    try {
        clearstatcache();
        if (!nn_geo_stale()) return;
        @touch($mark);
        @set_time_limit(300);
        ignore_user_abort(true);
        $gz = GEO_DIR . '/download.csv.gz';
        $ok = false;
        foreach ([0, 1] as $back) {
            $month = date('Y-m', strtotime("first day of -$back month"));
            if (nn_geo_download("https://download.db-ip.com/free/dbip-country-lite-$month.csv.gz", $gz)) {
                $ok = true;
                break;
            }
        }
        if (!$ok) {
            error_log('freeicons geo: could not download the DB-IP country database');
            return;
        }
        $counts = nn_geo_build($gz, GEO_DIR);
        if ($counts) error_log("freeicons geo: built {$counts[0]} IPv4 and {$counts[1]} IPv6 ranges");
    } catch (Throwable $e) {
        error_log('freeicons geo: ' . $e->getMessage());
    } finally {
        @unlink(GEO_DIR . '/download.csv.gz');
        flock($lock, LOCK_UN);
        fclose($lock);
    }
}

function nn_geo_download(string $url, string $dest): bool
{
    $out = @fopen($dest, 'wb');
    if (!$out) return false;
    $ok = false;
    if (function_exists('curl_init')) {
        $ch = curl_init($url);
        curl_setopt_array($ch, [CURLOPT_FILE => $out, CURLOPT_FOLLOWLOCATION => true, CURLOPT_CONNECTTIMEOUT => 15, CURLOPT_TIMEOUT => 180, CURLOPT_FAILONERROR => true, CURLOPT_USERAGENT => 'freeicons-geo/1.0']);
        $ok = curl_exec($ch) && curl_getinfo($ch, CURLINFO_RESPONSE_CODE) === 200;
        curl_close($ch);
    } elseif (ini_get('allow_url_fopen')) {
        $ctx = stream_context_create(['http' => ['timeout' => 180, 'user_agent' => 'freeicons-geo/1.0', 'ignore_errors' => false]]);
        $in = @fopen($url, 'rb', false, $ctx);
        if ($in) {
            $ok = stream_copy_to_stream($in, $out) > 0;
            fclose($in);
        }
    }
    fclose($out);
    return $ok && filesize($dest) > 1024;
}

function nn_geo_build(string $csv, string $outDir): ?array
{
    $fh = str_ends_with($csv, '.gz') ? gzopen($csv, 'rb') : fopen($csv, 'rb');
    if (!$fh) return null;
    $tmp4 = $outDir . '/geo4.bin.tmp';
    $tmp6 = $outDir . '/geo6.bin.tmp';
    $o4 = fopen($tmp4, 'wb');
    $o6 = fopen($tmp6, 'wb');
    $n4 = $n6 = 0;
    $last4 = $last6 = '';
    $sorted = true;
    while (($line = fgets($fh)) !== false) {
        $p = str_getcsv(trim($line));
        if (count($p) < 3) continue;
        $a = @inet_pton($p[0]);
        $b = @inet_pton($p[1]);
        $cc = strtoupper(substr($p[2], 0, 2));
        if ($a === false || $b === false || strlen($a) !== strlen($b) || !preg_match('/^[A-Z]{2}$/', $cc)) continue;
        if (strlen($a) === 4) {
            if (strcmp($a, $last4) < 0) $sorted = false;
            $last4 = $a;
            fwrite($o4, $a . $b . $cc);
            $n4++;
        } else {
            if (strcmp($a, $last6) < 0) $sorted = false;
            $last6 = $a;
            fwrite($o6, $a . $b . $cc);
            $n6++;
        }
    }
    fclose($fh);
    fclose($o4);
    fclose($o6);
    if ($n4 === 0) {
        @unlink($tmp4);
        @unlink($tmp6);
        return null;
    }
    if (!$sorted) {
        nn_geo_sort_file($tmp4, 10);
        nn_geo_sort_file($tmp6, 34);
    }
    rename($tmp6, $outDir . '/geo6.bin');
    rename($tmp4, $outDir . '/geo4.bin');
    return [$n4, $n6];
}

function nn_geo_sort_file(string $file, int $rec): void
{
    $rows = str_split((string)file_get_contents($file), $rec);
    sort($rows, SORT_STRING);
    file_put_contents($file, implode('', $rows));
}

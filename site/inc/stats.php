<?php
const NN_VISIT_GAP = 1800;
const NN_BOT_UA = '/bot|crawl|spider|slurp|fetch|preview|scan|monitor|headless|lighthouse|pingdom|curl|wget|python|java\/|go-http|axios|node-fetch|facebookexternalhit|embedly|whatsapp|telegram|discord|skype/i';

function nn_db(): PDO
{
    static $db = null;
    if ($db) return $db;
    if (!is_dir(STORE_DIR)) {
        @mkdir(STORE_DIR, 0775, true);
        @file_put_contents(STORE_DIR . '/.htaccess', "Require all denied\n");
    }
    $db = new PDO('sqlite:' . STORE_DIR . '/visits.sqlite', null, null, [PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION, PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC]);
    $db->exec('PRAGMA journal_mode = WAL');
    $db->exec('PRAGMA synchronous = NORMAL');
    $db->exec('PRAGMA busy_timeout = 3000');
    $db->exec('CREATE TABLE IF NOT EXISTS visitors (id TEXT PRIMARY KEY, first_ts INTEGER NOT NULL, last_ts INTEGER NOT NULL, last_visit INTEGER, visits INTEGER NOT NULL DEFAULT 0, country TEXT NOT NULL DEFAULT "")');
    $db->exec('CREATE TABLE IF NOT EXISTS visits (id INTEGER PRIMARY KEY, ts INTEGER NOT NULL, visitor TEXT NOT NULL, is_new INTEGER NOT NULL, country TEXT NOT NULL DEFAULT "", views INTEGER NOT NULL DEFAULT 1, landing TEXT NOT NULL DEFAULT "")');
    $db->exec('CREATE INDEX IF NOT EXISTS visits_ts ON visits (ts)');
    return $db;
}

function nn_client_ip(): string
{
    $ip = (string)($_SERVER['REMOTE_ADDR'] ?? '');
    if (nn_public_ip($ip)) return $ip;
    $cands = [$_SERVER['HTTP_CF_CONNECTING_IP'] ?? '', $_SERVER['HTTP_TRUE_CLIENT_IP'] ?? '', $_SERVER['HTTP_X_REAL_IP'] ?? ''];
    foreach (explode(',', (string)($_SERVER['HTTP_X_FORWARDED_FOR'] ?? '')) as $c) $cands[] = $c;
    if (preg_match_all('/for="?\[?([0-9a-fA-F:.]+)/i', (string)($_SERVER['HTTP_FORWARDED'] ?? ''), $m)) array_push($cands, ...$m[1]);
    foreach ($cands as $cand) {
        $cand = trim((string)$cand);
        if (preg_match('/^(\d+\.\d+\.\d+\.\d+):\d+$/', $cand, $mm)) $cand = $mm[1];
        if (nn_public_ip($cand)) return $cand;
    }
    return $ip;
}

function nn_public_ip(string $ip): bool
{
    return (bool)filter_var($ip, FILTER_VALIDATE_IP, FILTER_FLAG_NO_PRIV_RANGE | FILTER_FLAG_NO_RES_RANGE);
}

function nn_geo_lookup(string $ip): string
{
    $bin = @inet_pton($ip);
    if ($bin === false) return '';
    if (strlen($bin) === 16 && substr($bin, 0, 12) === "\0\0\0\0\0\0\0\0\0\0\xff\xff") $bin = substr($bin, 12);
    $v4 = strlen($bin) === 4;
    $file = GEO_DIR . ($v4 ? '/geo4.bin' : '/geo6.bin');
    $w = $v4 ? 4 : 16;
    $rec = $w * 2 + 2;
    $fh = @fopen($file, 'rb');
    if (!$fh) return '';
    $n = intdiv((int)filesize($file), $rec);
    $lo = 0;
    $hi = $n - 1;
    $cc = '';
    while ($lo <= $hi) {
        $mid = intdiv($lo + $hi, 2);
        fseek($fh, $mid * $rec);
        $r = fread($fh, $rec);
        $start = substr($r, 0, $w);
        $end = substr($r, $w, $w);
        if (strcmp($bin, $start) < 0) $hi = $mid - 1;
        elseif (strcmp($bin, $end) > 0) $lo = $mid + 1;
        else { $cc = substr($r, $w * 2, 2); break; }
    }
    fclose($fh);
    return preg_match('/^[A-Z]{2}$/', $cc) && $cc !== 'ZZ' ? $cc : '';
}

function nn_visitor_country(): string
{
    $cf = strtoupper((string)($_SERVER['HTTP_CF_IPCOUNTRY'] ?? ''));
    if (preg_match('/^[A-Z]{2}$/', $cf) && !in_array($cf, ['XX', 'T1'], true)) return $cf;
    return nn_geo_lookup(nn_client_ip());
}

function nn_same_origin(): bool
{
    $src = (string)($_SERVER['HTTP_ORIGIN'] ?? $_SERVER['HTTP_REFERER'] ?? '');
    $host = (string)parse_url($src, PHP_URL_HOST);
    $self = (string)parse_url('http://' . ($_SERVER['HTTP_HOST'] ?? ''), PHP_URL_HOST);
    return $host !== '' && strcasecmp($host, $self) === 0;
}

function nn_record_hit(string $path): void
{
    $ua = (string)($_SERVER['HTTP_USER_AGENT'] ?? '');
    if ($ua === '' || preg_match(NN_BOT_UA, $ua) || !nn_same_origin()) return;
    $id = (string)($_COOKIE['fi_v'] ?? '');
    if (!preg_match('/^[a-f0-9]{32}$/', $id)) $id = bin2hex(random_bytes(16));
    $secure = str_starts_with(nn_site_url(), 'https://');
    setcookie('fi_v', $id, ['expires' => time() + 63072000, 'path' => nn_base(), 'secure' => $secure, 'httponly' => true, 'samesite' => 'Lax']);
    $now = time();
    $path = substr(preg_replace('/[^\x20-\x7e]/', '', $path), 0, 200);
    $db = nn_db();
    $db->beginTransaction();
    try {
        $st = $db->prepare('SELECT last_ts, last_visit, country FROM visitors WHERE id = ?');
        $st->execute([$id]);
        $v = $st->fetch();
        if ($v && $now - (int)$v['last_ts'] < NN_VISIT_GAP && $v['last_visit']) {
            $db->prepare('UPDATE visits SET views = views + 1 WHERE id = ?')->execute([$v['last_visit']]);
            $db->prepare('UPDATE visitors SET last_ts = ? WHERE id = ?')->execute([$now, $id]);
        } else {
            $country = nn_visitor_country() ?: ($v['country'] ?? '');
            $db->prepare('INSERT INTO visits (ts, visitor, is_new, country, landing) VALUES (?, ?, ?, ?, ?)')->execute([$now, $id, $v ? 0 : 1, $country, $path]);
            $visit = (int)$db->lastInsertId();
            if ($v) $db->prepare('UPDATE visitors SET last_ts = ?, last_visit = ?, visits = visits + 1, country = ? WHERE id = ?')->execute([$now, $visit, $country, $id]);
            else $db->prepare('INSERT INTO visitors (id, first_ts, last_ts, last_visit, visits, country) VALUES (?, ?, ?, ?, 1, ?)')->execute([$id, $now, $now, $visit, $country]);
        }
        $db->commit();
    } catch (Throwable $e) {
        $db->rollBack();
        throw $e;
    }
}

function nn_stats(int $from, int $to, int $offsetMin): array
{
    $db = nn_db();
    $off = max(-840, min(840, $offsetMin)) * 60;
    $span = $to - $from;
    $unit = $span <= 3 * 86400 ? 3600 : 86400;
    $q = $db->prepare('SELECT COUNT(*) visits, COALESCE(SUM(is_new), 0) new, COALESCE(SUM(views), 0) views, COUNT(DISTINCT visitor) people, COUNT(DISTINCT NULLIF(country, "")) countries FROM visits WHERE ts >= ? AND ts < ?');
    $q->execute([$from, $to]);
    $tot = array_map('intval', $q->fetch());
    $q = $db->prepare("SELECT (ts + $off) / $unit b, SUM(is_new) n, COUNT(*) - SUM(is_new) r, SUM(views) v FROM visits WHERE ts >= ? AND ts < ? GROUP BY b ORDER BY b");
    $q->execute([$from, $to]);
    $series = array_map(fn($r) => [(int)$r['b'], (int)$r['n'], (int)$r['r'], (int)$r['v']], $q->fetchAll());
    $q = $db->prepare('SELECT country c, COUNT(*) visits, SUM(is_new) new, SUM(views) views FROM visits WHERE ts >= ? AND ts < ? GROUP BY country ORDER BY visits DESC, country');
    $q->execute([$from, $to]);
    $countries = array_map(fn($r) => [$r['c'], (int)$r['visits'], (int)$r['new'], (int)$r['views']], $q->fetchAll());
    $all = $db->query('SELECT MIN(ts) first, COUNT(*) visits FROM visits')->fetch();
    return [
        'from' => $from, 'to' => $to, 'unit' => $unit === 3600 ? 'hour' : 'day', 'offset' => $off / 60,
        'totals' => ['visits' => $tot['visits'], 'new' => $tot['new'], 'returning' => $tot['visits'] - $tot['new'], 'views' => $tot['views'], 'people' => $tot['people'], 'countries' => $tot['countries']],
        'series' => $series,
        'countries' => $countries,
        'first' => $all['first'] !== null ? (int)$all['first'] : null,
        'allVisits' => (int)$all['visits'],
    ];
}

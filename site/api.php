<?php
require __DIR__ . '/inc/bootstrap.php';
require __DIR__ . '/inc/stats.php';
require __DIR__ . '/inc/geo.php';

header('X-Robots-Tag: noindex');
$action = (string)($_GET['a'] ?? '');

try {
    if ($action === 'hit' && ($_SERVER['REQUEST_METHOD'] ?? '') === 'POST') {
        $body = json_decode((string)file_get_contents('php://input', false, null, 0, 2048), true);
        if (!nn_geo_ready()) nn_geo_maintain();
        nn_record_hit(is_array($body) ? (string)($body['p'] ?? '') : '');
        nn_geo_maintain();
        header('Cache-Control: no-store');
        http_response_code(204);
        exit;
    }
    if ($action === 'stats') {
        $now = time();
        $to = min((int)($_GET['to'] ?? $now + 1), $now + 86400);
        $from = max(0, (int)($_GET['from'] ?? $to - 30 * 86400));
        if ($from >= $to) $from = $to - 86400;
        $data = nn_stats($from, $to, (int)($_GET['tz'] ?? 0));
        header('Content-Type: application/json; charset=utf-8');
        header('Cache-Control: no-store');
        echo json_encode($data, JSON_UNESCAPED_SLASHES);
        exit;
    }
    http_response_code(404);
    header('Content-Type: application/json; charset=utf-8');
    echo '{"error":"not found"}';
} catch (Throwable $e) {
    error_log('freeicons api: ' . $e->getMessage());
    http_response_code(503);
    header('Content-Type: application/json; charset=utf-8');
    echo '{"error":"unavailable"}';
}

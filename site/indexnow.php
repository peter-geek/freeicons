<?php
require __DIR__ . '/inc/bootstrap.php';

$key = (string)($_GET['key'] ?? '');
if (INDEXNOW_KEY === '' || !hash_equals(INDEXNOW_KEY, $key)) nn_not_found();
header('Content-Type: text/plain; charset=utf-8');
echo INDEXNOW_KEY;

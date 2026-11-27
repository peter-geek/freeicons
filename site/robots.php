<?php
require __DIR__ . '/inc/bootstrap.php';
header('Content-Type: text/plain; charset=utf-8');
echo "User-agent: *\n";
echo "Disallow: " . nn_base() . "cache/\n";
echo "Disallow: " . nn_base() . "inc/\n";
echo "Disallow: " . nn_base() . "api/\n\n";
echo "Sitemap: " . abs_url('sitemap.xml') . "\n";

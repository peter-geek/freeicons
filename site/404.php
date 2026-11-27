<?php
if (!function_exists('nn_header')) require __DIR__ . '/inc/bootstrap.php';
if (!headers_sent()) http_response_code(404);

nn_header(['title' => 'Page not found | ' . SITE_NAME, 'description' => 'That page does not exist.', 'canonical' => '', 'noindex' => true]);
?>
<main id="main" class="wrap notfound">
  <div class="nf-glyph"><?= nn_svg('magnifying-glass', 'duotone', ' aria-hidden="true"') ?></div>
  <h1>We couldn't find that page</h1>
  <p>The icon may have been renamed. Try searching for it:</p>
  <form action="<?= e(url()) ?>" method="get" class="nf-search">
    <input type="search" name="q" placeholder="Search icons…" aria-label="Search icons" autofocus>
    <button class="btn primary" type="submit">Search</button>
  </form>
  <p><a href="<?= e(url()) ?>">← Back to all icons</a></p>
</main>
<?php nn_footer();

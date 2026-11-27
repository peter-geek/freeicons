<?php
require __DIR__ . '/inc/bootstrap.php';

nn_header([
    'title' => 'Licence – Free for Commercial Use (CC BY 4.0) | ' . SITE_NAME,
    'description' => 'How you can use ' . SITE_NAME . ' icons: free for personal and commercial projects under CC BY 4.0, with simple ways to give credit. The code is MIT licensed.',
    'canonical' => 'license',
    'jsonld' => [
        nn_breadcrumb_ld([['Icons', ''], ['Licence', 'license']]),
        [
            '@context' => 'https://schema.org',
            '@type' => 'WebPage',
            'name' => SITE_NAME . ' licence',
            'url' => abs_url('license'),
            'license' => SITE_LICENSE_URL,
        ],
    ],
    'nav' => 'license',
]);
?>
<main id="main" class="wrap cat-page">
  <?= nn_breadcrumb_html([['Icons', ''], ['Licence', null]]) ?>
  <header class="cat-head">
    <h1>Licence</h1>
    <p class="lead-l">The icons are free for personal and commercial use under <a href="<?= e(SITE_LICENSE_URL) ?>">Creative Commons Attribution 4.0 (CC BY 4.0)</a>. The code, including the React package, is MIT licensed.</p>
  </header>
  <section class="prose">
    <h2>What you can do</h2>
    <ul class="ticks">
      <li>Use the icons in websites, apps, software, games, documents, presentations, print and merchandise</li>
      <li>Use them in commercial work and client projects</li>
      <li>Change their colour, size, shape and style, and combine them with other artwork</li>
      <li>Share and redistribute them, including inside your own products and templates</li>
    </ul>

    <h2>What we ask in return</h2>
    <p>Give credit to <?= e(SITE_NAME) ?> somewhere sensible, as the CC BY 4.0 licence asks. A short line is enough, and it does not need to sit next to the icons themselves.</p>
    <pre class="code-block"><code>Icons by freeicons – <?= e(abs_url()) ?></code></pre>
    <p>Good places for the credit: your website footer or about page, the credits screen of an app, a README file, or the colophon of a document. In HTML:</p>
    <pre class="code-block"><code>&lt;a href="<?= e(abs_url()) ?>"&gt;Icons by freeicons&lt;/a&gt;</code></pre>

    <h2>What is not allowed</h2>
    <ul class="ticks">
      <li>Claiming you drew the icons, or selling them as a standalone icon pack</li>
      <li>Implying that <?= e(SITE_NAME) ?> endorses your product</li>
    </ul>

    <h2>Code</h2>
    <p>The website, build tools and the <a href="<?= e(url('react')) ?>"><?= e(PACKAGE_NAME) ?></a> component code are released under the MIT License. The full texts of both licences are in the <a href="https://github.com/peter-geek/freeicons/blob/main/LICENSE">LICENSE file on GitHub</a>.</p>
  </section>
</main>
<?php nn_footer();

<?php
require __DIR__ . '/inc/bootstrap.php';

$count = count(nn_icons());
$styles = nn_styles();
$pkg = PACKAGE_NAME;

nn_header([
    'title' => 'React Icons – ' . number_format($count) . ' Free Icon Components in ' . count($styles) . ' Styles | ' . SITE_NAME,
    'description' => 'Free React icons: ' . number_format($count) . ' tree-shakeable icon components in ' . count($styles) . ' styles, with TypeScript types. Install ' . $pkg . ' from npm.',
    'canonical' => 'react',
    'jsonld' => [
        nn_breadcrumb_ld([['Icons', ''], ['React', 'react']]),
        [
            '@context' => 'https://schema.org',
            '@type' => 'SoftwareSourceCode',
            'name' => $pkg,
            'description' => number_format($count) . ' free icons in ' . count($styles) . ' styles as tree-shakeable React components.',
            'codeRepository' => 'https://github.com/peter-geek/freeicons',
            'programmingLanguage' => ['JavaScript', 'TypeScript'],
            'runtimePlatform' => 'React',
            'license' => 'https://opensource.org/licenses/MIT',
            'url' => abs_url('react'),
        ],
    ],
    'nav' => 'react',
]);
?>
<main id="main" class="wrap cat-page">
  <?= nn_breadcrumb_html([['Icons', ''], ['React', null]]) ?>
  <header class="cat-head">
    <h1>React icons</h1>
    <p class="lead-l"><?= number_format($count) ?> free icons as React components, in <?= count($styles) ?> styles, with TypeScript types. Only the icons you import end up in your bundle.</p>
  </header>
  <section class="prose">
    <h2>Install</h2>
    <pre class="code-block"><code>npm install <?= e($pkg) ?></code></pre>

    <h2>Use</h2>
    <pre class="code-block"><code>import { House, Bell, MagnifyingGlass } from "<?= e($pkg) ?>/regular";

export function Toolbar() {
  return (
    &lt;nav style={{ color: "#c2410c" }}&gt;
      &lt;House /&gt;
      &lt;Bell size={24} /&gt;
      &lt;MagnifyingGlass color="#111827" title="Search" /&gt;
    &lt;/nav&gt;
  );
}</code></pre>
    <p>Icons are 1em by default, so they follow the font size around them, and use <code>currentColor</code>, so they follow the CSS text colour.</p>

    <h2>Props</h2>
    <div class="table-wrap">
      <table class="specs">
        <thead><tr><th>Prop</th><th>Type</th><th>Default</th><th>What it does</th></tr></thead>
        <tbody>
          <tr><td>size</td><td><code>number | string</code></td><td><code>"1em"</code></td><td>Width and height</td></tr>
          <tr><td>color</td><td><code>string</code></td><td><code>"currentColor"</code></td><td>Icon colour</td></tr>
          <tr><td>title</td><td><code>string</code></td><td>none</td><td>Accessible name; without it the icon is hidden from screen readers</td></tr>
          <tr><td>…rest</td><td>SVG props</td><td></td><td><code>className</code>, <code>style</code>, <code>onClick</code> and <code>ref</code> go to the &lt;svg&gt;</td></tr>
        </tbody>
      </table>
    </div>

    <h2>Styles</h2>
    <p>Import from the style you want. Importing from <code><?= e($pkg) ?></code> on its own gives the regular style.</p>
    <div class="table-wrap">
      <table class="specs">
        <thead><tr><th>Style</th><th>Import path</th><th></th></tr></thead>
        <tbody>
          <?php foreach ($styles as $st): ?>
            <tr><td><span class="g"><?= nn_svg('house', $st, ' aria-hidden="true"') ?></span><?= e(nn_style_label($st)) ?></td><td><code><?= e($pkg . '/' . $st) ?></code></td><td><a href="<?= e(url('style/' . $st)) ?>">Browse</a></td></tr>
          <?php endforeach ?>
        </tbody>
      </table>
    </div>

    <h2>Component names</h2>
    <p>Each component is the icon name in PascalCase: <code>arrow-right-from-bracket</code> becomes <code>ArrowRightFromBracket</code>. Single letters and digits are <code>LetterA</code> to <code>LetterZ</code> and <code>Number0</code> to <code>Number9</code>. Every icon page on this site shows the exact import for that icon, and every style module exports <code>iconNames</code>, a list of all names.</p>

    <h2>Licence</h2>
    <p>The component code is MIT licensed and the icon artwork is <a href="<?= e(url('license')) ?>">CC BY 4.0</a>. Source on <a href="https://github.com/peter-geek/freeicons">GitHub</a>, package on <a href="https://www.npmjs.com/package/<?= e($pkg) ?>">npm</a>.</p>
  </section>
</main>
<?php nn_footer();

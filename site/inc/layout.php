<?php
function nn_header(array $m): void
{
    $title = $m['title'] ?? SITE_NAME;
    $desc = $m['description'] ?? SITE_TAGLINE;
    $canonical = abs_url($m['canonical'] ?? '');
    $ogType = $m['og_type'] ?? 'website';
    $styleVer = @filemtime(__DIR__ . '/../styles.css') ?: 1;
    $nav = $m['nav'] ?? '';
    $image = abs_url($m['image'] ?? 'og/site.png');
    $imageAlt = $m['image_alt'] ?? SITE_NAME . ' icon library preview';
    ?><!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title><?= e($title) ?></title>
  <meta name="description" content="<?= e($desc) ?>">
  <link rel="canonical" href="<?= e($canonical) ?>">
<?php if (!empty($m['noindex'])): ?>
  <meta name="robots" content="noindex,follow">
<?php else: ?>
  <meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">
<?php endif ?>
  <meta property="og:site_name" content="<?= e(SITE_NAME) ?>">
  <meta property="og:type" content="<?= e($ogType) ?>">
  <meta property="og:title" content="<?= e($title) ?>">
  <meta property="og:description" content="<?= e($desc) ?>">
  <meta property="og:url" content="<?= e($canonical) ?>">
  <meta property="og:locale" content="en_GB">
  <meta property="og:image" content="<?= e($image) ?>">
  <meta property="og:image:type" content="image/png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="<?= e($imageAlt) ?>">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="<?= e($title) ?>">
  <meta name="twitter:description" content="<?= e($desc) ?>">
  <meta name="twitter:image" content="<?= e($image) ?>">
  <meta name="twitter:image:alt" content="<?= e($imageAlt) ?>">
  <meta name="theme-color" content="#c2410c">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="<?= e(url('styles.css')) ?>?v=<?= $styleVer ?>">
  <link rel="icon" href="<?= e(url('favicon.svg')) ?>" type="image/svg+xml">
  <link rel="icon" href="<?= e(url('assets/favicon-48.png')) ?>" sizes="48x48" type="image/png">
  <link rel="apple-touch-icon" href="<?= e(url('assets/apple-touch-icon.png')) ?>">
  <link rel="manifest" href="<?= e(url('manifest.webmanifest')) ?>">
  <link rel="sitemap" type="application/xml" href="<?= e(url('sitemap.xml')) ?>">
<?php if (GOOGLE_VERIFICATION !== ''): ?>
  <meta name="google-site-verification" content="<?= e(GOOGLE_VERIFICATION) ?>">
<?php endif ?>
<?php if (BING_VERIFICATION !== ''): ?>
  <meta name="msvalidate.01" content="<?= e(BING_VERIFICATION) ?>">
<?php endif ?>
  <script>try{var t=localStorage.getItem('csi:theme');if(t)document.documentElement.setAttribute('data-theme',t)}catch(e){}</script>
<?php foreach (($m['jsonld'] ?? []) as $ld) echo '  ', nn_json_ld($ld); ?>
</head>
<body class="<?= e($m['body_class'] ?? '') ?>" data-base="<?= e(nn_base()) ?>">
  <a class="skip" href="#main">Skip to content</a>
  <header class="topbar">
    <div class="wrap topbar-inner">
      <a class="brand" href="<?= e(url()) ?>">
        <span class="brand-mark"><?= nn_svg('cube', 'solid', ' aria-hidden="true"') ?></span>
        <span class="brand-name"><?= e(SITE_NAME) ?></span>
      </a>
      <nav class="topnav" aria-label="Main">
        <a href="<?= e(url()) ?>#icons"<?= $nav === 'icons' ? ' aria-current="page"' : '' ?>>Icons</a>
        <a href="<?= e(url('categories')) ?>"<?= $nav === 'categories' ? ' aria-current="page"' : '' ?>>Categories</a>
        <a href="<?= e(url('styles')) ?>"<?= $nav === 'styles' ? ' aria-current="page"' : '' ?>>Styles</a>
        <a href="<?= e(url('react')) ?>"<?= $nav === 'react' ? ' aria-current="page"' : '' ?>>React</a>
        <a href="<?= e(url()) ?>#download">Download</a>
        <button class="hire-btn" type="button" data-hire><?= nn_svg('briefcase', 'solid', ' aria-hidden="true"') ?><span>Hire Me</span></button>
        <button class="donate-btn" type="button" data-donate><?= nn_svg('heart', 'solid', ' aria-hidden="true"') ?><span>Donate</span></button>
        <button class="theme-btn" id="themeBtn" type="button" aria-label="Toggle dark mode">
          <span class="i-moon"><?= nn_svg('moon', 'regular', ' aria-hidden="true"') ?></span>
          <span class="i-sun"><?= nn_svg('sun', 'regular', ' aria-hidden="true"') ?></span>
        </button>
      </nav>
    </div>
  </header>
<?php
}

function nn_footer(array $m = []): void
{
    $cats = nn_categories();
    ?>
  <section class="traffic" id="traffic" aria-labelledby="trafficTitle">
    <div class="wrap">
      <div class="traffic-head">
        <div>
          <h2 id="trafficTitle"><?= nn_svg('chart-column', 'duotone', ' aria-hidden="true"') ?>Site traffic</h2>
          <p class="traffic-sub">Last 30 days<span data-t="alltime"></span></p>
        </div>
        <button class="btn sm" type="button" data-stats-open><?= nn_svg('calendar-days', 'regular', ' aria-hidden="true"') ?>Explore any date range</button>
      </div>
      <div class="traffic-grid">
        <div class="kpis" data-t="kpis">
          <div class="kpi"><span>Visits</span><strong>–</strong></div>
          <div class="kpi"><span>New visitors</span><strong>–</strong></div>
          <div class="kpi"><span>Returning visits</span><strong>–</strong></div>
          <div class="kpi"><span>Countries</span><strong>–</strong></div>
        </div>
        <div class="traffic-chart" data-t="chart" role="button" tabindex="0" aria-label="Open the traffic explorer"></div>
        <div class="traffic-countries">
          <h3>Top countries</h3>
          <ol data-t="countries"><li class="muted">Loading…</li></ol>
        </div>
      </div>
      <div class="chart-legend"><span><i class="sw sw-new"></i>New visitors</span><span><i class="sw sw-ret"></i>Returning visits</span><button type="button" class="link-btn" data-stats-open>Open the full explorer</button></div>
    </div>
  </section>
  <footer class="footer">
    <div class="wrap footer-inner">
      <div class="footer-brand">
        <a class="brand" href="<?= e(url()) ?>">
          <span class="brand-mark"><?= nn_svg('cube', 'solid', ' aria-hidden="true"') ?></span>
          <span class="brand-name"><?= e(SITE_NAME) ?></span>
        </a>
        <p><?= number_format(count(nn_icons())) ?> icons in <?= count(nn_styles()) ?> styles. <?= e(SITE_LICENSE_NAME) ?>.</p>
        <p class="footer-links"><a href="<?= e(url('about')) ?>">About</a> · <a href="<?= e(url('license')) ?>">Licence</a> · <a href="<?= e(url('react')) ?>">React</a> · <a href="<?= e(url('styles')) ?>">Styles</a> · <a href="<?= e(url('categories')) ?>">Categories</a> · <a href="https://github.com/peter-geek/freeicons">GitHub</a></p>
        <p class="donate-note"><?= nn_svg('hand-holding-heart', 'duotone', ' aria-hidden="true"') ?><span>Like freeicons? Feel free to donate, every gift keeps it online. <button type="button" class="link-btn" data-donate>Donate</button></span></p>
        <p class="gift-mini"><?= nn_svg('gift', 'duotone', ' aria-hidden="true"') ?><span><?= e(GIFT_NOTE) ?> <strong><?= e(GIFT_QUOTE) ?></strong></span></p>
      </div>
      <nav class="footer-cats" aria-label="Icon categories">
        <?php foreach ($cats as $c): ?>
          <a href="<?= e(category_url($c['slug'])) ?>"><?= e($c['name']) ?> <small><?= count($c['icons']) ?></small></a>
        <?php endforeach ?>
      </nav>
      <nav class="footer-cats footer-styles" aria-label="Icon styles">
        <?php foreach (nn_styles() as $st): ?>
          <a href="<?= e(url('style/' . $st)) ?>"><?= e(nn_style_label($st)) ?> icons</a>
        <?php endforeach ?>
      </nav>
    </div>
  </footer>
  <?php nn_dialogs(); ?>
  <div class="toast" id="toast" role="status" aria-live="polite"></div>
  <script src="<?= e(url('common.js')) ?>?v=<?= @filemtime(__DIR__ . '/../common.js') ?: 1 ?>"></script>
  <script src="<?= e(url('stats.js')) ?>?v=<?= @filemtime(__DIR__ . '/../stats.js') ?: 1 ?>" defer></script>
<?php foreach (($m['scripts'] ?? []) as $src): ?>
  <script src="<?= e(preg_match('#^https?://#', $src) ? $src : url($src) . '?v=' . (@filemtime(__DIR__ . '/../' . $src) ?: 1)) ?>"></script>
<?php endforeach ?>
</body>
</html>
<?php
}

function nn_breadcrumb_ld(array $items): array
{
    $list = [];
    foreach ($items as $i => [$label, $path]) {
        $el = ['@type' => 'ListItem', 'position' => $i + 1, 'name' => $label];
        if ($path !== null) $el['item'] = abs_url($path);
        $list[] = $el;
    }
    return ['@context' => 'https://schema.org', '@type' => 'BreadcrumbList', 'itemListElement' => $list];
}

function nn_breadcrumb_html(array $items): string
{
    $out = '<nav class="crumbs" aria-label="Breadcrumb"><ol>';
    $last = count($items) - 1;
    foreach ($items as $i => [$label, $path]) {
        $out .= $i === $last || $path === null
            ? '<li aria-current="page">' . e($label) . '</li>'
            : '<li><a href="' . e(url($path)) . '">' . e($label) . '</a></li>';
    }
    return $out . '</ol></nav>';
}

function nn_tile(string $name, ?string $style = null, bool $quick = false): string
{
    $glyph = $style ? nn_svg($name, $style, ' aria-hidden="true"') : '';
    $q = $quick ? '<div class="quick"><button type="button" data-act="copy" title="Copy SVG" aria-label="Copy ' . e($name) . ' SVG">'
        . nn_svg('copy', 'regular', ' aria-hidden="true"') . '</button><button type="button" data-act="dl" title="Download SVG" aria-label="Download ' . e($name) . ' SVG">'
        . nn_svg('download', 'regular', ' aria-hidden="true"') . '</button></div>' : '';
    return '<div class="tile" data-name="' . e($name) . '">' . $q
        . '<div class="glyph">' . $glyph . '</div>'
        . '<a class="name" href="' . e(icon_url($name, $style)) . '">' . e($name) . '</a></div>';
}

function nn_dialogs(): void
{
    $digits = preg_replace('/\D/', '', DONATE_WHATSAPP);
    $phone = preg_replace('/^\+(\d{3})(\d{3})(\d{3})(\d{3})$/', '+$1 $2 $3 $4', DONATE_WHATSAPP);
    $wa = 'https://wa.me/' . $digits . '?text=' . rawurlencode("Hi! I'd like to donate to " . SITE_NAME . '.');
    $mail = 'mailto:' . DONATE_EMAIL . '?subject=' . rawurlencode('Donation to ' . SITE_NAME);
    $hireWa = 'https://wa.me/' . $digits . '?text=' . rawurlencode("Hi! I found you through " . SITE_NAME . " and I'd like to hire you for a project.");
    $hireMail = 'mailto:' . DONATE_EMAIL . '?subject=' . rawurlencode('Project inquiry via ' . SITE_NAME);
    $portraitV = @filemtime(dirname(__DIR__) . '/assets/portrait.html') ?: 1;
    ?>
  <dialog class="dlg dlg-hire" id="hireDlg" aria-labelledby="hireTitle">
    <button class="dlg-x" type="button" data-close aria-label="Close"><?= nn_svg('xmark', 'regular', ' aria-hidden="true"') ?></button>
    <div class="hire-grid">
      <figure class="hire-term">
        <div class="hire-term-bar" aria-hidden="true"><i></i><i></i><i></i><span>~/portrait.txt</span></div>
        <pre class="hire-ascii" id="hireAscii" data-src="<?= e(url('assets/portrait.html') . '?v=' . $portraitV) ?>" role="img" aria-label="A portrait of the developer behind <?= e(SITE_NAME) ?>, drawn in ASCII characters"></pre>
      </figure>
      <div class="hire-body">
        <span class="hire-kicker"><?= nn_svg('terminal', 'solid', ' aria-hidden="true"') ?>Available for work</span>
        <h2 id="hireTitle">Hire me</h2>
        <p>I built <?= e(SITE_NAME) ?>: the website, the icon pipeline and the React package. If you need a fast website, a web app or a custom icon set for your product, let's talk.</p>
        <ul class="hire-list">
          <li><?= nn_svg('laptop-code', 'solid', ' aria-hidden="true"') ?>Websites and web apps</li>
          <li><?= nn_svg('code', 'solid', ' aria-hidden="true"') ?>React and PHP development</li>
          <li><?= nn_svg('rocket', 'solid', ' aria-hidden="true"') ?>Icon sets and design systems</li>
        </ul>
        <div class="hire-acts">
          <a class="btn primary" href="<?= e($hireWa) ?>" target="_blank" rel="noopener"><?= nn_svg('comment-dots', 'regular', ' aria-hidden="true"') ?>WhatsApp me</a>
          <a class="btn" href="<?= e($hireMail) ?>"><?= nn_svg('envelope', 'regular', ' aria-hidden="true"') ?>Email me</a>
        </div>
      </div>
    </div>
  </dialog>

  <dialog class="dlg dlg-donate" id="donateDlg" aria-labelledby="donateTitle">
    <button class="dlg-x" type="button" data-close aria-label="Close"><?= nn_svg('xmark', 'regular', ' aria-hidden="true"') ?></button>
    <div class="donate-hero">
      <span class="donate-badge"><?= nn_svg('hand-holding-heart', 'duotone', ' aria-hidden="true"') ?></span>
      <h2 id="donateTitle">Support <?= e(SITE_NAME) ?></h2>
      <p><?= e(SITE_NAME) ?> is free for everyone and it will stay that way. If these icons saved you time, feel free to donate. Any amount helps keep the site online and new icons coming.</p>
    </div>
    <div class="donate-ways">
      <div class="way">
        <span class="way-ic"><?= nn_svg('comment-dots', 'regular', ' aria-hidden="true"') ?></span>
        <div class="way-txt"><span>WhatsApp</span><strong><?= e($phone) ?></strong></div>
        <div class="way-act">
          <a class="btn sm primary" href="<?= e($wa) ?>" target="_blank" rel="noopener">Chat<?= nn_svg('arrow-up-right-from-square', 'regular', ' aria-hidden="true"') ?></a>
          <button class="btn sm icon-only" type="button" data-copy="<?= e($phone) ?>" aria-label="Copy the WhatsApp number"><?= nn_svg('copy', 'regular', ' aria-hidden="true"') ?></button>
        </div>
      </div>
      <div class="way">
        <span class="way-ic"><?= nn_svg('envelope', 'regular', ' aria-hidden="true"') ?></span>
        <div class="way-txt"><span>Email</span><strong><?= e(DONATE_EMAIL) ?></strong></div>
        <div class="way-act">
          <a class="btn sm primary" href="<?= e($mail) ?>">Email<?= nn_svg('arrow-up-right-from-square', 'regular', ' aria-hidden="true"') ?></a>
          <button class="btn sm icon-only" type="button" data-copy="<?= e(DONATE_EMAIL) ?>" aria-label="Copy the email address"><?= nn_svg('copy', 'regular', ' aria-hidden="true"') ?></button>
        </div>
      </div>
    </div>
    <p class="donate-foot"><?= nn_svg('heart', 'solid', ' aria-hidden="true"') ?>Thank you for supporting <?= e(SITE_NAME) ?>.</p>
  </dialog>

  <dialog class="dlg dlg-stats" id="statsDlg" aria-labelledby="statsTitle">
    <div class="sx-head">
      <div>
        <h2 id="statsTitle">Traffic explorer</h2>
        <p class="traffic-sub">Every visit since the site opened, by date and country.</p>
      </div>
      <div class="sx-tools">
        <div class="rp" data-rp>
          <button class="rp-btn" type="button" aria-expanded="false" data-rp-btn><?= nn_svg('calendar', 'regular', ' aria-hidden="true"') ?><span class="rp-label">Last 30 days</span><?= nn_svg('chevron-down', 'regular', ' aria-hidden="true"') ?></button>
          <div class="rp-panel" data-rp-panel hidden>
            <div class="rp-side">
              <div class="rp-cap">Quick ranges</div>
              <div data-rp-presets></div>
              <div class="rp-cap">Open-ended</div>
              <button type="button" class="rp-preset" data-rp-all><span>All time</span><small data-rp-allsince></small></button>
            </div>
            <div class="rp-main">
              <label class="rp-type">
                <?= nn_svg('magnifying-glass', 'regular', ' aria-hidden="true"') ?>
                <input type="text" data-rp-text placeholder="Type a range, like “last 2 weeks”" aria-label="Type a range" autocomplete="off">
                <span class="rp-parsed" data-rp-parsed hidden></span>
              </label>
              <p class="rp-try">Try <button type="button">last month</button><button type="button">since 1 Oct</button><button type="button">last 90 days</button><button type="button">january</button></p>
              <div class="rp-cals">
                <button type="button" class="rp-nav prev" data-rp-prev aria-label="Previous month"><?= nn_svg('chevron-left', 'regular', ' aria-hidden="true"') ?></button>
                <button type="button" class="rp-nav next" data-rp-next aria-label="Next month"><?= nn_svg('chevron-right', 'regular', ' aria-hidden="true"') ?></button>
                <div data-rp-m1></div>
                <div class="rp-m2" data-rp-m2></div>
              </div>
              <div class="rp-foot">
                <span class="rp-hint" data-rp-hint>Pick the first day, then the last.</span>
                <button type="button" class="btn sm" data-rp-cancel>Cancel</button>
                <button type="button" class="btn sm primary" data-rp-apply disabled>Apply</button>
              </div>
            </div>
          </div>
        </div>
        <button class="dlg-x static" type="button" data-close aria-label="Close"><?= nn_svg('xmark', 'regular', ' aria-hidden="true"') ?></button>
      </div>
    </div>
    <div class="sx-body">
      <div class="kpis kpis-5" data-x="kpis"></div>
      <div class="sx-card">
        <div class="sx-card-head">
          <div class="chart-legend"><span><i class="sw sw-new"></i>New visitors</span><span><i class="sw sw-ret"></i>Returning visits</span></div>
          <div class="seg" role="tablist" aria-label="View">
            <button type="button" role="tab" aria-selected="true" data-view="chart">Chart</button>
            <button type="button" role="tab" aria-selected="false" data-view="table">Table</button>
          </div>
        </div>
        <div class="sx-chart" data-x="chart"></div>
        <div class="sx-table table-wrap" data-x="table" hidden></div>
      </div>
      <div class="sx-card">
        <h3>Countries</h3>
        <div class="table-wrap" data-x="countries"></div>
      </div>
      <p class="sx-note">Visits are counted with a random first-party cookie; IP addresses are never stored. A new visit starts after 30 minutes away. Country data: <a href="https://db-ip.com" target="_blank" rel="noopener">IP Geolocation by DB-IP</a>.</p>
    </div>
  </dialog>
<?php
}

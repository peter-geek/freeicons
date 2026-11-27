<?php
require __DIR__ . '/inc/bootstrap.php';

header('Content-Type: text/plain; charset=utf-8');
$count = count(nn_icons());
$styles = nn_styles();

echo '# ', SITE_NAME, "\n\n";
echo '> ', number_format($count), ' free, original icons in ', count($styles), ' styles (', nn_style_list(), '). ',
    'Download any icon as SVG or PNG in any colour and size, or use them as React components. ',
    'Icons are free for personal and commercial use under CC BY 4.0; code is MIT.', "\n\n";
echo GIFT_NOTE, ' ', GIFT_QUOTE, "\n\n";
echo "## Key pages\n\n";
echo '- [All icons](', abs_url(), '): searchable grid of every icon', "\n";
echo '- [Icon styles](', abs_url('styles'), '): the ', count($styles), " styles compared\n";
echo '- [Categories](', abs_url('categories'), '): icons grouped by topic', "\n";
echo '- [React icons](', abs_url('react'), '): install and use ', PACKAGE_NAME, "\n";
echo '- [Licence](', abs_url('license'), '): CC BY 4.0 for icons, MIT for code, and how to give credit', "\n";
echo '- [About](', abs_url('about'), '): who makes ', SITE_NAME, ' and how the icons are drawn', "\n\n";
echo "## Styles\n\n";
foreach ($styles as $st) {
    [$heading, $intro] = nn_style_info($st);
    echo '- [', $heading, '](', abs_url('style/' . $st), '): ', $intro, "\n";
}
echo "\n## Categories\n\n";
foreach (nn_categories() as $c) {
    echo '- [', $c['name'], '](', abs_url('category/' . $c['slug']), '): ', count($c['icons']), " icons\n";
}
echo "\n## URL patterns\n\n";
echo '- Icon page: ', abs_url('icon/{name}'), ' (for example ', abs_url('icon/house'), ")\n";
echo '- Raw SVG: ', abs_url('svg/{style}/{name}.svg'), ' (fill="currentColor"; add ?color=hex to bake in a colour)', "\n";
echo '- React: import { House } from "', PACKAGE_NAME, '/{style}"', "\n";
echo '- Source: https://github.com/peter-geek/freeicons', "\n";

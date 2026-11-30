<?php
declare(strict_types=1);
$u = current_user();
adm_head('Dashboard', 'dashboard');
$hour = (int) date('G');
adm_top(($hour < 12 ? 'Good morning' : ($hour < 17 ? 'Good afternoon' : 'Good evening')) . ', ' . e(explode(' ', $u['name'])[0]), '<a class="btn line" href="/" target="_blank" rel="noopener">' . ico('ext') . 'Open website</a>', fmt_date(now(), 'l, d F Y'));

$mine = can('enquiries.all') ? '' : ' AND (assigned_to = ' . (int) $u['id'] . ' OR assigned_to IS NULL)';
if (can('enquiries')) {
    $d7 = date('Y-m-d H:i:s', strtotime('-7 days')); $m1 = date('Y-m-01 00:00:00');
    $kNew = (int) val("SELECT COUNT(*) FROM enquiries WHERE status = 'new'$mine");
    $k7 = (int) val("SELECT COUNT(*) FROM enquiries WHERE created_at >= ?$mine", [$d7]);
    $kWon = (int) val("SELECT COUNT(*) FROM enquiries WHERE status = 'won' AND updated_at >= ?$mine", [$m1]);
    $kClicks = (int) val("SELECT COUNT(*) FROM events WHERE type IN ('call','whatsapp') AND created_at >= ?", [$d7]);
    echo '<div class="kpis">'
        . '<a class="kpi hot" href="' . adm_url('enquiries', ['status' => 'new']) . '"><b>' . $kNew . '</b><span>New enquiries waiting</span></a>'
        . '<a class="kpi" href="' . adm_url('enquiries', ['from' => date('Y-m-d', strtotime('-7 days'))]) . '"><b>' . $k7 . '</b><span>Enquiries in the last 7 days</span></a>'
        . '<a class="kpi" href="' . adm_url('enquiries', ['status' => 'won']) . '"><b>' . $kWon . '</b><span>Won this month</span></a>'
        . '<div class="kpi"><b>' . $kClicks . '</b><span>Call & WhatsApp taps, 7 days</span></div></div>';

    // 14-day chart
    $days = []; for ($i = 13; $i >= 0; $i--) $days[date('Y-m-d', strtotime("-$i days"))] = [0, 0];
    $since = array_key_first($days) . ' 00:00:00';
    foreach (rows("SELECT created_at FROM enquiries WHERE created_at >= ?$mine", [$since]) as $r) { $k = substr($r['created_at'], 0, 10); if (isset($days[$k])) $days[$k][0]++; }
    foreach (rows("SELECT created_at FROM events WHERE type IN ('call','whatsapp') AND created_at >= ?", [$since]) as $r) { $k = substr($r['created_at'], 0, 10); if (isset($days[$k])) $days[$k][1]++; }
    $max = max(1, ...array_map(fn($d) => max($d), array_values($days)));
    $bars = '';
    foreach ($days as $d => [$en, $ev]) {
        $bars .= '<div class="bar" title="' . date('d M', strtotime($d)) . ': ' . $en . ' enquiries, ' . $ev . ' taps"><b>' . ($en ?: '') . '</b><div style="display:flex;gap:2px;width:100%;align-items:flex-end;height:100%"><i style="height:' . round($en / $max * 100) . '%;flex:1"></i><i style="height:' . round($ev / $max * 100) . '%;flex:1;background:#b8d9ee"></i></div><small>' . date('d', strtotime($d)) . '</small></div>';
    }
    $recent = rows("SELECT * FROM enquiries WHERE 1=1$mine ORDER BY id DESC LIMIT 7");
    $li = '';
    foreach ($recent as $r) {
        $li .= '<li><span><a class="row-link" style="font-weight:700;text-decoration:none" href="' . adm_url('enquiry', ['id' => $r['id']]) . '">' . e($r['name'] ?: 'Catalogue list') . '</a><br><span class="muted small">' . e(mb_strimwidth($r['product'] ?: ENQ_TYPES[$r['type']] ?? '', 0, 60, '…')) . '</span></span><span style="text-align:right">' . bdg($r['status'], ENQ_STATUSES[$r['status']] ?? '') . '<br><span class="muted small">' . ago($r['created_at']) . '</span></span></li>';
    }
    echo '<div class="split"><div class="card"><div style="display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap"><h2 style="margin:0">Last 14 days</h2><div class="legend"><span><i></i>Enquiries</span><span><i class="ev"></i>Call / WhatsApp taps</span></div></div><div class="chart">' . $bars . '</div></div>'
        . '<div class="card"><div style="display:flex;justify-content:space-between;align-items:center"><h2 style="margin:0">Latest enquiries</h2><a class="small" href="' . adm_url('enquiries') . '">See all</a></div>' . ($li ? '<ul class="list-mini">' . $li . '</ul>' : '<p class="muted">No enquiries yet. They will appear here as soon as a visitor sends a form.</p>') . '</div></div>';

    $d30 = date('Y-m-d H:i:s', strtotime('-30 days'));
    $top = rows("SELECT product, COUNT(*) n FROM enquiries WHERE created_at >= ? AND product <> '' AND type <> 'catalogue'$mine GROUP BY product ORDER BY n DESC LIMIT 6", [$d30]);
    $pages = rows("SELECT page, COUNT(*) n FROM events WHERE created_at >= ? AND type IN ('call','whatsapp','email') GROUP BY page ORDER BY n DESC LIMIT 6", [$d30]);
    $status = rows("SELECT status, COUNT(*) n FROM enquiries WHERE created_at >= ?$mine GROUP BY status", [$d30]);
    $li1 = ''; foreach ($top as $t) $li1 .= '<li><span>' . e(mb_strimwidth($t['product'], 0, 50, '…')) . '</span><b>' . $t['n'] . '</b></li>';
    $li2 = ''; foreach ($pages as $t) $li2 .= '<li><span>' . e($t['page'] ?: '/') . '</span><b>' . $t['n'] . '</b></li>';
    $st = array_column($status, 'n', 'status'); $tot = array_sum($st);
    $li3 = ''; foreach (ENQ_STATUSES as $k => $l) $li3 .= '<li><span>' . bdg($k, $l) . '</span><b>' . ($st[$k] ?? 0) . '</b></li>';
    echo '<div class="g3">'
        . '<div class="card"><h2>Most asked-about products <span class="count">· 30 days</span></h2>' . ($li1 ? '<ul class="list-mini">' . $li1 . '</ul>' : '<p class="muted">No data yet.</p>') . '</div>'
        . '<div class="card"><h2>Pages that bring calls <span class="count">· 30 days</span></h2>' . ($li2 ? '<ul class="list-mini">' . $li2 . '</ul>' : '<p class="muted">No taps recorded yet.</p>') . '</div>'
        . '<div class="card"><h2>Pipeline <span class="count">· 30 days, ' . $tot . ' total</span></h2><ul class="list-mini">' . $li3 . '</ul></div></div>';
}

if (can('products') || can('seo')) {
    $issues = (int) val("SELECT COUNT(*) FROM seo_pages WHERE description = '' OR title = '' OR LENGTH(title) > 65 OR LENGTH(description) > 165");
    $prod = (int) val("SELECT COUNT(*) FROM products WHERE status = 'published'");
    $draft = (int) val("SELECT COUNT(*) FROM posts WHERE status = 'draft'");
    $pub = (int) val("SELECT COUNT(*) FROM posts WHERE status = 'published'");
    echo '<div class="kpis">'
        . (can('products') ? '<a class="kpi" href="' . adm_url('products') . '"><b>' . $prod . '</b><span>Products in the catalogue</span></a>' : '')
        . (can('blog') ? '<a class="kpi" href="' . adm_url('posts') . '"><b>' . $pub . '</b><span>Blog posts live</span></a><a class="kpi" href="' . adm_url('posts', ['status' => 'draft']) . '"><b>' . $draft . '</b><span>Drafts waiting</span></a>' : '')
        . (can('seo') ? '<a class="kpi' . ($issues ? ' hot' : '') . '" href="' . adm_url('seo', ['issues' => 1]) . '"><b>' . $issues . '</b><span>Pages with SEO to fix</span></a>' : '')
        . '</div>';
}
adm_foot();

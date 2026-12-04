<?php
/** Admin layout and helpers. */
declare(strict_types=1);

function adm_url(string $p, array $args = []): string { return '/admin/?' . http_build_query(['p' => $p] + $args); }
function go(string $url): void { header('Location: ' . $url, true, 303); exit; }
function flash(string $msg, string $type = 'ok'): void { lpx_session(); $_SESSION['flash'][] = [$type, $msg]; }
function flashes(): string
{
    lpx_session(); $out = '';
    foreach ($_SESSION['flash'] ?? [] as [$t, $m]) $out .= '<p class="note ' . e($t) . '" role="status">' . e($m) . '</p>';
    unset($_SESSION['flash']);
    return $out;
}
function is_post(): bool { return ($_SERVER['REQUEST_METHOD'] ?? '') === 'POST'; }
function post(string $k, string $d = ''): string { $v = $_POST[$k] ?? $d; return is_string($v) ? trim($v) : $d; }
function get(string $k, string $d = ''): string { $v = $_GET[$k] ?? $d; return is_string($v) ? trim($v) : $d; }
function bdg(string $s, string $label = ''): string { return '<span class="bdg ' . e($s) . '">' . e($label ?: ucfirst($s)) . '</span>'; }
function user_name($id): string
{
    static $c = [];
    if (!$id) return '—';
    if (!isset($c[$id])) $c[$id] = (string) val('SELECT name FROM users WHERE id = ?', [(int) $id]);
    return $c[$id] ?: '—';
}
function ago(?string $d): string
{
    if (!$d) return '—';
    $s = time() - strtotime($d);
    if ($s < 60) return 'just now';
    if ($s < 3600) return floor($s / 60) . ' min ago';
    if ($s < 86400) return floor($s / 3600) . ' h ago';
    if ($s < 86400 * 7) return floor($s / 86400) . ' d ago';
    return fmt_date($d, 'd M Y');
}
function pager(int $total, int $page, int $per, array $args): string
{
    $pages = (int) ceil($total / $per);
    if ($pages < 2) return '';
    $o = '<nav class="pager" aria-label="Pages">';
    for ($i = max(1, $page - 3); $i <= min($pages, $page + 3); $i++) {
        $o .= $i === $page ? '<span>' . $i . '</span>' : '<a href="/admin/?' . e(http_build_query(['pg' => $i] + $args)) . '">' . $i . '</a>';
    }
    return $o . '</nav>';
}
function clear_cache(): void { foreach (glob(LPX_DIR . '/cache/*.html') ?: [] as $f) @unlink($f); }

function ico(string $n): string
{
    $p = [
        'home' => '<path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/>',
        'inbox' => '<path d="M22 12h-6l-2 3h-4l-2-3H2"/><path d="M5.5 5h13L22 12v7H2v-7z"/>',
        'store' => '<path d="M3 9 5 4h14l2 5"/><path d="M4 9v11h16V9"/><path d="M3 9h18"/><path d="M9 20v-6h6v6"/>',
        'box' => '<path d="M21 8 12 3 3 8v8l9 5 9-5z"/><path d="M3 8l9 5 9-5M12 13v8"/>',
        'tag' => '<path d="M20 12 12 20 3 11V3h8z"/><circle cx="7.5" cy="7.5" r="1.5"/>',
        'pen' => '<path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/>',
        'search' => '<circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3"/>',
        'route' => '<circle cx="6" cy="19" r="2"/><circle cx="18" cy="5" r="2"/><path d="M8 19h8a4 4 0 0 0 0-8H8a4 4 0 0 1 0-8h8"/>',
        'cog' => '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>',
        'users' => '<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8"/>',
        'clock' => '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
        'user' => '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
        'ext' => '<path d="M7 17 17 7M8 7h9v9"/>',
        'menu' => '<path d="M3 6h18M3 12h18M3 18h18"/>',
        'phone' => '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.5c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>',
        'dl' => '<path d="M12 3v12m0 0-4-4m4 4 4-4M4 21h16"/>',
        'plus' => '<path d="M12 5v14M5 12h14"/>',
        'spark' => '<path d="M12 3l1.9 5.6L19.5 10l-5.6 1.9L12 17.5l-1.9-5.6L4.5 10l5.6-1.4z"/><path d="M19 15l.7 2.3L22 18l-2.3.7L19 21l-.7-2.3L16 18l2.3-.7z"/>',
    ][$n] ?? '';
    return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' . $p . '</svg>';
}

function adm_head(string $title, string $active): void
{
    $u = current_user();
    $newEnq = can('enquiries') ? (int) val("SELECT COUNT(*) FROM enquiries WHERE status = 'new'" . (can('enquiries.all') ? '' : ' AND (assigned_to = ? OR assigned_to IS NULL)'), can('enquiries.all') ? [] : [$u['id']]) : 0;
    $newDl = can('dealers') ? (int) val("SELECT COUNT(*) FROM dealers WHERE status = 'applied'") : 0;
    $items = [
        'Manage' => [
            ['dashboard', 'Dashboard', 'home', 'dashboard', 0],
            ['enquiries', 'Enquiries', 'inbox', 'enquiries', $newEnq],
            ['dealers', 'Dealers', 'store', 'dealers', $newDl],
        ],
        'Website' => [
            ['products', 'Products', 'box', 'products', 0],
            ['categories', 'Categories', 'tag', 'products', 0],
            ['posts', 'Blog', 'pen', 'blog', 0],
            ['ai', 'Blog autopilot', 'spark', 'blog', 0],
            ['seo', 'SEO & pages', 'search', 'seo', 0],
            ['redirects', 'Redirects', 'route', 'seo', 0],
        ],
        'System' => [
            ['settings', 'Settings', 'cog', 'settings', 0],
            ['users', 'Team', 'users', 'users', 0],
            ['audit', 'Activity log', 'clock', 'audit', 0],
            ['account', 'My account', 'user', 'account', 0],
        ],
    ];
    $nav = '';
    foreach ($items as $h => $list) {
        $links = '';
        foreach ($list as [$p, $label, $ic, $perm, $ct]) {
            if (!can($perm)) continue;
            $links .= '<a href="' . adm_url($p) . '"' . ($active === $p ? ' class="on" aria-current="page"' : '') . '>' . ico($ic) . e($label) . ($ct ? '<span class="ct">' . $ct . '</span>' : '') . '</a>';
        }
        if ($links) $nav .= '<div class="nav-h">' . e($h) . '</div>' . $links;
    }
    header('Cache-Control: no-store');
    header('X-Frame-Options: DENY');
    header('X-Content-Type-Options: nosniff');
    echo '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">'
        . '<title>' . e($title) . ' · Litpax admin</title><link rel="stylesheet" href="/assets/admin.css?v=' . LPX_VERSION . '"></head><body>'
        . '<div class="app"><aside class="side" id="side"><a class="brand" href="' . adm_url('dashboard') . '"><span class="lg">L</span><span>Litpax<small>Website manager</small></span></a>'
        . '<nav class="nav" aria-label="Admin">' . $nav . '</nav>'
        . '<div class="side-foot">' . e($u['name']) . '<br><span class="small">' . e(LPX_ROLES[$u['role']] ?? $u['role']) . '</span><br><a href="/" target="_blank" rel="noopener">View website ↗</a> · <form method="post" action="' . adm_url('logout') . '" style="display:inline">' . csrf_field() . '<button style="background:none;border:0;color:#fff;cursor:pointer;padding:0;font:inherit;text-decoration:underline">Log out</button></form></div></aside>'
        . '<main class="main">' . flashes();
}

function adm_top(string $h1, string $actions = '', string $sub = ''): void
{
    echo '<div class="top"><div style="display:flex;gap:10px;align-items:center"><button class="btn line sm menu-btn" type="button" onclick="document.body.classList.toggle(\'nav-open\')" aria-label="Menu">' . ico('menu') . '</button><div><h1>' . $h1 . '</h1>' . ($sub ? '<div class="muted small">' . $sub . '</div>' : '') . '</div></div><div class="acts">' . $actions . '</div></div>';
}

function adm_foot(): void
{
    echo '</main></div><script src="/assets/admin.js?v=' . LPX_VERSION . '"></script></body></html>';
}

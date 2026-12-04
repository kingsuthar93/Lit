<?php
/** Litpax admin – front controller: /admin/?p=module */
declare(strict_types=1);
require_once dirname(__DIR__) . '/lpx/bootstrap.php';
require LPX_DIR . '/admin/_lib.php';

if (!lpx_installed()) { echo '<p style="font:16px Arial;padding:40px">Not set up yet. Open <a href="/install.php">/install.php</a> to install.</p>'; exit; }

$p = get('p', 'dashboard');
if (!preg_match('/^[a-z_]+$/', $p)) $p = 'dashboard';

require_once LPX_DIR . '/migrate.php';
try { lpx_migrate(); } catch (Throwable $ex) { error_log('[litpax migrate] ' . $ex->getMessage()); }

if ($p === 'login' || !current_user()) { require LPX_DIR . '/admin/login.php'; exit; }
if ($p === 'logout') {
    if (is_post()) { csrf_check(); audit('logout'); lpx_session(); $_SESSION = []; session_regenerate_id(true); }
    go('/admin/?p=login');
}

// any POST in the admin must carry the CSRF token
if (is_post()) csrf_check();

const ROUTES = [
    'dashboard' => ['dashboard', 'dashboard'],
    'enquiries' => ['enquiries', 'enquiries'], 'enquiry' => ['enquiries', 'enquiries'], 'enquiries_export' => ['enquiries', 'enquiries'],
    'dealers' => ['dealers', 'dealers'], 'dealer' => ['dealers', 'dealers'], 'dealers_export' => ['dealers', 'dealers'],
    'products' => ['products', 'products'], 'product' => ['products', 'products'], 'categories' => ['products', 'products'], 'category' => ['products', 'products'],
    'posts' => ['posts', 'blog'], 'post' => ['posts', 'blog'], 'ai' => ['ai', 'blog'],
    'seo' => ['seo', 'seo'], 'seo_page' => ['seo', 'seo'], 'redirects' => ['seo', 'seo'],
    'settings' => ['settings', 'settings'],
    'users' => ['users', 'users'], 'user' => ['users', 'users'], 'audit' => ['users', 'audit'], 'account' => ['users', 'account'],
];
if (!isset(ROUTES[$p])) $p = 'dashboard';
[$file, $perm] = ROUTES[$p];
if (!can($perm)) {
    if ($p === 'dashboard') { http_response_code(403); exit('No access.'); }
    flash('You do not have access to that section.', 'bad'); go(adm_url('dashboard'));
}
require LPX_DIR . '/admin/' . $file . '.php';

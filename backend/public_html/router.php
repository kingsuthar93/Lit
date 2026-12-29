<?php
/**
 * Front door for every public URL (see .htaccess).
 * Serves the designed pages in /site with SEO and settings applied, plus blog, dealers,
 * catalogue (from the database), privacy, sitemap.xml, robots.txt and redirects.
 */
declare(strict_types=1);
$uri  = (string) ($_SERVER['REQUEST_URI'] ?? '/');
$path = rawurldecode((string) parse_url($uri, PHP_URL_PATH));
$path = '/' . trim(preg_replace('~/+~', '/', $path), '/');

// PHP built-in server: let real files through
if (PHP_SAPI === 'cli-server' && $path !== '/' && !preg_match('~^/(lpx|site)(/|$)~', $path)
    && (is_file(__DIR__ . $path) || is_file(__DIR__ . $path . '/index.php'))) return false;

require_once __DIR__ . '/lpx/bootstrap.php';


function lpx_send(string $html, int $code = 200, string $type = 'text/html; charset=UTF-8', int $maxAge = 300): void
{
    http_response_code($code);
    header('Content-Type: ' . $type);
    header('X-Content-Type-Options: nosniff');
    header('Referrer-Policy: strict-origin-when-cross-origin');
    header('X-Frame-Options: SAMEORIGIN');
    header('Cache-Control: ' . ($maxAge > 0 ? 'public, max-age=' . $maxAge : 'no-store'));
    if (!headers_sent() && extension_loaded('zlib') && !ini_get('zlib.output_compression') && strpos((string) ($_SERVER['HTTP_ACCEPT_ENCODING'] ?? ''), 'gzip') !== false) {
        header('Content-Encoding: gzip'); header('Vary: Accept-Encoding');
        $html = gzencode($html, 6);
    }
    header('Content-Length: ' . strlen($html));
    echo $html;
    exit;
}

/* ---------- before installation: plain static site ---------- */
if (!lpx_installed()) {
    require_once __DIR__ . '/lpx/seed.php';
    $file = LPX_PAGES[$path][0] ?? null;
    if ($file && is_file(__DIR__ . '/site/' . $file)) lpx_send((string) file_get_contents(__DIR__ . '/site/' . $file));
    lpx_send('<!doctype html><title>Not found</title><p>Not found. <a href="/">Home</a></p>', 404);
}

require __DIR__ . '/lpx/render.php';

// old .html addresses → clean addresses
if (preg_match('~^(/(?!site/|lpx/).*)\.html$~', $path, $m)) {
    $clean = $m[1] === '/index' ? '/' : $m[1];
    if (row('SELECT id FROM seo_pages WHERE path = ?', [$clean])) { header('Location: ' . $clean, true, 301); exit; }
}

try {
    /* ---------- redirects ---------- */
    $r = row('SELECT * FROM redirects WHERE from_path = ?', [$path]);
    if (!$r && $path !== '/') {
        // old links often differ only in letter case or a trailing slash
        $p2 = rtrim($path, '/');
        $r = row('SELECT * FROM redirects WHERE LOWER(from_path) = LOWER(?)', [$p2]);
        if (!$r && $p2 !== $path) $r = row('SELECT * FROM redirects WHERE from_path = ?', [$p2]);
    }
    if ($r) {
        q('UPDATE redirects SET hits = hits + 1 WHERE id = ?', [$r['id']]);
        $to = $r['to_path'];
        if ($to !== '' && $to[0] === '/' && ($qs = parse_url($uri, PHP_URL_QUERY))) $to .= (strpos($to, '?') === false ? '?' : '&') . $qs;
        header('Location: ' . $to, true, in_array((int) $r['code'], [301, 302, 307, 308], true) ? (int) $r['code'] : 301);
        exit;
    }

    /* ---------- generated routes ---------- */
    if ($path === '/sitemap.xml') lpx_send(lpx_sitemap(), 200, 'application/xml; charset=UTF-8', 3600);
    if ($path === '/robots.txt')  lpx_send(lpx_robots(), 200, 'text/plain; charset=UTF-8', 3600);
    if ($path === '/blog')        lpx_send(lpx_blog_index(trim((string) ($_GET['c'] ?? ''))));
    if ($path === '/privacy')     lpx_send(lpx_privacy_page());

    if (preg_match('~^/blog/([a-z0-9-]+)$~', $path, $m)) {
        $p = row('SELECT * FROM posts WHERE slug = ?', [$m[1]]);
        $preview = false;
        if ($p && ($p['status'] !== 'published' || $p['published_at'] > now())) {
            // staff can preview drafts while logged in
            lpx_session(); $preview = !empty($_SESSION['uid']);
            if (!$preview) $p = null;
        }
        if ($p) lpx_send(lpx_blog_post($p), 200, 'text/html; charset=UTF-8', $preview ? 0 : 300);
    }

    if ($path === '/service' || $path === '/exports') {
        $msg = null;
        if ($_SERVER['REQUEST_METHOD'] === 'POST') {
            require __DIR__ . '/lpx/intake.php';
            $in = $_POST;
            $in['type'] = $path === '/service' ? 'service' : 'export';
            $in['channel'] = 'form';
            $in['page'] = $path;
            if ($path === '/exports' && trim((string) ($in['company'] ?? '')) !== '') $in['message'] = 'Company: ' . trim((string) $in['company']) . "\n" . ($in['message'] ?? '');
            if ($path === '/exports' && !filter_var(trim((string) ($in['email'] ?? '')), FILTER_VALIDATE_EMAIL)) $msg = 'Please enter a valid email address.';
            else { $r = lpx_save_enquiry($in); $msg = $r['ok'] ? 'ok' : ($r['error'] ?? 'Could not send. Please call us.'); }
        }
        lpx_send($path === '/service' ? lpx_service_page($msg) : lpx_exports_page($msg), 200, 'text/html; charset=UTF-8', $msg ? 0 : 300);
    }

    if ($path === '/ev-battery-dealership' || strpos($path, '/ev-battery-dealership/') === 0) {
        require_once __DIR__ . '/lpx/dealership.php';
        $slug = trim(substr($path, strlen('/ev-battery-dealership')), '/');
        $c = $slug === '' ? null : row('SELECT * FROM dealer_cities WHERE slug = ? AND publish_at <= ?', [$slug, now()]);
        if ($slug === '' || $c) {
            $msg = null;
            if ($_SERVER['REQUEST_METHOD'] === 'POST') {
                require __DIR__ . '/lpx/intake.php';
                $in = $_POST;
                $in['notes'] = trim('Applied from ' . $path . "\n" . (string) ($in['notes'] ?? ''));
                $msg = lpx_dealer_apply($in);
            }
            lpx_send($c ? lpx_dealership_city($c, $msg) : lpx_dealership_main($msg), 200, 'text/html; charset=UTF-8', $msg ? 0 : 300);
        }
    }

    if ($path === '/dealers') {
        $msg = null;
        if ($_SERVER['REQUEST_METHOD'] === 'POST') {
            require __DIR__ . '/lpx/intake.php';
            $msg = lpx_dealer_apply($_POST);
        }
        lpx_send(lpx_dealers_page('', $msg), 200, 'text/html; charset=UTF-8', $msg ? 0 : 300);
    }

    /* ---------- designed pages ---------- */
    $seo = row('SELECT * FROM seo_pages WHERE path = ?', [$path]);
    if ($seo && $seo['file'] !== '' && is_file(__DIR__ . '/site/' . $seo['file'])) {
        if ($path === '/catalogue') {
            $cache = LPX_DIR . '/cache/catalogue.html';
            if (is_file($cache)) $html = (string) file_get_contents($cache);
            else {
                $html = lpx_catalogue();
                if (!is_dir(dirname($cache))) @mkdir(dirname($cache), 0755, true);
                @file_put_contents($cache, $html);
            }
        } else {
            $html = (string) file_get_contents(__DIR__ . '/site/' . $seo['file']);
        }
        lpx_send(lpx_finish(lpx_apply_meta($html, $seo + ['jsonld' => lpx_page_schema($path)], $path)));
    }

    lpx_send(lpx_404(), 404, 'text/html; charset=UTF-8', 0);
} catch (Throwable $ex) {
    error_log('[litpax router] ' . $ex->getMessage() . ' @ ' . $ex->getFile() . ':' . $ex->getLine());
    // never show a blank site: fall back to the static page if there is one
    require_once __DIR__ . '/lpx/seed.php';
    $file = LPX_PAGES[$path][0] ?? null;
    if ($file && is_file(__DIR__ . '/site/' . $file)) lpx_send((string) file_get_contents(__DIR__ . '/site/' . $file), 200, 'text/html; charset=UTF-8', 0);
    lpx_send('<!doctype html><title>Temporarily unavailable</title><p style="font:16px Arial;padding:40px">The site is being updated. Please try again in a minute, or call 08069859776.</p>', 503, 'text/html; charset=UTF-8', 0);
}

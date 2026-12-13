<?php
/**
 * Litpax backend – core bootstrap.
 * Loaded by admin, API, router and installer.
 * Works on PHP 7.4+ with MySQL (cPanel) or SQLite (local testing).
 */
declare(strict_types=1);

define('LPX_DIR', __DIR__);
define('LPX_ROOT', dirname(__DIR__));
define('LPX_VERSION', '1.2.0');

date_default_timezone_set('Asia/Kolkata');

function lpx_config(?array $set = null): array
{
    static $cfg = null;
    if ($set !== null) $cfg = $set;
    if ($cfg === null) {
        $file = LPX_DIR . '/config.php';
        $cfg = is_file($file) ? (require $file) : [];
    }
    return $cfg;
}

function lpx_installed(): bool
{
    return is_file(LPX_DIR . '/config.php') && is_file(LPX_DIR . '/installed.lock');
}

/* ---------------- database ---------------- */
function db(): PDO
{
    static $pdo = null;
    if ($pdo) return $pdo;
    $c = lpx_config();
    if (($c['driver'] ?? 'mysql') === 'sqlite') {
        $pdo = new PDO('sqlite:' . $c['sqlite_path']);
        $pdo->exec('PRAGMA foreign_keys = ON');
    } else {
        $dsn = sprintf('mysql:host=%s;port=%s;dbname=%s;charset=utf8mb4', $c['db_host'], $c['db_port'] ?? '3306', $c['db_name']);
        $pdo = new PDO($dsn, $c['db_user'], $c['db_pass']);
    }
    $pdo->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);
    $pdo->setAttribute(PDO::ATTR_DEFAULT_FETCH_MODE, PDO::FETCH_ASSOC);
    return $pdo;
}

function q(string $sql, array $params = []): PDOStatement
{
    $st = db()->prepare($sql);
    $st->execute($params);
    return $st;
}
function row(string $sql, array $p = []): ?array { $r = q($sql, $p)->fetch(); return $r ?: null; }
function rows(string $sql, array $p = []): array { return q($sql, $p)->fetchAll(); }
function val(string $sql, array $p = []) { $v = q($sql, $p)->fetchColumn(); return $v === false ? null : $v; }

function insert(string $table, array $data): int
{
    $cols = array_keys($data);
    $sql = 'INSERT INTO ' . $table . ' (' . implode(',', $cols) . ') VALUES (' . implode(',', array_fill(0, count($cols), '?')) . ')';
    q($sql, array_values($data));
    return (int) db()->lastInsertId();
}
function update(string $table, array $data, int $id): void
{
    $set = implode(',', array_map(fn($c) => "$c = ?", array_keys($data)));
    q("UPDATE $table SET $set WHERE id = ?", array_merge(array_values($data), [$id]));
}

/** Convert the MySQL schema to SQLite where needed and run it. */
function lpx_run_schema(PDO $pdo, string $driver): void
{
    $sql = file_get_contents(LPX_DIR . '/schema.sql');
    if ($driver === 'sqlite') {
        $sql = str_replace('INT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY', 'INTEGER PRIMARY KEY AUTOINCREMENT', $sql);
        $sql = str_replace(['MEDIUMTEXT', 'INT UNSIGNED'], ['TEXT', 'INTEGER'], $sql);
    }
    foreach (array_filter(array_map('trim', explode(';', $sql))) as $stmt) {
        if ($driver !== 'sqlite' && stripos($stmt, 'CREATE TABLE') === 0) {
            $stmt .= ' ENGINE=InnoDB DEFAULT CHARSET=utf8mb4';
        }
        $pdo->exec($stmt);
    }
}

/* ---------------- helpers ---------------- */
function now(): string { return date('Y-m-d H:i:s'); }
function e($s): string { return htmlspecialchars((string) $s, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8'); }
function client_ip(): string { return substr((string) ($_SERVER['REMOTE_ADDR'] ?? ''), 0, 64); }
function slugify(string $s): string
{
    $s = strtolower(trim($s));
    $s = preg_replace('/[^a-z0-9]+/', '-', $s);
    return trim((string) $s, '-') ?: 'item';
}
function fmt_date(?string $d, string $f = 'd M Y, h:i A'): string { return $d ? date($f, strtotime($d)) : '—'; }
function clean_phone(string $p): string { return preg_replace('/[^0-9+]/', '', $p); }
function wa_number(string $p): string
{
    $d = preg_replace('/\D/', '', $p);
    if (strlen($d) === 10) $d = '91' . $d;
    return $d;
}
/** True when the visitor reached us over HTTPS, also behind a CDN or proxy (Hostinger, Cloudflare). */
function lpx_is_https(): bool
{
    if (!empty($_SERVER['HTTPS']) && $_SERVER['HTTPS'] !== 'off') return true;
    if (($_SERVER['SERVER_PORT'] ?? '') == 443) return true;
    if (strtolower((string) ($_SERVER['HTTP_X_FORWARDED_PROTO'] ?? '')) === 'https') return true;
    return strpos((string) ($_SERVER['HTTP_CF_VISITOR'] ?? ''), 'https') !== false;
}

function base_url(): string
{
    $c = lpx_config();
    if (!empty($c['base_url'])) return rtrim($c['base_url'], '/');
    $host = preg_replace('/[^A-Za-z0-9.:-]/', '', (string) ($_SERVER['HTTP_HOST'] ?? 'localhost'));
    return (lpx_is_https() ? 'https' : 'http') . '://' . $host;
}

/* ---------------- settings ---------------- */
function setting(string $k, string $default = ''): string
{
    if (!isset($GLOBALS['lpx_settings'])) {
        $GLOBALS['lpx_settings'] = [];
        try { foreach (rows('SELECT k, v FROM settings') as $r) $GLOBALS['lpx_settings'][$r['k']] = (string) $r['v']; } catch (Throwable $e) {}
    }
    $c = $GLOBALS['lpx_settings'];
    return array_key_exists($k, $c) && $c[$k] !== '' ? $c[$k] : $default;
}
function set_setting(string $k, string $v): void
{
    if (row('SELECT k FROM settings WHERE k = ?', [$k])) q('UPDATE settings SET v = ? WHERE k = ?', [$v, $k]);
    else q('INSERT INTO settings (k, v) VALUES (?, ?)', [$k, $v]);
    if (isset($GLOBALS['lpx_settings'])) $GLOBALS['lpx_settings'][$k] = $v;
}

/* ---------------- session, CSRF, auth ---------------- */
function lpx_session(): void
{
    if (session_status() === PHP_SESSION_ACTIVE) return;
    $secure = lpx_is_https();
    session_name('lpxadmin');
    session_set_cookie_params(['lifetime' => 0, 'path' => '/', 'secure' => $secure, 'httponly' => true, 'samesite' => 'Lax']);
    session_start();
}
function csrf_token(): string
{
    lpx_session();
    if (empty($_SESSION['csrf'])) $_SESSION['csrf'] = bin2hex(random_bytes(24));
    return $_SESSION['csrf'];
}
function csrf_field(): string { return '<input type="hidden" name="_csrf" value="' . e(csrf_token()) . '">'; }
function csrf_check(): void
{
    lpx_session();
    $t = $_POST['_csrf'] ?? '';
    if (!is_string($t) || !hash_equals($_SESSION['csrf'] ?? '', $t)) {
        http_response_code(419);
        exit('Your session expired. Please go back, refresh the page and try again.');
    }
}

const LPX_ROLES = [
    'admin'   => 'Administrator',
    'sales'   => 'Sales',
    'service' => 'Service',
    'editor'  => 'Content editor',
];
/** Which modules each role can open. */
const LPX_PERMS = [
    'admin'   => ['dashboard', 'enquiries', 'enquiries.delete', 'enquiries.all', 'dealers', 'products', 'blog', 'seo', 'settings', 'users', 'audit', 'account'],
    'sales'   => ['dashboard', 'enquiries', 'enquiries.all', 'dealers', 'account'],
    'service' => ['dashboard', 'enquiries', 'account'],
    'editor'  => ['dashboard', 'products', 'blog', 'seo', 'account'],
];

function current_user(): ?array
{
    static $u = false;
    if ($u !== false) return $u;
    lpx_session();
    $u = null;
    if (!empty($_SESSION['uid'])) {
        $u = row('SELECT * FROM users WHERE id = ? AND active = 1', [(int) $_SESSION['uid']]);
    }
    return $u;
}
function can(string $perm): bool
{
    $u = current_user();
    return $u && in_array($perm, LPX_PERMS[$u['role']] ?? [], true);
}
function require_perm(string $perm): void
{
    if (!can($perm)) { http_response_code(403); exit('You do not have access to this section.'); }
}
function audit(string $action, string $detail = ''): void
{
    try {
        $u = current_user();
        insert('audit', ['user_id' => $u['id'] ?? null, 'action' => $action, 'detail' => mb_substr($detail, 0, 250), 'ip' => client_ip(), 'created_at' => now()]);
    } catch (Throwable $e) {}
}
function login_blocked(): bool
{
    $since = date('Y-m-d H:i:s', time() - 900);
    return (int) val('SELECT COUNT(*) FROM login_attempts WHERE ip = ? AND created_at > ?', [client_ip(), $since]) >= 5;
}

/* ---------------- uploads ---------------- */
function handle_upload(string $field, string $sub = 'img'): ?string
{
    if (empty($_FILES[$field]) || ($_FILES[$field]['error'] ?? UPLOAD_ERR_NO_FILE) === UPLOAD_ERR_NO_FILE) return null;
    $f = $_FILES[$field];
    if ($f['error'] !== UPLOAD_ERR_OK) throw new RuntimeException('Upload failed (code ' . $f['error'] . ').');
    if ($f['size'] > 6 * 1024 * 1024) throw new RuntimeException('Image is larger than 6 MB.');
    $info = @getimagesize($f['tmp_name']);
    $ok = ['image/jpeg' => 'jpg', 'image/png' => 'png', 'image/webp' => 'webp', 'image/gif' => 'gif'];
    if (!$info || !isset($ok[$info['mime']])) throw new RuntimeException('Please upload a JPG, PNG, WebP or GIF image.');
    $dir = LPX_ROOT . '/uploads/' . $sub . '/' . date('Y/m');
    if (!is_dir($dir)) mkdir($dir, 0755, true);
    $name = bin2hex(random_bytes(8)) . '.' . $ok[$info['mime']];
    if (!move_uploaded_file($f['tmp_name'], $dir . '/' . $name)) {
        if (!rename($f['tmp_name'], $dir . '/' . $name)) throw new RuntimeException('Could not save the image.');
    }
    return '/uploads/' . $sub . '/' . date('Y/m') . '/' . $name;
}

/* ---------------- email ---------------- */
function send_mail(string $to, string $subject, string $html): bool
{
    if ($to === '') return false;
    $from = setting('mail_from', 'no-reply@' . preg_replace('/^www\./', '', preg_replace('/[^A-Za-z0-9.-]/', '', (string) ($_SERVER['HTTP_HOST'] ?? 'litpaxtechnology.com'))));
    if (!filter_var($from, FILTER_VALIDATE_EMAIL)) $from = 'no-reply@litpaxtechnology.com';
    $headers = "MIME-Version: 1.0\r\nContent-type: text/html; charset=UTF-8\r\nFrom: Litpax Website <$from>\r\n";
    try { return @mail($to, '=?UTF-8?B?' . base64_encode($subject) . '?=', $html, $headers); } catch (Throwable $e) { return false; }
}

const ENQ_STATUSES = ['new' => 'New', 'contacted' => 'Contacted', 'quoted' => 'Quoted', 'won' => 'Won', 'lost' => 'Lost'];
const ENQ_TYPES = ['quote' => 'Quote request', 'contact' => 'Contact form', 'callback' => 'Call-back request', 'service' => 'Service & warranty', 'export' => 'Export enquiry', 'catalogue' => 'Catalogue list', 'dealer' => 'Dealer application', 'custom' => 'Custom pack', 'other' => 'Other'];

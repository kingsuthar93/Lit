<?php
/**
 * Litpax website installer — one file, for Hostinger (hPanel), cPanel or any PHP host.
 *
 * 1. Upload this file into your website folder (public_html) with File Manager.
 * 2. Open https://yourdomain/litpax-installer.php in the browser.
 * 3. Follow the steps. The website files are inside this file and are unpacked here.
 * After setup, this file deletes itself.
 */
declare(strict_types=1);
error_reporting(E_ALL & ~E_DEPRECATED & ~E_NOTICE);
@set_time_limit(300);
@ini_set('memory_limit', '256M');

const LPXI_VERSION = '__VERSION__';
const LPXI_BUILT = '__BUILT__';
const LPXI_FILES = __FILES__;
const LPXI_SIZE = __ZIPSIZE__;
$root = __DIR__;

function h($s): string { return htmlspecialchars((string) $s, ENT_QUOTES, 'UTF-8'); }
function is_https(): bool
{
    return (!empty($_SERVER['HTTPS']) && $_SERVER['HTTPS'] !== 'off') || ($_SERVER['SERVER_PORT'] ?? '') == 443
        || strtolower((string) ($_SERVER['HTTP_X_FORWARDED_PROTO'] ?? '')) === 'https';
}
function self_url(string $path): string { return (is_https() ? 'https' : 'http') . '://' . preg_replace('/[^A-Za-z0-9.:-]/', '', (string) ($_SERVER['HTTP_HOST'] ?? 'localhost')) . $path; }

/** Server checks: [label, ok(bool|null), detail, required]. null = warning. */
function checks(string $root): array
{
    $c = [];
    $c[] = ['PHP 7.4 or newer', version_compare(PHP_VERSION, '7.4.0', '>='), 'This server runs PHP ' . PHP_VERSION . '. Hostinger: hPanel → Advanced → PHP Configuration → choose 8.2 or 8.3.', true];
    $c[] = ['MySQL support (pdo_mysql)', extension_loaded('pdo_mysql'), 'Turn on the pdo_mysql extension in your PHP settings.', true];
    $c[] = ['Text support (mbstring)', extension_loaded('mbstring'), 'Turn on the mbstring extension in your PHP settings.', true];
    $c[] = ['Unpacking (zip)', class_exists('ZipArchive') || class_exists('PharData'), 'Turn on the zip extension in your PHP settings.', true];
    $c[] = ['Folder can be written', is_writable($root), 'The website folder must be writable. In File Manager set public_html permissions to 755.', true];
    $free = @disk_free_space($root);
    $c[] = ['Free space (about 20 MB)', $free === false ? null : $free > 20 * 1024 * 1024, $free === false ? 'Could not check free space.' : round($free / 1048576) . ' MB free.', false];
    $c[] = ['Internet access for blog articles (cURL)', function_exists('curl_init') ? true : (ini_get('allow_url_fopen') ? true : null), 'Turn on cURL so new weekly articles can be fetched. Everything else works without it.', false];
    $c[] = ['Image support (gd)', extension_loaded('gd') ? true : null, 'Optional. Turn on gd for best image upload handling.', false];
    $c[] = ['Email (mail)', function_exists('mail') ? true : null, 'Optional. Needed for enquiry alert emails.', false];
    return $c;
}

/** Files Hostinger or cPanel put in a new website folder, which would hide the new site. */
function placeholder_files(string $root): array
{
    $out = [];
    foreach (['index.php', 'index.html', 'index.htm', 'default.php', 'default.html', 'home.html', 'coming-soon.html'] as $f) if (is_file("$root/$f")) $out[] = $f;
    return $out;
}

function others(string $root): array
{
    $keep = ['litpax-installer.php', '.well-known', 'cgi-bin', '.htaccess', 'error_log', '.user.ini', 'php.ini'];
    $mine = ['admin', 'api', 'assets', 'lpx', 'site', 'uploads', 'router.php', 'install.php'];
    $out = [];
    foreach (scandir($root) ?: [] as $f) {
        if ($f === '.' || $f === '..' || in_array($f, $keep, true) || in_array($f, $mine, true) || strpos($f, '_old_site_') === 0) continue;
        if (in_array($f, placeholder_files($root), true)) continue;
        $out[] = $f;
    }
    return $out;
}

function extract_payload(string $root): void
{
    $fh = fopen(__FILE__, 'rb');
    fseek($fh, __COMPILER_HALT_OFFSET__);
    $tmp = $root . '/lpx-payload-' . bin2hex(random_bytes(4)) . '.zip';
    $out = fopen($tmp, 'wb');
    stream_copy_to_stream($fh, $out);
    fclose($out); fclose($fh);
    if (filesize($tmp) !== LPXI_SIZE) { @unlink($tmp); throw new RuntimeException('This installer file is incomplete (the upload may have been cut off). Upload it again.'); }
    try {
        if (class_exists('ZipArchive')) {
            $z = new ZipArchive();
            if ($z->open($tmp) !== true) throw new RuntimeException('Could not open the website files.');
            if (!$z->extractTo($root)) throw new RuntimeException('Could not unpack the website files. Check folder permissions.');
            $z->close();
        } else {
            (new PharData($tmp))->extractTo($root, null, true);
        }
    } finally {
        @unlink($tmp);
    }
    foreach (['lpx', 'site', 'uploads', 'admin', 'api', 'assets'] as $d) if (is_dir("$root/$d")) @chmod("$root/$d", 0755);
    @chmod("$root/uploads", 0755);
}

$step = 'check'; $err = ''; $moved = [];
$installed = is_file("$root/lpx/installed.lock");
$checks = checks($root);
$blocking = array_filter($checks, fn($c) => $c[3] && $c[1] === false);

if ($installed) {
    $step = 'installed';
} elseif (($_SERVER['REQUEST_METHOD'] ?? '') === 'POST' && !$blocking) {
    try {
        if (empty($_POST['agree'])) throw new RuntimeException('Tick the box to confirm.');
        $ph = placeholder_files($root);
        if ($ph) {
            $dir = '_old_site_' . date('Ymd_His');
            @mkdir("$root/$dir", 0755);
            foreach ($ph as $f) if (@rename("$root/$f", "$root/$dir/$f")) $moved[] = $f;
            $moved = [$dir, $moved];
        }
        // keep an existing .htaccess (Hostinger may add rules) as a backup before replacing it
        if (is_file("$root/.htaccess") && strpos((string) file_get_contents("$root/.htaccess"), 'Litpax website') === false) @copy("$root/.htaccess", "$root/.htaccess.before-litpax");
        extract_payload($root);
        if (!empty($_POST['https']) && is_file("$root/.htaccess")) {
            $ht = (string) file_get_contents("$root/.htaccess");
            $ht = preg_replace_callback('~# LPX-HTTPS-START\n(.*?)# LPX-HTTPS-END~s', fn($m) => "# LPX-HTTPS-START\n" . preg_replace('~^# ~m', '', $m[1]) . "# LPX-HTTPS-END", $ht);
            file_put_contents("$root/.htaccess", $ht);
        }
        $step = 'done';
    } catch (Throwable $ex) {
        $err = $ex->getMessage();
    }
}
$ph = placeholder_files($root);
$other = others($root);
header('Cache-Control: no-store');
header('X-Robots-Tag: noindex');
?><!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>Install the Litpax website</title>
<style>
*{box-sizing:border-box}body{margin:0;min-height:100vh;display:grid;place-items:center;padding:24px;font:15px/1.55 Arial,Helvetica,sans-serif;color:#061c38;background:radial-gradient(circle at 85% 0%,rgba(238,92,94,.2),transparent 40%),linear-gradient(140deg,#061c38,#0e3767)}
.box{width:100%;max-width:640px;background:#fff;border-radius:22px;padding:30px 30px 26px;box-shadow:0 40px 80px -40px rgba(0,0,0,.6)}
.logo{display:flex;align-items:center;gap:10px;margin-bottom:10px}.lg{display:grid;place-items:center;width:34px;height:34px;border-radius:10px;color:#fff;font-weight:800;background:linear-gradient(100deg,#e2474a,#ff8a7a 45%,#ee5c5e)}
h1{font-size:24px;margin:6px 0 6px}.muted{color:#65788a}.small{font-size:13px}
.steps{display:flex;gap:6px;margin:14px 0 18px;font-size:12px;font-weight:700}.steps span{flex:1;padding:7px 8px;border-radius:999px;background:#f5f8fb;color:#65788a;text-align:center}.steps .on{background:#061c38;color:#fff}.steps .ok{background:#e6f5ec;color:#1d8a52}
ul.chk{list-style:none;margin:0 0 16px;padding:0;border:1px solid #e0e6eb;border-radius:14px}ul.chk li{display:flex;gap:10px;padding:10px 14px;border-bottom:1px solid #eef2f5}ul.chk li:last-child{border-bottom:0}
.dot{flex:0 0 22px;height:22px;border-radius:50%;display:grid;place-items:center;font-size:12px;font-weight:800;color:#fff}.y{background:#1d8a52}.n{background:#c2393b}.w{background:#c27c0e}
.note{border-radius:12px;padding:11px 14px;margin:0 0 14px;background:#e9f2fb}.bad{background:#fdeaea;color:#8e2224}.ok{background:#e6f5ec;color:#11643a}.warn{background:#fdf3e2;color:#7a4d06}
label.c{display:flex;gap:10px;align-items:flex-start;margin:10px 0;cursor:pointer}label.c input{margin-top:3px}
.btn{display:inline-flex;justify-content:center;width:100%;border:0;border-radius:999px;padding:13px 20px;margin-top:8px;font:700 15px Arial,Helvetica,sans-serif;color:#fff;cursor:pointer;text-decoration:none;background:linear-gradient(100deg,#e2474a,#ff8a7a 45%,#ee5c5e)}.btn[disabled]{opacity:.5;cursor:not-allowed}
code{background:#eef3f7;padding:1px 6px;border-radius:6px;font-size:13px;word-break:break-all}
</style></head><body><main class="box">
<div class="logo"><span class="lg">L</span><b>Litpax</b>&nbsp;website installer</div>
<div class="steps"><span class="<?= $step === 'check' ? 'on' : 'ok' ?>">1 · Check &amp; unpack</span><span class="<?= $step === 'done' ? 'on' : '' ?>">2 · Database &amp; admin</span><span>3 · Done</span></div>

<?php if ($step === 'installed'): ?>
  <h1>Already installed</h1>
  <p>This website is already set up, so the installer will not run again.</p>
  <p class="note warn">Delete <code>litpax-installer.php</code> from this folder with File Manager.</p>
  <a class="btn" href="/admin/">Go to the admin login</a>

<?php elseif ($step === 'done'): ?>
  <h1>Website files unpacked</h1>
  <p class="muted"><?= (int) LPXI_FILES ?> files are in place.</p>
  <?php if ($moved): ?><p class="note">Hostinger's placeholder page was moved out of the way into <code><?= h($moved[0]) ?></code> (<?= h(implode(', ', $moved[1])) ?>). You can delete that folder later.</p><?php endif; ?>
  <?php if (!empty($_POST['https'])): ?><p class="note ok">Visitors are now always sent to the secure https:// address.</p><?php endif; ?>
  <p>Next: connect the database and create your admin login.</p>
  <a class="btn" href="/install.php">Continue to step 2</a>

<?php else: ?>
  <h1>Install the Litpax website</h1>
  <p class="muted">This puts the full website and its admin panel into this folder:<br><code><?= h($root) ?></code></p>
  <?php if ($err): ?><p class="note bad"><?= h($err) ?></p><?php endif; ?>
  <ul class="chk">
  <?php foreach ($checks as [$label, $ok, $detail, $req]): ?>
    <li><span class="dot <?= $ok === true ? 'y' : ($ok === false && $req ? 'n' : 'w') ?>"><?= $ok === true ? '✓' : ($ok === false && $req ? '✕' : '!') ?></span><span><b><?= h($label) ?></b><?php if ($ok !== true): ?><br><span class="small muted"><?= h($detail) ?></span><?php endif; ?></span></li>
  <?php endforeach; ?>
  </ul>
  <?php if ($blocking): ?>
    <p class="note bad">Fix the items marked ✕, then reload this page.</p>
  <?php else: ?>
    <form method="post">
      <?php if ($ph): ?><p class="note">This folder has a placeholder page (<?= h(implode(', ', $ph)) ?>). It will be moved into a backup folder so your new site shows instead.</p><?php endif; ?>
      <?php if ($other): ?><p class="note warn">This folder already has other files: <?= h(implode(', ', array_slice($other, 0, 8))) . (count($other) > 8 ? '…' : '') ?>. They are left alone, but files with the same names as the website's would be replaced. If this folder holds another website, use an empty folder instead.</p><?php endif; ?>
      <?php if (is_https()): ?>
        <label class="c"><input type="checkbox" name="https" value="1" checked> <span><b>Always use the secure address (https)</b><br><span class="small muted">Recommended. Your SSL certificate is already working.</span></span></label>
      <?php else: ?>
        <p class="note small">You opened this page without https. When your free SSL certificate is active (Hostinger: hPanel → Security → SSL), open the installer at <code>https://</code> to turn on secure redirects, or do it later.</p>
      <?php endif; ?>
      <label class="c"><input type="checkbox" name="agree" value="1" required> <span>Unpack the Litpax website into this folder.</span></label>
      <button class="btn" type="submit">Install</button>
    </form>
  <?php endif; ?>
  <p class="small muted" style="margin:16px 0 0">Package <?= h(LPXI_VERSION) ?> · built <?= h(LPXI_BUILT) ?></p>
<?php endif; ?>
</main></body></html>
<?php __halt_compiler();
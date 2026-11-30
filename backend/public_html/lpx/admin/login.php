<?php
declare(strict_types=1);
lpx_session();
$err = '';
if (is_post()) {
    csrf_check();
    $email = strtolower(post('email')); $pass = (string) ($_POST['pass'] ?? '');
    if (login_blocked()) {
        $err = 'Too many attempts. Please wait 15 minutes and try again.';
    } else {
        $u = row('SELECT * FROM users WHERE email = ? AND active = 1', [$email]);
        if ($u && password_verify($pass, $u['pass'])) {
            session_regenerate_id(true);
            $_SESSION['uid'] = (int) $u['id'];
            $_SESSION['csrf'] = bin2hex(random_bytes(24));
            if (password_needs_rehash($u['pass'], PASSWORD_DEFAULT)) update('users', ['pass' => password_hash($pass, PASSWORD_DEFAULT)], (int) $u['id']);
            update('users', ['last_login' => now()], (int) $u['id']);
            q('DELETE FROM login_attempts WHERE ip = ?', [client_ip()]);
            audit('login');
            $next = get('next');
            go($next !== '' && preg_match('~^/admin/\?[\w=&%.-]*$~', $next) ? $next : adm_url('dashboard'));
        }
        insert('login_attempts', ['ip' => client_ip(), 'email' => mb_substr($email, 0, 190), 'created_at' => now()]);
        q('DELETE FROM login_attempts WHERE created_at < ?', [date('Y-m-d H:i:s', time() - 86400)]);
        $err = 'That email and password do not match.';
    }
}
header('Cache-Control: no-store'); header('X-Frame-Options: DENY');
$next = get('next', ($_SERVER['REQUEST_URI'] ?? '') !== '/admin/' && get('p') !== 'login' ? (string) ($_SERVER['REQUEST_URI'] ?? '') : '');
?><!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>Log in · Litpax admin</title><link rel="stylesheet" href="/assets/admin.css?v=<?= LPX_VERSION ?>"></head>
<body class="auth"><main class="auth-box">
<div class="auth-logo"><span class="lg">L</span> Litpax <b>website manager</b></div>
<h1>Log in</h1><p class="muted">Enquiries, products, blog and SEO in one place.</p>
<?php if ($err): ?><p class="note bad" role="alert"><?= e($err) ?></p><?php endif; ?>
<form method="post" action="/admin/?p=login&amp;next=<?= e(rawurlencode($next)) ?>" class="form"><?= csrf_field() ?>
  <label>Email<input name="email" type="email" required autocomplete="username" value="<?= e(post('email')) ?>" autofocus></label>
  <label>Password<input name="pass" type="password" required autocomplete="current-password"></label>
  <button class="btn" type="submit">Log in</button>
</form>
<p class="muted small" style="margin-top:16px">Forgot your password? Ask an administrator to reset it from <b>Team</b>.</p>
</main></body></html>

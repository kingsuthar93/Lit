<?php
declare(strict_types=1);
$me = current_user();
const ROLE_HELP = [
    'admin' => 'Everything, including settings, team and deleting records.',
    'sales' => 'All enquiries and dealers. Can assign enquiries.',
    'service' => 'Enquiries assigned to them or not yet assigned.',
    'editor' => 'Products, blog and SEO. No customer data.',
];

/* ---------- my account ---------- */
if ($p === 'account') {
    if (is_post()) {
        $name = mb_substr(post('name'), 0, 120);
        $cur = (string) ($_POST['current'] ?? ''); $new = (string) ($_POST['new'] ?? '');
        if ($name !== '' && $name !== $me['name']) { update('users', ['name' => $name], (int) $me['id']); flash('Name updated.'); }
        if ($new !== '') {
            if (!password_verify($cur, $me['pass'])) flash('Your current password is not correct.', 'bad');
            elseif (strlen($new) < 10) flash('Use at least 10 characters for the new password.', 'bad');
            elseif ($new !== (string) ($_POST['new2'] ?? '')) flash('The new passwords do not match.', 'bad');
            else { update('users', ['pass' => password_hash($new, PASSWORD_DEFAULT)], (int) $me['id']); session_regenerate_id(true); audit('account.password'); flash('Password changed.'); }
        }
        go(adm_url('account'));
    }
    adm_head('My account', 'account');
    adm_top('My account', '', e($me['email']) . ' · ' . e(LPX_ROLES[$me['role']]) . ' · last login ' . fmt_date($me['last_login']));
    echo '<form class="card form" method="post" style="max-width:560px" autocomplete="off">' . csrf_field()
        . '<label>Your name<input name="name" value="' . e($me['name']) . '" maxlength="120"></label>'
        . '<fieldset><legend>Change password</legend><label>Current password<input type="password" name="current" autocomplete="current-password"></label><div class="g2"><label>New password<input type="password" name="new" minlength="10" autocomplete="new-password"></label><label>Repeat new password<input type="password" name="new2" minlength="10" autocomplete="new-password"></label></div></fieldset>'
        . '<button class="btn" type="submit" style="justify-self:start">Save</button></form>';
    adm_foot(); exit;
}

/* ---------- activity log ---------- */
if ($p === 'audit') {
    $per = 50; $pg = max(1, (int) get('pg', '1'));
    $w = '1=1'; $a = [];
    if (ctype_digit(get('u'))) { $w .= ' AND user_id = ?'; $a[] = (int) get('u'); }
    $total = (int) val("SELECT COUNT(*) FROM audit WHERE $w", $a);
    $list = rows("SELECT * FROM audit WHERE $w ORDER BY id DESC LIMIT $per OFFSET " . (($pg - 1) * $per), $a);
    adm_head('Activity log', 'audit');
    adm_top('Activity log', '', 'Who changed what, and when.');
    $opt = '<option value="">Everyone</option>'; foreach (rows('SELECT id, name FROM users ORDER BY name') as $x) $opt .= '<option value="' . $x['id'] . '"' . (get('u') === (string) $x['id'] ? ' selected' : '') . '>' . e($x['name']) . '</option>';
    echo '<form class="filters"><input type="hidden" name="p" value="audit"><select name="u" onchange="this.form.submit()" aria-label="Person">' . $opt . '</select></form>';
    echo '<div class="tbl-wrap"><table class="tbl"><thead><tr><th>When</th><th>Who</th><th>Action</th><th class="hide-sm">Detail</th><th class="hide-sm">IP</th></tr></thead><tbody>';
    foreach ($list as $r) echo '<tr><td title="' . e(fmt_date($r['created_at'])) . '">' . ago($r['created_at']) . '</td><td>' . e(user_name($r['user_id'])) . '</td><td><code>' . e($r['action']) . '</code></td><td class="hide-sm small">' . e($r['detail']) . '</td><td class="hide-sm small muted">' . e($r['ip']) . '</td></tr>';
    if (!$list) echo '<tr><td colspan="5" class="empty">Nothing yet.</td></tr>';
    echo '</tbody></table></div>' . pager($total, $pg, $per, array_filter(['p' => 'audit', 'u' => get('u')]));
    adm_foot(); exit;
}

/* ---------- one team member ---------- */
if ($p === 'user') {
    $id = (int) get('id');
    $r = $id ? row('SELECT * FROM users WHERE id = ?', [$id]) : null;
    if ($id && !$r) go(adm_url('users'));
    $err = '';
    if (is_post()) {
        $d = ['name' => mb_substr(post('name'), 0, 120), 'email' => strtolower(mb_substr(post('email'), 0, 190)), 'role' => isset(LPX_ROLES[post('role')]) ? post('role') : 'sales', 'active' => isset($_POST['active']) ? 1 : 0];
        $pass = (string) ($_POST['pass'] ?? '');
        $admins = (int) val("SELECT COUNT(*) FROM users WHERE role = 'admin' AND active = 1 AND id <> ?", [$id]);
        if ($d['name'] === '' || !filter_var($d['email'], FILTER_VALIDATE_EMAIL)) $err = 'Name and a valid email are required.';
        elseif (row('SELECT id FROM users WHERE email = ? AND id <> ?', [$d['email'], $id])) $err = 'Someone already uses that email.';
        elseif (!$r && strlen($pass) < 10) $err = 'Set a starting password of at least 10 characters.';
        elseif ($pass !== '' && strlen($pass) < 10) $err = 'Passwords need at least 10 characters.';
        elseif ($r && (int) $r['id'] === (int) $me['id'] && ($d['role'] !== 'admin' || !$d['active'])) $err = 'You cannot remove your own admin access or deactivate yourself.';
        elseif ($r && $r['role'] === 'admin' && ($d['role'] !== 'admin' || !$d['active']) && $admins === 0) $err = 'Keep at least one active administrator.';
        else {
            if ($pass !== '') $d['pass'] = password_hash($pass, PASSWORD_DEFAULT);
            if ($r) { update('users', $d, $id); audit('user.update', $d['email'] . ' · ' . $d['role'] . ($d['active'] ? '' : ' · inactive') . ($pass ? ' · password reset' : '')); }
            else { $id = insert('users', $d + ['created_at' => now()]); audit('user.create', $d['email'] . ' · ' . $d['role']); }
            if (!$d['active']) q('UPDATE enquiries SET assigned_to = NULL WHERE assigned_to = ? AND status IN (\'new\',\'contacted\',\'quoted\')', [$id]);
            flash($r ? 'Saved.' : 'Team member added. Share the login address ' . base_url() . '/admin/ and their password with them privately.');
            go(adm_url('user', ['id' => $id]));
        }
        $r = array_merge($r ?? [], $d);
    }
    $r = $r ?? ['name' => '', 'email' => '', 'role' => 'sales', 'active' => 1, 'last_login' => null];
    adm_head($id ? $r['name'] : 'Add team member', 'users');
    adm_top($id ? e($r['name']) : 'Add team member', '<a class="btn line" href="' . adm_url('users') . '">All team</a>', $id ? 'Last login ' . fmt_date($r['last_login']) : '');
    if ($err) echo '<p class="note bad">' . e($err) . '</p>';
    $roles = ''; foreach (LPX_ROLES as $k => $l) $roles .= '<label class="check" style="align-items:flex-start"><input type="radio" name="role" value="' . $k . '"' . ($r['role'] === $k ? ' checked' : '') . '><span><b>' . e($l) . '</b><br><span class="muted small">' . e(ROLE_HELP[$k]) . '</span></span></label>';
    echo '<form class="split" method="post" autocomplete="off">' . csrf_field() . '<div class="card form">'
        . '<div class="g2"><label>Name *<input name="name" value="' . e($r['name']) . '" required maxlength="120"></label><label>Email (login) *<input name="email" type="email" value="' . e($r['email']) . '" required maxlength="190"></label></div>'
        . '<label>' . ($id ? 'Reset password <small>leave empty to keep the current one</small>' : 'Starting password *') . '<input name="pass" type="text" minlength="10" autocomplete="new-password" placeholder="10+ characters"></label>'
        . '<label class="check"><input type="checkbox" name="active" value="1"' . ($r['active'] ? ' checked' : '') . '> Active (can log in)</label></div>'
        . '<div class="card form"><span class="lbl">Role</span>' . $roles . '<button class="btn" type="submit">Save</button></div></form>';
    adm_foot(); exit;
}

/* ---------- team list ---------- */
$list = rows('SELECT * FROM users ORDER BY active DESC, name');
adm_head('Team', 'users');
adm_top('Team', '<a class="btn" href="' . adm_url('user') . '">' . ico('plus') . 'Add team member</a>', 'Give each person their own login. Their actions show in the activity log.');
echo '<div class="tbl-wrap"><table class="tbl"><thead><tr><th>Name</th><th>Role</th><th class="hide-sm">Open enquiries</th><th class="hide-sm">Last login</th><th>Status</th></tr></thead><tbody>';
$open = array_column(rows("SELECT assigned_to, COUNT(*) n FROM enquiries WHERE status IN ('new','contacted','quoted') AND assigned_to IS NOT NULL GROUP BY assigned_to"), 'n', 'assigned_to');
foreach ($list as $r) echo '<tr><td><a class="row-link" href="' . adm_url('user', ['id' => $r['id']]) . '">' . e($r['name']) . '</a><br><span class="muted small">' . e($r['email']) . '</span></td><td>' . e(LPX_ROLES[$r['role']] ?? $r['role']) . '</td><td class="hide-sm">' . (int) ($open[$r['id']] ?? 0) . '</td><td class="hide-sm">' . ago($r['last_login']) . '</td><td>' . ($r['active'] ? bdg('won', 'Active') : bdg('lost', 'Inactive')) . '</td></tr>';
echo '</tbody></table></div>';
adm_foot();

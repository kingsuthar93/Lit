<?php
declare(strict_types=1);
const DL_STATUSES = ['applied' => 'New application', 'approved' => 'Approved dealer', 'rejected' => 'Not approved'];
$fields = ['firm' => 190, 'contact' => 150, 'phone' => 40, 'email' => 190, 'address' => 255, 'city' => 120, 'state' => 120, 'categories' => 255];

if ($p === 'dealers_export') {
    audit('dealers.export');
    header('Content-Type: text/csv; charset=UTF-8');
    header('Content-Disposition: attachment; filename="litpax-dealers-' . date('Y-m-d') . '.csv"');
    $out = fopen('php://output', 'w'); fwrite($out, "\xEF\xBB\xBF");
    fputcsv($out, ['ID', 'Applied', 'Status', 'Firm', 'Contact', 'Phone', 'Email', 'Address', 'City', 'State', 'Interested in', 'On website', 'Notes']);
    foreach (rows('SELECT * FROM dealers ORDER BY id DESC') as $r) {
        $c = [$r['id'], $r['created_at'], DL_STATUSES[$r['status']] ?? $r['status'], $r['firm'], $r['contact'], $r['phone'], $r['email'], $r['address'], $r['city'], $r['state'], $r['categories'], $r['show_public'] ? 'Yes' : 'No', $r['notes']];
        fputcsv($out, array_map(fn($x) => is_string($x) && preg_match('/^[=+\-@\t\r]/', $x) ? "'" . $x : $x, $c));
    }
    exit;
}

if ($p === 'dealer') {
    $id = (int) get('id');
    $r = $id ? row('SELECT * FROM dealers WHERE id = ?', [$id]) : null;
    if ($id && !$r) { flash('Dealer not found.', 'bad'); go(adm_url('dealers')); }
    $err = '';
    if (is_post()) {
        if (post('act') === 'delete' && can('enquiries.delete') && $r) {
            q('DELETE FROM dealers WHERE id = ?', [$id]); audit('dealer.delete', $r['firm']); clear_cache();
            flash('Dealer removed.'); go(adm_url('dealers'));
        }
        $d = [];
        foreach ($fields as $f => $max) $d[$f] = mb_substr(post($f), 0, $max);
        $d['status'] = isset(DL_STATUSES[post('status')]) ? post('status') : 'applied';
        $d['show_public'] = isset($_POST['show_public']) && $d['status'] === 'approved' ? 1 : 0;
        $d['notes'] = mb_substr(post('notes'), 0, 4000);
        $d['updated_at'] = now();
        if ($d['firm'] === '' || $d['phone'] === '') $err = 'Firm name and phone are required.';
        elseif ($d['email'] !== '' && !filter_var($d['email'], FILTER_VALIDATE_EMAIL)) $err = 'Please check the email address.';
        else {
            if ($r) { update('dealers', $d, $id); audit('dealer.update', $d['firm'] . ' · ' . $d['status']); }
            else { $id = insert('dealers', $d + ['created_at' => now()]); audit('dealer.create', $d['firm']); }
            flash('Dealer saved.' . ($d['show_public'] ? ' It now shows on the /dealers page.' : ''));
            go(adm_url('dealer', ['id' => $id]));
        }
        $r = array_merge($r ?? [], $d);
    }
    $r = $r ?? array_fill_keys(array_keys($fields), '') + ['status' => 'approved', 'show_public' => 0, 'notes' => '', 'created_at' => null];
    adm_head($id ? $r['firm'] : 'Add dealer', 'dealers');
    $acts = $id && $r['phone'] ? '<a class="btn wa" target="_blank" rel="noopener" href="https://wa.me/' . e(wa_number($r['phone'])) . '?text=' . rawurlencode('Hello ' . $r['contact'] . ', this is Litpax Technology regarding your dealership application.') . '">WhatsApp</a><a class="btn navy" href="tel:' . e(clean_phone($r['phone'])) . '">' . ico('phone') . 'Call</a>' : '';
    adm_top($id ? e($r['firm']) . ' ' . bdg($r['status'], DL_STATUSES[$r['status']] ?? '') : 'Add a dealer', $acts, $id ? 'Applied ' . fmt_date($r['created_at']) : 'Add an existing dealer so they appear in your list and, if you choose, on the website.');
    if ($err) echo '<p class="note bad">' . e($err) . '</p>';
    $in = fn($f, $label, $type = 'text') => '<label>' . $label . '<input name="' . $f . '" type="' . $type . '" value="' . e($r[$f] ?? '') . '" maxlength="' . $fields[$f] . '"></label>';
    $stOpt = ''; foreach (DL_STATUSES as $k => $l) $stOpt .= '<option value="' . $k . '"' . ($r['status'] === $k ? ' selected' : '') . '>' . e($l) . '</option>';
    echo '<form class="split" method="post">' . csrf_field() . '<div class="card form">'
        . '<div class="g2">' . $in('firm', 'Firm name *') . $in('contact', 'Contact person') . '</div>'
        . '<div class="g2">' . $in('phone', 'Phone *', 'tel') . $in('email', 'Email', 'email') . '</div>'
        . $in('address', 'Address') . '<div class="g2">' . $in('city', 'City') . $in('state', 'State') . '</div>'
        . $in('categories', 'Interested in / sells')
        . '<label>Internal notes<textarea name="notes" rows="4">' . e($r['notes'] ?? '') . '</textarea></label></div>'
        . '<div><div class="card form"><label>Status<select name="status">' . $stOpt . '</select></label>'
        . '<label class="check"><input type="checkbox" name="show_public" value="1"' . (!empty($r['show_public']) ? ' checked' : '') . '> Show on the website’s dealer list</label><p class="muted small" style="margin:0">Only approved dealers are shown. Their firm name, city, state and phone appear publicly.</p>'
        . '<button class="btn" type="submit">Save dealer</button></div></div></form>';
    if ($id && can('enquiries.delete')) echo '<form method="post" onsubmit="return confirm(\'Remove this dealer permanently?\')">' . csrf_field() . '<input type="hidden" name="act" value="delete"><button class="btn danger sm">Remove dealer</button></form>';
    adm_foot();
    exit;
}

$st = get('status');
$w = '1=1'; $a = [];
if (isset(DL_STATUSES[$st])) { $w .= ' AND status = ?'; $a[] = $st; }
if ($q = get('q')) { $w .= ' AND (firm LIKE ? OR contact LIKE ? OR phone LIKE ? OR city LIKE ? OR state LIKE ?)'; $l = "%$q%"; array_push($a, $l, $l, $l, $l, $l); }
$list = rows("SELECT * FROM dealers WHERE $w ORDER BY CASE status WHEN 'applied' THEN 0 ELSE 1 END, id DESC LIMIT 500", $a);
$counts = array_column(rows('SELECT status, COUNT(*) n FROM dealers GROUP BY status'), 'n', 'status');
adm_head('Dealers', 'dealers');
adm_top('Dealers', '<a class="btn line" href="' . adm_url('dealers_export') . '">' . ico('dl') . 'Export CSV</a><a class="btn" href="' . adm_url('dealer') . '">' . ico('plus') . 'Add dealer</a>', 'Applications from <a href="/dealers" target="_blank">/dealers</a> arrive here. Approve them to build your dealer network.');
$tabs = '<a href="' . adm_url('dealers') . '"' . ($st === '' ? ' class="on"' : '') . '>All <b>' . array_sum($counts) . '</b></a>';
foreach (DL_STATUSES as $k => $l) $tabs .= '<a href="' . adm_url('dealers', ['status' => $k]) . '"' . ($st === $k ? ' class="on"' : '') . '>' . e($l) . ' <b>' . ($counts[$k] ?? 0) . '</b></a>';
echo '<nav class="tabs">' . $tabs . '</nav><form class="filters" method="get"><input type="hidden" name="p" value="dealers"><input type="hidden" name="status" value="' . e($st) . '"><input type="search" name="q" value="' . e(get('q')) . '" placeholder="Search firm, city, phone…"><button class="btn navy sm">Search</button></form>';
if (!$list) echo '<div class="tbl-wrap"><p class="empty">No dealers here yet.</p></div>';
else {
    echo '<div class="tbl-wrap"><table class="tbl"><thead><tr><th>Firm</th><th>Location</th><th class="hide-sm">Interested in</th><th>Status</th><th class="hide-sm">On site</th><th class="hide-sm">Received</th></tr></thead><tbody>';
    foreach ($list as $r) echo '<tr class="' . ($r['status'] === 'applied' ? 'new' : '') . '"><td><a class="row-link" href="' . adm_url('dealer', ['id' => $r['id']]) . '">' . e($r['firm']) . '</a><br><span class="muted small">' . e($r['contact']) . ' · ' . e($r['phone']) . '</span></td><td>' . e(trim($r['city'] . ', ' . $r['state'], ', ')) . '</td><td class="hide-sm small">' . e($r['categories']) . '</td><td>' . bdg($r['status'], DL_STATUSES[$r['status']] ?? '') . '</td><td class="hide-sm">' . ($r['show_public'] ? 'Yes' : '—') . '</td><td class="hide-sm">' . ago($r['created_at']) . '</td></tr>';
    echo '</tbody></table></div>';
}
adm_foot();

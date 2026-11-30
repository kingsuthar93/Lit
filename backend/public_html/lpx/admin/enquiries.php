<?php
declare(strict_types=1);
$u = current_user();
$scope = can('enquiries.all') ? '' : ' AND (assigned_to = ' . (int) $u['id'] . ' OR assigned_to IS NULL)';
$staff = rows("SELECT id, name, role FROM users WHERE active = 1 AND role IN ('admin','sales','service') ORDER BY name");

function enq_filters(string $scope): array
{
    $w = '1=1' . $scope; $a = [];
    $st = get('status'); if (isset(ENQ_STATUSES[$st])) { $w .= ' AND status = ?'; $a[] = $st; }
    $ty = get('type'); if (isset(ENQ_TYPES[$ty])) { $w .= ' AND type = ?'; $a[] = $ty; }
    $as = get('who');
    if ($as === 'none') $w .= ' AND assigned_to IS NULL';
    elseif ($as === 'me') { $w .= ' AND assigned_to = ?'; $a[] = (int) current_user()['id']; }
    elseif (ctype_digit($as)) { $w .= ' AND assigned_to = ?'; $a[] = (int) $as; }
    if ($q = get('q')) { $w .= ' AND (name LIKE ? OR phone LIKE ? OR email LIKE ? OR city LIKE ? OR product LIKE ? OR message LIKE ?)'; $l = '%' . $q . '%'; array_push($a, $l, $l, $l, $l, $l, $l); }
    if (preg_match('/^\d{4}-\d{2}-\d{2}$/', get('from'))) { $w .= ' AND created_at >= ?'; $a[] = get('from') . ' 00:00:00'; }
    if (preg_match('/^\d{4}-\d{2}-\d{2}$/', get('to'))) { $w .= ' AND created_at <= ?'; $a[] = get('to') . ' 23:59:59'; }
    return [$w, $a];
}

function enq_get(int $id, string $scope): array
{
    $r = row('SELECT * FROM enquiries WHERE id = ?' . $scope, [$id]);
    if (!$r) { flash('That enquiry was not found, or it is assigned to someone else.', 'bad'); go(adm_url('enquiries')); }
    return $r;
}

/* ---------- CSV export ---------- */
if ($p === 'enquiries_export') {
    [$w, $a] = enq_filters($scope);
    audit('enquiries.export', get('status') ?: 'all');
    header('Content-Type: text/csv; charset=UTF-8');
    header('Content-Disposition: attachment; filename="litpax-enquiries-' . date('Y-m-d') . '.csv"');
    $out = fopen('php://output', 'w');
    fwrite($out, "\xEF\xBB\xBF");
    fputcsv($out, ['ID', 'Date', 'Type', 'Status', 'Name', 'Phone', 'Email', 'City', 'Product', 'Option', 'Quantity', 'Message', 'Page', 'Channel', 'Assigned to']);
    foreach (rows("SELECT * FROM enquiries WHERE $w ORDER BY id DESC", $a) as $r) {
        $cells = [$r['id'], $r['created_at'], ENQ_TYPES[$r['type']] ?? $r['type'], ENQ_STATUSES[$r['status']] ?? $r['status'], $r['name'], $r['phone'], $r['email'], $r['city'], $r['product'], $r['details'], $r['quantity'], $r['message'], $r['page'], $r['channel'], user_name($r['assigned_to'])];
        // stop spreadsheet formula injection
        $cells = array_map(fn($c) => is_string($c) && preg_match('/^[=+\-@\t\r]/', $c) ? "'" . $c : $c, $cells);
        fputcsv($out, $cells);
    }
    exit;
}

/* ---------- one enquiry ---------- */
if ($p === 'enquiry') {
    $id = (int) get('id');
    $r = enq_get($id, $scope);
    if (is_post()) {
        $act = post('act');
        if ($act === 'update') {
            $st = post('status'); $as = post('assigned_to');
            $data = ['updated_at' => now()];
            $log = [];
            if (isset(ENQ_STATUSES[$st]) && $st !== $r['status']) { $data['status'] = $st; $log[] = 'Status: ' . ENQ_STATUSES[$r['status']] . ' → ' . ENQ_STATUSES[$st]; }
            if (can('enquiries.all')) {
                $asId = ctype_digit($as) ? (int) $as : null;
                if ($asId !== null && !in_array($asId, array_map('intval', array_column($staff, 'id')), true)) $asId = null;
                if ($asId !== ($r['assigned_to'] !== null ? (int) $r['assigned_to'] : null)) { $data['assigned_to'] = $asId; $log[] = 'Assigned to ' . ($asId ? user_name($asId) : 'nobody'); }
            }
            $note = mb_substr(post('note'), 0, 4000);
            update('enquiries', $data, $id);
            if ($log) insert('enquiry_notes', ['enquiry_id' => $id, 'user_id' => $u['id'], 'note' => '• ' . implode("\n• ", $log), 'created_at' => now()]);
            if ($note !== '') insert('enquiry_notes', ['enquiry_id' => $id, 'user_id' => $u['id'], 'note' => $note, 'created_at' => now()]);
            audit('enquiry.update', '#' . $id . ' ' . implode('; ', $log));
            flash('Saved.');
        } elseif ($act === 'delete' && can('enquiries.delete')) {
            q('DELETE FROM enquiry_notes WHERE enquiry_id = ?', [$id]);
            q('DELETE FROM enquiries WHERE id = ?', [$id]);
            audit('enquiry.delete', '#' . $id . ' ' . $r['name'] . ' ' . $r['phone']);
            flash('Enquiry #' . $id . ' deleted.');
            go(adm_url('enquiries'));
        }
        go(adm_url('enquiry', ['id' => $id]));
    }
    // opening a new enquiry marks it as seen by moving it on only when staff choose; show "new" until then
    $notes = rows('SELECT * FROM enquiry_notes WHERE enquiry_id = ? ORDER BY id DESC', [$id]);
    $prev = val('SELECT id FROM enquiries WHERE id > ?' . $scope . ' ORDER BY id ASC LIMIT 1', [$id]);
    $next = val('SELECT id FROM enquiries WHERE id < ?' . $scope . ' ORDER BY id DESC LIMIT 1', [$id]);
    $first = explode(' ', trim($r['name']))[0] ?? '';
    $waText = 'Hello ' . $first . ', this is ' . explode(' ', $u['name'])[0] . ' from Litpax Technology. Thank you for your enquiry' . ($r['product'] && $r['type'] !== 'catalogue' ? ' about the ' . $r['product'] : '') . '. ';
    $acts = '';
    if ($r['phone']) {
        $acts .= '<a class="btn wa" target="_blank" rel="noopener" href="https://wa.me/' . e(wa_number($r['phone'])) . '?text=' . rawurlencode($waText) . '">Reply on WhatsApp</a>';
        $acts .= '<a class="btn navy" href="tel:' . e(clean_phone($r['phone'])) . '">' . ico('phone') . 'Call</a>';
    }
    if ($r['email']) $acts .= '<a class="btn line" href="mailto:' . e($r['email']) . '?subject=' . rawurlencode('Your Litpax enquiry') . '&body=' . rawurlencode($waText) . '">Email</a>';

    adm_head('Enquiry #' . $id, 'enquiries');
    adm_top(e($r['name'] ?: 'Catalogue list') . ' ' . bdg($r['status'], ENQ_STATUSES[$r['status']] ?? ''), $acts, 'Enquiry #' . $id . ' · ' . e(ENQ_TYPES[$r['type']] ?? $r['type']) . ' · received ' . fmt_date($r['created_at']) . ' (' . ago($r['created_at']) . ')');
    $kv = [
        'Phone' => $r['phone'] ? '<a href="tel:' . e(clean_phone($r['phone'])) . '">' . e($r['phone']) . '</a>' : '—',
        'Email' => $r['email'] ? '<a href="mailto:' . e($r['email']) . '">' . e($r['email']) . '</a>' : '—',
        'City' => e($r['city'] ?: '—'), 'Product' => e($r['product'] ?: '—'), 'Option' => e($r['details'] ?: '—'), 'Quantity' => e($r['quantity'] ?: '—'),
        'From page' => $r['page'] ? '<a href="' . e($r['page']) . '" target="_blank" rel="noopener">' . e($r['page']) . '</a>' : '—',
        'Sent via' => e($r['channel'] === 'whatsapp' ? 'Website form, then WhatsApp' : ($r['channel'] === 'email' ? 'Website form, then email' : 'Website form')),
        'Assigned to' => e(user_name($r['assigned_to'])),
    ];
    $dl = ''; foreach ($kv as $k => $v) $dl .= '<dt>' . e($k) . '</dt><dd>' . $v . '</dd>';
    $tl = ''; foreach ($notes as $n) $tl .= '<div class="tl"><small>' . e(user_name($n['user_id'])) . ' · ' . fmt_date($n['created_at']) . '</small><div style="white-space:pre-wrap">' . e($n['note']) . '</div></div>';
    $stOpt = ''; foreach (ENQ_STATUSES as $k => $l) $stOpt .= '<option value="' . $k . '"' . ($k === $r['status'] ? ' selected' : '') . '>' . e($l) . '</option>';
    $asOpt = '<option value="">Nobody</option>'; foreach ($staff as $s) $asOpt .= '<option value="' . $s['id'] . '"' . ((int) $r['assigned_to'] === (int) $s['id'] ? ' selected' : '') . '>' . e($s['name']) . '</option>';
    echo '<div class="split"><div>'
        . '<div class="card"><h2>Details</h2><dl class="kv">' . $dl . '</dl>' . ($r['message'] ? '<h2 style="margin-top:18px">Message</h2><div class="msg">' . e($r['message']) . '</div>' : '') . '</div>'
        . '<div class="card"><h2>History & notes</h2>' . ($tl ? '<div class="timeline">' . $tl . '</div>' : '<p class="muted">No notes yet. Add what was discussed, the price quoted, or the next follow-up date.</p>') . '</div>'
        . '<div style="display:flex;justify-content:space-between;gap:10px">' . ($prev ? '<a class="btn line sm" href="' . adm_url('enquiry', ['id' => $prev]) . '">← Newer</a>' : '<span></span>') . ($next ? '<a class="btn line sm" href="' . adm_url('enquiry', ['id' => $next]) . '">Older →</a>' : '') . '</div>'
        . '</div><div>'
        . '<form class="card form" method="post">' . csrf_field() . '<input type="hidden" name="act" value="update"><h2 style="margin:0">Update</h2>'
        . '<label>Status<select name="status">' . $stOpt . '</select></label>'
        . (can('enquiries.all') ? '<label>Assigned to<select name="assigned_to">' . $asOpt . '</select></label>' : '')
        . '<label>Add a note<textarea name="note" rows="4" placeholder="Called, quoted ₹… for 10 units, follow up on Friday"></textarea></label>'
        . '<button class="btn" type="submit">Save</button></form>'
        . (can('enquiries.delete') ? '<form class="card" method="post" onsubmit="return confirm(\'Delete enquiry #' . $id . ' from ' . e(addslashes($r['name'])) . ' permanently? This cannot be undone.\')">' . csrf_field() . '<input type="hidden" name="act" value="delete"><p class="muted small" style="margin-top:0">Spam or a test? Remove it permanently.</p><button class="btn danger sm" type="submit">Delete enquiry</button></form>' : '')
        . '</div></div>';
    adm_foot();
    exit;
}

/* ---------- list ---------- */
if (is_post() && post('act') === 'bulk') {
    $ids = array_map('intval', is_array($_POST['ids'] ?? null) ? $_POST['ids'] : []);
    $st = post('status');
    if ($ids && isset(ENQ_STATUSES[$st])) {
        $n = 0;
        foreach ($ids as $id) if (row('SELECT id FROM enquiries WHERE id = ?' . $scope, [$id])) { update('enquiries', ['status' => $st, 'updated_at' => now()], $id); $n++; }
        audit('enquiry.bulk', $n . ' → ' . $st);
        flash($n . ' enquir' . ($n === 1 ? 'y' : 'ies') . ' marked ' . ENQ_STATUSES[$st] . '.');
    }
    go('/admin/?' . (string) parse_url((string) ($_SERVER['REQUEST_URI'] ?? ''), PHP_URL_QUERY));
}
[$w, $a] = enq_filters($scope);
$per = 30; $pg = max(1, (int) get('pg', '1'));
$total = (int) val("SELECT COUNT(*) FROM enquiries WHERE $w", $a);
$list = rows("SELECT * FROM enquiries WHERE $w ORDER BY id DESC LIMIT $per OFFSET " . (($pg - 1) * $per), $a);
$keep = array_filter(['p' => 'enquiries', 'status' => get('status'), 'type' => get('type'), 'who' => get('who'), 'q' => get('q'), 'from' => get('from'), 'to' => get('to')]);
$counts = array_column(rows("SELECT status, COUNT(*) n FROM enquiries WHERE 1=1$scope GROUP BY status"), 'n', 'status');

adm_head('Enquiries', 'enquiries');
adm_top('Enquiries', '<a class="btn line" href="/admin/?' . e(http_build_query(['p' => 'enquiries_export'] + $keep)) . '">' . ico('dl') . 'Export CSV</a>', $total . ' matching' . (can('enquiries.all') ? '' : ' · showing enquiries assigned to you or not yet assigned'));
$tabs = '<a href="' . adm_url('enquiries') . '"' . (get('status') === '' ? ' class="on"' : '') . '>All <b>' . array_sum($counts) . '</b></a>';
foreach (ENQ_STATUSES as $k => $l) $tabs .= '<a href="' . adm_url('enquiries', ['status' => $k]) . '"' . (get('status') === $k ? ' class="on"' : '') . '>' . e($l) . ' <b>' . ($counts[$k] ?? 0) . '</b></a>';
echo '<nav class="tabs">' . $tabs . '</nav>';
$tyOpt = '<option value="">All types</option>'; foreach (ENQ_TYPES as $k => $l) $tyOpt .= '<option value="' . $k . '"' . (get('type') === $k ? ' selected' : '') . '>' . e($l) . '</option>';
$whoOpt = '<option value="">Anyone</option><option value="me"' . (get('who') === 'me' ? ' selected' : '') . '>Assigned to me</option><option value="none"' . (get('who') === 'none' ? ' selected' : '') . '>Not assigned</option>';
if (can('enquiries.all')) foreach ($staff as $s) $whoOpt .= '<option value="' . $s['id'] . '"' . (get('who') === (string) $s['id'] ? ' selected' : '') . '>' . e($s['name']) . '</option>';
echo '<form class="filters" method="get"><input type="hidden" name="p" value="enquiries"><input type="hidden" name="status" value="' . e(get('status')) . '">'
    . '<input type="search" name="q" value="' . e(get('q')) . '" placeholder="Search name, phone, city, product…" aria-label="Search">'
    . '<select name="type" aria-label="Type">' . $tyOpt . '</select><select name="who" aria-label="Assigned">' . $whoOpt . '</select>'
    . '<input type="date" name="from" value="' . e(get('from')) . '" aria-label="From date"><input type="date" name="to" value="' . e(get('to')) . '" aria-label="To date">'
    . '<button class="btn navy sm" type="submit">Filter</button>' . (count($keep) > 1 ? '<a class="small" href="' . adm_url('enquiries') . '">Clear</a>' : '') . '</form>';

if (!$list) {
    echo '<div class="tbl-wrap"><p class="empty">' . ($total === 0 && count($keep) === 1 ? 'No enquiries yet. Every quote form, contact form and catalogue list sent from the website will land here.' : 'Nothing matches these filters.') . '</p></div>';
} else {
    $stOpt = ''; foreach (ENQ_STATUSES as $k => $l) $stOpt .= '<option value="' . $k . '">' . e($l) . '</option>';
    echo '<form method="post">' . csrf_field() . '<input type="hidden" name="act" value="bulk"><div class="tbl-wrap"><table class="tbl resp"><thead><tr><th><input type="checkbox" aria-label="Select all" onclick="document.querySelectorAll(\'.pick\').forEach(c=>c.checked=this.checked)"></th><th>Received</th><th>Name</th><th>Product</th><th class="hide-sm">City</th><th class="hide-sm">Type</th><th>Status</th><th class="hide-sm">Assigned</th></tr></thead><tbody>';
    foreach ($list as $r) {
        echo '<tr class="' . ($r['status'] === 'new' ? 'new' : '') . '"><td class="c-chk"><input class="pick" type="checkbox" name="ids[]" value="' . $r['id'] . '" aria-label="Select #' . $r['id'] . '"></td>'
            . '<td class="c-when" title="' . e(fmt_date($r['created_at'])) . '">' . ago($r['created_at']) . '</td>'
            . '<td class="c-name"><a class="row-link" href="' . adm_url('enquiry', ['id' => $r['id']]) . '">' . e($r['name'] ?: 'Catalogue list') . '</a><br><span class="muted small">' . e($r['phone']) . '</span></td>'
            . '<td class="c-prod">' . e(mb_strimwidth($r['product'], 0, 60, '…')) . ($r['details'] ? '<br><span class="muted small">' . e(mb_strimwidth($r['details'], 0, 50, '…')) . '</span>' : '') . '</td>'
            . '<td class="hide-sm">' . e($r['city']) . '</td><td class="hide-sm">' . e(ENQ_TYPES[$r['type']] ?? $r['type']) . '</td>'
            . '<td class="c-stat">' . bdg($r['status'], ENQ_STATUSES[$r['status']] ?? '') . '</td><td class="hide-sm">' . e(user_name($r['assigned_to'])) . '</td></tr>';
    }
    echo '</tbody></table></div><div class="filters" style="margin-top:12px"><span class="muted small">With selected:</span><select name="status" aria-label="New status">' . $stOpt . '</select><button class="btn line sm" type="submit">Change status</button></div></form>';
    echo pager($total, $pg, $per, $keep);
}
adm_foot();

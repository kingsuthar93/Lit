<?php
/** Receiving enquiries and dealer applications from the public site. */
declare(strict_types=1);

function lpx_str($v, int $max): string
{
    $s = is_string($v) ? $v : (is_numeric($v) ? (string) $v : '');
    $s = trim(preg_replace('/[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]/u', '', $s) ?? '');
    return mb_substr($s, 0, $max);
}

function lpx_valid_phone(string $p): bool { return (bool) preg_match('/^[+\d][\d\s-]{7,}$/', $p) && strlen(preg_replace('/\D/', '', $p)) >= 8; }

/** Too many submissions from one IP in 10 minutes? */
function lpx_flooding(string $table, int $limit): bool
{
    $since = date('Y-m-d H:i:s', time() - 600);
    if ($table === 'enquiries') return (int) val('SELECT COUNT(*) FROM enquiries WHERE ip = ? AND created_at > ?', [client_ip(), $since]) >= $limit;
    return (int) val("SELECT COUNT(*) FROM events WHERE type = 'dealer_post' AND label = ? AND created_at > ?", [client_ip(), $since]) >= $limit;
}

function lpx_notify(string $subject, array $fields, string $link): void
{
    $to = array_filter(array_map('trim', explode(',', setting('notify_emails'))));
    if (!$to) return;
    $rows = '';
    foreach ($fields as $k => $v) if ($v !== '' && $v !== null) $rows .= '<tr><td style="padding:6px 12px 6px 0;color:#65788a;vertical-align:top">' . e($k) . '</td><td style="padding:6px 0;color:#061c38"><b>' . nl2br(e($v)) . '</b></td></tr>';
    $html = '<div style="font-family:Arial,Helvetica,sans-serif;max-width:560px"><div style="background:#061c38;color:#fff;padding:16px 20px;border-radius:12px 12px 0 0;font-size:17px"><b>' . e($subject) . '</b></div>'
        . '<div style="border:1px solid #e0e6eb;border-top:0;padding:16px 20px;border-radius:0 0 12px 12px"><table style="font-size:14px;border-collapse:collapse">' . $rows . '</table>'
        . '<p style="margin:18px 0 0"><a href="' . e($link) . '" style="background:#ee5c5e;color:#fff;padding:10px 16px;border-radius:999px;text-decoration:none;font-weight:bold">Open in admin</a></p></div></div>';
    foreach ($to as $addr) if (filter_var($addr, FILTER_VALIDATE_EMAIL)) send_mail($addr, $subject, $html);
}

/**
 * Save an enquiry. Returns ['ok'=>bool, 'id'=>int|null, 'error'=>string|null].
 * Never throws for bad input; the visitor's WhatsApp flow must keep working.
 */
function lpx_save_enquiry(array $in): array
{
    if (lpx_str($in['website'] ?? '', 50) !== '') return ['ok' => true, 'id' => null]; // honeypot: pretend success
    $d = [
        'type'     => lpx_str($in['type'] ?? 'quote', 20),
        'name'     => lpx_str($in['name'] ?? '', 150),
        'phone'    => lpx_str($in['phone'] ?? '', 40),
        'email'    => lpx_str($in['email'] ?? '', 190),
        'city'     => lpx_str($in['city'] ?? '', 120),
        'product'  => lpx_str($in['product'] ?? '', 255),
        'details'  => lpx_str($in['details'] ?? '', 255),
        'quantity' => lpx_str($in['quantity'] ?? '', 40),
        'message'  => lpx_str($in['message'] ?? '', 4000),
        'page'     => lpx_str($in['page'] ?? '', 255),
        'channel'  => lpx_str($in['channel'] ?? 'whatsapp', 30),
    ];
    if (!isset(ENQ_TYPES[$d['type']])) $d['type'] = 'other';
    if (!in_array($d['channel'], ['whatsapp', 'email', 'form'], true)) $d['channel'] = 'form';
    if ($d['email'] !== '' && !filter_var($d['email'], FILTER_VALIDATE_EMAIL)) $d['email'] = '';
    $isList = $d['type'] === 'catalogue';
    if (!$isList && ($d['name'] === '' || !lpx_valid_phone($d['phone']))) return ['ok' => false, 'id' => null, 'error' => 'Name and a valid phone number are required.'];
    if ($isList && $d['product'] === '') return ['ok' => false, 'id' => null, 'error' => 'No products selected.'];
    if (lpx_flooding('enquiries', 8)) return ['ok' => false, 'id' => null, 'error' => 'Too many enquiries. Please try again later.'];

    // the same person pressing the button twice
    $since = date('Y-m-d H:i:s', time() - 180);
    $dupe = $isList
        ? row('SELECT id FROM enquiries WHERE ip = ? AND product = ? AND created_at > ?', [client_ip(), $d['product'], $since])
        : row('SELECT id FROM enquiries WHERE phone = ? AND product = ? AND created_at > ?', [$d['phone'], $d['product'], $since]);
    if ($dupe) return ['ok' => true, 'id' => (int) $dupe['id']];

    $t = now();
    $id = insert('enquiries', $d + ['status' => 'new', 'assigned_to' => null, 'ip' => client_ip(), 'created_at' => $t, 'updated_at' => $t]);
    $title = $isList ? 'Catalogue list' : (ENQ_TYPES[$d['type']] . ' – ' . $d['name']);
    lpx_notify('New website enquiry: ' . $title, [
        'Type' => ENQ_TYPES[$d['type']], 'Name' => $d['name'], 'Phone' => $d['phone'], 'Email' => $d['email'], 'City' => $d['city'],
        'Product' => $d['product'], 'Option' => $d['details'], 'Quantity' => $d['quantity'], 'Message' => $d['message'], 'Page' => $d['page'],
        'Sent via' => $d['channel'] === 'whatsapp' ? 'WhatsApp (visitor also opened WhatsApp)' : ucfirst($d['channel']),
    ], base_url() . '/admin/?p=enquiry&id=' . $id);
    return ['ok' => true, 'id' => $id];
}

/** Dealer form on /dealers. Returns 'ok' or an error message for the visitor. */
function lpx_dealer_apply(array $in): string
{
    if (lpx_str($in['website'] ?? '', 50) !== '') return 'ok';
    if ((int) ($in['_t'] ?? 0) > time() - 3) return 'Please take a moment to check your details, then send again.';
    $d = [
        'firm' => lpx_str($in['firm'] ?? '', 190), 'contact' => lpx_str($in['contact'] ?? '', 150), 'phone' => lpx_str($in['phone'] ?? '', 40),
        'email' => lpx_str($in['email'] ?? '', 190), 'address' => lpx_str($in['address'] ?? '', 255), 'city' => lpx_str($in['city'] ?? '', 120),
        'state' => lpx_str($in['state'] ?? '', 120), 'notes' => lpx_str($in['notes'] ?? '', 2000),
    ];
    $cats = array_filter(array_map(fn($c) => lpx_str($c, 60), is_array($in['cats'] ?? null) ? $in['cats'] : []));
    $d['categories'] = mb_substr(implode(', ', $cats), 0, 255);
    if ($d['firm'] === '' || $d['contact'] === '' || $d['city'] === '' || !lpx_valid_phone($d['phone'])) return 'Please fill in firm name, your name, city and a valid phone number.';
    if ($d['email'] !== '' && !filter_var($d['email'], FILTER_VALIDATE_EMAIL)) return 'Please check the email address.';
    if (lpx_flooding('dealers', 3)) return 'We already received your application. Our team will call you soon.';
    insert('events', ['type' => 'dealer_post', 'label' => client_ip(), 'page' => '/dealers', 'created_at' => now()]);
    if (row("SELECT id FROM dealers WHERE phone = ? AND created_at > ?", [$d['phone'], date('Y-m-d H:i:s', time() - 86400)])) return 'ok';
    $t = now();
    $id = insert('dealers', $d + ['status' => 'applied', 'show_public' => 0, 'created_at' => $t, 'updated_at' => $t]);
    lpx_notify('New dealer application: ' . $d['firm'] . ', ' . $d['city'], ['Firm' => $d['firm'], 'Contact' => $d['contact'], 'Phone' => $d['phone'], 'Email' => $d['email'], 'City' => $d['city'], 'State' => $d['state'], 'Address' => $d['address'], 'Interested in' => $d['categories'], 'Notes' => $d['notes']], base_url() . '/admin/?p=dealer&id=' . $id);
    return 'ok';
}

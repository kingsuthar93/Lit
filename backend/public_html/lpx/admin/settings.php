<?php
declare(strict_types=1);
const SET_GROUPS = [
    'Phone numbers & email (replaced across every page)' => [
        'phone_main'     => ['Main number', 'Landline shown on all pages, e.g. 08069859776'],
        'phone_care'     => ['Customer care mobile', 'e.g. +91 79889 82922'],
        'phone_sales'    => ['Sales mobile', 'e.g. +91 97290 82922'],
        'phone_service'  => ['Service mobile', 'e.g. +91 98967 82922'],
        'whatsapp_care'  => ['WhatsApp for quote forms & catalogue', 'Country code + number, e.g. 917988982922'],
        'whatsapp_sales' => ['WhatsApp for contact form & dealers', 'e.g. 919729082922'],
        'email_main'     => ['Public email', 'info@litpaxtechnology.com'],
    ],
    'Enquiry alerts' => [
        'notify_emails' => ['Email new enquiries to', 'Comma-separated, e.g. sales@litpaxtechnology.com, owner@gmail.com'],
        'mail_from'     => ['Send alerts from', 'An address on your domain, e.g. website@litpaxtechnology.com'],
    ],
    'Announcement banner' => [
        'banner_text' => ['Banner text', 'e.g. Diwali offer: free delivery on e-rickshaw batteries till 5 Nov'],
        'banner_link' => ['Banner link (optional)', '/catalogue'],
    ],
    'Google' => [
        'ga4_id'     => ['Google Analytics 4 ID', 'G-XXXXXXXXXX'],
        'gsc_verify' => ['Search Console verification code', 'Only the content="…" value of the meta tag'],
        'google_review_url' => ['Google review link', 'Leave empty to use the Litpax Sirsa Google Business Profile'],
    ],
    'Company' => [
        'company_name' => ['Company name', ''],
        'address'      => ['Address', ''],
    ],
];

if (is_post()) {
    $act = post('act');
    if ($act === 'save') {
        $err = [];
        foreach (SET_GROUPS as $g) foreach ($g as $k => $_) {
            $v = mb_substr(post($k), 0, 500);
            if (strpos($k, 'whatsapp_') === 0 && $v !== '') { $v = wa_number($v); if (strlen($v) < 11) { $err[] = 'WhatsApp numbers need the country code (91…).'; continue; } }
            if (in_array($k, ['phone_care', 'phone_sales', 'phone_service'], true) && $v !== '' && strlen(preg_replace('/\D/', '', $v)) < 10) { $err[] = 'Check the ' . strtolower($g[$k][0]) . '.'; continue; }
            if ($k === 'notify_emails' && $v !== '') foreach (array_map('trim', explode(',', $v)) as $m) if (!filter_var($m, FILTER_VALIDATE_EMAIL)) { $err[] = '“' . $m . '” is not a valid email.'; continue 2; }
            if ($k === 'ga4_id' && $v !== '' && !preg_match('/^G-[A-Z0-9]{4,20}$/i', $v)) { $err[] = 'Google Analytics IDs look like G-ABC123XYZ.'; continue; }
            if ($k === 'google_review_url' && $v !== '' && !preg_match('~^https://~', $v)) { $err[] = 'The Google review link must start with https://'; continue; }
            if ($k === 'gsc_verify') { if (preg_match('/content="([^"]+)"/', $v, $m)) $v = $m[1]; $v = preg_replace('/[^A-Za-z0-9_\-]/', '', $v); }
            set_setting($k, $v);
        }
        set_setting('banner_on', isset($_POST['banner_on']) ? '1' : '0');
        set_setting('privacy_html', mb_substr((string) ($_POST['privacy_html'] ?? ''), 0, 30000));
        try { if ($img = handle_upload('og_default', 'share')) set_setting('og_default', $img); } catch (RuntimeException $ex) { $err[] = $ex->getMessage(); }
        clear_cache(); audit('settings.save');
        flash($err ? 'Saved, except: ' . implode(' ', array_unique($err)) : 'Settings saved. The website uses them straight away.', $err ? 'warn' : 'ok');
    } elseif ($act === 'testmail') {
        $to = array_filter(array_map('trim', explode(',', setting('notify_emails'))));
        $ok = $to && send_mail($to[0], 'Test alert from your Litpax website', '<p style="font-family:Arial">This is a test. New enquiries will arrive like this.</p>');
        flash($ok ? 'Test email sent to ' . $to[0] . '. Check the inbox and the spam folder.' : 'The server could not send the email. In cPanel, check Email → Email Deliverability, or ask your host to enable PHP mail().', $ok ? 'ok' : 'bad');
    }
    go(adm_url('settings'));
}

adm_head('Settings', 'settings');
adm_top('Settings', '', 'Change contact numbers, enquiry alerts and tracking without editing any page.');
echo '<form method="post" enctype="multipart/form-data" class="split">' . csrf_field() . '<input type="hidden" name="act" value="save"><div>';
foreach (SET_GROUPS as $title => $fields) {
    echo '<div class="card form"><h2 style="margin:0">' . e($title) . '</h2>';
    if ($title === 'Announcement banner') echo '<label class="check"><input type="checkbox" name="banner_on" value="1"' . (setting('banner_on') === '1' ? ' checked' : '') . '> Show a banner at the top of every page</label>';
    $html = '';
    foreach ($fields as $k => [$label, $hint]) $html .= '<label>' . e($label) . '<input name="' . $k . '" value="' . e(setting($k)) . '" placeholder="' . e($hint) . '"></label>';
    echo '<div class="g2">' . $html . '</div></div>';
}
echo '<div class="card form"><h2 style="margin:0">Privacy policy</h2><p class="muted small" style="margin:0">Shown at <a href="/privacy" target="_blank">/privacy</a>. Leave empty to use the standard text. Simple HTML allowed (&lt;h2&gt;, &lt;p&gt;, &lt;a&gt;).</p><textarea name="privacy_html" rows="8" style="font-family:monospace;font-size:13px">' . e(setting('privacy_html')) . '</textarea></div>';
echo '</div><div><div class="card form"><h2 style="margin:0">Default share image</h2><p class="muted small" style="margin:0">Used when a page without its own image is shared on WhatsApp or social media.</p>'
    . '<input type="file" name="og_default" accept="image/jpeg,image/png,image/webp" data-preview="ogd"><img id="ogd" class="img-prev" style="aspect-ratio:1200/630" src="' . e(setting('og_default', '/uploads/products/51-2v-e-rickshaw-battery.webp')) . '" alt="">'
    . '<button class="btn" type="submit">Save settings</button></div></div></form>';
echo '<div class="g2"><form class="card" method="post">' . csrf_field() . '<input type="hidden" name="act" value="testmail"><h2>Email alerts</h2><p class="muted small">Send a test to the first alert address.</p><button class="btn line sm">Send test email</button></form>'
    . '<div class="card"><h2>System</h2><dl class="kv small"><dt>Version</dt><dd>' . LPX_VERSION . '</dd><dt>PHP</dt><dd>' . PHP_VERSION . '</dd><dt>Database</dt><dd>' . e(lpx_config()['driver'] ?? 'mysql') . '</dd><dt>Uploads</dt><dd>' . (is_writable(LPX_ROOT . '/uploads') ? 'Writable' : '<span style="color:#c2393b">Not writable</span>') . '</dd>'
    . (is_file(LPX_ROOT . '/install.php') ? '<dt>Installer</dt><dd><span style="color:#c2393b">install.php is still on the server. Delete it.</span></dd>' : '') . '</dl></div></div>';
adm_foot();

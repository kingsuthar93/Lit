<?php
/** Public-side rendering helpers used by router.php. */
declare(strict_types=1);
require_once __DIR__ . '/seed.php';

/** Numbers baked into the static pages, and the setting that replaces each. */
const LPX_NUMBERS = [
    // digits in page => [setting key, kind]
    '917988982922' => ['phone_care', 'mobile'],
    '919729082922' => ['phone_sales', 'mobile'],
    '919896782922' => ['phone_service', 'mobile'],
];
const LPX_WA = ['917988982922' => 'whatsapp_care', '919729082922' => 'whatsapp_sales'];

function lpx_fmt_mobile(string $digits): string
{
    $d = wa_number($digits);
    return strlen($d) === 12 ? '+' . substr($d, 0, 2) . ' ' . substr($d, 2, 5) . ' ' . substr($d, 7) : $digits;
}

/** Replace phone / WhatsApp numbers and email with the values from Settings. */
function lpx_swap_numbers(string $html): string
{
    $from = []; $to = [];
    foreach (LPX_WA as $old => $key) {
        $old = (string) $old;
        $new = wa_number(setting($key, $old));
        if ($new !== $old) { $from[] = 'wa.me/' . $old; $to[] = 'wa.me/' . $new; }
    }
    foreach (LPX_NUMBERS as $old => [$key]) {
        $old = (string) $old;
        $new = wa_number(setting($key, $old));
        if ($new !== $old) {
            array_push($from, 'tel:+' . $old, lpx_fmt_mobile($old));
            array_push($to, 'tel:+' . $new, lpx_fmt_mobile($new));
        }
    }
    $main = clean_phone(setting('phone_main', '08069859776'));
    if ($main !== '08069859776') { array_push($from, 'tel:08069859776', '>08069859776<'); array_push($to, 'tel:' . $main, '>' . e(setting('phone_main')) . '<'); }
    $mail = setting('email_main', 'info@litpaxtechnology.com');
    if ($mail !== 'info@litpaxtechnology.com') { $from[] = 'info@litpaxtechnology.com'; $to[] = $mail; }
    return $from ? str_replace($from, $to, $html) : $html;
}

/** Put title, description, canonical, Open Graph and robots into a page head. */
function lpx_apply_meta(string $html, array $m, string $path): string
{
    $headEnd = strpos($html, '</head>');
    if ($headEnd === false) return $html;
    $head = substr($html, 0, $headEnd); $rest = substr($html, $headEnd);
    $title = trim($m['title'] ?? ''); $desc = trim($m['description'] ?? '');
    if ($title !== '') $head = preg_replace('~<title>.*?</title>~s', '<title>' . e($title) . '</title>', $head, 1);
    else if (preg_match('~<title>(.*?)</title>~s', $head, $t)) $title = html_entity_decode($t[1]);
    if ($desc !== '') {
        if (preg_match('~<meta name="description"[^>]*>~', $head)) $head = preg_replace('~<meta name="description"[^>]*>~', '<meta name="description" content="' . e($desc) . '">', $head, 1);
        else $head .= '<meta name="description" content="' . e($desc) . '">';
    } elseif (preg_match('~<meta name="description" content="([^"]*)"~', $head, $d)) $desc = html_entity_decode($d[1]);
    $head = preg_replace('~<meta name="robots"[^>]*>\s*~', '', $head);
    $head = preg_replace('~<link rel="canonical"[^>]*>\s*~', '', $head);
    $head = preg_replace('~<meta property="og:[^>]*>\s*~', '', $head);
    $url = base_url() . ($path === '/' ? '/' : $path);
    $img = $m['og_image'] ?? '';
    if ($img === '') $img = setting('og_default', '/uploads/products/51-2v-e-rickshaw-battery.webp');
    if ($img !== '' && $img[0] === '/') $img = base_url() . $img;
    $add = "\n" . '<meta name="robots" content="' . (!empty($m['noindex']) ? 'noindex,nofollow' : 'index,follow') . '">'
        . "\n" . '<link rel="canonical" href="' . e($url) . '">'
        . "\n" . '<meta property="og:type" content="' . e($m['og_type'] ?? 'website') . '"><meta property="og:site_name" content="Litpax Technology">'
        . '<meta property="og:title" content="' . e($title) . '"><meta property="og:description" content="' . e($desc) . '">'
        . '<meta property="og:url" content="' . e($url) . '"><meta property="og:image" content="' . e($img) . '">'
        . '<meta name="twitter:card" content="summary_large_image">';
    if ($v = setting('gsc_verify')) $add .= "\n" . '<meta name="google-site-verification" content="' . e($v) . '">';
    if ($ga = setting('ga4_id')) {
        $ga = e($ga);
        $add .= "\n<script async src=\"https://www.googletagmanager.com/gtag/js?id=$ga\"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}gtag('js',new Date());gtag('config','$ga');</script>";
    }
    $blocks = $m['jsonld'] ?? [];
    if ($blocks && isset($blocks['@context'])) $blocks = [$blocks];
    foreach ($blocks as $b) $add .= "\n" . '<script type="application/ld+json">' . json_encode(array_filter($b, fn($v) => $v !== null && $v !== ''), JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE | JSON_HEX_TAG) . '</script>';
    return $head . $add . "\n" . $rest;
}

/** Banner + tracking script, then number swaps. */
function lpx_finish(string $html): string
{
    if (setting('banner_on') === '1' && setting('banner_text') !== '') {
        $txt = e(setting('banner_text')); $lnk = setting('banner_link');
        $inner = $lnk ? '<a href="' . e($lnk) . '">' . $txt . ' →</a>' : $txt;
        $b = '<div class="lpx-banner" style="position:relative;z-index:200;background:#ee5c5e;background-image:linear-gradient(100deg,#e2474a,#ff8a7a 45%,#ee5c5e);color:#fff;text-align:center;font:700 14px/1.35 Arial,Helvetica,sans-serif;padding:9px 16px">'
            . '<style>.lpx-banner a{color:#fff;text-decoration:underline;text-underline-offset:3px}</style>' . $inner . '</div>';
        $html = preg_replace('~(<body[^>]*>)~', '$1' . $b, $html, 1);
    }
    $html = lpx_service_chrome($html);
    $html = str_replace('</body>', '<script src="/assets/forms.js?v=' . LPX_VERSION . '" defer></script><script src="/assets/site-extra.js?v=' . LPX_VERSION . '" defer></script></body>', $html);
    return lpx_swap_numbers($html);
}

const LPX_IC = [
    'phone'  => '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>',
    'wa'     => '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.1-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.1-1.2-.5-2.4-1.5-.9-.8-1.5-1.8-1.6-2.1-.2-.3 0-.5.1-.6l.4-.5c.2-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.8-.7 2-1.4.2-.7.2-1.3.2-1.4-.1-.2-.3-.3-.6-.4zM12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2z"/></svg>',
    'tool'   => '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.8-3.8a6 6 0 0 1-7.9 7.9l-6.9 6.9a2.1 2.1 0 0 1-3-3l6.9-6.9a6 6 0 0 1 7.9-7.9z"/></svg>',
    'chat'   => '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>',
    'x'      => '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M18 6 6 18M6 6l12 12"/></svg>',
    'check'  => '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>',
];

/** Phone numbers used for service, formatted for display and for links. */
function lpx_service_numbers(): array
{
    $help = setting('phone_main', '08069859776');
    $hd = preg_replace('/\D/', '', $help);
    $helpShow = strlen($hd) === 11 && $hd[0] === '0' ? substr($hd, 0, 3) . ' ' . substr($hd, 3, 4) . ' ' . substr($hd, 7) : $help;
    $wa = wa_number(setting('whatsapp_care', '917988982922'));
    return ['help' => clean_phone($help), 'help_show' => $helpShow, 'wa' => $wa, 'wa_show' => lpx_fmt_mobile($wa), 'hours' => setting('service_hours', '24×7 helpline')];
}

/** Service strip above the header, Service/Exports in the menu, mobile Call/WhatsApp/Enquire bar and the quick enquiry sheet. */
function lpx_service_chrome(string $html): string
{
    if (strpos($html, 'class="hdr"') === false || strpos($html, 'id="lxSheet"') !== false) return $html;
    $n = lpx_service_numbers(); $ic = LPX_IC;
    $path = rtrim((string) parse_url($_SERVER['REQUEST_URI'] ?? '/', PHP_URL_PATH), '/') ?: '/';

    $html = str_replace(['href="/warranty-support"', 'href="/service-support"'], 'href="/service"', $html);
    // menu: Resources (which only pointed to the blog) becomes Service; Exports is added
    $html = str_replace('<li><a href="/resources">Resources</a></li>', '', $html);
    $html = preg_replace('~<a href="/resources"(?: class="active" aria-current="page")?>Resources</a>~', '<a href="/service">Service</a><a href="/exports">Exports</a>', $html);
    if (in_array($path, ['/service', '/exports'], true)) {
        $html = str_replace(' class="active" aria-current="page"', '', $html);
        $html = preg_replace('~(<nav class="nav"[^>]*>.*?)<a href="' . $path . '">~s', '$1<a href="' . $path . '" class="active" aria-current="page">', $html, 1);
    }
    $rev = setting('google_review_url') ?: 'https://search.google.com/local/writereview?placeid=ChIJ6Y20K6lNETkRnGAPpQFkybE';
    $html = str_replace('https://search.google.com/local/writereview?placeid=ChIJ6Y20K6lNETkRnGAPpQFkybE', e($rev), $html);
    $html = str_replace('<li><a href="/contact">Contact</a></li></ul>', '<li><a href="/contact">Contact</a></li><li><a href="' . e($rev) . '" target="_blank" rel="noopener">Review us on Google ★</a></li></ul>', $html);
    $html = str_replace('<li><a href="/about">About</a></li><li><a href="/lithium-battery-manufacturer-india">', '<li><a href="/about">About</a></li><li><a href="/service">Service &amp; warranty</a></li><li><a href="/exports">Exports</a></li><li><a href="/ev-battery-dealership">EV battery dealership</a></li><li><a href="/lithium-battery-manufacturer-india">', $html);

    $strip = '<div class="lx-svc" role="region" aria-label="Service and warranty helpline"><div class="wrap">'
        . '<b>' . $ic['tool'] . '<span><span class="lbl-long">Service &amp; </span>warranty claims</span></b>'
        . '<a class="call" href="tel:' . e($n['help']) . '">' . $ic['phone'] . '<span class="d">Call</span><span class="m">Service helpline</span> ' . e($n['help_show']) . '</a>'
        . '<a class="wa2" href="https://wa.me/' . e($n['wa']) . '?text=' . rawurlencode('Hello Litpax, I need service / warranty help for my battery.') . '" target="_blank" rel="noopener">' . $ic['wa'] . 'WhatsApp ' . e($n['wa_show']) . '</a>'
        . '<span class="hrs">' . e($n['hours']) . '</span>'
        . '<a class="more" href="/service">How to claim</a>'
        . '</div></div>';
    $html = preg_replace('~(<header class="hdr")~', $strip . '$1', $html, 1);

    $bar = '<nav class="lx-bar" aria-label="Quick contact">'
        . '<a class="b-call" href="tel:' . e($n['help']) . '">' . $ic['phone'] . 'Call</a>'
        . '<a class="b-wa" href="https://wa.me/' . e($n['wa']) . '" target="_blank" rel="noopener">' . $ic['wa'] . 'WhatsApp</a>'
        . '<a class="b-enq" href="/contact" data-enquire="">' . $ic['chat'] . 'Enquire</a></nav>';

    $topics = ['buy' => 'Buy a battery', 'service' => 'Service & warranty', 'dealer' => 'Become a dealer', 'export' => 'Export', 'oem' => 'OEM / custom pack'];
    $chips = '';
    foreach ($topics as $k => $l) $chips .= '<label><input type="radio" name="topic" value="' . $k . '"' . ($k === 'buy' ? ' checked' : '') . '><span>' . e($l) . '</span></label>';
    $sheet = '<div class="lx-sheet" id="lxSheet" aria-hidden="true"><div class="lx-card" role="dialog" aria-modal="true" aria-labelledby="lxT">'
        . '<button class="lx-x" type="button" aria-label="Close">' . $ic['x'] . '</button>'
        . '<div class="lx-body"><h2 id="lxT">We’ll call you back</h2><p class="sub">Leave your name and number. Our team calls you back as soon as possible, 24×7.</p>'
        . '<form class="lx-f" novalidate><fieldset class="lx-tps"><legend>What do you need?</legend>' . $chips . '</fieldset>'
        . '<div class="g2"><label class="fl">Your name<input type="text" name="name" autocomplete="name" maxlength="150" required></label>'
        . '<label class="fl">Phone number<input type="tel" name="phone" autocomplete="tel" inputmode="tel" maxlength="40" required></label></div>'
        . '<label class="fl"><span>City <i class="op">(optional)</i></span><input type="text" name="city" autocomplete="address-level2" maxlength="120"></label>'
        . '<label class="fl"><span>Message <i class="op">(optional)</i></span><textarea name="msg" rows="2" maxlength="2000" placeholder="E.g. 51.2V e-rickshaw battery, 5 units · or battery model and problem"></textarea></label>'
        . '<input type="text" name="website" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px" aria-hidden="true">'
        . '<p class="lx-err" role="alert"></p><button class="lx-go" type="submit">Request a call back</button>'
        . '<div class="lx-alt">Or <a href="tel:' . e($n['help']) . '">call ' . e($n['help_show']) . '</a> · <a href="https://wa.me/' . e($n['wa']) . '" target="_blank" rel="noopener">WhatsApp us</a></div>'
        . '<small style="color:#65788a;text-align:center">Your details are only used to reply. <a href="/privacy" style="color:#65788a">Privacy</a></small></form></div>'
        . '<div class="lx-ok" hidden role="status"><div class="tick">' . $ic['check'] . '</div><h2>Thank you, <span class="who"></span>!</h2><p>We have your request. Our team will call you on <b class="num"></b>.</p>'
        . '<div class="row"><a class="c" href="tel:' . e($n['help']) . '">' . str_replace('<svg', '<svg width="16" height="16"', $ic['phone']) . 'Call now</a><a class="w" href="https://wa.me/' . e($n['wa']) . '" target="_blank" rel="noopener">WhatsApp</a></div></div>'
        . '</div></div>';
    $html = str_replace('</body>', $bar . $sheet . '</body>', $html);
    return str_replace('</head>', '<link rel="stylesheet" href="/assets/site-extra.css?v=' . LPX_VERSION . '"></head>', $html);
}

/* ---------------- structured data (schema.org) ---------------- */
function lpx_org(): array
{
    $b = base_url();
    $addr = setting('address', '72B HSIIDC Industrial Area, Hisar Road, Sirsa – 125055, Haryana, India');
    return [
        '@context' => 'https://schema.org', '@type' => 'Organization', '@id' => $b . '/#organization',
        'name' => setting('company_name', 'Litpax Technology Pvt. Ltd.'), 'alternateName' => 'Litpax', 'url' => $b . '/',
        'logo' => $b . '/assets/img/litpax-logo.png', 'email' => setting('email_main', 'info@litpaxtechnology.com'),
        'telephone' => clean_phone(setting('phone_main', '08069859776')),
        'address' => ['@type' => 'PostalAddress', 'streetAddress' => '72B HSIIDC Industrial Area, Hisar Road', 'addressLocality' => 'Sirsa', 'postalCode' => '125055', 'addressRegion' => 'Haryana', 'addressCountry' => 'IN', 'description' => $addr],
        'contactPoint' => array_values(array_filter([
            ['@type' => 'ContactPoint', 'contactType' => 'sales', 'telephone' => '+' . wa_number(setting('phone_sales', '919729082922')), 'areaServed' => 'IN', 'availableLanguage' => ['en', 'hi']],
            ['@type' => 'ContactPoint', 'contactType' => 'customer service', 'telephone' => '+' . wa_number(setting('phone_care', '917988982922')), 'areaServed' => 'IN', 'availableLanguage' => ['en', 'hi']],
        ])),
        'sameAs' => ['https://www.facebook.com/litpaxtechnology', 'https://www.instagram.com/litpax_technology/'],
    ];
}

/** Breadcrumb trail for a path, using the page names from LPX_PAGES. */
function lpx_breadcrumb(string $path, string $last = ''): ?array
{
    if ($path === '/' || $path === '/404') return null;
    $b = base_url();
    $trail = [['Home', '/']];
    if (strpos($path, '/products/') === 0) $trail[] = ['Products', '/products'];
    if (strpos($path, '/blog/') === 0) $trail[] = ['Blog', '/blog'];
    $trail[] = [$last !== '' ? $last : (LPX_PAGES[$path][1] ?? ucfirst(trim(strrchr($path, '/'), '/'))), $path];
    $items = [];
    foreach ($trail as $i => [$name, $p]) $items[] = ['@type' => 'ListItem', 'position' => $i + 1, 'name' => $name, 'item' => $b . ($p === '/' ? '/' : $p)];
    return ['@context' => 'https://schema.org', '@type' => 'BreadcrumbList', 'itemListElement' => $items];
}

/** JSON-LD for a designed page. */
function lpx_page_schema(string $path): array
{
    $out = [];
    if ($path === '/') {
        $out[] = lpx_org();
        $out[] = ['@context' => 'https://schema.org', '@type' => 'WebSite', '@id' => base_url() . '/#website', 'name' => 'Litpax Technology', 'url' => base_url() . '/', 'publisher' => ['@id' => base_url() . '/#organization'], 'inLanguage' => 'en-IN'];
    }
    if ($path === '/contact' || $path === '/about') {
        $o = lpx_org(); $o['@type'] = 'LocalBusiness'; $o['@id'] = base_url() . '/#localbusiness'; $o['image'] = $o['logo']; $o['parentOrganization'] = ['@id' => base_url() . '/#organization'];
        if ($path === '/contact') $out[] = $o;
    }
    if ($bc = lpx_breadcrumb($path)) $out[] = $bc;
    return $out;
}

/* ---------------- shared page shell (header + footer from about.html) ---------------- */
function lpx_shell(): array
{
    static $s = null;
    if ($s) return $s;
    $src = (string) file_get_contents(LPX_ROOT . '/site/about.html');
    $a = strpos($src, '<main'); $b = strpos($src, '</main>');
    $top = str_replace(' class="active" aria-current="page"', '', substr($src, 0, $a));
    $s = [$top, substr($src, $b + 7)];
    return $s;
}

function lpx_page(string $path, array $meta, string $main, string $css = ''): string
{
    [$top, $bottom] = lpx_shell();
    $nav = $path === '/blog' || strpos($path, '/blog/') === 0 ? '/blog' : ($path === '/dealers' ? '/contact' : '');
    if ($nav) $top = preg_replace('~<a href="' . preg_quote($nav, '~') . '">~', '<a href="' . $nav . '" class="active" aria-current="page">', $top, 1);
    if ($css !== '') $top = str_replace('</head>', '<style>' . $css . '</style></head>', $top);
    $html = $top . '<main id="main">' . $main . '</main>' . $bottom;
    return lpx_finish(lpx_apply_meta($html, $meta, $path));
}

const LPX_PAGE_CSS = <<<'CSS'
.lp-hero{background:linear-gradient(135deg,#061c38,#0d3466);color:#fff;padding:124px 0 56px;position:relative;overflow:hidden}
.lp-hero::after{content:"";position:absolute;right:-120px;top:-120px;width:420px;height:420px;border-radius:50%;background:radial-gradient(circle,rgba(238,92,94,.35),transparent 70%)}
.lp-hero h1{font-size:clamp(32px,4.6vw,54px);line-height:1.06;margin:12px 0 14px;max-width:820px}
.lp-hero p{color:#b8d9ee;font-size:17px;max-width:640px;margin:0}
.lp-hero .crumbs{display:flex;gap:8px;align-items:center;font-size:13px;color:#b8d9ee;margin-bottom:14px}.lp-hero .crumbs a{color:#fff}.lp-hero .crumbs span{color:#b8d9ee!important}
.lp-sec{padding:60px 0}
.lp-h2{font-size:clamp(26px,3vw,36px);line-height:1.15;color:#061c38;margin:8px 0 0}
.lp-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.lp-card{display:flex;flex-direction:column;background:#fff;border:1px solid #e0e6eb;border-radius:20px;overflow:hidden;transition:transform .3s,box-shadow .3s,border-color .3s;color:inherit}
.lp-card:hover{transform:translateY(-4px);border-color:rgba(238,92,94,.45);box-shadow:0 24px 48px -30px rgba(6,28,56,.45)}
.lp-card img{width:100%;height:200px;object-fit:cover;background:#f5f8fb}
.lp-card .ph{height:200px;background:linear-gradient(135deg,#061c38,#13467f);display:grid;place-items:center;color:#fff;font:800 22px Arial}
.lp-card .bd{padding:18px 20px 22px;display:flex;flex-direction:column;gap:8px;flex:1}
.lp-card small{color:#ee5c5e;font-weight:700;letter-spacing:.06em;text-transform:uppercase;font-size:11.5px}
.lp-card h2,.lp-card h3{margin:0;font-size:19px;line-height:1.3;color:#061c38}
.lp-card p{margin:0;color:#65788a;font-size:14.5px;line-height:1.55}
.lp-art{max-width:780px;margin:0 auto;font-size:17px;line-height:1.75;color:#24384d}
.lp-art h2{font-size:26px;color:#061c38;margin:36px 0 10px}.lp-art h3{font-size:20px;color:#061c38;margin:28px 0 8px}
.lp-art img{max-width:100%;height:auto;border-radius:16px}.lp-art a{color:#ee5c5e}
.lp-art table{width:100%;border-collapse:collapse;margin:18px 0;font-size:15px;display:block;overflow-x:auto}
.lp-art th,.lp-art td{text-align:left;padding:10px 12px;border-bottom:1px solid #e0e6eb;vertical-align:top}
.lp-art thead th{background:#061c38;color:#fff;font-size:13px;letter-spacing:.02em}.lp-art thead th:first-child{border-radius:10px 0 0 0}.lp-art thead th:last-child{border-radius:0 10px 0 0}
.lp-art tbody tr:nth-child(even) td{background:#f5f8fb}.lp-art td:first-child{font-weight:700;color:#061c38}
.lp-art ul{padding-left:20px}.lp-art li{margin:6px 0}
.lp-art blockquote{margin:20px 0;padding:14px 20px;border-left:4px solid #ee5c5e;background:#f5f8fb;border-radius:0 12px 12px 0}
.lp-cover{max-width:980px;margin:-40px auto 30px;position:relative;z-index:2}.lp-cover img{width:100%;max-height:420px;object-fit:contain;background:#fff;border-radius:22px;box-shadow:0 30px 60px -35px rgba(6,28,56,.6)}
.lp-meta{color:#b8d9ee;font-size:14px;margin-top:14px}
.lp-cta{margin:40px auto 0;max-width:780px;background:#061c38;color:#fff;border-radius:22px;padding:26px 28px;display:flex;gap:18px;align-items:center;justify-content:space-between;flex-wrap:wrap}
.lp-cta h3{margin:0;font-size:20px}.lp-cta p{margin:4px 0 0;color:#b8d9ee}
.lp-empty{text-align:center;color:#65788a;padding:40px 0}.lp-empty a{color:#ee5c5e;font-weight:700}
.lp-form{background:#fff;border:1px solid #e0e6eb;border-radius:22px;padding:26px;display:grid;gap:14px}
.lp-form .g2{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.lp-form label{display:flex;flex-direction:column;gap:6px;font-size:13px;font-weight:700;color:#061c38}
.lp-form input,.lp-form select,.lp-form textarea{font:15px Arial,Helvetica,sans-serif;padding:12px 14px;border:1px solid #e0e6eb;border-radius:12px;background:#f5f8fb;color:#061c38}
.lp-form input:focus,.lp-form textarea:focus,.lp-form select:focus{outline:2px solid rgba(238,92,94,.4);border-color:#ee5c5e;background:#fff}
.lp-form .chk{display:flex;flex-wrap:wrap;gap:8px}.lp-form .chk label{flex-direction:row;align-items:center;gap:6px;font-weight:400;border:1px solid #e0e6eb;border-radius:999px;padding:8px 12px;cursor:pointer}
.lp-ok{background:#e8f7ee;color:#11643a;border-radius:14px;padding:14px 16px;font-weight:700}
.lp-err{background:#fdecec;color:#a12a2c;border-radius:14px;padding:14px 16px}
.lp-two{display:grid;grid-template-columns:1.1fr .9fr;gap:28px;align-items:stretch}
.lp-perks{display:grid;gap:12px;align-content:start}.lp-perk{background:#fff;border:1px solid #e0e6eb;border-radius:18px;padding:16px 18px}.lp-perk b{display:block;color:#061c38;margin-bottom:4px}.lp-perk span{color:#65788a;font-size:14.5px}
.lp-dl{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:22px}
.lp-dl div{background:#fff;border:1px solid #e0e6eb;border-radius:16px;padding:14px 16px}.lp-dl b{display:block;color:#061c38}.lp-dl small{color:#65788a}
.lp-tags{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:22px}.lp-tags a{border:1px solid #e0e6eb;border-radius:999px;padding:7px 14px;font-size:13.5px;font-weight:700;color:#061c38;background:#fff}.lp-tags a.on{background:#061c38;color:#fff;border-color:#061c38}
@media (max-width:900px){.lp-grid,.lp-dl{grid-template-columns:1fr 1fr}.lp-two{grid-template-columns:1fr}}
@media (max-width:640px){.lp-hero{padding:110px 0 46px}.lp-grid,.lp-dl{grid-template-columns:1fr}.lp-form .g2{grid-template-columns:1fr}.lp-sec{padding:40px 0}.lp-card img,.lp-card .ph{height:170px}.lp-art{font-size:16px}.lp-cover{margin-top:-24px}}
CSS;

function lpx_hero(string $eyebrow, string $h1, string $p, array $crumbs): string
{
    $c = '<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a>';
    foreach ($crumbs as $href => $label) $c .= ' › ' . ($href ? '<a href="' . e($href) . '">' . e($label) . '</a>' : '<span aria-current="page">' . e($label) . '</span>');
    return '<section class="lp-hero"><div class="wrap">' . $c . '</nav><span class="eyebrow">' . e($eyebrow) . '</span><h1>' . $h1 . '</h1>' . ($p ? '<p>' . e($p) . '</p>' : '') . '</div></section>';
}

/* ---------------- blog ---------------- */
function lpx_blog_index(string $cat = ''): string
{
    $where = "status = 'published' AND published_at <= ?"; $args = [now()];
    if ($cat !== '') { $where .= ' AND category = ?'; $args[] = $cat; }
    $posts = rows("SELECT * FROM posts WHERE $where ORDER BY published_at DESC LIMIT 60", $args);
    $cats = rows("SELECT category, COUNT(*) n FROM posts WHERE status = 'published' AND published_at <= ? AND category <> '' GROUP BY category ORDER BY category", [now()]);
    $tags = '';
    if ($cats) {
        $tags = '<div class="lp-tags"><a href="/blog"' . ($cat === '' ? ' class="on"' : '') . '>All</a>';
        foreach ($cats as $c) $tags .= '<a href="/blog?c=' . urlencode($c['category']) . '"' . ($cat === $c['category'] ? ' class="on"' : '') . '>' . e($c['category']) . '</a>';
        $tags .= '</div>';
    }
    $cards = '';
    foreach ($posts as $p) {
        $img = $p['cover'] ? '<img src="' . e($p['cover']) . '" alt="" loading="lazy">' : '<span class="ph">Litpax</span>';
        $cards .= '<a class="lp-card" href="/blog/' . e($p['slug']) . '">' . $img . '<div class="bd"><small>' . e($p['category'] ?: 'Article') . ' · ' . fmt_date($p['published_at'], 'd M Y') . '</small><h2>' . e($p['title']) . '</h2><p>' . e($p['excerpt']) . '</p></div></a>';
    }
    $main = lpx_hero('Litpax blog', 'Battery guides & <span class="acc">news</span>', 'Practical advice on lithium batteries for e-rickshaws, EVs, inverters and solar, from the Litpax engineering team.', ['' => 'Blog'])
        . '<section class="lp-sec"><div class="wrap">' . $tags . ($cards ? '<div class="lp-grid">' . $cards . '</div>' : '<p class="lp-empty">New articles are on the way. Meanwhile, <a href="/catalogue">browse the catalogue</a>.</p>') . '</div></section>';
    $seo = row('SELECT * FROM seo_pages WHERE path = ?', ['/blog']) ?: [];
    $meta = ['title' => $seo['title'] ?? '' ?: 'Blog – Lithium Battery Guides & News | Litpax Technology', 'description' => $seo['description'] ?? '' ?: 'Guides on choosing lithium batteries for e-rickshaws, e-bikes, inverters and solar, plus news from Litpax Technology.', 'noindex' => $seo['noindex'] ?? 0];
    $meta['jsonld'] = [lpx_breadcrumb('/blog', 'Blog')];
    return lpx_page('/blog', $meta, $main, LPX_PAGE_CSS);
}

function lpx_blog_post(array $p): string
{
    $wa = wa_number(setting('whatsapp_care', '917988982922'));
    $main = lpx_hero($p['category'] ?: 'Article', e($p['title']), '', ['/blog' => 'Blog', '' => mb_strimwidth($p['title'], 0, 40, '…')])
        . ($p['cover'] ? '<div class="wrap lp-cover"><img src="' . e($p['cover']) . '" alt=""></div>' : '')
        . '<section class="lp-sec"><div class="wrap"><article class="lp-art">' . lpx_safe_html((string) $p['body']) . '</article>'
        . '<div class="lp-cta"><div><h3>Need help choosing a battery?</h3><p>Tell us your vehicle or load. We reply within working hours.</p></div><a class="btn btn-coral" target="_blank" rel="noopener" href="https://wa.me/' . $wa . '?text=' . rawurlencode('Hello Litpax, I read "' . $p['title'] . '" and have a question.') . '">Ask on WhatsApp</a></div>'
        . '</div></section>';
    $main = str_replace('</h1>', '</h1><div class="lp-meta">' . fmt_date($p['published_at'], 'd M Y') . ' · ' . max(1, (int) ceil(count(preg_split('/\s+/u', trim(strip_tags((string) $p['body'])))) / 200)) . ' min read</div>', $main);
    $meta = [
        'title' => $p['seo_title'] ?: $p['title'] . ' | Litpax Blog', 'description' => $p['seo_desc'] ?: (string) $p['excerpt'],
        'og_image' => $p['cover'], 'og_type' => 'article', 'noindex' => $p['status'] !== 'published',
        'jsonld' => ['@context' => 'https://schema.org', '@type' => 'BlogPosting', 'headline' => $p['title'], 'datePublished' => date('c', strtotime((string) ($p['published_at'] ?: $p['created_at']))), 'dateModified' => date('c', strtotime((string) $p['updated_at'])),
            'image' => $p['cover'] ? base_url() . $p['cover'] : null, 'description' => $p['seo_desc'] ?: (string) $p['excerpt'], 'articleSection' => $p['category'] ?: null, 'inLanguage' => 'en-IN',
            'author' => ['@type' => 'Organization', 'name' => 'Litpax Technology', 'url' => base_url() . '/'], 'publisher' => ['@type' => 'Organization', 'name' => 'Litpax Technology', 'logo' => ['@type' => 'ImageObject', 'url' => base_url() . '/assets/img/litpax-logo.png']], 'mainEntityOfPage' => base_url() . '/blog/' . $p['slug']],
    ];
    $meta['jsonld'] = [$meta['jsonld'], lpx_breadcrumb('/blog/' . $p['slug'], $p['title'])];
    return lpx_page('/blog/' . $p['slug'], $meta, $main, LPX_PAGE_CSS);
}

/** Allow only a safe subset of HTML in blog bodies written by staff. */
function lpx_safe_html(string $html): string
{
    $html = preg_replace('~<(script|style|iframe|object|embed|form)[^>]*>.*?</\1>~is', '', $html);
    $html = strip_tags($html, '<p><br><h2><h3><h4><ul><ol><li><strong><b><em><i><a><img><blockquote><table><thead><tbody><tr><th><td><hr><figure><figcaption>');
    $html = preg_replace('~\son\w+\s*=\s*("[^"]*"|\'[^\']*\'|[^\s>]+)~i', '', $html);
    $html = preg_replace('~(href|src)\s*=\s*(["\'])\s*(javascript|data|vbscript):[^"\']*\2~i', '$1="#"', $html);
    return $html;
}

/* ---------------- dealers ---------------- */
function lpx_dealers_page(string $state = '', ?string $msg = null): string
{
    $list = rows("SELECT firm, city, state, phone, categories FROM dealers WHERE status = 'approved' AND show_public = 1 ORDER BY state, city, firm");
    $wa = wa_number(setting('whatsapp_sales', '919729082922'));
    $cards = '';
    foreach ($list as $d) {
        $cards .= '<div><b>' . e($d['firm']) . '</b><small>' . e(trim($d['city'] . ', ' . $d['state'], ', ')) . ($d['phone'] ? ' · <a href="tel:' . e(clean_phone($d['phone'])) . '">' . e($d['phone']) . '</a>' : '') . '</small></div>';
    }
    $cats = ['E-rickshaw batteries', 'E-bike / scooter batteries', 'Inverter & solar batteries', 'Portable power', 'Custom packs'];
    $chk = ''; foreach ($cats as $c) $chk .= '<label><input type="checkbox" name="cats[]" value="' . e($c) . '"> ' . e($c) . '</label>';
    $note = $msg === 'ok' ? '<p class="lp-ok" role="status">Thank you. Your application has reached our sales team. We will call you within 2 working days.</p>' : ($msg ? '<p class="lp-err" role="alert">' . e($msg) . '</p>' : '');
    $main = lpx_hero('Dealers & distributors', 'Become a Litpax <span class="acc">dealer</span>', 'Sell India-made lithium batteries with factory support, dealer pricing and fast replacement.', ['' => 'Dealers'])
        . '<section class="lp-sec" id="apply"><div class="wrap lp-two">'
        . '<form class="lp-form" method="post" action="/dealers#apply">' . $note
        . '<h2 style="margin:0;font-size:24px;color:#061c38">Dealer application</h2>'
        . '<div class="g2"><label>Firm name *<input name="firm" required maxlength="190"></label><label>Your name *<input name="contact" required maxlength="150" autocomplete="name"></label></div>'
        . '<div class="g2"><label>Phone *<input name="phone" type="tel" required maxlength="40" autocomplete="tel"></label><label>Email<input name="email" type="email" maxlength="190" autocomplete="email"></label></div>'
        . '<div class="g2"><label>City *<input name="city" required maxlength="120"></label><label>State<input name="state" maxlength="120"></label></div>'
        . '<label>Shop / warehouse address<input name="address" maxlength="255"></label>'
        . '<div><span style="font-size:13px;font-weight:700;color:#061c38">Interested in</span><div class="chk" style="margin-top:8px">' . $chk . '</div></div>'
        . '<label>Anything else?<textarea name="notes" rows="3" maxlength="2000" placeholder="Current brands you sell, expected monthly volume…"></textarea></label>'
        . '<input type="text" name="website" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px" aria-hidden="true">'
        . '<input type="hidden" name="_t" value="' . time() . '">'
        . '<button class="btn btn-coral" type="submit">Send application</button>'
        . '<small style="color:#65788a">Or WhatsApp our sales team: <a href="https://wa.me/' . $wa . '" target="_blank" rel="noopener">' . e(lpx_fmt_mobile($wa)) . '</a></small></form>'
        . '<div class="lp-perks"><div class="lp-perk"><b>Dealer pricing</b><span>Margins that work for your shop, with clear price lists.</span></div><div class="lp-perk"><b>Factory warranty support</b><span>Direct service help from our Sirsa plant.</span></div><div class="lp-perk"><b>Marketing material</b><span>Shop boards, brochures and an online catalogue you can share.</span></div><div class="lp-perk"><b>Fast dispatch</b><span>Common e-rickshaw and inverter packs ready to ship.</span></div><div class="lp-perk" style="border-color:#ee5c5e"><b>EV battery dealership</b><span>Exclusive territory, low investment and high margins for e-rickshaw and scooter batteries. <a href="/ev-battery-dealership" style="color:#ee5c5e;font-weight:700">See the programme →</a></span></div></div>'
        . '</div></section>'
        . ($cards ? '<section class="lp-sec" style="padding-top:0"><div class="wrap"><h2 class="lp-h2">Find a dealer near you</h2><div class="lp-dl">' . $cards . '</div></div></section>' : '');
    $seo = row('SELECT * FROM seo_pages WHERE path = ?', ['/dealers']) ?: [];
    $meta = ['title' => $seo['title'] ?? '' ?: 'Become a Lithium Battery Dealer | Litpax Technology', 'description' => $seo['description'] ?? '' ?: 'Apply to become a Litpax dealer or distributor for e-rickshaw, EV, inverter and solar lithium batteries made in India.', 'noindex' => $seo['noindex'] ?? 0];
    $meta['jsonld'] = [lpx_breadcrumb('/dealers', 'Dealers')];
    return lpx_page('/dealers', $meta, $main, LPX_PAGE_CSS);
}

/* ---------------- service & warranty ---------------- */
function lpx_service_page(?string $msg = null): string
{
    $n = lpx_service_numbers(); $ic = LPX_IC;
    $waText = rawurlencode('Hello Litpax, I need service / warranty help.' . "\n" . 'Battery model: ' . "\n" . 'Serial number: ' . "\n" . 'Problem: ');
    $cats = ['E-rickshaw / e-loader battery', 'Electric scooter / bike battery', 'Inverter / solar battery', 'E-cycle battery', 'Portable power', 'Medical battery', 'Custom pack', 'Not sure'];
    $opt = '<option value="">Choose…</option>'; foreach ($cats as $c) $opt .= '<option>' . e($c) . '</option>';
    $note = $msg === 'ok' ? '<p class="lp-ok" role="status">Thank you. Your service request has reached our team. We will call you soon. For anything urgent, call ' . e($n['help_show']) . '.</p>' : ($msg ? '<p class="lp-err" role="alert">' . e($msg) . '</p>' : '');
    $main = lpx_hero('Service & warranty', 'Battery problem? <span class="acc">Call us first.</span>', 'Most problems are sorted out on the phone. Our service team handles warranty claims for every Litpax battery, whether you bought it from a dealer or directly from us.', ['' => 'Service & warranty'])
        . '<section class="lp-sec sv-top"><div class="wrap sv-call">'
        . '<a class="sv-big" href="tel:' . e($n['help']) . '"><span class="sv-ic">' . $ic['phone'] . '</span><small>Service helpline</small><b>' . e($n['help_show']) . '</b><span class="sv-sub">' . e($n['hours']) . ' · Tap to call</span></a>'
        . '<a class="sv-big sv-wa" href="https://wa.me/' . e($n['wa']) . '?text=' . $waText . '" target="_blank" rel="noopener"><span class="sv-ic">' . $ic['wa'] . '</span><small>WhatsApp service</small><b>' . e($n['wa_show']) . '</b><span class="sv-sub">Send photos or a short video of the problem</span></a>'
        . '</div></section>'
        . '<section class="lp-sec" id="claim" style="padding-top:10px"><div class="wrap"><span class="eyebrow">Warranty claim</span><h2 class="lp-h2">How a warranty claim works</h2>'
        . '<ol class="sv-steps">'
        . '<li><b>Call or WhatsApp us</b><span>Tell us your battery model and what is going wrong. You can call us directly even if you bought from a dealer.</span></li>'
        . '<li><b>Share the details</b><span>The serial number from the battery label, your invoice or purchase date, the dealer’s name, and a photo or video if you can.</span></li>'
        . '<li><b>We check it with you</b><span>Our technician goes through the problem with you on the phone. On compatible packs, readings from the Litpax Connect app help us find the cause quickly.</span></li>'
        . '<li><b>Repair or replacement</b><span>If the battery is covered by warranty, we arrange repair or replacement through your dealer or our Sirsa service centre.</span></li>'
        . '</ol></div></section>'
        . '<section class="lp-sec" id="request" style="padding-top:0"><div class="wrap lp-two">'
        . '<div class="lp-perks"><div class="lp-perk sv-keep"><b>Keep these ready before you call</b><ul><li>Battery model or voltage (for example 51.2V e-rickshaw)</li><li>Serial number from the battery label</li><li>Invoice or purchase date</li><li>Dealer or shop name and city</li><li>What happens: no charge, low backup, cuts off, swelling, error light…</li></ul></div>'
        . '<div class="lp-perk"><b>Safety first</b><span>If a battery is swollen, very hot, smells of burning or leaks, stop using it, disconnect it if it is safe to do so, keep it away from people and call us straight away.</span></div>'
        . '<div class="lp-perk"><b>Dealers</b><span>Call the same helpline for customer claims and spare battery support for your shop.</span></div></div>'
        . '<form class="lp-form" method="post" action="/service#request">' . $note
        . '<h2 style="margin:0;font-size:24px;color:#061c38">Can’t call now? Send a service request</h2><p style="margin:-6px 0 0;color:#65788a">We will call you back.</p>'
        . '<div class="g2"><label>Your name *<input name="name" required maxlength="150" autocomplete="name"></label><label>Phone *<input name="phone" type="tel" required maxlength="40" autocomplete="tel" inputmode="tel"></label></div>'
        . '<div class="g2"><label>Battery type<select name="product">' . $opt . '</select></label><label>Serial number<input name="details" maxlength="120" placeholder="On the battery label"></label></div>'
        . '<div class="g2"><label>Purchase date<input name="quantity" type="month" maxlength="40"></label><label>City<input name="city" maxlength="120" autocomplete="address-level2"></label></div>'
        . '<label>What is the problem? *<textarea name="message" rows="3" required maxlength="2000" placeholder="E.g. backup dropped to 2 hours, battery not charging"></textarea></label>'
        . '<input type="text" name="website" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px" aria-hidden="true">'
        . '<button class="btn btn-coral" type="submit">Send service request</button></form>'
        . '</div></section>'
        . '<section class="lp-sec" style="padding-top:0"><div class="wrap lp-faq"><h2 class="lp-h2">Common questions</h2>'
        . '<details><summary>How long is my battery’s warranty?</summary><p>It depends on the battery model. The warranty period is printed on your warranty card and invoice, and our team will confirm it when you call.</p></details>'
        . '<details><summary>I bought from a dealer. Whom should I contact?</summary><p>Either. You can call our helpline directly or visit your dealer. We work with the dealer on every claim.</p></details>'
        . '<details><summary>What does the warranty not cover?</summary><p>Usually physical damage, water damage, opening or modifying the pack, and using the wrong charger. The exact terms are on your warranty card; ask us if you are unsure.</p></details>'
        . '<details><summary>How can I share feedback about the service?</summary><p>We read every review. If we helped you, please <a href="https://search.google.com/local/writereview?placeid=ChIJ6Y20K6lNETkRnGAPpQFkybE" target="_blank" rel="noopener" style="color:#ee5c5e;font-weight:700">write a Google review</a>. If something went wrong, call the helpline so we can put it right.</p></details>'
        . '<details><summary>Do you help with batteries out of warranty?</summary><p>Yes. Call us and we will tell you what can be checked or repaired, and what it would cost.</p></details>'
        . '</div></section>';
    $css = LPX_PAGE_CSS . '
.sv-top{padding:34px 0 30px}.sv-call{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.sv-big{display:grid;grid-template-columns:auto 1fr;grid-template-rows:auto auto auto;column-gap:18px;align-items:center;background:#061c38;color:#fff;border-radius:22px;padding:24px 26px;text-decoration:none;box-shadow:0 24px 50px -32px rgba(6,28,56,.8);transition:transform .2s}
.sv-big:hover{transform:translateY(-3px)}.sv-big.sv-wa{background:#0f7a3f}
.sv-ic{grid-row:1/4;width:62px;height:62px;border-radius:18px;background:#ee5c5e;display:grid;place-items:center}.sv-big.sv-wa .sv-ic{background:#25d366}.sv-ic svg{width:30px;height:30px;color:#fff}
.sv-big small{color:#b8d9ee;font-size:13px;letter-spacing:.06em;text-transform:uppercase;font-weight:700}.sv-big b{font-size:clamp(26px,3.4vw,36px);line-height:1.15}.sv-sub{color:#d8e6f1;font-size:14px}
.sv-steps{list-style:none;counter-reset:s;padding:0;margin:22px 0 0;display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.sv-steps li{counter-increment:s;background:#fff;border:1px solid #e0e6eb;border-radius:18px;padding:20px}
.sv-steps li::before{content:counter(s);display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:#ee5c5e;color:#fff;font-weight:700;margin-bottom:12px}
.sv-steps b{display:block;color:#061c38;font-size:17px;margin-bottom:6px}.sv-steps span{color:#65788a;font-size:14.5px;line-height:1.55}
.sv-keep ul{margin:8px 0 0;padding-left:18px;color:#65788a;font-size:14.5px;line-height:1.7}
.lp-faq{max-width:860px}.lp-faq details{background:#fff;border:1px solid #e0e6eb;border-radius:14px;margin:10px 0;padding:0 18px}.lp-faq summary{cursor:pointer;padding:16px 0;font-weight:700;color:#061c38}.lp-faq details p{margin:0 0 16px;color:#65788a;line-height:1.6}
.lp-h2{font-size:clamp(26px,3vw,36px);line-height:1.15;color:#061c38;margin:8px 0 0}
@media (max-width:900px){.sv-steps{grid-template-columns:1fr 1fr}}
@media (max-width:640px){.sv-call,.sv-steps{grid-template-columns:1fr}.sv-big{padding:18px}.sv-ic{width:50px;height:50px}}';
    $meta = ['title' => 'Battery Service & Warranty Claims | Litpax Technology', 'description' => 'Litpax battery service and warranty claims: call ' . $n['help_show'] . ' or WhatsApp ' . $n['wa_show'] . '. How to raise a claim, what to keep ready, and a service request form.'];
    $meta['jsonld'] = [lpx_breadcrumb('/service', 'Service & warranty')];
    return lpx_page('/service', $meta, $main, $css);
}

/* ---------------- exports ---------------- */
function lpx_exports_page(?string $msg = null): string
{
    $n = lpx_service_numbers();
    $wa = wa_number(setting('whatsapp_sales', '919729082922'));
    $email = setting('email_main', 'info@litpaxtechnology.com');
    $cats = ['E-rickshaw / e-loader batteries (LiFePO4)', 'Electric scooter & bike batteries', 'Inverter & solar batteries (LiFePO4)', 'E-cycle batteries', 'Portable power', 'Medical batteries', 'Custom battery packs'];
    $opt = '<option value="">Choose…</option>'; foreach ($cats as $c) $opt .= '<option>' . e($c) . '</option>';
    $note = $msg === 'ok' ? '<p class="lp-ok" role="status">Thank you. Your export enquiry has reached our team. We will reply by email or WhatsApp within 2 working days.</p>' : ($msg ? '<p class="lp-err" role="alert">' . e($msg) . '</p>' : '');
    $main = lpx_hero('Exports', 'Lithium batteries made in India, <span class="acc">for buyers worldwide</span>', 'Litpax designs, assembles and tests LiFePO₄ and lithium-ion battery packs in Sirsa, India, for importers, distributors and OEMs in Nepal, Africa and other markets.', ['' => 'Exports'])
        . '<section class="lp-sec"><div class="wrap"><span class="eyebrow">What we can supply</span><h2 class="lp-h2">Battery packs we build for you</h2>'
        . '<div class="lp-grid ex-grid">'
        . '<a class="lp-card" href="/products/3-wheeler"><div class="bd"><small>LiFePO₄ · 51.2V, 60V</small><h3>E-rickshaw &amp; e-loader</h3><p>Long-life packs for three-wheelers and cargo loaders.</p></div></a>'
        . '<a class="lp-card" href="/products/e-mobility"><div class="bd"><small>Lithium-ion · 48V, 60V, 74V</small><h3>Electric scooter &amp; bike</h3><p>Compact packs for two-wheelers, multiple Ah options.</p></div></a>'
        . '<a class="lp-card" href="/catalogue#cat-inv"><div class="bd"><small>LiFePO₄ · 12.8V, 25.6V, 51.2V</small><h3>Inverter &amp; solar storage</h3><p>Home, office and solar energy storage.</p></div></a>'
        . '<a class="lp-card" href="/products/e-cycle"><div class="bd"><small>25.6V, 36V</small><h3>E-cycle</h3><p>Batteries for electric bicycles.</p></div></a>'
        . '<a class="lp-card" href="/products/medical"><div class="bd"><small>3.2V to 14.8V</small><h3>Medical &amp; devices</h3><p>Small packs for medical and portable equipment.</p></div></a>'
        . '<a class="lp-card" href="/products/custom"><div class="bd"><small>NMC or LiFePO₄</small><h3>Custom packs</h3><p>Your voltage, capacity, connector and case.</p></div></a>'
        . '</div></div></section>'
        . '<section class="lp-sec" style="padding-top:0"><div class="wrap"><span class="eyebrow">Export markets</span><h2 class="lp-h2">Where we supply</h2>'
        . '<div class="ex-mk">'
        . '<div class="ex-m"><h3>Nepal</h3><p>Overland supply from North India for distributors, dealers and fleet operators. E-rickshaw, electric scooter, inverter and solar batteries, plus custom packs.</p></div>'
        . '<div class="ex-m"><h3>Africa</h3><p>Sea shipments from Indian ports for importers and distributors. Solar and inverter storage, e-mobility batteries and custom packs for African markets.</p></div>'
        . '<div class="ex-m"><h3>Other countries</h3><p>Importers and OEMs elsewhere are welcome to send their requirement. We confirm the pack design, documents and shipping terms with you.</p></div>'
        . '</div></div></section>'
        . '<section class="lp-sec" style="padding-top:0"><div class="wrap"><span class="eyebrow">Working with Litpax</span><h2 class="lp-h2">How an export order works</h2>'
        . '<ol class="sv-steps"><li><b>Send your requirement</b><span>Application, voltage and capacity, quantity, destination country and any standards your market needs.</span></li>'
        . '<li><b>Technical discussion &amp; quote</b><span>Our engineers confirm the pack design and we send a quotation for the shipping terms you need.</span></li>'
        . '<li><b>Samples &amp; approval</b><span>Ask about sample units so you can test before a bulk order.</span></li>'
        . '<li><b>Production &amp; dispatch</b><span>Packs are built and tested in Sirsa. We work with you and your freight forwarder on packing and documents for shipping lithium batteries.</span></li></ol>'
        . '<div class="ex-facts"><div><b>Manufacturer</b><span>Own plant in Sirsa, Haryana, India</span></div><div><b>Quality system</b><span>ISO 9001:2015 certified</span></div><div><b>Chemistries</b><span>LiFePO₄ and lithium-ion (NMC)</span></div><div><b>Documents</b><span>Ask for the test reports and shipping documents your country requires</span></div></div>'
        . '</div></section>'
        . '<section class="lp-sec" id="enquiry" style="padding-top:0"><div class="wrap lp-two">'
        . '<form class="lp-form" method="post" action="/exports#enquiry">' . $note
        . '<h2 style="margin:0;font-size:24px;color:#061c38">Export enquiry</h2>'
        . '<div class="g2"><label>Your name *<input name="name" required maxlength="150" autocomplete="name"></label><label>Company<input name="company" maxlength="150" autocomplete="organization"></label></div>'
        . '<div class="g2"><label>Country *<input name="city" required maxlength="120" autocomplete="country-name"></label><label>Email *<input name="email" type="email" required maxlength="190" autocomplete="email"></label></div>'
        . '<div class="g2"><label>Phone / WhatsApp (with country code) *<input name="phone" type="tel" required maxlength="40" autocomplete="tel" placeholder="+971 50 123 4567"></label><label>Quantity<input name="quantity" maxlength="40" placeholder="E.g. 200 packs / month"></label></div>'
        . '<label>Product<select name="product">' . $opt . '</select></label>'
        . '<label>Requirement<textarea name="message" rows="3" maxlength="2000" placeholder="Voltage, capacity, application, standards needed"></textarea></label>'
        . '<input type="text" name="website" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px" aria-hidden="true">'
        . '<button class="btn btn-coral" type="submit">Send export enquiry</button></form>'
        . '<div class="lp-perks"><div class="lp-perk"><b>Email</b><span><a href="mailto:' . e($email) . '?subject=' . rawurlencode('Export enquiry') . '" style="color:#ee5c5e">' . e($email) . '</a></span></div>'
        . '<div class="lp-perk"><b>WhatsApp</b><span><a href="https://wa.me/' . e($wa) . '?text=' . rawurlencode('Hello Litpax, export enquiry:') . '" target="_blank" rel="noopener" style="color:#ee5c5e">' . e(lpx_fmt_mobile($wa)) . '</a></span></div>'
        . '<div class="lp-perk"><b>Phone</b><span><a href="tel:+91' . e(ltrim($n['help'], '0')) . '" style="color:#ee5c5e">+91 ' . e(ltrim($n['help_show'], '0')) . '</a> (India, ' . e($n['hours']) . ' IST)</span></div>'
        . '<div class="lp-perk"><b>Visit the plant</b><span>72B HSIIDC Industrial Area, Hisar Road, Sirsa 125055, Haryana, India</span></div></div>'
        . '</div></section>';
    $css = LPX_PAGE_CSS . '
.sv-steps{list-style:none;counter-reset:s;padding:0;margin:22px 0 0;display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.sv-steps li{counter-increment:s;background:#fff;border:1px solid #e0e6eb;border-radius:18px;padding:20px}
.sv-steps li::before{content:counter(s);display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:#ee5c5e;color:#fff;font-weight:700;margin-bottom:12px}
.sv-steps b{display:block;color:#061c38;font-size:17px;margin-bottom:6px}.sv-steps span{color:#65788a;font-size:14.5px;line-height:1.55}
.ex-mk{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:20px}.ex-m{background:#fff;border:1px solid #e0e6eb;border-radius:18px;padding:20px}.ex-m h3{margin:0 0 8px;color:#061c38;font-size:20px}.ex-m p{margin:0;color:#65788a;font-size:15px;line-height:1.55}
.ex-grid{margin-top:20px}.ex-facts{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:18px}.ex-facts div{background:#061c38;color:#fff;border-radius:16px;padding:16px 18px}.ex-facts b{display:block;color:#b8d9ee;font-size:12px;letter-spacing:.06em;text-transform:uppercase;margin-bottom:6px}.ex-facts span{font-size:15px;line-height:1.45}
.lp-h2{font-size:clamp(26px,3vw,36px);line-height:1.15;color:#061c38;margin:8px 0 0}
@media (max-width:900px){.sv-steps,.ex-facts,.ex-mk{grid-template-columns:1fr 1fr}}
@media (max-width:640px){.sv-steps,.ex-facts,.ex-mk{grid-template-columns:1fr}}';
    $meta = ['title' => 'Lithium Battery Exporter from India | Litpax Technology', 'description' => 'Lithium battery exporter from India to Nepal, Africa and more: LiFePO4 and lithium-ion e-rickshaw, EV, inverter, solar and custom packs from Litpax, Sirsa.'];
    $meta['jsonld'] = [lpx_breadcrumb('/exports', 'Exports')];
    return lpx_page('/exports', $meta, $main, $css);
}

/* ---------------- privacy & 404 ---------------- */
function lpx_privacy_page(): string
{
    $body = setting('privacy_html');
    if ($body === '') $body = (string) @file_get_contents(__DIR__ . '/privacy_default.html');
    $main = lpx_hero('Legal', 'Privacy policy', '', ['' => 'Privacy']) . '<section class="lp-sec"><div class="wrap"><article class="lp-art">' . lpx_safe_html($body) . '</article></div></section>';
    return lpx_page('/privacy', ['title' => 'Privacy Policy | Litpax Technology', 'description' => 'How Litpax Technology handles information sent through this website.'], $main, LPX_PAGE_CSS);
}

function lpx_404(): string
{
    $main = lpx_hero('Error 404', 'This page is not <span class="acc">here</span>', 'The link may be old or mistyped. These will get you back on track:', ['' => 'Not found'])
        . '<section class="lp-sec"><div class="wrap lp-grid">'
        . '<a class="lp-card" href="/catalogue"><div class="bd"><small>All products</small><h3>Product catalogue</h3><p>Every Litpax battery in one place.</p></div></a>'
        . '<a class="lp-card" href="/products/3-wheeler"><div class="bd"><small>Best sellers</small><h3>E-rickshaw batteries</h3><p>51.2V and 60V LiFePO₄ packs.</p></div></a>'
        . '<a class="lp-card" href="/contact"><div class="bd"><small>Talk to us</small><h3>Contact</h3><p>Call, WhatsApp or send an enquiry.</p></div></a>'
        . '</div></section>';
    return lpx_page('/404', ['title' => 'Page not found | Litpax Technology', 'noindex' => 1], $main, LPX_PAGE_CSS);
}

/* ---------------- catalogue from the database ---------------- */
function lpx_catalogue(): string
{
    $src = (string) file_get_contents(LPX_ROOT . '/site/catalogue.html');
    $cats = rows('SELECT * FROM categories ORDER BY sort, id');
    $prods = rows("SELECT * FROM products WHERE status = 'published' ORDER BY sort, id");
    if (!$prods) return $src;
    // icons and the "need a different spec?" tile, copied from the designed page
    preg_match('~<label class="cg-pick"[^>]*><input[^>]*><span>(.*?)</span></label>~s', $src, $m1);
    preg_match('~<p class="cg-app">(<svg.*?</svg>)~s', $src, $m2);
    preg_match('~>Details (<svg.*?</svg>)</a>~s', $src, $m3);
    preg_match('~<a class="btn btn-line cg-wa"[^>]*>(<svg.*?</svg>)~s', $src, $m4);
    preg_match('~<span class="cg-more-ic">(.*?)</span>~s', $src, $m5);
    [$iPlus, $iZap, $iArrow, $iWa, $iBox] = [$m1[1] ?? '+', $m2[1] ?? '', $m3[1] ?? '→', $m4[1] ?? '', $m5[1] ?? ''];
    $wa = wa_number(setting('whatsapp_care', '917988982922'));
    $by = [];
    foreach ($prods as $p) $by[(int) $p['category_id']][] = $p;

    $secs = ''; $chips = ''; $n = 0; $k = 0; $total = 0;
    foreach ($cats as $c) {
        if ($c['slug'] === 'custom') continue;
        $list = $by[(int) $c['id']] ?? [];
        if (!$list) continue;
        $n++; $cnt = count($list); $total += $cnt;
        $cards = '';
        foreach ($list as $p) {
            $specs = json_decode((string) $p['specs'], true) ?: [];
            $dl = ''; foreach (array_slice($specs, 0, 6) as $s) $dl .= '<div><dt>' . e($s[0] ?? '') . '</dt><dd>' . e($s[1] ?? '') . '</dd></div>';
            $v = $p['badge'];
            $imgHtml = $p['image']
                ? ($v ? '<span class="cg-volt">' . e($v) . '</span>' : '') . '<img src="' . e($p['image']) . '" alt="Litpax ' . e($p['name']) . '" loading="lazy">'
                : '<span class="cg-ph" role="img" aria-label="Litpax ' . e($v) . ' battery"><span class="cg-ph-cap"></span><span class="cg-ph-body"><b>' . e($v ?: 'Li') . '</b><small>' . e(strtoupper($c['name'])) . '</small><i>Litpax</i></span></span>';
            $url = $p['url'] ?: $c['url'];
            $search = strtolower($p['name'] . ' ' . $p['sku'] . ' ' . $p['application'] . ' ' . $v);
            $cards .= '<article class="cg-card rv" data-c="' . e($c['slug']) . '" data-id="' . $k++ . '" data-name="' . e($p['name']) . '" data-s="' . e($search) . '">'
                . '<div class="cg-img">' . $imgHtml . '</div><div class="cg-body">'
                . '<div class="cg-top"><small class="cg-sku">' . e($p['sku'] ?: 'Litpax') . '</small><label class="cg-pick" title="Add to enquiry list"><input type="checkbox" aria-label="Add ' . e($p['name']) . ' to enquiry list"><span>' . $iPlus . '</span></label></div>'
                . '<h3><a href="' . e($url) . '">' . e($p['name']) . '</a></h3>'
                . ($p['application'] ? '<p class="cg-app">' . $iZap . ' ' . e($p['application']) . '</p>' : '')
                . '<dl class="cg-spec">' . $dl . '</dl>'
                . '<div class="cg-act"><a class="btn btn-navy" href="' . e($url) . '">Details ' . $iArrow . '</a><a class="btn btn-line cg-wa" href="https://wa.me/' . $wa . '?text=' . rawurlencode('Hello Litpax, please share price and details for: ' . $p['name']) . '" target="_blank" rel="noopener">' . $iWa . ' Ask price</a></div>'
                . '</div></article>';
        }
        if ($cnt % 3) {
            $cards .= '<div class="cg-more rv"><span class="cg-more-ic">' . $iBox . '</span><h3>Need a different spec?</h3><p>Other voltages, capacities and sizes in ' . e(strtolower($c['name'])) . ' batteries are available on request.</p><a class="btn btn-coral" href="https://wa.me/' . $wa . '?text=' . rawurlencode('Hello Litpax, I need a different specification in ' . $c['name'] . ' batteries.') . '" target="_blank" rel="noopener">' . $iWa . ' Ask our team</a></div>';
        }
        $secs .= '<section class="cg-sec" id="cat-' . e($c['slug']) . '" data-c="' . e($c['slug']) . '">'
            . '<header class="cg-head rv"><div class="cg-hbg">' . ($c['image'] ? '<img src="' . e($c['image']) . '" alt="" loading="lazy">' : '') . '</div><div class="cg-htxt"><span class="cg-num">' . sprintf('%02d', $n) . '</span><div><span class="eyebrow">' . e($c['subtitle']) . '</span><h2>' . e($c['name']) . ' Batteries</h2><p>' . e($c['description']) . '</p></div></div>'
            . '<div class="cg-hside"><b>' . $cnt . '</b><small>product' . ($cnt > 1 ? 's' : '') . '</small>' . ($c['url'] ? '<a href="' . e($c['url']) . '">View range ' . $iArrow . '</a>' : '') . '</div></header>'
            . '<div class="cg-grid">' . $cards . '</div></section>';
        $chips .= '<button class="cg-chip" data-c="' . e($c['slug']) . '">' . e($c['name']) . ' <b>' . $cnt . '</b></button>';
    }
    // keep the designed custom-pack section from the static page
    $customStart = strpos($src, '<section class="cg-sec" id="cat-custom"');
    $firstSec = strpos($src, '<section class="cg-sec"');
    if ($firstSec === false || $customStart === false) return $src;
    $custom = substr($src, $customStart, strpos($src, '</section>', $customStart) + 10 - $customStart);
    $out = substr($src, 0, $firstSec) . $secs . $custom . substr($src, $customStart + strlen($custom));
    $chips = '<button class="cg-chip on" data-c="all">All <b>' . ($total + 1) . '</b></button>' . $chips . '<button class="cg-chip" data-c="custom">Custom <b>1</b></button>';
    $out = preg_replace('~(<div class="cg-chips"[^>]*>).*?(</div>)~s', '$1' . str_replace(['\\', '$'], ['\\\\', '\$'], $chips) . '$2', $out, 1);
    $out = preg_replace('~(<div class="cg-stat"><b>)\d+(</b><small>Products)~', '${1}' . ($total + 1) . '$2', $out, 1);
    $out = preg_replace('~(<div class="cg-stat"><b>)\d+(</b><small>Categories)~', '${1}' . ($n + 1) . '$2', $out, 1);
    return $out;
}

/* ---------------- sitemap & robots ---------------- */
function lpx_sitemap(): string
{
    $x = '<?xml version="1.0" encoding="UTF-8"?>' . "\n" . '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' . "\n";
    $add = function (string $path, string $mod, string $pri) use (&$x) {
        $x .= '  <url><loc>' . e(base_url() . $path) . '</loc><lastmod>' . date('Y-m-d', strtotime($mod)) . '</lastmod><priority>' . $pri . "</priority></url>\n";
    };
    foreach (rows('SELECT path, file, updated_at FROM seo_pages WHERE noindex = 0 AND in_sitemap = 1 ORDER BY id') as $p) {
        $f = LPX_ROOT . '/site/' . $p['file'];
        $mod = is_file($f) ? max(strtotime((string) $p['updated_at']), filemtime($f)) : strtotime((string) $p['updated_at']);
        $add($p['path'], date('Y-m-d', $mod), $p['path'] === '/' ? '1.0' : (strpos($p['path'], '/products/') === 0 ? '0.8' : '0.6'));
    }
    $add('/blog', now(), '0.6');
    $add('/dealers', now(), '0.5');
    $add('/service', now(), '0.7');
    $add('/exports', now(), '0.6');
    $add('/ev-battery-dealership', now(), '0.8');
    try { foreach (rows('SELECT slug, updated_at, publish_at FROM dealer_cities WHERE publish_at <= ? ORDER BY id', [now()]) as $c) $add('/ev-battery-dealership/' . $c['slug'], max((string) $c['updated_at'], (string) $c['publish_at']), '0.7'); } catch (Throwable $e) {}
    foreach (rows("SELECT slug, updated_at FROM posts WHERE status = 'published' AND published_at <= ? ORDER BY published_at DESC", [now()]) as $p) $add('/blog/' . $p['slug'], $p['updated_at'], '0.5');
    return $x . '</urlset>';
}

function lpx_robots(): string
{
    $r = rtrim(setting('robots_txt', "User-agent: *\nAllow: /\n"));
    return $r . "\n\nSitemap: " . base_url() . "/sitemap.xml\n";
}

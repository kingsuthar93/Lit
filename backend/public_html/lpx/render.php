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
    $html = str_replace('</body>', '<script src="/assets/forms.js?v=' . LPX_VERSION . '" defer></script></body>', $html);
    return lpx_swap_numbers($html);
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
        . '<div class="lp-perks"><div class="lp-perk"><b>Dealer pricing</b><span>Margins that work for your shop, with clear price lists.</span></div><div class="lp-perk"><b>Factory warranty support</b><span>Direct service help from our Sirsa plant.</span></div><div class="lp-perk"><b>Marketing material</b><span>Shop boards, brochures and an online catalogue you can share.</span></div><div class="lp-perk"><b>Fast dispatch</b><span>Common e-rickshaw and inverter packs ready to ship.</span></div></div>'
        . '</div></section>'
        . ($cards ? '<section class="lp-sec" style="padding-top:0"><div class="wrap"><h2 class="h2">Find a dealer near you</h2><div class="lp-dl">' . $cards . '</div></div></section>' : '');
    $seo = row('SELECT * FROM seo_pages WHERE path = ?', ['/dealers']) ?: [];
    $meta = ['title' => $seo['title'] ?? '' ?: 'Become a Lithium Battery Dealer | Litpax Technology', 'description' => $seo['description'] ?? '' ?: 'Apply to become a Litpax dealer or distributor for e-rickshaw, EV, inverter and solar lithium batteries made in India.', 'noindex' => $seo['noindex'] ?? 0];
    $meta['jsonld'] = [lpx_breadcrumb('/dealers', 'Dealers')];
    return lpx_page('/dealers', $meta, $main, LPX_PAGE_CSS);
}

/* ---------------- privacy & 404 ---------------- */
function lpx_privacy_page(): string
{
    $body = setting('privacy_html');
    if ($body === '') {
        $co = e(setting('company_name', 'Litpax Technology Pvt. Ltd.')); $mail = e(setting('email_main', 'info@litpaxtechnology.com'));
        $body = "<p>This policy explains how $co collects and uses information sent through this website.</p>"
            . '<h2>What we collect</h2><p>When you send an enquiry, quote request or dealer application we receive the details you type in: usually your name, phone number, city, email (optional) and your requirement. We also count anonymous clicks on call and WhatsApp buttons to understand which pages help visitors.</p>'
            . '<h2>How we use it</h2><p>Only to reply to your enquiry, prepare quotes, process dealer applications and provide warranty or service support. We do not sell your information.</p>'
            . '<h2>WhatsApp and email</h2><p>If you choose to contact us on WhatsApp or by email, your message is also handled by that service under its own privacy policy.</p>'
            . '<h2>How long we keep it</h2><p>Enquiry records are kept for as long as needed to serve you and for normal business records, then deleted.</p>'
            . "<h2>Your choices</h2><p>To see, correct or delete the details you sent us, email <a href=\"mailto:$mail\">$mail</a>.</p>";
    }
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
    foreach (rows("SELECT slug, updated_at FROM posts WHERE status = 'published' AND published_at <= ? ORDER BY published_at DESC", [now()]) as $p) $add('/blog/' . $p['slug'], $p['updated_at'], '0.5');
    return $x . '</urlset>';
}

function lpx_robots(): string
{
    $r = rtrim(setting('robots_txt', "User-agent: *\nAllow: /\n"));
    return $r . "\n\nSitemap: " . base_url() . "/sitemap.xml\n";
}

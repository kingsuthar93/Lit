<?php
/** EV battery dealership landing page and city pages (/ev-battery-dealership, /ev-battery-dealership/<city>). */
declare(strict_types=1);

const LPX_DEALERSHIP = '/ev-battery-dealership';
if (!function_exists('lpx_safe_html')) require_once __DIR__ . '/render.php';

/** Import a city pack (array with "cities"). New cities are added, existing ones updated. Returns the count. */
function lpx_cities_import(array $pack): int
{
    $n = 0;
    foreach (($pack['cities'] ?? []) as $c) {
        if (!is_array($c)) continue;
        $slug = strtolower(trim((string) ($c['slug'] ?? '')));
        if (!preg_match('~^[a-z0-9-]{2,80}$~', $slug) || trim((string) ($c['city'] ?? '')) === '') continue;
        $banner = (string) ($c['banner'] ?? '');
        if (!preg_match('~^/uploads/[a-z0-9/._-]+\.(jpg|jpeg|webp|png)$~', $banner)) $banner = '';
        $faq = [];
        foreach (($c['faq'] ?? []) as $f) if (is_array($f) && count($f) === 2) $faq[] = [mb_substr(trim((string) $f[0]), 0, 255), mb_substr(trim((string) $f[1]), 0, 1000)];
        $pub = (string) ($c['publish_at'] ?? '');
        $data = [
            'city' => mb_substr(trim((string) $c['city']), 0, 120), 'state' => mb_substr(trim((string) ($c['state'] ?? '')), 0, 120),
            'state_slug' => preg_replace('~[^a-z0-9-]~', '', strtolower((string) ($c['state_slug'] ?? ''))), 'tier' => mb_substr((string) ($c['tier'] ?? ''), 0, 10),
            'seo_title' => mb_substr(trim((string) ($c['seo_title'] ?? '')), 0, 255), 'seo_desc' => mb_substr(trim((string) ($c['seo_desc'] ?? '')), 0, 255),
            'h1' => mb_substr(trim((string) ($c['h1'] ?? '')), 0, 255), 'intro' => mb_substr(trim((string) ($c['lead'] ?? '')), 0, 600),
            'body' => lpx_safe_html((string) ($c['local_html'] ?? '')), 'nearby' => json_encode(array_values(array_slice(array_map('strval', (array) ($c['nearby'] ?? [])), 0, 30)), JSON_UNESCAPED_UNICODE),
            'faq' => json_encode($faq, JSON_UNESCAPED_UNICODE), 'banner' => $banner,
            'publish_at' => preg_match('~^\d{4}-\d\d-\d\d \d\d:\d\d:\d\d$~', $pub) ? $pub : now(), 'updated_at' => now(),
        ];
        $ex = row('SELECT id FROM dealer_cities WHERE slug = ?', [$slug]);
        if ($ex) update('dealer_cities', $data, (int) $ex['id']);
        else insert('dealer_cities', $data + ['slug' => $slug, 'created_at' => now()]);
        $n++;
    }
    return $n;
}

/** Cities that are live, grouped by state. */
function lpx_cities_live(): array
{
    $out = [];
    foreach (rows('SELECT slug, city, state, state_slug FROM dealer_cities WHERE publish_at <= ? ORDER BY state, tier, city', [now()]) as $c) $out[$c['state']][] = $c;
    return $out;
}

function lpx_dl_form(string $city, string $state, string $action, ?string $msg): string
{
    $note = $msg === 'ok' ? '<p class="lp-ok" role="status">Thank you. Your dealership application has reached our sales team. We will call you within 2 working days.</p>' : ($msg ? '<p class="lp-err" role="alert">' . e($msg) . '</p>' : '');
    $chk = '';
    foreach (['E-rickshaw (toto) batteries', 'Electric scooter batteries', 'Chargers & accessories'] as $i => $c) $chk .= '<label><input type="checkbox" name="cats[]" value="' . e($c) . '"' . ($i < 2 ? ' checked' : '') . '> ' . e($c) . '</label>';
    return '<form class="lp-form dl-form" method="post" action="' . e($action) . '#apply" id="apply">' . $note
        . '<h2 style="margin:0;font-size:24px;color:#061c38">Apply for dealership' . ($city ? ' in ' . e($city) : '') . '</h2>'
        . '<p style="margin:-6px 0 0;color:#65788a;font-size:14.5px">Takes 1 minute. Our team calls you back, usually within 2 working days.</p>'
        . '<div class="g2"><label>Your name *<input name="contact" required maxlength="150" autocomplete="name"></label><label>Mobile / WhatsApp *<input name="phone" type="tel" required maxlength="40" autocomplete="tel" placeholder="10-digit mobile"></label></div>'
        . '<div class="g2"><label>Shop / firm name *<input name="firm" required maxlength="190" placeholder="Or your own name if new"></label><label>Email<input name="email" type="email" maxlength="190" autocomplete="email"></label></div>'
        . '<div class="g2"><label>City / town *<input name="city" required maxlength="120" value="' . e($city) . '"></label><label>State<input name="state" maxlength="120" value="' . e($state) . '"></label></div>'
        . '<div><span style="font-size:13px;font-weight:700;color:#061c38">Interested in</span><div class="chk" style="margin-top:8px">' . $chk . '</div></div>'
        . '<label>Current business (optional)<textarea name="notes" rows="2" maxlength="2000" placeholder="E.g. battery shop, e-rickshaw dealer, auto parts, new business"></textarea></label>'
        . '<input type="text" name="website" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px" aria-hidden="true">'
        . '<input type="hidden" name="_t" value="' . time() . '">'
        . '<button class="btn btn-coral" type="submit">Send dealership application</button></form>';
}

function lpx_dl_wa(string $city): string
{
    $wa = wa_number(setting('whatsapp_sales', '919729082922'));
    return 'https://wa.me/' . $wa . '?text=' . rawurlencode('Hello Litpax, I want an EV battery dealership' . ($city ? ' in ' . $city : '') . '. Please call me.');
}

function lpx_dl_perks(): string
{
    $p = [
        ['Exclusive territory', 'Your city or district is reserved for you, so you are not competing with another Litpax dealer next door.'],
        ['Low starting investment', 'Start with a small opening stock of fast-moving batteries and grow as sales come in.'],
        ['High dealer margins', 'Attractive margins on every battery, shared with you on the first call.'],
        ['Training & marketing support', 'Product and fitting training, shop board, brochures and a WhatsApp catalogue.'],
        ['Factory warranty support', 'Claims handled with our Sirsa plant, plus a 24×7 service helpline for your customers.'],
        ['Made in India', 'LiFePO₄ and lithium-ion packs designed, built and tested at our ISO 9001:2015 plant.'],
    ];
    $h = '<div class="dl-perks">';
    foreach ($p as [$t, $d]) $h .= '<div><b>' . e($t) . '</b><span>' . e($d) . '</span></div>';
    return $h . '</div>';
}

function lpx_dl_products(): string
{
    return '<table><thead><tr><th>Battery</th><th>Chemistry</th><th>Options</th><th>Rated life</th><th>Warranty</th></tr></thead><tbody>'
        . '<tr><td><a href="/products/electric-rikshaw-battery-51-2v">51.2V e-rickshaw (toto)</a></td><td>LiFePO₄, 16S, IP65</td><td>105Ah, 150Ah</td><td>4,000+ cycles at 80% DOD</td><td>36 months</td></tr>'
        . '<tr><td><a href="/products/electric-rikshaw-battery-60v">60V e-rickshaw / e-loader</a></td><td>LiFePO₄, 19S, IP65, smart BMS</td><td>105Ah, 150Ah</td><td>4,000+ cycles</td><td>as per model</td></tr>'
        . '<tr><td><a href="/products/electric-bike-battery-48v">48V scooter</a></td><td>NMC 18650, 13S</td><td>multiple Ah options</td><td>800–1,200 cycles</td><td>12–36 months</td></tr>'
        . '<tr><td><a href="/products/electric-bike-battery-60v">60V scooter</a></td><td>NMC 18650, 16S</td><td>multiple Ah options</td><td>800–1,200 cycles</td><td>12–36 months</td></tr>'
        . '<tr><td><a href="/products/electric-bike-battery-74v">74V scooter / e-bike</a></td><td>NMC 18650, 20S</td><td>multiple Ah options</td><td>800–1,200 cycles</td><td>12–36 months</td></tr>'
        . '</tbody></table>';
}

function lpx_dl_steps(): string
{
    return '<ol class="sv-steps"><li><b>Apply</b><span>Send the form or WhatsApp us with your city and current business.</span></li>'
        . '<li><b>Call with our team</b><span>We discuss your territory, expected sales, starting stock and dealer margins.</span></li>'
        . '<li><b>Agreement & first order</b><span>Your territory is confirmed and the opening stock is dispatched from Sirsa.</span></li>'
        . '<li><b>Training & launch</b><span>Product and fitting training, shop board and marketing material to start selling.</span></li></ol>';
}

function lpx_dl_faq_html(array $faq): string
{
    $h = '<h2>Frequently asked questions</h2>';
    foreach ($faq as [$q, $a]) $h .= '<h3>' . e($q) . '</h3><p>' . e($a) . '</p>';
    return $h;
}

function lpx_dl_faq_ld(array $faq): array
{
    $items = [];
    foreach ($faq as [$q, $a]) $items[] = ['@type' => 'Question', 'name' => $q, 'acceptedAnswer' => ['@type' => 'Answer', 'text' => $a]];
    return ['@context' => 'https://schema.org', '@type' => 'FAQPage', 'mainEntity' => $items];
}

function lpx_dl_hero(string $h1, string $p, string $banner, array $crumbs, string $city): string
{
    $c = '<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a>';
    foreach ($crumbs as $href => $label) $c .= ' › ' . ($href ? '<a href="' . e($href) . '">' . e($label) . '</a>' : '<span aria-current="page">' . e($label) . '</span>');
    $bg = $banner && is_file(LPX_ROOT . $banner) ? ' style="background-image:linear-gradient(90deg,rgba(6,28,56,.96) 0%,rgba(6,28,56,.86) 42%,rgba(6,28,56,.25) 75%,rgba(6,28,56,.1)),url(' . e($banner) . ')"' : '';
    return '<section class="lp-hero dl-hero"' . $bg . '><div class="wrap">' . $c . '</nav><span class="eyebrow">Dealership open' . ($city ? ' · ' . e($city) : '') . '</span><h1>' . $h1 . '</h1><p>' . e($p) . '</p>'
        . '<div class="dl-cta"><a class="btn btn-coral" href="#apply">Apply for dealership</a><a class="btn dl-wa" href="' . e(lpx_dl_wa($city)) . '" target="_blank" rel="noopener">WhatsApp us</a></div>'
        . '<ul class="dl-trust"><li><b>ISO 9001:2015</b> certified plant</li><li><b>2 lakh+</b> batteries supplied</li><li><b>28</b> states served</li><li><b>24×7</b> service helpline</li></ul></div></section>';
}

const LPX_DL_CSS = '
.dl-hero{background-size:cover;background-position:center right;padding-bottom:64px}.dl-hero h1{max-width:760px}
.dl-cta{display:flex;gap:12px;flex-wrap:wrap;margin-top:24px}.dl-wa{background:#25d366;color:#fff!important;border-color:#25d366}
.dl-trust{list-style:none;display:flex;flex-wrap:wrap;gap:10px 22px;padding:0;margin:26px 0 0;color:#b8d9ee;font-size:14.5px}.dl-trust b{color:#fff}
.dl-perks{display:grid;grid-template-columns:1fr 1fr;gap:12px;align-content:start}.dl-perks div{background:#fff;border:1px solid #e0e6eb;border-radius:18px;padding:16px 18px}.dl-perks b{display:block;color:#061c38;margin-bottom:4px;font-size:16px}.dl-perks span{color:#65788a;font-size:14px;line-height:1.5}
.dl-perks div:nth-child(-n+3){border-color:rgba(238,92,94,.5);background:#fff7f7}
.dl-shop{width:100%;border-radius:20px;margin:22px 0 4px;display:block}
.dl-cities{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:18px}.dl-cities div{background:#fff;border:1px solid #e0e6eb;border-radius:18px;padding:16px 18px}.dl-cities b{display:block;color:#061c38;margin-bottom:8px}.dl-cities a{display:inline-block;margin:0 10px 6px 0;color:#ee5c5e;font-weight:700;font-size:14.5px}
.dl-near{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0 4px}.dl-near span{border:1px solid #e0e6eb;border-radius:999px;padding:6px 12px;font-size:14px;background:#fff;color:#061c38}
.dl-band{background:#061c38;color:#fff;border-radius:22px;padding:26px 28px;display:flex;gap:18px;align-items:center;justify-content:space-between;flex-wrap:wrap;margin:34px 0}.dl-band h3{margin:0;font-size:21px;color:#fff}.dl-band p{margin:4px 0 0;color:#b8d9ee}
.sv-steps{list-style:none;counter-reset:s;padding:0;margin:22px 0 0;display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.sv-steps li{counter-increment:s;background:#fff;border:1px solid #e0e6eb;border-radius:18px;padding:20px}
.sv-steps li::before{content:counter(s);display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:#ee5c5e;color:#fff;font-weight:700;margin-bottom:12px}
.sv-steps b{display:block;color:#061c38;font-size:17px;margin-bottom:6px}.sv-steps span{color:#65788a;font-size:14.5px;line-height:1.55}
.dl-art{max-width:900px}.lp-art a.btn{color:#fff}
@media (max-width:900px){.dl-perks{grid-template-columns:1fr}.dl-cities{grid-template-columns:1fr 1fr}.sv-steps{grid-template-columns:1fr 1fr}}
@media (max-width:640px){.dl-cities,.sv-steps{grid-template-columns:1fr}.dl-hero{background-position:72% center}.dl-hero::before{content:"";position:absolute;inset:0;background:rgba(6,28,56,.62)}.dl-hero .wrap{position:relative;z-index:1}}';

const LPX_DL_MAIN_FAQ = [
    ['How can I get an EV lithium battery dealership?', 'Fill in the form on this page or WhatsApp us with your city and current business. Our sales team calls you to discuss territory, starting stock and margins.'],
    ['How much investment is needed for a Litpax dealership?', 'The starting investment is low: you begin with a small opening stock of fast-moving e-rickshaw and scooter batteries. The exact amount depends on your city and is shared on the first call.'],
    ['Do I get an exclusive territory?', 'Yes. Litpax dealers get an exclusive territory, usually a city or district, agreed when you sign up.'],
    ['What margin does a Litpax dealer earn?', 'Litpax offers high dealer margins on every battery. Margins depend on the product mix and are shared with you directly during the dealership call.'],
    ['Which batteries will I sell?', 'LiFePO₄ e-rickshaw (toto) batteries in 51.2V and 60V, and lithium-ion scooter batteries in 48V, 60V and 74V, plus matching chargers.'],
    ['Do I need technical knowledge?', 'Basic electrical knowledge helps. Litpax gives product and fitting training, and our service team supports you and your customers 24×7.'],
    ['Who handles warranty claims?', 'You handle the customer, and Litpax handles the claim with you through the Sirsa plant and the 24×7 service helpline.'],
    ['Can an existing battery or e-rickshaw shop apply?', 'Yes. Battery shops, e-rickshaw and EV dealers, auto-parts and electrical shops are ideal, and new entrepreneurs are welcome too.'],
];

function lpx_dealership_main(?string $msg = null): string
{
    $groups = lpx_cities_live();
    $cities = '';
    foreach ($groups as $state => $list) {
        $cities .= '<div><b>' . e($state) . '</b>';
        foreach ($list as $c) $cities .= '<a href="' . LPX_DEALERSHIP . '/' . e($c['slug']) . '">' . e($c['city']) . '</a>';
        $cities .= '</div>';
    }
    $shop = is_file(LPX_ROOT . '/uploads/dealer/dealer-shop.jpg') ? '<img class="dl-shop" src="/uploads/dealer/dealer-shop.jpg" alt="A battery dealer counter stocked with Litpax e-rickshaw and scooter lithium batteries" loading="lazy" width="1200" height="800">' : '';
    $main = lpx_dl_hero('EV Lithium Battery <span class="acc">Dealership</span> with exclusive territory', 'Sell India-made e-rickshaw (toto) and electric scooter lithium batteries. Low starting investment, high dealer margins, training and factory support from Litpax.', '/uploads/dealer/dealership-hero.jpg', ['' => 'EV battery dealership'], '')
        . '<section class="lp-sec"><div class="wrap lp-two">' . lpx_dl_form('', '', LPX_DEALERSHIP, $msg) . lpx_dl_perks() . '</div></section>'
        . '<section class="lp-sec" style="padding-top:0"><div class="wrap"><div class="lp-art dl-art">'
        . '<h2>Why an EV battery dealership is a good business now</h2>'
        . '<p>Across India, e-rickshaws and electric scooters are switching from heavy lead-acid batteries to <strong>lithium</strong>. Drivers want batteries that run more kilometres, charge faster and do not need water every week. Every one of those vehicles needs a battery, a charger and someone local to fit and service it. That someone is the dealer.</p>'
        . '<p>A lithium battery dealership lets you sell into a market that grows every month: new e-rickshaws, older ones replacing lead-acid sets, and scooter owners whose first battery is wearing out. Because lithium batteries are a higher-value product than lead-acid, each sale is worth more to your shop.</p>'
        . '<ul><li><strong>Replacement demand:</strong> lead-acid e-rickshaw batteries often need replacing within one to two years, and many owners now choose lithium.</li><li><strong>Fleet buyers:</strong> e-rickshaw owners with several vehicles buy many batteries at once.</li><li><strong>Service income:</strong> fitting, chargers and battery checks bring customers back.</li><li><strong>Long-term relationships:</strong> a driver who trusts your shop buys his next battery from you.</li></ul>'
        . '<h2>Batteries you will sell</h2><p>Litpax dealers focus on EV batteries: LiFePO₄ e-rickshaw batteries and lithium-ion scooter batteries, all made at our plant in Sirsa, Haryana.</p>' . lpx_dl_products()
        . $shop
        . '<h2>What you get as a Litpax dealer</h2>'
        . '<table><thead><tr><th>Benefit</th><th>What it means for your shop</th></tr></thead><tbody>'
        . '<tr><td>Exclusive territory</td><td>Your city or district is reserved for you once you sign up.</td></tr>'
        . '<tr><td>High dealer margins</td><td>Attractive margins on each battery, shared on the first call.</td></tr>'
        . '<tr><td>Low starting investment</td><td>Begin with a small opening stock and reorder as you sell.</td></tr>'
        . '<tr><td>Training</td><td>How to choose the right battery, fit it, set the charger and handle common problems.</td></tr>'
        . '<tr><td>Marketing support</td><td>Shop board, brochures and a WhatsApp catalogue you can send to customers.</td></tr>'
        . '<tr><td>Warranty and service</td><td>Factory warranty support from Sirsa and a 24×7 service helpline for your customers.</td></tr>'
        . '</tbody></table>'
        . '<h2>Who can apply</h2><ul><li>Battery shops selling lead-acid or inverter batteries</li><li>E-rickshaw and electric scooter dealers and showrooms</li><li>Auto-parts, electrical and solar shops</li><li>Mechanics and service centres for e-rickshaws</li><li>New entrepreneurs with a small shop or godown and good local contacts</li></ul>'
        . '<h2>What you need to start</h2>'
        . '<table><thead><tr><th>Requirement</th><th>Details</th></tr></thead><tbody>'
        . '<tr><td>Space</td><td>A shop or counter with safe, dry storage for batteries</td></tr>'
        . '<tr><td>Opening stock</td><td>A small set of fast-moving e-rickshaw and scooter batteries, agreed with our team</td></tr>'
        . '<tr><td>Basic tools</td><td>Digital multimeter, insulated tools and a charger for testing</td></tr>'
        . '<tr><td>Registration</td><td>GST registration for billing</td></tr>'
        . '<tr><td>Local network</td><td>Contacts with e-rickshaw drivers, fleet owners, mechanics or scooter showrooms</td></tr>'
        . '</tbody></table>'
        . '<h2>How dealers earn</h2><ul><li><strong>Margin on every battery</strong> sold, with repeat orders as your customer base grows.</li><li><strong>Chargers and accessories:</strong> every lithium battery needs a matched lithium charger.</li><li><strong>Fitting and set-up:</strong> customers pay for correct installation.</li><li><strong>Fleet orders:</strong> owners of several e-rickshaws buy in bulk.</li><li><strong>Upgrades:</strong> lead-acid customers switching to lithium.</li></ul>'
        . '<h2>How to become a Litpax dealer</h2>' . lpx_dl_steps()
        . '<div class="dl-band"><div><h3>Is your city still open?</h3><p>Territories are given city by city. Apply now to check yours.</p></div><a class="btn btn-coral" href="#apply">Check my city</a></div>'
        . '<h2>What you will tell customers: lithium vs lead-acid</h2>'
        . '<p>Most of your sales will be to drivers who already run a lead-acid set. This simple comparison is what closes the sale:</p>'
        . '<table><thead><tr><th></th><th>Lead-acid e-rickshaw set (4 × 12V)</th><th>Litpax LiFePO₄ e-rickshaw battery</th></tr></thead><tbody>'
        . '<tr><td>Weight</td><td>very heavy</td><td>much lighter</td></tr>'
        . '<tr><td>Charging</td><td>slow, often 8–10 hours</td><td>faster, often 5–7 hours</td></tr>'
        . '<tr><td>Maintenance</td><td>distilled water, terminal cleaning</td><td>none</td></tr>'
        . '<tr><td>Rated life</td><td>a few hundred deep cycles</td><td>4,000+ cycles at 80% DOD</td></tr>'
        . '<tr><td>Case</td><td>open terminals</td><td>IP65, dust and splash resistant</td></tr>'
        . '<tr><td>Price to buy</td><td>lower</td><td>higher</td></tr>'
        . '<tr><td>Cost over its life</td><td>usually higher (repeated replacements)</td><td>usually lower</td></tr>'
        . '</tbody></table>'
        . '<p>A good dealer explains the second half of this table: the higher price is paid once, while lead-acid sets are bought again and again. That is why customers who switch usually come back to the same shop for their next battery and recommend it to other drivers.</p>'
        . '<h2>What to stock first</h2>'
        . '<p>You do not need a large warehouse to start. Most new dealers begin with a small mix of the fastest-moving batteries and reorder as they sell. Our team suggests the exact mix for your city on the first call.</p>'
        . '<table><thead><tr><th>Product line</th><th>Why stock it</th></tr></thead><tbody>'
        . '<tr><td>51.2V 105Ah e-rickshaw battery</td><td>the standard lithium upgrade for most e-rickshaws</td></tr>'
        . '<tr><td>51.2V 150Ah e-rickshaw battery</td><td>for long routes and drivers who want extra range</td></tr>'
        . '<tr><td>60V e-rickshaw / e-loader battery</td><td>for vehicles and loaders with a 60V controller</td></tr>'
        . '<tr><td>48V and 60V scooter batteries</td><td>replacement packs for electric scooters</td></tr>'
        . '<tr><td>Matched lithium chargers</td><td>every lithium battery needs the right charger</td></tr>'
        . '</tbody></table>'
        . '<h2>Your first months as a dealer</h2>'
        . '<ol><li><strong>Week 1:</strong> opening stock arrives, product and fitting training, shop board installed.</li><li><strong>Weeks 2–4:</strong> tell local drivers, mechanics and fleet owners; share the WhatsApp catalogue; fit your first batteries.</li><li><strong>Month 2:</strong> reorder the models that sell fastest; start talking to fleet owners about bulk orders.</li><li><strong>Month 3 onwards:</strong> customers return for chargers and service, and recommend you to other drivers.</li></ol>'
        . '<h2>Mistakes new dealers should avoid</h2>'
        . '<ul><li>Selling a battery without checking the vehicle\'s controller voltage (48V lead-acid systems take a 51.2V lithium battery; 60V controllers need 60V).</li><li>Letting customers use their old lead-acid charger on a lithium battery.</li><li>Giving long credit without clear terms.</li><li>Competing only on price instead of advice, fitting and service.</li></ul>'
        . '<p>Avoid these and your shop quickly becomes the place drivers trust for batteries. For more on running the business, read our guide on <a href="/blog/lithium-battery-dealership-cost-how-to-apply">lithium battery dealership cost and how to apply</a>.</p>'
        . '<h2>डीलरशिप कैसे लें?</h2><p>Litpax की EV बैटरी डीलरशिप के लिए ऊपर दिया फॉर्म भरें या WhatsApp करें। हमारी टीम आपको कॉल करके आपके शहर का एक्सक्लूसिव एरिया, शुरुआती स्टॉक और मार्जिन की जानकारी देगी। शुरुआत कम निवेश से होती है, और ट्रेनिंग व मार्केटिंग सपोर्ट Litpax देती है।</p><ul><li><strong>एक्सक्लूसिव एरिया:</strong> आपका शहर या ज़िला आपके लिए रिज़र्व।</li><li><strong>अच्छा मार्जिन:</strong> हर बैटरी पर आकर्षक डीलर मार्जिन।</li><li><strong>कम निवेश:</strong> छोटे शुरुआती स्टॉक से शुरुआत।</li><li><strong>ट्रेनिंग और मार्केटिंग:</strong> फिटिंग ट्रेनिंग, शॉप बोर्ड, ब्रोशर और WhatsApp कैटलॉग।</li><li><strong>वारंटी सपोर्ट:</strong> सिरसा प्लांट से सीधा सपोर्ट और 24×7 सर्विस हेल्पलाइन।</li></ul>'
        . ($cities ? '<h2>Dealership pages by city</h2><div class="dl-cities">' . $cities . '</div>' : '')
        . lpx_dl_faq_html(LPX_DL_MAIN_FAQ)
        . '</div></div></section>';
    $meta = ['title' => 'EV Lithium Battery Dealership | Apply Now – Litpax', 'description' => 'Become an EV lithium battery dealer: exclusive territory, low investment, high margins. E-rickshaw (toto) and electric scooter batteries. Apply in 1 minute.', 'og_image' => base_url() . '/uploads/dealer/dealership-hero.jpg'];
    $meta['jsonld'] = [lpx_breadcrumb(LPX_DEALERSHIP, 'EV battery dealership'), lpx_dl_faq_ld(LPX_DL_MAIN_FAQ)];
    return lpx_page(LPX_DEALERSHIP, $meta, $main, LPX_PAGE_CSS . LPX_DL_CSS);
}

function lpx_dealership_city(array $c, ?string $msg = null): string
{
    $city = $c['city']; $state = $c['state'];
    $path = LPX_DEALERSHIP . '/' . $c['slug'];
    $faq = json_decode((string) $c['faq'], true) ?: [];
    $faq[] = ['How much investment is needed for a Litpax dealership in ' . $city . '?', 'The starting investment is low: you begin with a small opening stock of fast-moving batteries. The exact amount for ' . $city . ' is shared on the first call.'];
    $faq[] = ['Is the ' . $city . ' territory exclusive?', 'Yes. Litpax dealers get an exclusive territory, agreed when you sign up. Apply now to check whether ' . $city . ' is still open.'];
    $near = json_decode((string) $c['nearby'], true) ?: [];
    $nearH = '';
    foreach ($near as $n) $nearH .= '<span>' . e($n) . '</span>';
    $others = '';
    foreach (rows('SELECT slug, city FROM dealer_cities WHERE state = ? AND slug <> ? AND publish_at <= ? ORDER BY tier, city', [$state, $c['slug'], now()]) as $o) $others .= '<a href="' . LPX_DEALERSHIP . '/' . e($o['slug']) . '">' . e($o['city']) . '</a>';
    $wa = wa_number(setting('whatsapp_sales', '919729082922'));
    $n = lpx_service_numbers();
    $h1 = $c['h1'] !== '' ? e($c['h1']) : 'EV Lithium Battery Dealership in <span class="acc">' . e($city) . '</span>';
    $main = lpx_dl_hero($h1, $c['intro'] !== '' ? $c['intro'] : 'Sell Litpax e-rickshaw and electric scooter lithium batteries in ' . $city . ' with an exclusive territory, low starting investment and high dealer margins.', $c['banner'] !== '' ? $c['banner'] : '/uploads/dealer/dealership-hero.jpg', [LPX_DEALERSHIP => 'EV battery dealership', '' => $city], $city)
        . '<section class="lp-sec"><div class="wrap lp-two">' . lpx_dl_form($city, $state, $path, $msg) . lpx_dl_perks() . '</div></section>'
        . '<section class="lp-sec" style="padding-top:0"><div class="wrap"><div class="lp-art dl-art">'
        . $c['body']
        . '<h2>Litpax batteries you will sell in ' . e($city) . '</h2>' . lpx_dl_products()
        . '<h2>What a Litpax dealer in ' . e($city) . ' gets</h2><ul><li><strong>Exclusive territory</strong> in ' . e($city) . ' once you sign up.</li><li><strong>High dealer margins</strong> on every battery.</li><li><strong>Low starting investment</strong>: begin with a small opening stock.</li><li><strong>Training and marketing support</strong>: fitting training, shop board, brochures and a WhatsApp catalogue.</li><li><strong>Factory warranty support</strong> from Sirsa and a 24×7 service helpline for your customers.</li></ul>'
        . '<h2>What to stock first in ' . e($city) . '</h2><p>Most new dealers in ' . e($city) . ' start with a small mix of fast-moving batteries and reorder as they sell. Our team suggests the exact mix on the first call, based on what your customers drive.</p>'
        . '<table><thead><tr><th>Product line</th><th>Why stock it</th></tr></thead><tbody><tr><td>51.2V 105Ah e-rickshaw battery</td><td>the standard lithium upgrade for most totos</td></tr><tr><td>51.2V 150Ah e-rickshaw battery</td><td>for long routes and extra range</td></tr><tr><td>60V e-rickshaw / e-loader battery</td><td>for vehicles with a 60V controller</td></tr><tr><td>48V and 60V scooter batteries</td><td>replacement packs for electric scooters</td></tr><tr><td>Matched lithium chargers</td><td>every lithium battery needs the right charger</td></tr></tbody></table>'
        . '<h2>Your first months as a ' . e($city) . ' dealer</h2><ol><li><strong>Week 1:</strong> opening stock arrives from Sirsa, product and fitting training, shop board installed.</li><li><strong>Weeks 2–4:</strong> tell local drivers, mechanics and fleet owners in ' . e($city) . '; share the WhatsApp catalogue; fit your first batteries.</li><li><strong>Month 2:</strong> reorder the fastest-selling models and start talking to fleet owners about bulk orders.</li><li><strong>Month 3 onwards:</strong> customers return for chargers and service and recommend you to other drivers.</li></ol>'
        . ($nearH ? '<h2>Areas you can serve from ' . e($city) . '</h2><p>A ' . e($city) . ' dealer can supply drivers, fleet owners and shops in the surrounding area, including:</p><div class="dl-near">' . $nearH . '</div>' : '')
        . '<h2>How to become a dealer in ' . e($city) . '</h2>' . lpx_dl_steps()
        . '<div class="dl-band"><div><h3>Want to buy Litpax batteries in ' . e($city) . '?</h3><p>Not a dealer? Call or WhatsApp us and we will connect you with the nearest supply.</p></div><a class="btn btn-coral" href="https://wa.me/' . e($wa) . '?text=' . rawurlencode('Hello Litpax, I want to buy a battery in ' . $city . '.') . '" target="_blank" rel="noopener">WhatsApp to buy</a></div>'
        . lpx_dl_faq_html($faq)
        . ($others ? '<h2>Dealership in other ' . e($state) . ' cities</h2><div class="dl-near" style="gap:4px 14px">' . str_replace('<a ', '<a style="color:#ee5c5e;font-weight:700" ', $others) . '</div>' : '')
        . '<p style="margin-top:28px"><a href="' . LPX_DEALERSHIP . '">See the full Litpax EV battery dealership programme</a> · Sales: <a href="tel:+91' . e(ltrim($n['help'], '0')) . '">' . e($n['help_show']) . '</a></p>'
        . '</div></div></section>';
    $meta = [
        'title' => $c['seo_title'] !== '' ? $c['seo_title'] : 'Lithium Battery Dealership in ' . $city . ' | Litpax',
        'description' => $c['seo_desc'] !== '' ? $c['seo_desc'] : 'Become an EV lithium battery dealer in ' . $city . ': exclusive territory, low investment, high margins. E-rickshaw and scooter batteries. Apply today.',
        'og_image' => base_url() . ($c['banner'] !== '' ? $c['banner'] : '/uploads/dealer/dealership-hero.jpg'),
    ];
    $bc = ['@context' => 'https://schema.org', '@type' => 'BreadcrumbList', 'itemListElement' => [
        ['@type' => 'ListItem', 'position' => 1, 'name' => 'Home', 'item' => base_url() . '/'],
        ['@type' => 'ListItem', 'position' => 2, 'name' => 'EV battery dealership', 'item' => base_url() . LPX_DEALERSHIP],
        ['@type' => 'ListItem', 'position' => 3, 'name' => $city, 'item' => base_url() . $path],
    ]];
    $meta['jsonld'] = [$bc, lpx_dl_faq_ld($faq)];
    return lpx_page($path, $meta, $main, LPX_PAGE_CSS . LPX_DL_CSS);
}

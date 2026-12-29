<?php
/** First-run data: settings, page SEO, redirects, products. */
declare(strict_types=1);

const LPX_PAGES = [
    // path => [file, label]
    '/'                                         => ['index.html', 'Home'],
    '/about'                                    => ['about.html', 'About'],
    '/products'                                 => ['products.html', 'Products'],
    '/catalogue'                                => ['catalogue.html', 'Catalogue'],
    '/solutions'                                => ['solutions.html', 'Solutions'],
    '/contact'                                  => ['contact.html', 'Contact'],
    '/lithium-battery-manufacturer-india'       => ['lithium-battery-manufacturer-india.html', 'Lithium battery manufacturer'],
    '/products/e-mobility'                      => ['e-mobility.html', 'E-mobility batteries'],
    '/products/electric-bike-battery-48v'       => ['electric-bike-battery-48v.html', '48V e-bike battery'],
    '/products/electric-bike-battery-60v'       => ['electric-bike-battery-60v.html', '60V e-bike battery'],
    '/products/electric-bike-battery-74v'       => ['electric-bike-battery-74v.html', '74V e-bike battery'],
    '/products/3-wheeler'                       => ['3-wheeler.html', 'E-rickshaw batteries'],
    '/products/electric-rikshaw-battery-51-2v'  => ['electric-rikshaw-battery-51-2v.html', '51.2V e-rickshaw battery'],
    '/products/electric-rikshaw-battery-60v'    => ['electric-rikshaw-battery-60v.html', '60V e-rickshaw battery'],
    '/products/inverter-battery-12-8v'          => ['inverter-battery-12-8v.html', '12.8V inverter battery'],
    '/products/inverter-battery-25-6v'          => ['inverter-battery-25-6v.html', '25.6V inverter battery'],
    '/products/inverter-battery-51-2v'          => ['inverter-battery-51-2v.html', '51.2V inverter battery'],
    '/products/portable-inverter-1000w'         => ['portable-inverter-1000w.html', 'Portable inverter 1000W'],
    '/products/portable'                        => ['portable.html', '311Wh power bank'],
    '/products/e-cycle'                         => ['e-cycle.html', 'E-cycle batteries'],
    '/products/medical'                         => ['medical.html', 'Medical batteries'],
    '/products/custom'                          => ['custom.html', 'Custom battery packs'],
];

/** Addresses from the old litpaxtechnology.com (before Dec 2026) that Google still has. */
const LPX_OLD_SITE_REDIRECTS = [
    '/Home' => '/',
    '/gallery.html' => '/about',
    '/e-rickshaw.html' => '/products/3-wheeler',
    '/privacy.html' => '/privacy',
    '/solar-battery.html' => '/catalogue#cat-inv',
    '/medical-application.html' => '/products/medical',
    '/about.html' => '/about',
    '/contact.html' => '/contact',
    '/home.html' => '/',
    '/products.html' => '/catalogue',
    '/inverter-battery.html' => '/catalogue#cat-inv',
    '/electric-bike-battery.html' => '/products/e-mobility',
    '/portable-battery.html' => '/products/portable',
    '/e-cycle.html' => '/products/e-cycle',
    '/news-media.html' => '/blog',
    '/Contact-Us'                                                                            => '/contact',
    '/About-Us'                                                                              => '/about',
    '/News-Media'                                                                            => '/blog',
    '/Solar-Battery'                                                                         => '/catalogue#cat-inv',
    '/Privacy-Policy'                                                                        => '/privacy',
    '/Electric-Bike-Battery'                                                                 => '/products/e-mobility',
    '/Electric-Bike-Battery-48v'                                                             => '/products/electric-bike-battery-48v',
    '/Electric-Bike-Battery-60v'                                                             => '/products/electric-bike-battery-60v',
    '/Electric-Bike-Battery-74v'                                                             => '/products/electric-bike-battery-74v',
    '/Electric-Rickshaw-Battery'                                                             => '/products/3-wheeler',
    '/Electric-Rikshaw-Battery'                                                              => '/products/3-wheeler',
    '/Electric-Rikshaw-Battery-51.2v'                                                        => '/products/electric-rikshaw-battery-51-2v',
    '/Electric-Rikshaw-Battery-60v'                                                          => '/products/electric-rikshaw-battery-60v',
    '/Inverter-Battery'                                                                      => '/catalogue#cat-inv',
    '/Inverter-Battery-12.8v'                                                                => '/products/inverter-battery-12-8v',
    '/Inverter-Battery-25.6v'                                                                => '/products/inverter-battery-25-6v',
    '/Inverter-Battery-51.2v'                                                                => '/products/inverter-battery-51-2v',
    '/Electric-Cycle-Battery'                                                                => '/products/e-cycle',
    '/Portable-Battery'                                                                      => '/products/portable',
    '/Medical-Application'                                                                   => '/products/medical',
    '/assets/images/e-bike/battery-sizes.pdf'                                                => '/assets/docs/litpax-battery-sizes.pdf',
    '/51.2V-150Ah-Battery-for-Electric-Rickshaw'                                             => '/blog/51-2v-150ah-battery-for-electric-rickshaw',
    '/Difference-between-Lithium-Ion-and-Lead-Acid-Battery'                                  => '/blog/difference-between-lithium-ion-and-lead-acid-battery',
    '/Lithium-ion-vs-Lead-Acid-Batteries'                                                    => '/blog/difference-between-lithium-ion-and-lead-acid-battery',
    '/Lead-Acid-or-Lithium-Ion-Battery'                                                      => '/blog/difference-between-lithium-ion-and-lead-acid-battery',
    '/Litpax-vs-Traditional-Batteries'                                                       => '/blog/difference-between-lithium-ion-and-lead-acid-battery',
    '/Environmental-Impact-of-Lithium-Ion-vs-Lead-Acid-Batteries'                            => '/blog/environmental-impact-of-lithium-ion-vs-lead-acid-batteries',
    '/Which-Battery-is-More-Eco-Friendly'                                                    => '/blog/environmental-impact-of-lithium-ion-vs-lead-acid-batteries',
    '/Why-Litpax-Lithium-Ion-Batteries-Are-the-Smart-Choice'                                 => '/about',
    '/Where-Power-Meets-Precision'                                                           => '/about',
    '/Powering-Innovative-India-with-Advanced-Battery-Technology'                            => '/about',
    '/How-Litpax-is-Transforming-Energy-Storage-with-Next-Generation-Lithium-Ion-Batteries'  => '/about',
    '/Why-Litpax-Technology-Makes-the-Best-Electric-Bike-Batteries'                          => '/products/e-mobility',
    '/Litpax-Batteries-for-Electric-Scooties-in-India'                                       => '/products/e-mobility',
    '/Power-Your-Home-with-the-51.2V-Inverter-Battery'                                       => '/products/inverter-battery-51-2v',
    '/Power-Your-Home-with-Reliability-and-Efficiency'                                       => '/blog/lithium-inverter-battery-backup-time-and-size',
    '/Litpax-India-Foremost-Solar-Battery'                                                   => '/catalogue#cat-inv',
    '/Powering-the-Future-Advanced-Solar-Battery-Solutions-by-Litpax-Technology'             => '/catalogue#cat-inv',
    '/How-Solar-Batteries-Are-Transforming-Home-Energy-Storage'                              => '/catalogue#cat-inv',
    '/Solar-Batteries-vs-Diesel-Generators'                                                  => '/catalogue#cat-inv',
    '/Why-Lithium-Ion-Batteries-Are-the-Future-of-Electric-Rickshaws'                        => '/products/3-wheeler',
    '/Power-Your-Ride-with-a-25.6V-Electric-Cycle-Battery'                                   => '/products/e-cycle',
    '/Why-3.7V-Lithium-Batteries-Are-Best-for-Portable-Devices'                              => '/products/medical',
    '/The-Lithium-Battery-Revolution'                                                        => '/blog',
    '/How-To-Increase-Shelf-Life'                                                            => '/blog',
    '/The-Evolution-of-EV-Batteries-in-India'                                                => '/blog',
];

function lpx_seed(): void
{
    $now = now();
    $defaults = [
        'company_name'   => 'Litpax Technology Pvt. Ltd.',
        'phone_main'     => '08069859776',
        'phone_sales'    => '+91 97290 82922',
        'phone_care'     => '+91 79889 82922',
        'whatsapp_sales' => '919729082922',
        'whatsapp_care'  => '917988982922',
        'email_main'     => 'info@litpaxtechnology.com',
        'notify_emails'  => 'crm@litpaxtechnology.com, info@litpaxtechnology.com',
        'address'        => '72B HSIIDC Industrial Area, Hisar Road, Sirsa – 125055, Haryana, India',
        'banner_on'      => '0',
        'banner_text'    => '',
        'banner_link'    => '',
        'ga4_id'         => '',
        'gsc_verify'     => '',
        'robots_txt'     => "User-agent: *\nAllow: /\nDisallow: /admin/\nDisallow: /api/\nDisallow: /lpx/\n",
        'facebook'       => '', 'instagram' => '', 'linkedin' => '', 'youtube' => '',
    ];
    foreach ($defaults as $k => $v) if (!row('SELECT k FROM settings WHERE k = ?', [$k])) set_setting($k, $v);

    // page SEO, read from the built pages
    foreach (LPX_PAGES as $path => [$file, $label]) {
        if (row('SELECT id FROM seo_pages WHERE path = ?', [$path])) continue;
        $title = ''; $desc = '';
        $f = LPX_ROOT . '/site/' . $file;
        if (is_file($f)) {
            $head = (string) file_get_contents($f, false, null, 0, 400000);
            if (preg_match('~<title>(.*?)</title>~s', $head, $m)) $title = html_entity_decode(trim($m[1]));
            if (preg_match('~<meta name="description" content="([^"]*)"~', $head, $m)) $desc = html_entity_decode($m[1]);
        }
        insert('seo_pages', ['path' => $path, 'file' => $file, 'title' => $title, 'description' => $desc, 'og_image' => '', 'noindex' => 0, 'in_sitemap' => 1, 'updated_at' => $now]);
    }

    // redirects for retired URLs
    $redir = LPX_OLD_SITE_REDIRECTS + [
        '/products/medical-3-2v-lithium-batteries'  => '/products/medical',
        '/products/medical-3-7v-lithium-batteries'  => '/products/medical',
        '/products/medical-7-4v-lithium-batteries'  => '/products/medical',
        '/products/medical-11-1v-lithium-batteries' => '/products/medical',
        '/products/medical-14-8v-lithium-batteries' => '/products/medical',
        '/products/cycle-25-6v-electric-cycle-battery' => '/products/e-cycle',
        '/products/cycle-36v-electric-cycle-battery'   => '/products/e-cycle',
        '/products/inverter' => '/catalogue#cat-inv',
        '/products/solar'    => '/catalogue#cat-inv',
        '/products/all'      => '/catalogue',
        '/resources'         => '/blog',
        '/imported/38d2f1ed69a7-battery-sizes.pdf' => '/assets/docs/litpax-battery-sizes.pdf',
        '/downloads'         => '/catalogue',
        '/dealer-enquiry'    => '/dealers',
        '/oem-enquiry'       => '/products/custom',
        '/warranty-support'  => '/service',
        '/service-support'   => '/service',
        '/warranty'          => '/service',
        '/export'            => '/exports',
        '/solutions/industrial' => '/solutions',
        '/solutions/telecom'    => '/solutions',
        '/solutions/marine'     => '/solutions',
        '/solutions/renewable'  => '/solutions',
        '/solutions/healthcare' => '/solutions',
    ];
    foreach ($redir as $from => $to) {
        if (!row('SELECT id FROM redirects WHERE from_path = ?', [$from])) {
            insert('redirects', ['from_path' => $from, 'to_path' => $to, 'code' => 301, 'hits' => 0, 'created_at' => $now]);
        }
    }

    // categories & products from the catalogue
    if ((int) val('SELECT COUNT(*) FROM products') === 0 && is_file(LPX_DIR . '/seed_products.json')) {
        $data = json_decode((string) file_get_contents(LPX_DIR . '/seed_products.json'), true);
        $catIds = [];
        foreach ($data['categories'] as $c) {
            $catIds[$c['slug']] = insert('categories', ['name' => $c['name'], 'slug' => $c['slug'], 'subtitle' => $c['subtitle'], 'description' => $c['description'], 'url' => $c['url'], 'image' => $c['image'], 'sort' => $c['sort']]);
        }
        foreach ($data['products'] as $p) {
            insert('products', [
                'category_id' => $catIds[$p['cat']] ?? null, 'name' => $p['name'], 'slug' => $p['slug'], 'sku' => $p['sku'],
                'badge' => $p['badge'], 'application' => $p['application'], 'image' => $p['image'], 'url' => $p['url'],
                'specs' => json_encode($p['specs'], JSON_UNESCAPED_UNICODE), 'status' => 'published', 'sort' => $p['sort'], 'updated_at' => $now,
            ]);
        }
    }

    // starter blog posts (published, newest first in the order given)
    if (is_file(LPX_DIR . '/seed_posts.json')) {
        $posts = json_decode((string) file_get_contents(LPX_DIR . '/seed_posts.json'), true) ?: [];
        foreach (array_reverse($posts) as $i => $p) {
            if (row('SELECT id FROM posts WHERE slug = ?', [$p['slug']])) continue;
            $t = date('Y-m-d H:i:s', time() - (count($posts) - $i) * 3600);
            insert('posts', [
                'title' => $p['title'], 'slug' => $p['slug'], 'excerpt' => $p['excerpt'], 'body' => $p['body'], 'cover' => $p['cover'],
                'category' => $p['category'], 'status' => 'published', 'seo_title' => $p['seo_title'], 'seo_desc' => $p['seo_desc'],
                'author_id' => null, 'published_at' => $t, 'created_at' => $t, 'updated_at' => $t,
            ]);
        }
    }
}

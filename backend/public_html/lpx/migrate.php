<?php
/** Database upgrades after the first install. Safe to call on every admin load. */
declare(strict_types=1);

const LPX_DB_VERSION = 10;

function lpx_exec_sql(string $sql): void
{
    $driver = lpx_config()['driver'] ?? 'mysql';
    if ($driver === 'sqlite') {
        $sql = str_replace('INT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY', 'INTEGER PRIMARY KEY AUTOINCREMENT', $sql);
        $sql = str_replace(['MEDIUMTEXT', 'INT UNSIGNED'], ['TEXT', 'INTEGER'], $sql);
    }
    foreach (array_filter(array_map('trim', explode(';', $sql))) as $stmt) {
        if ($driver !== 'sqlite' && stripos($stmt, 'CREATE TABLE') === 0) $stmt .= ' ENGINE=InnoDB DEFAULT CHARSET=utf8mb4';
        db()->exec($stmt);
    }
}

function lpx_migrate(): void
{
    $v = (int) setting('db_version', '1');
    if ($v >= LPX_DB_VERSION) return;

    if ($v < 2) {
        // AI blog writer: keyword queue, run log, post source
        lpx_exec_sql("
CREATE TABLE keywords (
  id INT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
  keyword VARCHAR(190) NOT NULL,
  title VARCHAR(255) NOT NULL DEFAULT '',
  cluster VARCHAR(40) NOT NULL DEFAULT '',
  intent VARCHAR(20) NOT NULL DEFAULT '',
  language VARCHAR(5) NOT NULL DEFAULT 'en',
  priority INT NOT NULL DEFAULT 2,
  week INT NOT NULL DEFAULT 0,
  target_page VARCHAR(255) NOT NULL DEFAULT '',
  competitors TEXT NULL,
  status VARCHAR(20) NOT NULL DEFAULT 'queued',
  attempts INT NOT NULL DEFAULT 0,
  post_id INT UNSIGNED NULL,
  position DECIMAL(6,1) NULL,
  clicks INT NULL,
  impressions INT NULL,
  position_at DATETIME NULL,
  created_at DATETIME NOT NULL,
  updated_at DATETIME NOT NULL
);
CREATE UNIQUE INDEX kw_keyword ON keywords (keyword);
CREATE INDEX kw_status ON keywords (status, week, priority);
CREATE TABLE ai_runs (
  id INT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
  keyword_id INT UNSIGNED NULL,
  post_id INT UNSIGNED NULL,
  status VARCHAR(20) NOT NULL,
  trigger_by VARCHAR(20) NOT NULL DEFAULT 'schedule',
  message TEXT NULL,
  tokens_in INT NULL,
  tokens_out INT NULL,
  created_at DATETIME NOT NULL
);
CREATE INDEX ai_runs_created ON ai_runs (created_at);
ALTER TABLE posts ADD COLUMN source VARCHAR(20) NOT NULL DEFAULT 'manual'
");
        $defaults = [
            'ai_enabled' => '0', 'ai_api_key' => '', 'ai_model' => 'claude-sonnet-5-5', 'ai_per_week' => '6',
            'ai_days' => '1,2,3,4,5,6', 'ai_hour' => '10', 'ai_publish' => 'review', 'ai_words' => '1200',
            'ai_endpoint' => 'https://api.anthropic.com/v1/messages', 'cron_key' => bin2hex(random_bytes(16)),
        ];
        foreach ($defaults as $k => $d) if (!row('SELECT k FROM settings WHERE k = ?', [$k])) set_setting($k, $d);
        lpx_seed_keywords();
        set_setting('db_version', '2');
    }

    if ($v < 3) {
        // no API: articles arrive as packs; drop the API settings
        q("DELETE FROM settings WHERE k IN ('ai_api_key', 'ai_endpoint', 'ai_model', 'ai_words')");
        set_setting('ai_enabled', '1');
        set_setting('ai_publish', 'auto');
        foreach (['pack_source' => 'https://raw.githubusercontent.com/kingsuthar93/Lit/main/articles/index.json', 'packs_imported' => '[]', 'notify_published_at' => now()] as $k => $d) {
            if (!row('SELECT k FROM settings WHERE k = ?', [$k])) set_setting($k, $d);
        }
        set_setting('db_version', '3');
    }

    if ($v < 4) {
        // new designed pages (e.g. /lithium-battery-manufacturer-india) and old-website redirects
        require_once __DIR__ . '/seed.php';
        $now = now();
        foreach (LPX_PAGES as $path => [$file, $label]) {
            if (row('SELECT id FROM seo_pages WHERE path = ?', [$path])) continue;
            $f = LPX_ROOT . '/site/' . $file;
            if (!is_file($f)) continue;
            $head = (string) file_get_contents($f, false, null, 0, 400000); $title = ''; $desc = '';
            if (preg_match('~<title>(.*?)</title>~s', $head, $m)) $title = html_entity_decode(trim($m[1]));
            if (preg_match('~<meta name="description" content="([^"]*)"~', $head, $m)) $desc = html_entity_decode($m[1]);
            insert('seo_pages', ['path' => $path, 'file' => $file, 'title' => $title, 'description' => $desc, 'og_image' => '', 'noindex' => 0, 'in_sitemap' => 1, 'updated_at' => $now]);
        }
        foreach (LPX_OLD_SITE_REDIRECTS as $from => $to) {
            if (!row('SELECT id FROM redirects WHERE from_path = ?', [$from])) insert('redirects', ['from_path' => $from, 'to_path' => $to, 'code' => 301, 'hits' => 0, 'created_at' => $now]);
        }
        // service and exports pages
        q("UPDATE redirects SET to_path = '/service' WHERE from_path IN ('/warranty-support', '/service-support')");
        foreach (['/warranty' => '/service', '/export' => '/exports'] as $from => $to) {
            if (!row('SELECT id FROM redirects WHERE from_path = ?', [$from])) insert('redirects', ['from_path' => $from, 'to_path' => $to, 'code' => 301, 'hits' => 0, 'created_at' => $now]);
        }
        @unlink(LPX_DIR . '/cache/catalogue.html');
        set_setting('db_version', '4');
    }

    if ($v < 5) {
        // sites that ran v4 from an earlier package: point the old service links at /service
        $now = now();
        foreach (['/warranty-support' => '/service', '/service-support' => '/service', '/warranty' => '/service', '/export' => '/exports'] as $from => $to) {
            if (row('SELECT id FROM redirects WHERE from_path = ?', [$from])) q('UPDATE redirects SET to_path = ? WHERE from_path = ?', [$to, $from]);
            else insert('redirects', ['from_path' => $from, 'to_path' => $to, 'code' => 301, 'hits' => 0, 'created_at' => $now]);
        }
        set_setting('db_version', '5');
    }

    if ($v < 6) {
        // 10 articles a week, up to 2 a day; re-space anything already scheduled
        set_setting('ai_per_week', '10');
        set_setting('ai_per_day', '2');
        if (function_exists('pack_next_slot')) lpx_reslot_pack_posts();
        set_setting('db_version', '6');
    }

    if ($v < 7) {
        // Clearer Google titles and descriptions for the 10 most-seen articles
        foreach ([
            "e-rickshaw-lithium-battery-hindi-guide" => ["ई-रिक्शा लिथियम बैटरी कौन सी लें? 51V या 60V | Litpax", "51.2V या 60V, 105Ah या 150Ah: आपके ई-रिक्शा के लिए कौन सी लिथियम बैटरी सही है, कितने साल चलती है, कैसे चार्ज करें और लेड-एसिड से क्या फर्क है।"],
            "51-2v-150ah-battery-for-electric-rickshaw" => ["51.2V 150Ah E-Rickshaw Battery: 7.68 kWh, 4000+ Cycles", "How far a 51.2V 150Ah lithium e-rickshaw battery runs per charge, what 7.68 kWh means, 4000+ cycles, IP65 and 36-month warranty. Check it against your route."],
            "lithium-inverter-battery-hindi-guide" => ["लिथियम इन्वर्टर बैटरी कौन सी लें? 12.8V, 25.6V, 51.2V", "घर के इन्वर्टर के लिए लिथियम बैटरी: कितना बैकअप मिलेगा, 12.8V, 25.6V या 51.2V में कौन सी सही है, ट्यूबलर से क्या फर्क है और लगाने से पहले क्या देखें।"],
            "e-rickshaw-battery-price-105ah-150ah-200ah" => ["E-Rickshaw Battery Price 2026: 105Ah, 150Ah, 200Ah | Litpax", "E-rickshaw lithium battery prices in India (Dec 2026): 51.2V 105Ah ₹50,000–70,000, 150Ah ₹65,000–1,00,000. Range, payback and which Ah to buy."],
            "e-rickshaw-battery-charging-time" => ["E-Rickshaw Battery Charging Time: How Many Hours? | Litpax", "How many hours an e-rickshaw lithium battery takes to charge: the simple Ah ÷ charger amps formula, worked examples, and the habits that add years of life."],
            "difference-between-lithium-ion-and-lead-acid-battery" => ["Lithium vs Lead-Acid Battery: Which Is Better? | Litpax", "Lithium vs lead-acid side by side: life cycles, weight, charging time, usable capacity, maintenance and real lifetime cost, for home inverters and e-rickshaws."],
            "48v-lithium-battery-for-electric-scooter" => ["48V Lithium Battery for Electric Scooter: Range & Fit | Litpax", "Will a 48V lithium battery fit your electric scooter? Check the motor and controller match, km per charge, charging, BMS protection and which Ah to choose."],
            "environmental-impact-of-lithium-ion-vs-lead-acid-batteries" => ["Is Lithium Greener Than Lead-Acid? Battery Impact | Litpax", "Lithium vs lead-acid for the environment: toxic materials, mining, recycling and lifespan compared, and what India’s Battery Waste Management Rules mean for you."],
            "51-2v-105ah-lithium-battery" => ["51.2V 105Ah Lithium Battery: 5.37 kWh, Range & Fit | Litpax", "51.2V 105Ah LiFePO₄ e-rickshaw battery: 5.37 kWh of energy, km per charge, charging, size and cycle life, and when to choose 150Ah instead."],
            "60v-lithium-battery-for-e-rickshaw" => ["60V vs 51.2V E-Rickshaw Lithium Battery: Which to Buy?", "When a 60V lithium battery makes sense for an e-rickshaw or loader: motor and controller fit, 105Ah vs 150Ah, charging, and how it compares with 51.2V."],
        ] as $slug => [$t, $d]) {
            q('UPDATE posts SET seo_title = ?, seo_desc = ? WHERE slug = ?', [$t, $d, $slug]);
        }
        set_setting('db_version', '7');
    }

    if ($v < 8) {
        // old-site .html addresses Google still crawls (404 in Search Console, 18 Dec)
        $now = now();
        foreach ([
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
        ] as $from => $to) {
            if (!row('SELECT id FROM redirects WHERE from_path = ?', [$from])) insert('redirects', ['from_path' => $from, 'to_path' => $to, 'code' => 301, 'hits' => 0, 'created_at' => $now]);
        }
        set_setting('db_version', '8');
    }

    if ($v < 9) {
        // form enquiries also go to the CRM inbox
        $to = array_filter(array_map('trim', explode(',', setting('notify_emails'))));
        if (!in_array('crm@litpaxtechnology.com', array_map('strtolower', $to), true)) array_unshift($to, 'crm@litpaxtechnology.com');
        set_setting('notify_emails', implode(', ', $to));
        @unlink(LPX_DIR . '/cache/catalogue.html');
        set_setting('db_version', '9');
    }

    if ($v < 10) {
        // EV battery dealership city pages
        lpx_exec_sql("
CREATE TABLE dealer_cities (
  id INT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
  slug VARCHAR(120) NOT NULL,
  city VARCHAR(120) NOT NULL,
  state VARCHAR(120) NOT NULL DEFAULT '',
  state_slug VARCHAR(120) NOT NULL DEFAULT '',
  tier VARCHAR(10) NOT NULL DEFAULT '',
  seo_title VARCHAR(255) NOT NULL DEFAULT '',
  seo_desc VARCHAR(255) NOT NULL DEFAULT '',
  h1 VARCHAR(255) NOT NULL DEFAULT '',
  intro VARCHAR(600) NOT NULL DEFAULT '',
  body MEDIUMTEXT NULL,
  nearby TEXT NULL,
  faq MEDIUMTEXT NULL,
  banner VARCHAR(255) NOT NULL DEFAULT '',
  publish_at DATETIME NOT NULL,
  created_at DATETIME NOT NULL,
  updated_at DATETIME NOT NULL
);
CREATE UNIQUE INDEX dealer_cities_slug ON dealer_cities (slug)");
        foreach (['/dealership' => '/ev-battery-dealership', '/ev-dealership' => '/ev-battery-dealership', '/lithium-battery-dealership' => '/ev-battery-dealership'] as $from => $to) {
            if (!row('SELECT id FROM redirects WHERE from_path = ?', [$from])) insert('redirects', ['from_path' => $from, 'to_path' => $to, 'code' => 301, 'hits' => 0, 'created_at' => now()]);
        }
        set_setting('db_version', '10');
    }
}

/** Re-space scheduled (future) pack articles using the current publishing settings, keeping their order. */
function lpx_reslot_pack_posts(): int
{
    $ids = array_column(rows("SELECT id FROM posts WHERE source = 'pack' AND published_at > ? ORDER BY published_at, id", [now()]), 'id');
    if (!$ids) return 0;
    $park = '2099-01-01 00:00:00';
    foreach ($ids as $id) q('UPDATE posts SET published_at = ? WHERE id = ?', [$park, $id]);
    foreach ($ids as $id) q('UPDATE posts SET published_at = ? WHERE id = ?', [pack_next_slot(), $id]);
    return count($ids);
}

/** Load the researched keyword plan into the queue (skips keywords already there). */
function lpx_seed_keywords(): int
{
    $f = LPX_DIR . '/seed_keywords.json';
    if (!is_file($f)) return 0;
    $n = 0; $t = now();
    foreach (json_decode((string) file_get_contents($f), true) ?: [] as $k) {
        if (row('SELECT id FROM keywords WHERE keyword = ?', [$k['keyword']])) continue;
        insert('keywords', [
            'keyword' => $k['keyword'], 'title' => $k['title'], 'cluster' => $k['cluster'], 'intent' => $k['intent'],
            'language' => $k['language'], 'priority' => (int) $k['priority'], 'week' => (int) $k['week'],
            'target_page' => $k['target_page'], 'competitors' => $k['competitors'], 'status' => 'queued', 'attempts' => 0,
            'created_at' => $t, 'updated_at' => $t,
        ]);
        $n++;
    }
    return $n;
}

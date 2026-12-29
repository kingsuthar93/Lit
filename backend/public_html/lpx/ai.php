<?php
/**
 * Blog autopilot (no API key needed).
 * Articles arrive as "packs" (JSON files): fetched automatically from the GitHub repo,
 * or uploaded in Admin → Blog autopilot. Each article is given a publish slot
 * (one a day on the chosen days, up to the weekly number) and goes live on its own
 * at that time, or is saved as a draft for review.
 */
declare(strict_types=1);
require_once LPX_DIR . '/render.php';
require_once LPX_DIR . '/migrate.php';

const PACK_DEFAULT_SOURCE = 'https://raw.githubusercontent.com/kingsuthar93/Lit/main/articles/index.json';

/** Internal addresses an article may link to. */
function ai_links(): array
{
    $l = array_column(rows('SELECT path FROM seo_pages WHERE noindex = 0'), 'path');
    foreach (rows('SELECT slug FROM posts') as $p) $l[] = '/blog/' . $p['slug'];
    $l[] = '/dealers'; $l[] = '/blog';
    return array_values(array_unique($l));
}

/** Keep only links to allowed internal addresses; unwrap the rest. */
function ai_clean_links(string $html, array $allowed): string
{
    return (string) preg_replace_callback('~<a\b[^>]*href\s*=\s*"([^"]*)"[^>]*>(.*?)</a>~is', function ($m) use ($allowed) {
        $href = html_entity_decode($m[1]);
        return in_array(explode('#', $href)[0], $allowed, true) ? '<a href="' . e($href) . '">' . $m[2] . '</a>' : $m[2];
    }, $html);
}

/** The next free publish time: up to N a day on writing days (spread through the day), at most M a week. */
function pack_next_slot(): string
{
    $days = array_filter(array_map('intval', explode(',', setting('ai_days', '1,2,3,4,5,6')))) ?: [1, 2, 3, 4, 5, 6];
    $hour = max(0, min(23, (int) setting('ai_hour', '10')));
    $per = max(1, (int) setting('ai_per_week', '6'));
    $perDay = max(1, min(6, (int) setting('ai_per_day', '1')));
    $count = [];
    foreach (rows("SELECT published_at FROM posts WHERE source = 'pack' AND published_at IS NOT NULL AND published_at >= ?", [date('Y-m-d 00:00:00', strtotime('monday this week'))]) as $r) {
        $d = substr((string) $r['published_at'], 0, 10);
        $count[$d] = ($count[$d] ?? 0) + 1;
    }
    $t = strtotime(date('Y-m-d') . sprintf(' %02d:00:00', $hour));
    if ($t <= time()) $t = strtotime('+1 day', $t);
    for ($i = 0; $i < 400; $i++, $t = strtotime('+1 day', $t)) {
        $d = date('Y-m-d', $t);
        $n = $count[$d] ?? 0;
        if (!in_array((int) date('N', $t), $days, true) || $n >= $perDay) continue;
        $monday = date('Y-m-d', strtotime('monday this week', $t));
        $sunday = date('Y-m-d', strtotime($monday . ' +6 days'));
        $inWeek = 0;
        foreach ($count as $x => $c) if ($x >= $monday && $x <= $sunday) $inWeek += $c;
        if ($inWeek >= $per) continue;
        return date('Y-m-d H:i:s', $t + $n * 4 * 3600);
    }
    return date('Y-m-d H:i:s', strtotime('+1 day'));
}

/** Import one pack. Returns [imported, skipped, messages]. */
function pack_import(array $pack, string $origin): array
{
    $articles = $pack['articles'] ?? null;
    if (!is_array($articles) || !$articles) throw new RuntimeException('The file has no articles.');
    $auto = setting('ai_publish', 'auto') === 'auto';
    $done = 0; $skipped = 0; $msgs = [];
    foreach ($articles as $a) {
        $title = trim((string) ($a['title'] ?? '')); $bodyIn = (string) ($a['body_html'] ?? '');
        $slug = slugify((string) ($a['slug'] ?? ''));
        if ($title === '' || $bodyIn === '' || $slug === 'item') { $skipped++; $msgs[] = 'Skipped an article with no title, body or web address.'; continue; }
        $existing = row('SELECT id, source, published_at FROM posts WHERE slug = ?', [$slug]);
        $body = ai_clean_links(preg_replace('~</?h1[^>]*>~i', '', lpx_safe_html($bodyIn)), array_merge(ai_links(), ['/blog/' . $slug]));
        $cover = (string) ($a['cover'] ?? '');
        if (!preg_match('~^/uploads/products/[a-z0-9.-]+\.(webp|jpg|png)$~', $cover) || !is_file(LPX_ROOT . $cover)) $cover = '/uploads/products/cat-3w.webp';
        if ($existing) {
            // An "update" pack replaces articles that are still waiting to be published; live articles are left alone.
            if (!empty($pack['update']) && $existing['source'] === 'pack' && $existing['published_at'] && $existing['published_at'] > now()) {
                update('posts', ['title' => mb_substr($title, 0, 255), 'excerpt' => mb_substr(trim((string) ($a['excerpt'] ?? '')), 0, 400), 'body' => $body, 'cover' => $cover,
                    'seo_title' => mb_substr(trim((string) ($a['seo_title'] ?? '')), 0, 255), 'seo_desc' => mb_substr(trim((string) ($a['seo_desc'] ?? '')), 0, 255), 'updated_at' => now()], (int) $existing['id']);
                $done++;
                insert('ai_runs', ['keyword_id' => null, 'post_id' => (int) $existing['id'], 'status' => 'ok', 'trigger_by' => $origin, 'message' => 'Updated before publishing: ' . $title, 'created_at' => now()]);
            } else { $skipped++; $msgs[] = 'Already on the site: /blog/' . $slug; }
            continue;
        }
        if (!empty($pack['update'])) { $skipped++; $msgs[] = 'Update for an article not on the site: /blog/' . $slug; continue; }
        $when = $auto ? pack_next_slot() : null;
        $t = now();
        $postId = insert('posts', [
            'title' => mb_substr($title, 0, 255), 'slug' => $slug, 'excerpt' => mb_substr(trim((string) ($a['excerpt'] ?? '')), 0, 400),
            'body' => $body, 'cover' => $cover, 'category' => mb_substr(trim((string) ($a['category'] ?? 'Guides')), 0, 80),
            'status' => $auto ? 'published' : 'draft', 'seo_title' => mb_substr(trim((string) ($a['seo_title'] ?? '')), 0, 255),
            'seo_desc' => mb_substr(trim((string) ($a['seo_desc'] ?? '')), 0, 255), 'author_id' => null, 'published_at' => $when,
            'created_at' => $t, 'updated_at' => $t, 'source' => 'pack',
        ]);
        $kw = mb_strtolower(trim((string) ($a['keyword'] ?? '')));
        if ($kw !== '') {
            $k = row('SELECT id FROM keywords WHERE keyword = ?', [$kw]);
            if ($k) update('keywords', ['status' => 'done', 'post_id' => $postId, 'updated_at' => $t], (int) $k['id']);
            else insert('keywords', ['keyword' => mb_substr($kw, 0, 190), 'title' => mb_substr($title, 0, 255), 'cluster' => '', 'intent' => '', 'language' => ($a['language'] ?? 'en') === 'hi' ? 'hi' : 'en',
                'priority' => 2, 'week' => 0, 'target_page' => '', 'competitors' => '', 'status' => 'done', 'attempts' => 0, 'post_id' => $postId, 'created_at' => $t, 'updated_at' => $t]);
        }
        $done++;
        insert('ai_runs', ['keyword_id' => null, 'post_id' => $postId, 'status' => 'ok', 'trigger_by' => $origin,
            'message' => ($auto ? 'Scheduled for ' . fmt_date($when) : 'Draft saved') . ': ' . $title, 'created_at' => now()]);
    }
    return [$done, $skipped, $msgs];
}

function pack_http_get(string $url): string
{
    if (!preg_match('~^https://~', $url)) throw new RuntimeException('The article source must be an https:// address.');
    if (function_exists('curl_init')) {
        $ch = curl_init($url);
        curl_setopt_array($ch, [CURLOPT_RETURNTRANSFER => true, CURLOPT_FOLLOWLOCATION => true, CURLOPT_MAXREDIRS => 3, CURLOPT_TIMEOUT => 40, CURLOPT_USERAGENT => 'Litpax-website/' . LPX_VERSION]);
        $body = curl_exec($ch); $code = (int) curl_getinfo($ch, CURLINFO_HTTP_CODE); $err = curl_error($ch); curl_close($ch);
        if ($body === false) throw new RuntimeException('Could not reach ' . $url . ': ' . $err);
        if ($code !== 200) throw new RuntimeException('Got HTTP ' . $code . ' from ' . $url);
        return (string) $body;
    }
    $body = @file_get_contents($url, false, stream_context_create(['http' => ['timeout' => 40, 'user_agent' => 'Litpax-website']]));
    if ($body === false) throw new RuntimeException('Could not reach ' . $url . ' (turn on PHP cURL or allow_url_fopen).');
    return $body;
}

/** Look for new packs at the source address and import them. */
function pack_fetch(bool $force = false): array
{
    $src = setting('pack_source', PACK_DEFAULT_SOURCE);
    if ($src === '') return ['checked' => false, 'reason' => 'No article source set.'];
    if (!$force && (int) strtotime(setting('pack_fetched_at', '2000-01-01')) > time() - 6 * 3600) return ['checked' => false, 'reason' => 'Checked less than 6 hours ago.'];
    set_setting('pack_fetched_at', now());
    $index = json_decode(pack_http_get($src), true);
    if (!is_array($index) || !isset($index['packs']) || !is_array($index['packs'])) throw new RuntimeException('The article source is not a valid index file.');
    $seen = json_decode(setting('packs_imported', '[]'), true) ?: [];
    $base = substr($src, 0, (int) strrpos($src, '/') + 1);
    $new = 0; $articles = 0;
    foreach ($index['packs'] as $name) {
        $name = (string) $name;
        if (!preg_match('~^[A-Za-z0-9._-]+\.json$~', $name) || in_array($name, $seen, true)) continue;
        $pack = json_decode(pack_http_get($base . $name), true);
        if (!is_array($pack)) throw new RuntimeException($name . ' is not valid JSON.');
        [$n] = pack_import($pack, 'github');
        $seen[] = $name; $new++; $articles += $n;
        set_setting('packs_imported', json_encode($seen));
    }
    // "updates": packs that improve articles still waiting to be published (pack_import update mode)
    $seenU = json_decode(setting('updates_imported', '[]'), true) ?: [];
    foreach (($index['updates'] ?? []) as $name) {
        $name = (string) $name;
        if (!preg_match('~^[A-Za-z0-9._-]+\.json$~', $name) || in_array($name, $seenU, true)) continue;
        $pack = json_decode(pack_http_get($base . $name), true);
        if (!is_array($pack)) throw new RuntimeException($name . ' is not valid JSON.');
        $pack['update'] = true;
        [$n] = pack_import($pack, 'github');
        $seenU[] = $name; $new++; $articles += $n;
        set_setting('updates_imported', json_encode($seenU));
    }
    // "cities": dealership city pages
    $seenC = json_decode(setting('cities_imported', '[]'), true) ?: [];
    foreach (($index['cities'] ?? []) as $name) {
        $name = (string) $name;
        if (!preg_match('~^[A-Za-z0-9._-]+\\.json$~', $name) || in_array($name, $seenC, true)) continue;
        $pack = json_decode(pack_http_get($base . $name), true);
        if (!is_array($pack)) throw new RuntimeException($name . ' is not valid JSON.');
        require_once LPX_DIR . '/dealership.php';
        lpx_cities_import($pack);
        $seenC[] = $name; $new++;
        set_setting('cities_imported', json_encode($seenC));
    }
    return ['checked' => true, 'new_packs' => $new, 'articles' => $articles];
}

/** Email the team about articles that went live since the last check. */
function pack_notify_published(): int
{
    $since = setting('notify_published_at', now());
    $now = now();
    $list = rows("SELECT title, slug FROM posts WHERE source = 'pack' AND status = 'published' AND published_at > ? AND published_at <= ? ORDER BY published_at", [$since, $now]);
    set_setting('notify_published_at', $now);
    $to = array_filter(array_map('trim', explode(',', setting('notify_emails'))));
    if (!$list || !$to) return count($list);
    $li = ''; foreach ($list as $p) $li .= '<li><a href="' . e(base_url() . '/blog/' . $p['slug']) . '">' . e($p['title']) . '</a></li>';
    $html = '<div style="font-family:Arial,Helvetica,sans-serif"><p>New on the Litpax blog:</p><ul>' . $li . '</ul><p style="color:#65788a">Share them on WhatsApp and social media to help them rank.</p></div>';
    foreach ($to as $addr) if (filter_var($addr, FILTER_VALIDATE_EMAIL)) send_mail($addr, count($list) === 1 ? 'Published today: ' . $list[0]['title'] : count($list) . ' new articles published', $html);
    return count($list);
}

/** Articles published this week from packs. */
function ai_week_count(): int
{
    return (int) val("SELECT COUNT(*) FROM posts WHERE source = 'pack' AND status = 'published' AND published_at >= ? AND published_at <= ?", [date('Y-m-d 00:00:00', strtotime('monday this week')), now()]);
}

function pack_queue_days(): int
{
    $last = val("SELECT MAX(published_at) FROM posts WHERE source = 'pack' AND status = 'published'");
    return $last && strtotime((string) $last) > time() ? (int) ceil((strtotime((string) $last) - time()) / 86400) : 0;
}

/** Called by cron. */
function ai_tick(bool $force = false): array
{
    lpx_migrate();
    $out = [];
    try { $out['fetch'] = pack_fetch($force); }
    catch (Throwable $ex) {
        $out['fetch'] = ['checked' => true, 'error' => $ex->getMessage()];
        insert('ai_runs', ['keyword_id' => null, 'post_id' => null, 'status' => 'error', 'trigger_by' => 'github', 'message' => mb_substr($ex->getMessage(), 0, 2000), 'created_at' => now()]);
    }
    $out['emailed_about'] = pack_notify_published();
    return $out;
}

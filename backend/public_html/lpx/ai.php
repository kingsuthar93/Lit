<?php
/**
 * AI blog writer: turns queued keywords into articles with the Claude API.
 * Articles are grounded on the products and company details in the database, and
 * either saved as drafts for review (default) or published straight away.
 */
declare(strict_types=1);
require_once LPX_DIR . '/render.php';
require_once LPX_DIR . '/migrate.php';

const AI_CLUSTER_COVERS = [
    'erickshaw' => ['51-2v-e-rickshaw-battery.webp', '60v-e-rickshaw-battery.webp', 'cat-3w.webp'],
    'inverter'  => ['12-8v-12v-inverter-battery.webp', '25-6v-24v-inverter-battery.webp', 'cat-inv.webp'],
    'solar'     => ['51-2v-48v-inverter-battery.webp', 'cat-inv.webp', '25-6v-24v-inverter-battery.webp'],
    'escooter'  => ['60v-electric-bike-battery.webp', '48v-electric-bike-battery.webp', '74v-electric-bike-battery.webp', 'cat-emob.webp'],
    'portable'  => ['portable-inverter-1000w.webp', 'cat-port.webp', '311wh-portable-power-bank.webp'],
    'ecycle'    => ['cat-cycle.webp'],
    'custom'    => ['cat-med.webp', 'cat-emob.webp'],
    'brand'     => ['cat-3w.webp', 'cat-inv.webp', 'cat-emob.webp'],
    'haryana'   => ['cat-3w.webp', '51-2v-e-rickshaw-battery.webp'],
];
const AI_CATEGORY = ['informational' => 'Guides', 'commercial' => 'Buying guides', 'local' => 'Guides'];

/** Everything the writer may say about Litpax, taken from the database. */
function ai_facts(): string
{
    $out = "COMPANY\n- Name: " . setting('company_name', 'Litpax Technology Pvt. Ltd.')
        . "\n- Factory: " . setting('address') . "\n- Lithium battery manufacturer; ISO 9001:2015 certified quality system; products made in India."
        . "\n- Phone: " . setting('phone_main') . "; WhatsApp: +" . wa_number(setting('whatsapp_care', '917988982922'))
        . "\n- Website sections: product catalogue (/catalogue), dealer programme (/dealers), contact (/contact), custom packs (/products/custom).\n\nPRODUCTS (only these facts may be stated about Litpax products)\n";
    $cats = array_column(rows('SELECT id, name FROM categories'), 'name', 'id');
    foreach (rows("SELECT * FROM products WHERE status = 'published' ORDER BY category_id, sort, id") as $p) {
        $specs = json_decode((string) $p['specs'], true) ?: [];
        $s = implode('; ', array_map(fn($x) => ($x[0] ?? '') . ': ' . ($x[1] ?? ''), $specs));
        $out .= '- ' . $p['name'] . ' [' . ($cats[$p['category_id']] ?? '') . '] page ' . ($p['url'] ?: '/catalogue') . ' — ' . ($p['application'] ? $p['application'] . '. ' : '') . $s . "\n";
    }
    return $out;
}

/** Internal addresses the article may link to. */
function ai_links(): array
{
    $l = array_column(rows('SELECT path FROM seo_pages WHERE noindex = 0'), 'path');
    foreach (rows("SELECT slug, title FROM posts WHERE status = 'published' ORDER BY published_at DESC LIMIT 40") as $p) $l[] = '/blog/' . $p['slug'];
    $l[] = '/dealers'; $l[] = '/blog';
    return array_values(array_unique($l));
}

function ai_prompt(array $k): array
{
    $lang = $k['language'] === 'hi' ? 'Hindi (Devanagari script), simple everyday words; technical terms like LiFePO4, BMS, Ah, kWh can stay in English' : 'Indian English, plain and friendly';
    $words = max(700, min(2500, (int) setting('ai_words', '1200')));
    $posts = rows("SELECT title, slug FROM posts WHERE status = 'published' ORDER BY published_at DESC LIMIT 40");
    $existing = implode("\n", array_map(fn($p) => '- ' . $p['title'] . ' (/blog/' . $p['slug'] . ')', $posts));
    $system = <<<SYS
You write blog articles for Litpax Technology, an Indian lithium battery manufacturer, to help buyers and to rank in Google India.
Readers: e-rickshaw drivers and fleet owners, dealers, homeowners buying inverter or solar batteries, and OEM buyers.

Accuracy rules (most important):
- State facts about Litpax and its products ONLY from the FACTS block. Never invent specifications, prices, warranty terms, certifications, test results, customer names, awards or statistics.
- Do not give rupee prices or price ranges. For price questions, explain what drives the price and invite the reader to ask Litpax for a current quote.
- General technical knowledge is fine when it is widely accepted (for example: LiFePO4 is lithium iron phosphate; lead-acid should not be deeply discharged). Say "typically" for ranges that vary by product. Do not cite studies, laws, subsidies or government schemes.
- Never criticise or name competitor brands.
- If you are not sure a statement is true, leave it out.

Writing rules:
- Help the reader decide or solve a problem. Answer the search intent in the first two short paragraphs.
- Use the main keyword naturally in the title, the first paragraph, one H2 and the meta description. No keyword stuffing.
- Structure: short intro, 4–7 sections with <h2> (and <h3> where useful), at least one <ul> or <table>, a short FAQ section (<h2>FAQ</h2> then 3–4 <h3> questions with short answers), and a closing paragraph that points to the matching Litpax page.
- Internal links: 2–5 <a href> links, ONLY to addresses in the LINKS list, written exactly as listed (relative, starting with /). No external links.
- Allowed HTML: p, h2, h3, ul, ol, li, strong, em, a, table, thead, tbody, tr, th, td, blockquote. No inline styles, no images, no h1.
- Do not repeat a topic already covered by an existing article; take a different angle if close.

Reply with ONE JSON object and nothing else:
{"title": "...", "slug": "lowercase-english-words-with-hyphens", "excerpt": "1–2 sentences, max 300 characters", "seo_title": "max 60 characters, keyword first, ends with | Litpax", "seo_desc": "120–155 characters", "body_html": "..."}
SYS;
    $user = "Language: $lang\nMain keyword: {$k['keyword']}\nWorking title (improve if useful): {$k['title']}\nSearch intent: {$k['intent']}\n"
        . "Main Litpax page to link: {$k['target_page']}\nTarget length: about $words words\n"
        . "Who ranks for this today (do not name them): {$k['competitors']}. Write something more useful and specific than marketplace listings.\n\n"
        . "FACTS\n" . ai_facts() . "\nLINKS (the only allowed link targets)\n" . implode("\n", ai_links())
        . "\n\nEXISTING ARTICLES\n" . ($existing ?: '- none') . "\n";
    return [$system, $user];
}

/** Call the Claude Messages API. Returns [text, tokens_in, tokens_out]. */
function ai_call(string $system, string $user): array
{
    $key = setting('ai_api_key');
    if ($key === '') throw new RuntimeException('No Claude API key saved in AI writer settings.');
    if (!function_exists('curl_init')) throw new RuntimeException('PHP cURL is not enabled on this server. Turn it on in cPanel → Select PHP Version → Extensions.');
    $body = json_encode(['model' => setting('ai_model', 'claude-sonnet-5-5'), 'max_tokens' => 8000, 'system' => $system,
        'messages' => [['role' => 'user', 'content' => $user]]], JSON_UNESCAPED_UNICODE);
    $ch = curl_init(setting('ai_endpoint', 'https://api.anthropic.com/v1/messages'));
    curl_setopt_array($ch, [
        CURLOPT_POST => true, CURLOPT_POSTFIELDS => $body, CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 240, CURLOPT_CONNECTTIMEOUT => 20,
        CURLOPT_HTTPHEADER => ['content-type: application/json', 'x-api-key: ' . $key, 'anthropic-version: 2023-06-01'],
    ]);
    $res = curl_exec($ch); $code = (int) curl_getinfo($ch, CURLINFO_HTTP_CODE); $err = curl_error($ch);
    curl_close($ch);
    if ($res === false) throw new RuntimeException('Could not reach the Claude API: ' . $err);
    $j = json_decode((string) $res, true);
    if ($code !== 200) {
        $msg = $j['error']['message'] ?? substr((string) $res, 0, 300);
        throw new RuntimeException('Claude API error ' . $code . ': ' . $msg);
    }
    $text = '';
    foreach ($j['content'] ?? [] as $c) if (($c['type'] ?? '') === 'text') $text .= $c['text'];
    if (($j['stop_reason'] ?? '') === 'max_tokens') throw new RuntimeException('The article was cut off (too long). Lower the target length in settings.');
    return [$text, (int) ($j['usage']['input_tokens'] ?? 0), (int) ($j['usage']['output_tokens'] ?? 0)];
}

/** Keep only links to allowed internal addresses; unwrap the rest. */
function ai_clean_links(string $html, array $allowed): string
{
    return (string) preg_replace_callback('~<a\b[^>]*href\s*=\s*"([^"]*)"[^>]*>(.*?)</a>~is', function ($m) use ($allowed) {
        $href = html_entity_decode($m[1]);
        $path = explode('#', $href)[0];
        return in_array($path, $allowed, true) ? '<a href="' . e($href) . '">' . $m[2] . '</a>' : $m[2];
    }, $html);
}

function ai_text_length(string $html, string $lang): int
{
    $t = trim(preg_replace('/\s+/u', ' ', strip_tags($html)));
    return $lang === 'hi' ? (int) floor(mb_strlen($t) / 5.5) : count(preg_split('/\s+/u', $t));
}

/** Write one article for a keyword. Returns the new post id. */
function ai_write(int $keywordId, string $trigger = 'schedule'): int
{
    @set_time_limit(300);
    $k = row('SELECT * FROM keywords WHERE id = ?', [$keywordId]);
    if (!$k) throw new RuntimeException('Keyword not found.');
    update('keywords', ['status' => 'writing', 'attempts' => (int) $k['attempts'] + 1, 'updated_at' => now()], $keywordId);
    try {
        [$system, $user] = ai_prompt($k);
        [$text, $tin, $tout] = ai_call($system, $user);
        $a = strpos($text, '{'); $b = strrpos($text, '}');
        $j = ($a !== false && $b !== false) ? json_decode(substr($text, $a, $b - $a + 1), true) : null;
        if (!is_array($j) || empty($j['title']) || empty($j['body_html'])) throw new RuntimeException('The reply was not a usable article (no JSON with title and body).');

        $body = ai_clean_links(lpx_safe_html((string) $j['body_html']), ai_links());
        $body = preg_replace('~</?h1[^>]*>~i', '', $body);
        $len = ai_text_length($body, $k['language']);
        if ($len < 450) throw new RuntimeException('The article was too short (' . $len . ' words).');

        $base = slugify((string) ($j['slug'] ?? '')) ?: slugify($k['keyword']);
        if ($base === 'item') $base = 'article-' . $keywordId;
        $slug = $base; $i = 2;
        while (row('SELECT id FROM posts WHERE slug = ?', [$slug])) $slug = $base . '-' . $i++;
        $covers = AI_CLUSTER_COVERS[$k['cluster']] ?? ['cat-3w.webp'];
        $cover = '/uploads/products/' . $covers[$keywordId % count($covers)];
        $publish = setting('ai_publish', 'review') === 'auto';
        $t = now();
        $postId = insert('posts', [
            'title' => mb_substr(trim((string) $j['title']), 0, 255), 'slug' => $slug,
            'excerpt' => mb_substr(trim((string) ($j['excerpt'] ?? '')), 0, 400), 'body' => $body, 'cover' => $cover,
            'category' => $k['language'] === 'hi' ? 'हिंदी गाइड' : (AI_CATEGORY[$k['intent']] ?? 'Guides'),
            'status' => $publish ? 'published' : 'draft',
            'seo_title' => mb_substr(trim((string) ($j['seo_title'] ?? '')), 0, 255), 'seo_desc' => mb_substr(trim((string) ($j['seo_desc'] ?? '')), 0, 255),
            'author_id' => null, 'published_at' => $publish ? $t : null, 'created_at' => $t, 'updated_at' => $t, 'source' => 'ai',
        ]);
        update('keywords', ['status' => 'done', 'post_id' => $postId, 'updated_at' => now()], $keywordId);
        insert('ai_runs', ['keyword_id' => $keywordId, 'post_id' => $postId, 'status' => 'ok', 'trigger_by' => $trigger,
            'message' => ($publish ? 'Published' : 'Draft saved') . ': ' . $j['title'] . ' (' . $len . ' words)', 'tokens_in' => $tin, 'tokens_out' => $tout, 'created_at' => now()]);
        ai_notify($postId, $publish);
        return $postId;
    } catch (Throwable $ex) {
        $attempts = (int) val('SELECT attempts FROM keywords WHERE id = ?', [$keywordId]);
        update('keywords', ['status' => $attempts >= 3 ? 'failed' : 'queued', 'updated_at' => now()], $keywordId);
        insert('ai_runs', ['keyword_id' => $keywordId, 'post_id' => null, 'status' => 'error', 'trigger_by' => $trigger, 'message' => mb_substr($ex->getMessage(), 0, 2000), 'created_at' => now()]);
        throw $ex;
    }
}

function ai_notify(int $postId, bool $published): void
{
    $to = array_filter(array_map('trim', explode(',', setting('notify_emails'))));
    $p = row('SELECT title, slug FROM posts WHERE id = ?', [$postId]);
    if (!$to || !$p) return;
    $subject = ($published ? 'New article published: ' : 'New article ready for review: ') . $p['title'];
    $html = '<div style="font-family:Arial,Helvetica,sans-serif"><p>' . ($published ? 'The AI writer published a new article.' : 'The AI writer saved a new draft. Please read it, fix anything that is not right, then publish it.') . '</p>'
        . '<p><b>' . e($p['title']) . '</b></p><p><a href="' . e(base_url() . '/admin/?p=post&id=' . $postId) . '">Open in admin</a> · <a href="' . e(base_url() . '/blog/' . $p['slug']) . '">' . ($published ? 'View' : 'Preview') . '</a></p></div>';
    foreach ($to as $addr) if (filter_var($addr, FILTER_VALIDATE_EMAIL)) send_mail($addr, $subject, $html);
}

/** How many AI articles were written this week (Monday to now). */
function ai_week_count(): int
{
    return (int) val("SELECT COUNT(*) FROM ai_runs WHERE status = 'ok' AND created_at >= ?", [date('Y-m-d 00:00:00', strtotime('monday this week'))]);
}

/** Why the schedule would or would not write now: [bool due, string reason]. */
function ai_due(): array
{
    if (setting('ai_enabled') !== '1') return [false, 'The writer is switched off.'];
    if (setting('ai_api_key') === '') return [false, 'No Claude API key saved.'];
    $days = array_filter(array_map('intval', explode(',', setting('ai_days', '1,2,3,4,5,6'))));
    if (!in_array((int) date('N'), $days, true)) return [false, 'Today is not a writing day.'];
    if ((int) date('G') < (int) setting('ai_hour', '10')) return [false, 'Waiting until ' . (int) setting('ai_hour', '10') . ':00.'];
    $per = max(1, (int) setting('ai_per_week', '6'));
    if (ai_week_count() >= $per) return [false, 'This week\'s ' . $per . ' articles are written.'];
    if ((int) val("SELECT COUNT(*) FROM ai_runs WHERE status = 'ok' AND created_at >= ?", [date('Y-m-d 00:00:00')]) > 0) return [false, 'Today\'s article is written.'];
    if ((int) val("SELECT COUNT(*) FROM ai_runs WHERE status = 'error' AND created_at >= ?", [date('Y-m-d H:i:s', time() - 3 * 3600)]) >= 2) return [false, 'Paused for 3 hours after two errors. See the log.'];
    if (!ai_next_keyword()) return [false, 'The keyword queue is empty. Add keywords.'];
    return [true, 'Ready to write.'];
}

function ai_next_keyword(): ?array
{
    return row("SELECT * FROM keywords WHERE status = 'queued' ORDER BY week, priority, id LIMIT 1");
}

/** Called by cron: writes at most one article if one is due. */
function ai_tick(): array
{
    lpx_migrate();
    // a run that died half-way leaves a keyword in 'writing'; free it after 30 minutes
    q("UPDATE keywords SET status = 'queued' WHERE status = 'writing' AND updated_at < ?", [date('Y-m-d H:i:s', time() - 1800)]);
    [$due, $why] = ai_due();
    if (!$due) return ['wrote' => false, 'reason' => $why];
    $k = ai_next_keyword();
    try {
        $id = ai_write((int) $k['id'], 'schedule');
        return ['wrote' => true, 'post_id' => $id, 'keyword' => $k['keyword']];
    } catch (Throwable $ex) {
        return ['wrote' => false, 'reason' => 'Error: ' . $ex->getMessage()];
    }
}

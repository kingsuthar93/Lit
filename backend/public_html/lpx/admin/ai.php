<?php
declare(strict_types=1);
require_once LPX_DIR . '/ai.php';
lpx_migrate();
$tab = get('tab', 'queue');
const KW_STATUS = ['queued' => 'In queue', 'writing' => 'Writing', 'done' => 'Written', 'skipped' => 'Skipped', 'failed' => 'Failed'];
const KW_BADGE = ['queued' => 'contacted', 'writing' => 'quoted', 'done' => 'won', 'skipped' => 'lost', 'failed' => 'new'];
const CLUSTERS = ['erickshaw' => 'E-rickshaw', 'inverter' => 'Inverter', 'solar' => 'Solar', 'escooter' => 'E-scooter', 'portable' => 'Portable', 'ecycle' => 'E-cycle', 'brand' => 'Brand / trust', 'haryana' => 'Local (Haryana)', 'custom' => 'Custom / OEM'];

/** Read an uploaded CSV into rows of lower-cased header => value. */
function csv_rows(string $field): array
{
    if (empty($_FILES[$field]['tmp_name']) || !is_uploaded_file($_FILES[$field]['tmp_name'])) return [];
    if ($_FILES[$field]['size'] > 2 * 1024 * 1024) throw new RuntimeException('The file is larger than 2 MB.');
    $fh = fopen($_FILES[$field]['tmp_name'], 'r');
    $head = fgetcsv($fh);
    if (!$head) return [];
    $head = array_map(fn($h) => strtolower(trim(preg_replace('/^\xEF\xBB\xBF/', '', (string) $h))), $head);
    $out = [];
    while (($r = fgetcsv($fh)) !== false) {
        if (count($r) < 1 || trim(implode('', $r)) === '') continue;
        $out[] = array_combine($head, array_pad(array_slice($r, 0, count($head)), count($head), ''));
    }
    fclose($fh);
    return $out;
}

if (is_post()) {
    $act = post('act');
    try {
        if ($act === 'write') {
            $id = (int) post('id');
            $postId = ai_write($id, 'manual');
            audit('ai.write', '#' . $id);
            flash(setting('ai_publish') === 'auto' ? 'Article written and published.' : 'Draft written. Read it, edit anything that is not right, then publish.');
            go(adm_url('post', ['id' => $postId]));
        } elseif ($act === 'add') {
            $kw = mb_strtolower(mb_substr(post('keyword'), 0, 190));
            if ($kw === '') throw new RuntimeException('Enter a keyword.');
            if (row('SELECT id FROM keywords WHERE keyword = ?', [$kw])) throw new RuntimeException('That keyword is already in the list.');
            $t = now();
            insert('keywords', ['keyword' => $kw, 'title' => mb_substr(post('title'), 0, 255), 'cluster' => isset(CLUSTERS[post('cluster')]) ? post('cluster') : 'brand',
                'intent' => in_array(post('intent'), ['informational', 'commercial', 'local'], true) ? post('intent') : 'informational',
                'language' => post('language') === 'hi' ? 'hi' : 'en', 'priority' => max(1, min(3, (int) post('priority', '2'))),
                'week' => max(0, (int) post('week', '0')), 'target_page' => mb_substr(post('target_page'), 0, 255), 'competitors' => '',
                'status' => 'queued', 'attempts' => 0, 'created_at' => $t, 'updated_at' => $t]);
            audit('ai.keyword.add', $kw); flash('Keyword added to the queue.');
        } elseif (in_array($act, ['skip', 'requeue', 'delete'], true)) {
            $k = row('SELECT * FROM keywords WHERE id = ?', [(int) post('id')]);
            if ($k) {
                if ($act === 'delete') q('DELETE FROM keywords WHERE id = ?', [$k['id']]);
                else update('keywords', ['status' => $act === 'skip' ? 'skipped' : 'queued', 'attempts' => 0, 'updated_at' => now()], (int) $k['id']);
                audit('ai.keyword.' . $act, $k['keyword']);
            }
        } elseif ($act === 'import') {
            $n = 0; $t = now();
            foreach (csv_rows('csv') as $r) {
                $kw = mb_strtolower(trim((string) ($r['keyword'] ?? '')));
                if ($kw === '' || row('SELECT id FROM keywords WHERE keyword = ?', [$kw])) continue;
                insert('keywords', ['keyword' => mb_substr($kw, 0, 190), 'title' => mb_substr((string) ($r['title'] ?? ''), 0, 255),
                    'cluster' => isset(CLUSTERS[$r['cluster'] ?? '']) ? $r['cluster'] : 'brand', 'intent' => in_array($r['intent'] ?? '', ['informational', 'commercial', 'local'], true) ? $r['intent'] : 'informational',
                    'language' => ($r['language'] ?? '') === 'hi' ? 'hi' : 'en', 'priority' => max(1, min(3, (int) ($r['priority'] ?? 2))), 'week' => (int) ($r['week'] ?? 0),
                    'target_page' => mb_substr((string) ($r['target_page'] ?? ''), 0, 255), 'competitors' => '', 'status' => 'queued', 'attempts' => 0, 'created_at' => $t, 'updated_at' => $t]);
                $n++;
            }
            audit('ai.keyword.import', (string) $n); flash($n . ' keywords added.');
        } elseif ($act === 'reseed') {
            $n = lpx_seed_keywords(); flash($n ? $n . ' keywords from the research plan added back.' : 'All keywords from the research plan are already in the list.');
        } elseif ($act === 'gsc') {
            // Google Search Console → Performance → Queries → Export → CSV ("Queries.csv")
            $map = []; foreach (rows('SELECT id, keyword FROM keywords') as $k) $map[mb_strtolower($k['keyword'])] = (int) $k['id'];
            $matched = 0; $ideas = [];
            foreach (csv_rows('csv') as $r) {
                $query = mb_strtolower(trim((string) ($r['top queries'] ?? $r['query'] ?? $r['queries'] ?? '')));
                if ($query === '') continue;
                $pos = (float) str_replace(',', '.', (string) ($r['position'] ?? 0));
                $clicks = (int) str_replace(',', '', (string) ($r['clicks'] ?? 0)); $impr = (int) str_replace(',', '', (string) ($r['impressions'] ?? 0));
                if (isset($map[$query])) { update('keywords', ['position' => $pos, 'clicks' => $clicks, 'impressions' => $impr, 'position_at' => now()], $map[$query]); $matched++; }
                elseif ($impr >= 5) $ideas[] = ['q' => $query, 'pos' => $pos, 'impr' => $impr, 'clicks' => $clicks];
            }
            usort($ideas, fn($a, $b) => $b['impr'] <=> $a['impr']);
            set_setting('gsc_ideas', json_encode(array_slice($ideas, 0, 40), JSON_UNESCAPED_UNICODE));
            set_setting('gsc_imported_at', now());
            audit('ai.gsc.import', $matched . ' matched'); flash('Search Console data imported: ' . $matched . ' keywords updated, ' . count($ideas) . ' other searches found.');
            go(adm_url('ai', ['tab' => 'rankings']));
        } elseif ($act === 'settings' && can('settings')) {
            set_setting('ai_enabled', isset($_POST['ai_enabled']) ? '1' : '0');
            set_setting('ai_publish', post('ai_publish') === 'auto' ? 'auto' : 'review');
            set_setting('ai_per_week', (string) max(1, min(14, (int) post('ai_per_week', '6'))));
            $days = array_values(array_intersect(array_map('intval', is_array($_POST['ai_days'] ?? null) ? $_POST['ai_days'] : []), [1, 2, 3, 4, 5, 6, 7]));
            set_setting('ai_days', implode(',', $days ?: [1, 2, 3, 4, 5, 6]));
            set_setting('ai_hour', (string) max(0, min(23, (int) post('ai_hour', '10'))));
            set_setting('ai_words', (string) max(700, min(2500, (int) post('ai_words', '1200'))));
            if (preg_match('/^[a-z0-9.\-]{3,80}$/', post('ai_model'))) set_setting('ai_model', post('ai_model'));
            if (post('ai_api_key') !== '') set_setting('ai_api_key', post('ai_api_key'));
            if (isset($_POST['clear_key'])) set_setting('ai_api_key', '');
            if (isset($_POST['new_cron_key'])) set_setting('cron_key', bin2hex(random_bytes(16)));
            audit('ai.settings'); flash('AI writer settings saved.');
            go(adm_url('ai', ['tab' => 'settings']));
        }
    } catch (Throwable $ex) {
        flash($ex->getMessage(), 'bad');
    }
    go(adm_url('ai', array_filter(['tab' => $tab === 'queue' ? '' : $tab])));
}

[$due, $why] = ai_due();
$per = (int) setting('ai_per_week', '6');
$week = ai_week_count();
$counts = array_column(rows('SELECT status, COUNT(*) n FROM keywords GROUP BY status'), 'n', 'status');
$on = setting('ai_enabled') === '1';
adm_head('AI writer', 'ai');
adm_top('AI blog writer', '<a class="btn line" href="' . adm_url('posts', ['status' => 'draft']) . '">Drafts to review</a>', 'Writes articles from your keyword list with Claude, using only your product data for facts.');
echo '<div class="kpis">'
    . '<div class="kpi' . ($on ? '' : ' hot') . '"><b>' . ($on ? 'On' : 'Off') . '</b><span>' . ($on ? (setting('ai_publish') === 'auto' ? 'Publishes automatically' : 'Saves drafts for review') : 'Switch on in Settings') . '</span></div>'
    . '<div class="kpi"><b>' . $week . ' / ' . $per . '</b><span>Articles this week</span></div>'
    . '<div class="kpi"><b>' . (int) ($counts['queued'] ?? 0) . '</b><span>Keywords in queue (' . (int) ceil(((int) ($counts['queued'] ?? 0)) / max(1, $per)) . ' weeks)</span></div>'
    . '<div class="kpi"><b>' . (int) ($counts['done'] ?? 0) . '</b><span>Keywords written</span></div></div>';
echo '<p class="note ' . ($due ? 'ok' : '') . '">Next scheduled article: <b>' . e($why) . '</b>' . '</p>';
$tabs = ['queue' => 'Queue', 'rankings' => 'Rankings', 'settings' => 'Settings', 'log' => 'Log'];
echo '<nav class="tabs">'; foreach ($tabs as $k => $l) echo '<a href="' . adm_url('ai', $k === 'queue' ? [] : ['tab' => $k]) . '"' . ($tab === $k ? ' class="on"' : '') . '>' . e($l) . '</a>'; echo '</nav>';

if ($tab === 'queue') {
    $st = get('status');
    $w = '1=1'; $a = [];
    if (isset(KW_STATUS[$st])) { $w .= ' AND k.status = ?'; $a[] = $st; }
    $list = rows("SELECT k.*, p.title AS post_title, p.status AS post_status FROM keywords k LEFT JOIN posts p ON p.id = k.post_id WHERE $w ORDER BY CASE k.status WHEN 'writing' THEN 0 WHEN 'queued' THEN 1 WHEN 'failed' THEN 2 WHEN 'done' THEN 3 ELSE 4 END, k.week, k.priority, k.id LIMIT 500", $a);
    echo '<div class="filters">'; foreach (['' => 'All'] + KW_STATUS as $k => $l) echo '<a class="btn ' . ($st === $k ? 'navy' : 'line') . ' sm" href="' . adm_url('ai', $k ? ['status' => $k] : []) . '">' . e($l) . ($k ? ' ' . (int) ($counts[$k] ?? 0) : '') . '</a>'; echo '</div>';
    echo '<div class="tbl-wrap"><table class="tbl"><thead><tr><th>Wk</th><th>Keyword</th><th class="hide-sm">Planned title</th><th>Status</th><th class="hide-sm">Google position</th><th></th></tr></thead><tbody>';
    foreach ($list as $k) {
        $acts = '';
        if (in_array($k['status'], ['queued', 'failed'], true)) $acts .= '<form method="post" style="display:inline" onsubmit="this.querySelector(\'button\').textContent=\'Writing… (1–2 min)\'">' . csrf_field() . '<input type="hidden" name="act" value="write"><input type="hidden" name="id" value="' . $k['id'] . '"><button class="btn sm"' . (setting('ai_api_key') === '' ? ' disabled title="Save an API key in Settings first"' : '') . '>Write now</button></form> ';
        if ($k['status'] === 'queued') $acts .= '<form method="post" style="display:inline">' . csrf_field() . '<input type="hidden" name="act" value="skip"><input type="hidden" name="id" value="' . $k['id'] . '"><button class="btn line sm">Skip</button></form>';
        if (in_array($k['status'], ['skipped', 'failed', 'done'], true)) $acts .= '<form method="post" style="display:inline">' . csrf_field() . '<input type="hidden" name="act" value="requeue"><input type="hidden" name="id" value="' . $k['id'] . '"><button class="btn line sm">' . ($k['status'] === 'done' ? 'Write again' : 'Back to queue') . '</button></form>';
        $post = $k['post_id'] ? '<br><a class="small" href="' . adm_url('post', ['id' => $k['post_id']]) . '">' . e(mb_strimwidth((string) $k['post_title'], 0, 60, '…')) . '</a> ' . bdg((string) $k['post_status']) : '';
        echo '<tr><td>' . ((int) $k['week'] ?: '—') . '</td><td><b>' . e($k['keyword']) . '</b>' . ($k['language'] === 'hi' ? ' <span class="bdg">हिंदी</span>' : '') . '<br><span class="muted small">' . e(CLUSTERS[$k['cluster']] ?? $k['cluster']) . ' · ' . e($k['intent']) . ' · P' . (int) $k['priority'] . '</span>' . $post . '</td>'
            . '<td class="hide-sm small">' . e($k['title']) . '</td><td>' . bdg(KW_BADGE[$k['status']] ?? 'lost', KW_STATUS[$k['status']] ?? $k['status']) . '</td>'
            . '<td class="hide-sm">' . ($k['position'] !== null ? '<b>' . e(number_format((float) $k['position'], 1)) . '</b>' : '<span class="muted">—</span>') . '</td><td style="white-space:nowrap">' . $acts . '</td></tr>';
    }
    if (!$list) echo '<tr><td colspan="6" class="empty">No keywords here.</td></tr>';
    echo '</tbody></table></div>';
    $cl = ''; foreach (CLUSTERS as $k => $l) $cl .= '<option value="' . $k . '">' . e($l) . '</option>';
    echo '<div class="g2" style="margin-top:18px"><form class="card form" method="post">' . csrf_field() . '<input type="hidden" name="act" value="add"><h2 style="margin:0">Add a keyword</h2>'
        . '<label>Keyword people search<input name="keyword" required maxlength="190" placeholder="lithium battery for e rickshaw"></label>'
        . '<label>Article idea (optional)<input name="title" maxlength="255"></label>'
        . '<div class="g3"><label>Topic<select name="cluster">' . $cl . '</select></label><label>Language<select name="language"><option value="en">English</option><option value="hi">Hindi</option></select></label><label>Priority<select name="priority"><option value="1">1 · first</option><option value="2" selected>2</option><option value="3">3 · later</option></select></label></div>'
        . '<div class="g2"><label>Search type<select name="intent"><option value="informational">Question / guide</option><option value="commercial">Buying / price</option><option value="local">Local</option></select></label><label>Link to page<input name="target_page" placeholder="/products/3-wheeler"></label></div>'
        . '<button class="btn navy sm" style="justify-self:start">Add to queue</button></form>'
        . '<div><form class="card form" method="post" enctype="multipart/form-data">' . csrf_field() . '<input type="hidden" name="act" value="import"><h2 style="margin:0">Import keywords (CSV)</h2><p class="muted small" style="margin:0">Columns: <code>keyword, title, language, cluster, intent, priority, week, target_page</code>. Only <code>keyword</code> is required.</p><input type="file" name="csv" accept=".csv,text/csv" required><button class="btn line sm" style="justify-self:start">Import</button></form>'
        . '<form class="card" method="post">' . csrf_field() . '<input type="hidden" name="act" value="reseed"><p class="muted small" style="margin-top:0">Deleted some of the 60 researched keywords by mistake?</p><button class="btn line sm">Add back the research plan</button></form></div></div>';
}

if ($tab === 'rankings') {
    $list = rows("SELECT k.*, p.slug FROM keywords k LEFT JOIN posts p ON p.id = k.post_id ORDER BY CASE WHEN k.position IS NULL THEN 1 ELSE 0 END, k.position, k.keyword");
    $top3 = 0; $top10 = 0; $top20 = 0; $tracked = 0;
    foreach ($list as $k) if ($k['position'] !== null) { $tracked++; $p = (float) $k['position']; if ($p <= 3) $top3++; if ($p <= 10) $top10++; if ($p <= 20) $top20++; }
    echo '<div class="kpis"><div class="kpi"><b>' . $top3 . '</b><span>Keywords in top 3</span></div><div class="kpi"><b>' . $top10 . '</b><span>On page 1 (top 10)</span></div><div class="kpi"><b>' . $top20 . '</b><span>Top 20</span></div><div class="kpi"><b>' . (count($list) - $tracked) . '</b><span>Not ranking yet</span></div></div>';
    echo '<div class="g2"><form class="card form" method="post" enctype="multipart/form-data">' . csrf_field() . '<input type="hidden" name="act" value="gsc"><h2 style="margin:0">Update from Google Search Console</h2>'
        . '<p class="muted small" style="margin:0">In Search Console open <b>Performance → Search results</b>, pick the last 28 days, then <b>Export → Download CSV</b>. Unzip it and upload <code>Queries.csv</code> here.</p>'
        . '<input type="file" name="csv" accept=".csv,text/csv" required><button class="btn navy sm" style="justify-self:start">Import positions</button>'
        . (setting('gsc_imported_at') ? '<p class="muted small" style="margin:0">Last import: ' . fmt_date(setting('gsc_imported_at')) . '</p>' : '') . '</form>'
        . '<div class="card"><h2>How ranking works here</h2><p class="small muted" style="margin:0">Position is Google\'s average position for that search over the period you exported (1 = top). New articles usually take 4–12 weeks to settle. Keywords on page 2 (positions 11–20) are the quickest wins: improve that article and link to it from related pages.</p></div></div>';
    echo '<div class="tbl-wrap"><table class="tbl"><thead><tr><th>Keyword</th><th>Position</th><th class="hide-sm">Clicks</th><th class="hide-sm">Impressions</th><th class="hide-sm">Article</th></tr></thead><tbody>';
    foreach ($list as $k) {
        $p = $k['position'] !== null ? (float) $k['position'] : null;
        $b = $p === null ? '<span class="muted">—</span>' : bdg($p <= 3 ? 'won' : ($p <= 10 ? 'contacted' : ($p <= 20 ? 'quoted' : 'lost')), number_format($p, 1));
        echo '<tr><td>' . e($k['keyword']) . '</td><td>' . $b . '</td><td class="hide-sm">' . ($k['clicks'] ?? '—') . '</td><td class="hide-sm">' . ($k['impressions'] ?? '—') . '</td><td class="hide-sm small">' . ($k['slug'] ? '<a href="/blog/' . e($k['slug']) . '" target="_blank" rel="noopener">/blog/' . e($k['slug']) . '</a>' : '<span class="muted">not written</span>') . '</td></tr>';
    }
    echo '</tbody></table></div>';
    $ideas = json_decode(setting('gsc_ideas', '[]'), true) ?: [];
    if ($ideas) {
        echo '<div class="card" style="margin-top:18px"><h2>Other searches you already appear for</h2><p class="muted small">From your last Search Console import. Add the promising ones to the queue so they get their own article.</p><div class="tbl-wrap"><table class="tbl"><thead><tr><th>Search</th><th>Position</th><th>Impressions</th><th></th></tr></thead><tbody>';
        foreach ($ideas as $i) echo '<tr><td>' . e($i['q']) . '</td><td>' . e(number_format((float) $i['pos'], 1)) . '</td><td>' . (int) $i['impr'] . '</td><td><form method="post">' . csrf_field() . '<input type="hidden" name="act" value="add"><input type="hidden" name="keyword" value="' . e($i['q']) . '"><input type="hidden" name="priority" value="1"><button class="btn line sm">Add to queue</button></form></td></tr>';
        echo '</tbody></table></div></div>';
    }
}

if ($tab === 'settings') {
    if (!can('settings')) { echo '<p class="note">Only an administrator can change these settings.</p>'; adm_foot(); exit; }
    $days = array_map('intval', explode(',', setting('ai_days', '1,2,3,4,5,6')));
    $dn = [1 => 'Mon', 2 => 'Tue', 3 => 'Wed', 4 => 'Thu', 5 => 'Fri', 6 => 'Sat', 7 => 'Sun'];
    $dc = ''; foreach ($dn as $n => $l) $dc .= '<label class="check"><input type="checkbox" name="ai_days[]" value="' . $n . '"' . (in_array($n, $days, true) ? ' checked' : '') . '> ' . $l . '</label>';
    $key = setting('ai_api_key');
    $cronUrl = base_url() . '/api/cron.php?key=' . setting('cron_key');
    echo '<form class="split" method="post">' . csrf_field() . '<input type="hidden" name="act" value="settings"><div>'
        . '<div class="card form"><h2 style="margin:0">Schedule</h2><label class="check"><input type="checkbox" name="ai_enabled" value="1"' . ($on ? ' checked' : '') . '> Write articles automatically</label>'
        . '<div class="g3"><label>Articles per week<input type="number" name="ai_per_week" min="1" max="14" value="' . (int) setting('ai_per_week', '6') . '"></label><label>Start after (hour, 0–23)<input type="number" name="ai_hour" min="0" max="23" value="' . (int) setting('ai_hour', '10') . '"></label><label>Length (words)<input type="number" name="ai_words" min="700" max="2500" step="100" value="' . (int) setting('ai_words', '1200') . '"></label></div>'
        . '<div><span class="lbl">Writing days (one article per day)</span><div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:8px">' . $dc . '</div></div>'
        . '<fieldset><legend>When an article is written</legend>'
        . '<label class="check"><input type="radio" name="ai_publish" value="review"' . (setting('ai_publish', 'review') !== 'auto' ? ' checked' : '') . '> <span><b>Save as draft for review</b> (recommended)<br><span class="muted small">You get an email, read it, fix anything, then publish. Google ranks pages that show real experience; a quick human check keeps quality up and catches mistakes.</span></span></label>'
        . '<label class="check"><input type="radio" name="ai_publish" value="auto"' . (setting('ai_publish') === 'auto' ? ' checked' : '') . '> <span><b>Publish straight away</b><br><span class="muted small">Fully automatic. Check new articles regularly: you are responsible for what the site says.</span></span></label></fieldset></div></div>'
        . '<div><div class="card form"><h2 style="margin:0">Claude API</h2><p class="muted small" style="margin:0">Create a key at <a href="https://console.anthropic.com/" target="_blank" rel="noopener">console.anthropic.com</a> → API keys, add a payment method, then paste it here. Each article uses one API call.</p>'
        . '<label>API key<input type="password" name="ai_api_key" autocomplete="off" placeholder="' . ($key ? 'Saved: ••••' . e(substr($key, -4)) . ' — leave empty to keep' : 'sk-ant-…') . '"></label>'
        . ($key ? '<label class="check"><input type="checkbox" name="clear_key" value="1"> Remove the saved key</label>' : '')
        . '<label>Model<input name="ai_model" value="' . e(setting('ai_model', 'claude-sonnet-5-5')) . '"></label>'
        . '<button class="btn" type="submit">Save settings</button></div>'
        . '<div class="card"><h2>Run it on a schedule</h2><p class="small">In cPanel open <b>Cron Jobs</b>, choose <b>Once Per Hour</b>, and use this command:</p><p><code style="display:block;white-space:pre-wrap;word-break:break-all">php ' . e(LPX_DIR) . '/cron.php</code></p>'
        . '<p class="small">No cron on your hosting? Ask any free uptime or cron service to open this address every hour (keep it private):</p><p><code style="display:block;white-space:pre-wrap;word-break:break-all">' . e($cronUrl) . '</code></p>'
        . '<label class="check small"><input type="checkbox" name="new_cron_key" value="1"> Make a new secret address</label></div></div></form>';
}

if ($tab === 'log') {
    $list = rows('SELECT r.*, k.keyword FROM ai_runs r LEFT JOIN keywords k ON k.id = r.keyword_id ORDER BY r.id DESC LIMIT 200');
    echo '<div class="tbl-wrap"><table class="tbl"><thead><tr><th>When</th><th>Keyword</th><th>Result</th><th class="hide-sm">How</th><th class="hide-sm">Tokens</th></tr></thead><tbody>';
    foreach ($list as $r) echo '<tr><td title="' . e(fmt_date($r['created_at'])) . '">' . ago($r['created_at']) . '</td><td>' . e($r['keyword'] ?? '—') . '</td><td>' . bdg($r['status'] === 'ok' ? 'won' : 'new', $r['status'] === 'ok' ? 'OK' : 'Error') . ' <span class="small">' . e($r['message']) . '</span>' . ($r['post_id'] ? ' · <a class="small" href="' . adm_url('post', ['id' => $r['post_id']]) . '">open</a>' : '') . '</td><td class="hide-sm">' . e($r['trigger_by']) . '</td><td class="hide-sm small">' . ($r['tokens_in'] ? (int) $r['tokens_in'] . ' in / ' . (int) $r['tokens_out'] . ' out' : '—') . '</td></tr>';
    if (!$list) echo '<tr><td colspan="5" class="empty">Nothing yet.</td></tr>';
    echo '</tbody></table></div>';
}
adm_foot();

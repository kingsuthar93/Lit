<?php
declare(strict_types=1);
require_once LPX_DIR . '/ai.php';
lpx_migrate();
$tab = get('tab', 'schedule');
const KW_STATUS = ['queued' => 'Waiting', 'done' => 'Written', 'skipped' => 'Skipped'];
const KW_BADGE = ['queued' => 'contacted', 'done' => 'won', 'skipped' => 'lost'];
const CLUSTERS = ['erickshaw' => 'E-rickshaw', 'inverter' => 'Inverter', 'solar' => 'Solar', 'escooter' => 'E-scooter', 'portable' => 'Portable', 'ecycle' => 'E-cycle', 'brand' => 'Brand / trust', 'haryana' => 'Local (Haryana)', 'custom' => 'Custom / OEM'];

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
        if (trim(implode('', $r)) === '') continue;
        $out[] = array_combine($head, array_pad(array_slice($r, 0, count($head)), count($head), ''));
    }
    fclose($fh);
    return $out;
}

if (is_post()) {
    $act = post('act');
    try {
        if ($act === 'check') {
            $r = ai_tick(true)['fetch'];
            if (!empty($r['error'])) throw new RuntimeException('Could not get new articles: ' . $r['error']);
            flash(!empty($r['new_packs']) ? $r['articles'] . ' new articles added to the schedule.' : 'No new articles yet. The next pack appears on GitHub each week.');
        } elseif ($act === 'upload') {
            if (empty($_FILES['pack']['tmp_name']) || !is_uploaded_file($_FILES['pack']['tmp_name'])) throw new RuntimeException('Choose a pack file (.json).');
            if ($_FILES['pack']['size'] > 5 * 1024 * 1024) throw new RuntimeException('The file is larger than 5 MB.');
            $pack = json_decode((string) file_get_contents($_FILES['pack']['tmp_name']), true);
            if (!is_array($pack)) throw new RuntimeException('That file is not a valid article pack.');
            [$n, $skip, $msgs] = pack_import($pack, 'upload');
            $name = basename((string) $_FILES['pack']['name']);
            $seen = json_decode(setting('packs_imported', '[]'), true) ?: [];
            if (!in_array($name, $seen, true)) { $seen[] = $name; set_setting('packs_imported', json_encode($seen)); }
            audit('blog.pack.upload', $name . ': ' . $n);
            flash($n . ' articles added' . ($skip ? ', ' . $skip . ' skipped (' . implode(' ', array_slice($msgs, 0, 3)) . ')' : '') . '.', $n ? 'ok' : 'warn');
        } elseif ($act === 'now') {
            $p = row("SELECT * FROM posts WHERE id = ? AND source = 'pack'", [(int) post('id')]);
            if ($p) { update('posts', ['status' => 'published', 'published_at' => now(), 'updated_at' => now()], (int) $p['id']); audit('blog.pack.now', $p['title']); flash('Published now: ' . $p['title']); }
        } elseif ($act === 'hold') {
            $p = row("SELECT * FROM posts WHERE id = ? AND source = 'pack'", [(int) post('id')]);
            if ($p) { update('posts', ['status' => 'draft', 'published_at' => null, 'updated_at' => now()], (int) $p['id']); audit('blog.pack.hold', $p['title']); flash('Taken off the schedule and saved as a draft: ' . $p['title']); }
        } elseif ($act === 'reschedule') {
            $list = rows("SELECT id FROM posts WHERE source = 'pack' AND status = 'published' AND published_at > ? ORDER BY published_at", [now()]);
            q("UPDATE posts SET published_at = NULL WHERE source = 'pack' AND status = 'published' AND published_at > ?", [now()]);
            foreach ($list as $p) update('posts', ['published_at' => pack_next_slot()], (int) $p['id']);
            flash(count($list) . ' scheduled articles moved to the current days and time.');
        } elseif ($act === 'add') {
            $kw = mb_strtolower(mb_substr(post('keyword'), 0, 190));
            if ($kw === '') throw new RuntimeException('Enter a keyword.');
            if (row('SELECT id FROM keywords WHERE keyword = ?', [$kw])) throw new RuntimeException('That keyword is already in the list.');
            $t = now();
            insert('keywords', ['keyword' => $kw, 'title' => mb_substr(post('title'), 0, 255), 'cluster' => isset(CLUSTERS[post('cluster')]) ? post('cluster') : 'brand',
                'intent' => in_array(post('intent'), ['informational', 'commercial', 'local'], true) ? post('intent') : 'informational',
                'language' => post('language') === 'hi' ? 'hi' : 'en', 'priority' => max(1, min(3, (int) post('priority', '2'))),
                'week' => 0, 'target_page' => mb_substr(post('target_page'), 0, 255), 'competitors' => '', 'status' => 'queued', 'attempts' => 0, 'created_at' => $t, 'updated_at' => $t]);
            audit('blog.keyword.add', $kw); flash('Keyword added.');
        } elseif (in_array($act, ['skip', 'requeue'], true)) {
            $k = row('SELECT * FROM keywords WHERE id = ?', [(int) post('id')]);
            if ($k) { update('keywords', ['status' => $act === 'skip' ? 'skipped' : 'queued', 'updated_at' => now()], (int) $k['id']); audit('blog.keyword.' . $act, $k['keyword']); }
        } elseif ($act === 'reseed') {
            $n = lpx_seed_keywords(); flash($n ? $n . ' keywords from the research plan added back.' : 'All researched keywords are already in the list.');
        } elseif ($act === 'gsc') {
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
            audit('blog.gsc.import', $matched . ' matched'); flash('Search Console data imported: ' . $matched . ' keywords updated, ' . count($ideas) . ' other searches found.');
            go(adm_url('ai', ['tab' => 'rankings']));
        } elseif ($act === 'settings' && can('settings')) {
            set_setting('ai_enabled', isset($_POST['ai_enabled']) ? '1' : '0');
            set_setting('ai_publish', post('ai_publish') === 'review' ? 'review' : 'auto');
            set_setting('ai_per_week', (string) max(1, min(14, (int) post('ai_per_week', '6'))));
            set_setting('ai_per_day', (string) max(1, min(3, (int) post('ai_per_day', '1'))));
            $days = array_values(array_intersect(array_map('intval', is_array($_POST['ai_days'] ?? null) ? $_POST['ai_days'] : []), [1, 2, 3, 4, 5, 6, 7]));
            set_setting('ai_days', implode(',', $days ?: [1, 2, 3, 4, 5, 6]));
            set_setting('ai_hour', (string) max(0, min(23, (int) post('ai_hour', '10'))));
            lpx_reslot_pack_posts();
            $src = post('pack_source');
            if ($src === '' || preg_match('~^https://\S+\.json$~', $src)) set_setting('pack_source', $src);
            else flash('The article source must be an https:// address ending in .json. It was not changed.', 'warn');
            if (isset($_POST['new_cron_key'])) set_setting('cron_key', bin2hex(random_bytes(16)));
            audit('blog.autopilot.settings'); flash('Settings saved. To move articles that are already scheduled onto new days, use “Re-plan the schedule” on the Schedule tab.');
            go(adm_url('ai', ['tab' => 'settings']));
        }
    } catch (Throwable $ex) {
        flash($ex->getMessage(), 'bad');
    }
    go(adm_url('ai', $tab === 'schedule' ? [] : ['tab' => $tab]));
}

$per = (int) setting('ai_per_week', '6');
$counts = array_column(rows('SELECT status, COUNT(*) n FROM keywords GROUP BY status'), 'n', 'status');
$upcoming = rows("SELECT * FROM posts WHERE source = 'pack' AND status = 'published' AND published_at > ? ORDER BY published_at", [now()]);
$drafts = rows("SELECT * FROM posts WHERE source = 'pack' AND status = 'draft' ORDER BY id");
$recent = rows("SELECT * FROM posts WHERE source = 'pack' AND status = 'published' AND published_at <= ? ORDER BY published_at DESC LIMIT 12", [now()]);
$days = pack_queue_days();
adm_head('Blog autopilot', 'ai');
adm_top('Blog autopilot', '<form method="post" style="display:inline">' . csrf_field() . '<input type="hidden" name="act" value="check"><button class="btn line">Check for new articles</button></form>', 'New articles arrive every week and publish on their own, one a day.');
echo '<div class="kpis">'
    . '<div class="kpi"><b>' . ai_week_count() . ' / ' . $per . '</b><span>Published this week</span></div>'
    . '<div class="kpi' . (!$upcoming ? ' hot' : '') . '"><b>' . count($upcoming) . '</b><span>Scheduled' . ($days ? ', covering ' . $days . ' days' : '') . '</span></div>'
    . '<div class="kpi"><b>' . (int) ($counts['done'] ?? 0) . '</b><span>Keywords written</span></div>'
    . '<div class="kpi"><b>' . (int) ($counts['queued'] ?? 0) . '</b><span>Keywords waiting</span></div></div>';
if (setting('ai_enabled') !== '1') echo '<p class="note warn">Fetching new articles is switched off. Turn it on in Settings, or upload packs by hand.</p>';
elseif (setting('pack_fetched_at') === '') echo '<p class="note">New articles have not been fetched yet. Add the cron job from Settings, or press <b>Check for new articles</b>.</p>';
$tabs = ['schedule' => 'Schedule', 'keywords' => 'Keywords', 'rankings' => 'Rankings', 'settings' => 'Settings', 'log' => 'Log'];
echo '<nav class="tabs">'; foreach ($tabs as $k => $l) echo '<a href="' . adm_url('ai', $k === 'schedule' ? [] : ['tab' => $k]) . '"' . ($tab === $k ? ' class="on"' : '') . '>' . e($l) . '</a>'; echo '</nav>';

if ($tab === 'schedule') {
    $row = function (array $p, string $when, bool $future): string {
        $acts = $future ? '<form method="post" style="display:inline">' . csrf_field() . '<input type="hidden" name="act" value="now"><input type="hidden" name="id" value="' . $p['id'] . '"><button class="btn line sm">Publish now</button></form> <form method="post" style="display:inline">' . csrf_field() . '<input type="hidden" name="act" value="hold"><input type="hidden" name="id" value="' . $p['id'] . '"><button class="btn line sm">Hold</button></form>' : '';
        return '<tr><td style="white-space:nowrap">' . $when . '</td><td><a class="row-link" href="' . adm_url('post', ['id' => $p['id']]) . '">' . e($p['title']) . '</a><br><span class="muted small">' . e($p['category']) . '</span></td><td class="hide-sm"><a class="small" href="/blog/' . e($p['slug']) . '" target="_blank" rel="noopener">' . ($future || $p['status'] !== 'published' ? 'Preview' : 'View') . '</a></td><td style="white-space:nowrap">' . $acts . '</td></tr>';
    };
    echo '<div class="card"><div style="display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap"><h2 style="margin:0">Coming up</h2>' . ($upcoming ? '<form method="post">' . csrf_field() . '<input type="hidden" name="act" value="reschedule"><button class="btn line sm">Re-plan the schedule</button></form>' : '') . '</div>';
    if ($upcoming) { echo '<div class="tbl-wrap" style="margin-top:12px"><table class="tbl"><tbody>'; foreach ($upcoming as $p) echo $row($p, date('D d M, h:i A', strtotime((string) $p['published_at'])), true); echo '</tbody></table></div>'; }
    else echo '<p class="muted">Nothing scheduled. The next weekly pack will fill this up.</p>';
    echo '</div>';
    if ($drafts) { echo '<div class="card"><h2>Waiting for your review</h2><p class="muted small">Review mode is on: open each one, read it, then set it to Published.</p><div class="tbl-wrap"><table class="tbl"><tbody>'; foreach ($drafts as $p) echo $row($p, 'Draft', false); echo '</tbody></table></div></div>'; }
    if ($recent) { echo '<div class="card"><h2>Recently published</h2><div class="tbl-wrap"><table class="tbl"><tbody>'; foreach ($recent as $p) echo $row($p, date('D d M', strtotime((string) $p['published_at'])), false); echo '</tbody></table></div></div>'; }
    echo '<form class="card form" method="post" enctype="multipart/form-data">' . csrf_field() . '<input type="hidden" name="act" value="upload"><h2 style="margin:0">Add a pack by hand</h2><p class="muted small" style="margin:0">Have an article pack file (.json)? Upload it here. Its articles join the schedule the same way.</p><input type="file" name="pack" accept=".json,application/json" required><button class="btn line sm" style="justify-self:start">Upload pack</button></form>';
}

if ($tab === 'keywords') {
    $st = get('status');
    $w = '1=1'; $a = [];
    if (isset(KW_STATUS[$st])) { $w .= ' AND k.status = ?'; $a[] = $st; }
    $list = rows("SELECT k.*, p.title AS post_title FROM keywords k LEFT JOIN posts p ON p.id = k.post_id WHERE $w ORDER BY CASE k.status WHEN 'queued' THEN 0 WHEN 'done' THEN 1 ELSE 2 END, k.week, k.priority, k.id LIMIT 500", $a);
    echo '<p class="muted small">The research plan. Each week the next 6 waiting keywords are written as articles.</p>';
    echo '<div class="filters">'; foreach (['' => 'All'] + KW_STATUS as $k => $l) echo '<a class="btn ' . ($st === $k ? 'navy' : 'line') . ' sm" href="' . adm_url('ai', array_filter(['tab' => 'keywords', 'status' => $k])) . '">' . e($l) . ($k ? ' ' . (int) ($counts[$k] ?? 0) : '') . '</a>'; echo '</div>';
    echo '<div class="tbl-wrap"><table class="tbl"><thead><tr><th>Wk</th><th>Keyword</th><th>Status</th><th class="hide-sm">Google position</th><th></th></tr></thead><tbody>';
    foreach ($list as $k) {
        $acts = $k['status'] === 'queued' ? '<form method="post" style="display:inline">' . csrf_field() . '<input type="hidden" name="act" value="skip"><input type="hidden" name="id" value="' . $k['id'] . '"><button class="btn line sm">Skip</button></form>'
            : ($k['status'] === 'skipped' ? '<form method="post" style="display:inline">' . csrf_field() . '<input type="hidden" name="act" value="requeue"><input type="hidden" name="id" value="' . $k['id'] . '"><button class="btn line sm">Back to plan</button></form>' : '');
        $post = $k['post_id'] ? '<br><a class="small" href="' . adm_url('post', ['id' => $k['post_id']]) . '">' . e(mb_strimwidth((string) $k['post_title'], 0, 70, '…')) . '</a>' : '<br><span class="muted small">' . e($k['title']) . '</span>';
        echo '<tr><td>' . ((int) $k['week'] ?: '—') . '</td><td><b>' . e($k['keyword']) . '</b>' . ($k['language'] === 'hi' ? ' <span class="bdg">हिंदी</span>' : '') . $post . '</td>'
            . '<td>' . bdg(KW_BADGE[$k['status']] ?? 'lost', KW_STATUS[$k['status']] ?? ucfirst($k['status'])) . '</td>'
            . '<td class="hide-sm">' . ($k['position'] !== null ? '<b>' . e(number_format((float) $k['position'], 1)) . '</b>' : '<span class="muted">—</span>') . '</td><td>' . $acts . '</td></tr>';
    }
    if (!$list) echo '<tr><td colspan="5" class="empty">No keywords here.</td></tr>';
    echo '</tbody></table></div>';
    $cl = ''; foreach (CLUSTERS as $k => $l) $cl .= '<option value="' . $k . '">' . e($l) . '</option>';
    echo '<div class="g2" style="margin-top:18px"><form class="card form" method="post">' . csrf_field() . '<input type="hidden" name="act" value="add"><h2 style="margin:0">Add a keyword</h2>'
        . '<label>What people search<input name="keyword" required maxlength="190" placeholder="lithium battery for e rickshaw"></label><label>Article idea (optional)<input name="title" maxlength="255"></label>'
        . '<div class="g3"><label>Topic<select name="cluster">' . $cl . '</select></label><label>Language<select name="language"><option value="en">English</option><option value="hi">Hindi</option></select></label><label>Priority<select name="priority"><option value="1">1 · first</option><option value="2" selected>2</option><option value="3">3 · later</option></select></label></div>'
        . '<div class="g2"><label>Search type<select name="intent"><option value="informational">Question / guide</option><option value="commercial">Buying / price</option><option value="local">Local</option></select></label><label>Link to page<input name="target_page" placeholder="/products/3-wheeler"></label></div>'
        . '<button class="btn navy sm" style="justify-self:start">Add keyword</button></form>'
        . '<div class="card"><h2>Research plan</h2><p class="muted small">The 60 researched keywords are loaded on install. Keywords you add here are kept on your website; also send them to whoever writes the weekly pack so they are included.</p><form method="post">' . csrf_field() . '<input type="hidden" name="act" value="reseed"><button class="btn line sm">Add back the research plan</button></form></div></div>';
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
        echo '<div class="card" style="margin-top:18px"><h2>Other searches you already appear for</h2><p class="muted small">From your last Search Console import. Add the promising ones as keywords.</p><div class="tbl-wrap"><table class="tbl"><thead><tr><th>Search</th><th>Position</th><th>Impressions</th><th></th></tr></thead><tbody>';
        foreach ($ideas as $i) echo '<tr><td>' . e($i['q']) . '</td><td>' . e(number_format((float) $i['pos'], 1)) . '</td><td>' . (int) $i['impr'] . '</td><td><form method="post">' . csrf_field() . '<input type="hidden" name="act" value="add"><input type="hidden" name="keyword" value="' . e($i['q']) . '"><input type="hidden" name="priority" value="1"><button class="btn line sm">Add keyword</button></form></td></tr>';
        echo '</tbody></table></div></div>';
    }
}

if ($tab === 'settings') {
    if (!can('settings')) { echo '<p class="note">Only an administrator can change these settings.</p>'; adm_foot(); exit; }
    $sel = array_map('intval', explode(',', setting('ai_days', '1,2,3,4,5,6')));
    $dn = [1 => 'Mon', 2 => 'Tue', 3 => 'Wed', 4 => 'Thu', 5 => 'Fri', 6 => 'Sat', 7 => 'Sun'];
    $dc = ''; foreach ($dn as $n => $l) $dc .= '<label class="check"><input type="checkbox" name="ai_days[]" value="' . $n . '"' . (in_array($n, $sel, true) ? ' checked' : '') . '> ' . $l . '</label>';
    $cronUrl = base_url() . '/api/cron.php?key=' . setting('cron_key');
    echo '<form class="split" method="post">' . csrf_field() . '<input type="hidden" name="act" value="settings"><div>'
        . '<div class="card form"><h2 style="margin:0">Publishing</h2>'
        . '<div class="g2"><label>Articles per week<input type="number" name="ai_per_week" min="1" max="14" value="' . (int) setting('ai_per_week', '6') . '"></label><label>Most per day<input type="number" name="ai_per_day" min="1" max="3" value="' . (int) setting('ai_per_day', '1') . '"></label><label>Publish time (hour, 0–23)<input type="number" name="ai_hour" min="0" max="23" value="' . (int) setting('ai_hour', '10') . '"></label></div>'
        . '<div><span class="lbl">Publishing days (one article per day)</span><div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:8px">' . $dc . '</div></div>'
        . '<fieldset><legend>When new articles arrive</legend>'
        . '<label class="check"><input type="radio" name="ai_publish" value="auto"' . (setting('ai_publish', 'auto') !== 'review' ? ' checked' : '') . '> <span><b>Schedule them</b><br><span class="muted small">Each article gets the next free day and goes live on its own. Preview, edit, hold or publish early from the Schedule tab.</span></span></label>'
        . '<label class="check"><input type="radio" name="ai_publish" value="review"' . (setting('ai_publish') === 'review' ? ' checked' : '') . '> <span><b>Save as drafts for review</b><br><span class="muted small">Nothing goes live until you publish it yourself.</span></span></label></fieldset>'
        . '<button class="btn" type="submit" style="justify-self:start">Save settings</button></div></div>'
        . '<div><div class="card form"><h2 style="margin:0">Where new articles come from</h2>'
        . '<label class="check"><input type="checkbox" name="ai_enabled" value="1"' . (setting('ai_enabled') === '1' ? ' checked' : '') . '> Fetch new packs automatically</label>'
        . '<label>Article source<input name="pack_source" value="' . e(setting('pack_source', PACK_DEFAULT_SOURCE)) . '"><small>The <code>articles/index.json</code> file in your GitHub repository. Checked every 6 hours.</small></label></div>'
        . '<div class="card"><h2>Run it on a schedule</h2><p class="small">In cPanel open <b>Cron Jobs</b>, choose <b>Once Per Hour</b>, and use this command:</p><p><code style="display:block;white-space:pre-wrap;word-break:break-all">php ' . e(LPX_DIR) . '/cron.php</code></p>'
        . '<p class="small">No cron on your hosting? Ask any free cron service to open this address every hour (keep it private):</p><p><code style="display:block;white-space:pre-wrap;word-break:break-all">' . e($cronUrl) . '</code></p>'
        . '<p class="small muted">Scheduled articles go live at their time even without cron. Cron fetches new packs and sends the “published today” email.</p>'
        . '<label class="check small"><input type="checkbox" name="new_cron_key" value="1"> Make a new secret address</label></div></div></form>';
}

if ($tab === 'log') {
    $list = rows('SELECT * FROM ai_runs ORDER BY id DESC LIMIT 200');
    echo '<div class="tbl-wrap"><table class="tbl"><thead><tr><th>When</th><th>Result</th><th class="hide-sm">From</th></tr></thead><tbody>';
    foreach ($list as $r) echo '<tr><td title="' . e(fmt_date($r['created_at'])) . '">' . ago($r['created_at']) . '</td><td>' . bdg($r['status'] === 'ok' ? 'won' : 'new', $r['status'] === 'ok' ? 'OK' : 'Error') . ' <span class="small">' . e($r['message']) . '</span>' . ($r['post_id'] ? ' · <a class="small" href="' . adm_url('post', ['id' => $r['post_id']]) . '">open</a>' : '') . '</td><td class="hide-sm">' . e($r['trigger_by']) . '</td></tr>';
    if (!$list) echo '<tr><td colspan="3" class="empty">Nothing yet.</td></tr>';
    echo '</tbody></table></div>';
}
adm_foot();

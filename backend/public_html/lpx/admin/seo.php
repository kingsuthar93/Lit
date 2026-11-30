<?php
declare(strict_types=1);

function seo_issues(array $s): array
{
    $i = [];
    $tl = mb_strlen($s['title']); $dl = mb_strlen($s['description']);
    if ($tl === 0) $i[] = 'No title'; elseif ($tl > 65) $i[] = 'Title too long (' . $tl . ')'; elseif ($tl < 25) $i[] = 'Title short';
    if ($dl === 0) $i[] = 'No description'; elseif ($dl > 165) $i[] = 'Description too long (' . $dl . ')'; elseif ($dl < 70) $i[] = 'Description short';
    if ($s['noindex']) $i[] = 'Hidden from Google';
    return $i;
}

/* ---------- redirects ---------- */
if ($p === 'redirects') {
    if (is_post()) {
        if (post('act') === 'add') {
            $from = '/' . trim(preg_replace('~^https?://[^/]+~', '', post('from')), '/');
            $to = post('to'); $code = post('code') === '302' ? 302 : 301;
            if (!preg_match('~^https?://~', $to)) $to = '/' . ltrim(preg_replace('~^https?://[^/]+~', '', $to), '/');
            if ($from === '/' || $from === $to) flash('Enter an old address (not the home page) and a different new address.', 'bad');
            elseif (row('SELECT id FROM redirects WHERE from_path = ?', [$from])) flash('A redirect from ' . $from . ' already exists.', 'bad');
            elseif (row('SELECT id FROM seo_pages WHERE path = ?', [$from])) flash($from . ' is a live page. Redirecting it would hide that page.', 'bad');
            else { insert('redirects', ['from_path' => mb_substr($from, 0, 190), 'to_path' => mb_substr($to, 0, 255), 'code' => $code, 'hits' => 0, 'created_at' => now()]); audit('redirect.add', "$from → $to"); flash('Redirect added: ' . $from . ' → ' . $to); }
        } elseif (post('act') === 'del') {
            $r = row('SELECT * FROM redirects WHERE id = ?', [(int) post('id')]);
            if ($r) { q('DELETE FROM redirects WHERE id = ?', [$r['id']]); audit('redirect.delete', $r['from_path']); flash('Redirect removed.'); }
        }
        go(adm_url('redirects'));
    }
    $list = rows('SELECT * FROM redirects ORDER BY id DESC');
    adm_head('Redirects', 'redirects');
    adm_top('Redirects', '', 'Send visitors and Google from old or mistyped addresses to the right page, so links never break.');
    echo '<form class="card form" method="post">' . csrf_field() . '<input type="hidden" name="act" value="add"><div class="g3" style="grid-template-columns:1fr 1fr 140px auto;align-items:end">'
        . '<label>Old address<input name="from" required placeholder="/old-page"></label><label>New address<input name="to" required placeholder="/products/3-wheeler"></label>'
        . '<label>Type<select name="code"><option value="301">Permanent (301)</option><option value="302">Temporary (302)</option></select></label><button class="btn" type="submit">Add</button></div></form>';
    echo '<div class="tbl-wrap"><table class="tbl"><thead><tr><th>From</th><th>To</th><th class="hide-sm">Type</th><th>Visits</th><th></th></tr></thead><tbody>';
    foreach ($list as $r) echo '<tr><td><a href="' . e($r['from_path']) . '" target="_blank" rel="noopener">' . e($r['from_path']) . '</a></td><td>' . e($r['to_path']) . '</td><td class="hide-sm">' . (int) $r['code'] . '</td><td>' . (int) $r['hits'] . '</td><td><form method="post" onsubmit="return confirm(\'Remove this redirect?\')">' . csrf_field() . '<input type="hidden" name="act" value="del"><input type="hidden" name="id" value="' . $r['id'] . '"><button class="btn danger sm">Remove</button></form></td></tr>';
    if (!$list) echo '<tr><td colspan="5" class="empty">No redirects.</td></tr>';
    echo '</tbody></table></div>';
    adm_foot(); exit;
}

/* ---------- one page ---------- */
if ($p === 'seo_page') {
    $id = (int) get('id');
    $s = row('SELECT * FROM seo_pages WHERE id = ?', [$id]);
    if (!$s) go(adm_url('seo'));
    if (is_post()) {
        $d = ['title' => mb_substr(post('title'), 0, 255), 'description' => mb_substr(post('description'), 0, 300), 'noindex' => isset($_POST['noindex']) ? 1 : 0, 'in_sitemap' => isset($_POST['in_sitemap']) ? 1 : 0, 'updated_at' => now()];
        try { if ($img = handle_upload('og', 'share')) $d['og_image'] = $img; } catch (RuntimeException $ex) { flash($ex->getMessage(), 'bad'); }
        if (isset($_POST['remove_og'])) $d['og_image'] = '';
        update('seo_pages', $d, $id); clear_cache();
        audit('seo.save', $s['path']); flash('Saved. Search engines will see the change the next time they visit the page.');
        go(adm_url('seo_page', ['id' => $id]));
    }
    adm_head('SEO · ' . $s['path'], 'seo');
    adm_top('SEO for <code>' . e($s['path']) . '</code>', '<a class="btn line" href="' . e($s['path']) . '" target="_blank" rel="noopener">' . ico('ext') . 'Open page</a><a class="btn line" href="https://search.google.com/test/rich-results?url=' . rawurlencode(base_url() . $s['path']) . '" target="_blank" rel="noopener">Test in Google</a>', 'Designed page file: ' . e($s['file']));
    $iss = seo_issues($s);
    if ($iss) echo '<p class="note warn">To improve: ' . e(implode(' · ', $iss)) . '</p>';
    echo '<form class="split" method="post" enctype="multipart/form-data">' . csrf_field() . '<div class="card form">'
        . '<div class="serp" aria-hidden="true"><div class="u">' . e(preg_replace('~^https?://~', '', base_url()) . $s['path']) . '</div><div class="t" id="sTitle"></div><div class="d" id="sDesc"></div></div>'
        . '<label>Page title <span class="count" data-for="title" data-max="60"></span><input name="title" value="' . e($s['title']) . '" maxlength="255"><small>About 50–60 characters. Put the main search phrase first, brand last: “51.2V E-Rickshaw Battery | Litpax”.</small></label>'
        . '<label>Meta description <span class="count" data-for="description" data-max="155"></span><textarea name="description" rows="3" maxlength="300">' . e($s['description']) . '</textarea><small>About 120–155 characters. Say what the page offers and give a reason to click.</small></label>'
        . '<label class="check"><input type="checkbox" name="in_sitemap" value="1"' . ($s['in_sitemap'] ? ' checked' : '') . '> Include in sitemap.xml</label>'
        . '<label class="check"><input type="checkbox" name="noindex" value="1"' . ($s['noindex'] ? ' checked' : '') . '> Hide this page from Google (noindex)</label>'
        . '</div><div class="card form"><label>Share image<input type="file" name="og" accept="image/jpeg,image/png,image/webp" data-preview="ogi"><small>Shown when the link is shared on WhatsApp, Facebook or LinkedIn. 1200 × 630 px.</small></label>'
        . '<img id="ogi" class="img-prev" style="aspect-ratio:1200/630" src="' . e($s['og_image']) . '" alt=""' . ($s['og_image'] ? '' : ' hidden') . '>'
        . ($s['og_image'] ? '<label class="check"><input type="checkbox" name="remove_og" value="1"> Use the default share image</label>' : '')
        . '<button class="btn" type="submit">Save</button></div></form>';
    adm_foot(); exit;
}

/* ---------- list + tools ---------- */
if (is_post()) {
    if (post('act') === 'robots') { set_setting('robots_txt', mb_substr(str_replace("\r", '', (string) ($_POST['robots'] ?? '')), 0, 5000)); audit('seo.robots'); flash('robots.txt saved.'); }
    if (post('act') === 'cache') { clear_cache(); flash('Page cache cleared.'); }
    if (post('act') === 'addpage') {
        $file = basename(post('file')); $path = '/' . trim(post('path'), '/');
        if (!is_file(LPX_ROOT . '/site/' . $file) || !preg_match('/\.html$/', $file)) flash('Choose a page file.', 'bad');
        elseif (row('SELECT id FROM seo_pages WHERE path = ?', [$path])) flash('That address is already used.', 'bad');
        else {
            $h = (string) file_get_contents(LPX_ROOT . '/site/' . $file, false, null, 0, 400000);
            preg_match('~<title>(.*?)</title>~s', $h, $t); preg_match('~<meta name="description" content="([^"]*)"~', $h, $dd);
            q('DELETE FROM redirects WHERE from_path = ?', [$path]);
            insert('seo_pages', ['path' => $path, 'file' => $file, 'title' => html_entity_decode($t[1] ?? ''), 'description' => html_entity_decode($dd[1] ?? ''), 'og_image' => '', 'noindex' => 0, 'in_sitemap' => 1, 'updated_at' => now()]);
            audit('seo.addpage', "$path ← $file"); flash('Page published at ' . $path);
        }
    }
    go(adm_url('seo'));
}
$list = rows('SELECT * FROM seo_pages ORDER BY id');
$only = get('issues') === '1';
adm_head('SEO & pages', 'seo');
adm_top('SEO & pages', '<a class="btn line" href="/sitemap.xml" target="_blank" rel="noopener">sitemap.xml</a><a class="btn line" href="/robots.txt" target="_blank" rel="noopener">robots.txt</a>', 'Titles and descriptions Google shows for each page. Blog posts have their own SEO fields.');
echo '<nav class="tabs"><a href="' . adm_url('seo') . '"' . (!$only ? ' class="on"' : '') . '>All pages <b>' . count($list) . '</b></a><a href="' . adm_url('seo', ['issues' => 1]) . '"' . ($only ? ' class="on"' : '') . '>Needs attention <b>' . count(array_filter($list, fn($s) => seo_issues($s))) . '</b></a></nav>';
echo '<div class="tbl-wrap"><table class="tbl"><thead><tr><th>Page</th><th>Title shown in Google</th><th class="hide-sm">Description</th><th>Check</th></tr></thead><tbody>';
foreach ($list as $s) {
    $iss = seo_issues($s);
    if ($only && !$iss) continue;
    echo '<tr><td><a class="row-link" href="' . adm_url('seo_page', ['id' => $s['id']]) . '">' . e($s['path']) . '</a></td><td>' . e(mb_strimwidth($s['title'], 0, 70, '…')) . '</td><td class="hide-sm small muted">' . e(mb_strimwidth($s['description'], 0, 90, '…')) . '</td><td>' . ($iss ? '<span class="bdg quoted" title="' . e(implode(', ', $iss)) . '">' . e($iss[0]) . (count($iss) > 1 ? ' +' . (count($iss) - 1) : '') . '</span>' : bdg('won', 'Good')) . '</td></tr>';
}
echo '</tbody></table></div>';

$used = array_column($list, 'file');
$free = array_values(array_filter(array_map('basename', glob(LPX_ROOT . '/site/*.html') ?: []), fn($f) => !in_array($f, $used, true)));
echo '<div class="g2" style="margin-top:18px">';
echo '<form class="card form" method="post">' . csrf_field() . '<input type="hidden" name="act" value="robots"><h2 style="margin:0">robots.txt</h2><textarea name="robots" rows="7" style="font-family:monospace;font-size:13px">' . e(setting('robots_txt')) . '</textarea><small class="muted">The sitemap line is added automatically.</small><button class="btn navy sm" type="submit" style="justify-self:start">Save robots.txt</button></form>';
echo '<div><form class="card form" method="post">' . csrf_field() . '<input type="hidden" name="act" value="addpage"><h2 style="margin:0">Publish a new designed page</h2>';
if ($free) {
    $opt = ''; foreach ($free as $f) $opt .= '<option>' . e($f) . '</option>';
    echo '<p class="muted small" style="margin:0">Upload the new .html file into <code>site/</code>, then give it an address here.</p><label>Page file<select name="file">' . $opt . '</select></label><label>Address<input name="path" required placeholder="/products/solar"></label><button class="btn navy sm" style="justify-self:start">Publish page</button>';
} else echo '<p class="muted small" style="margin:0">When your developer uploads a new page file into the <code>site/</code> folder, it appears here so you can give it an address.</p>';
echo '</form><form class="card" method="post">' . csrf_field() . '<input type="hidden" name="act" value="cache"><p class="muted small" style="margin-top:0">Catalogue not showing a change? Clear the saved copy.</p><button class="btn line sm">Clear page cache</button></form></div></div>';
adm_foot();

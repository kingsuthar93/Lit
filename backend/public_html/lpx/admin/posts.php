<?php
declare(strict_types=1);
require_once LPX_DIR . '/render.php';
$u = current_user();

if ($p === 'post' && get('upload') === '1' && is_post()) {
    header('Content-Type: application/json');
    try { $url = handle_upload('file', 'blog'); echo json_encode(['ok' => (bool) $url, 'url' => $url]); }
    catch (RuntimeException $ex) { http_response_code(422); echo json_encode(['ok' => false, 'error' => $ex->getMessage()]); }
    exit;
}

if ($p === 'post') {
    $id = (int) get('id');
    $r = $id ? row('SELECT * FROM posts WHERE id = ?', [$id]) : null;
    if ($id && !$r) { flash('Post not found.', 'bad'); go(adm_url('posts')); }
    $err = '';
    if (is_post()) {
        if (post('act') === 'delete' && $r) {
            q('DELETE FROM posts WHERE id = ?', [$id]); audit('post.delete', $r['title']); flash('Post deleted.'); go(adm_url('posts'));
        }
        $status = post('status') === 'published' ? 'published' : 'draft';
        $when = post('published_at');
        $pub = $status === 'published' ? (preg_match('/^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}$/', $when) ? str_replace('T', ' ', $when) . ':00' : ($r['published_at'] ?? null ?: now())) : ($r['published_at'] ?? null);
        $d = [
            'title' => mb_substr(post('title'), 0, 255), 'excerpt' => mb_substr(post('excerpt'), 0, 400),
            'body' => lpx_safe_html((string) ($_POST['body'] ?? '')), 'category' => mb_substr(post('category'), 0, 80), 'status' => $status,
            'seo_title' => mb_substr(post('seo_title'), 0, 255), 'seo_desc' => mb_substr(post('seo_desc'), 0, 255), 'published_at' => $pub, 'updated_at' => now(),
        ];
        if ($d['title'] === '') $err = 'A title is required.';
        else {
            try { if ($img = handle_upload('cover', 'blog')) $d['cover'] = $img; } catch (RuntimeException $ex) { $err = $ex->getMessage(); }
            if (!$err && isset($_POST['remove_cover'])) $d['cover'] = '';
            if (!$err) {
                $base = slugify(post('slug') ?: $d['title']); $slug = $base; $i = 2;
                while (row('SELECT id FROM posts WHERE slug = ? AND id <> ?', [$slug, $id])) $slug = $base . '-' . $i++;
                $d['slug'] = $slug;
                if ($r) update('posts', $d, $id);
                else $id = insert('posts', $d + ['cover' => $d['cover'] ?? '', 'author_id' => $u['id'], 'created_at' => now()]);
                audit('post.save', $d['title'] . ' · ' . $status);
                flash($status === 'published' ? 'Published. It is live at /blog/' . $slug . (strtotime((string) $pub) > time() ? ' from ' . fmt_date($pub) : '') . '.' : 'Draft saved.');
                go(adm_url('post', ['id' => $id]));
            }
        }
        $r = array_merge($r ?? ['cover' => '', 'slug' => ''], $d);
    }
    $r = $r ?? ['title' => '', 'slug' => '', 'excerpt' => '', 'body' => '', 'cover' => '', 'category' => 'Guides', 'status' => 'draft', 'seo_title' => '', 'seo_desc' => '', 'published_at' => null];
    $cats = array_column(rows("SELECT DISTINCT category FROM posts WHERE category <> '' ORDER BY category"), 'category');
    adm_head($id ? $r['title'] : 'New post', 'posts');
    $live = $id && $r['status'] === 'published';
    adm_top($id ? e(mb_strimwidth($r['title'], 0, 70, '…')) . ' ' . bdg($r['status']) : 'New blog post', $id ? '<a class="btn line" href="/blog/' . e($r['slug']) . '" target="_blank" rel="noopener">' . ico('ext') . ($live ? 'View' : 'Preview') . '</a>' : '');
    if ($err) echo '<p class="note bad">' . e($err) . '</p>';
    $dl = ''; foreach (array_unique(array_merge(['Guides', 'News', 'Comparisons', 'Case studies'], $cats)) as $c) $dl .= '<option value="' . e($c) . '">';
    $pubVal = $r['published_at'] ? date('Y-m-d\TH:i', strtotime((string) $r['published_at'])) : '';
    echo '<form class="split" method="post" enctype="multipart/form-data" id="postForm">' . csrf_field() . '<div>'
        . '<div class="card form"><label>Title *<input name="title" id="pTitle" value="' . e($r['title']) . '" required maxlength="255" placeholder="51.2V or 60V: which e-rickshaw battery do I need?"></label>'
        . '<label>Short summary<textarea name="excerpt" rows="2" maxlength="400" placeholder="One or two sentences shown on the blog list">' . e($r['excerpt']) . '</textarea></label>'
        . '<div><span class="lbl">Article</span><div class="ed-bar" role="toolbar" aria-label="Formatting">'
        . '<button type="button" data-cmd="formatBlock" data-v="h2">H2</button><button type="button" data-cmd="formatBlock" data-v="h3">H3</button><button type="button" data-cmd="formatBlock" data-v="p">¶</button>'
        . '<button type="button" data-cmd="bold"><b>B</b></button><button type="button" data-cmd="italic"><i>I</i></button>'
        . '<button type="button" data-cmd="insertUnorderedList">• List</button><button type="button" data-cmd="insertOrderedList">1. List</button><button type="button" data-cmd="formatBlock" data-v="blockquote">❝ Quote</button>'
        . '<button type="button" data-cmd="link">Link</button><button type="button" data-cmd="unlink">Unlink</button><button type="button" data-cmd="image">Image</button><button type="button" data-cmd="removeFormat">Clear</button></div>'
        . '<div class="ed" id="ed" contenteditable="true" data-upload="' . e(adm_url('post', ['upload' => 1])) . '" data-csrf="' . e(csrf_token()) . '">' . lpx_safe_html((string) $r['body']) . '</div><textarea name="body" id="edBody" hidden></textarea>'
        . '<p class="muted small">Write in short paragraphs with H2 headings. Paste from Word or Google Docs works; formatting is cleaned on save.</p></div></div>'
        . '<div class="card form"><h2 style="margin:0">Search engine listing</h2>'
        . '<div class="serp" aria-hidden="true"><div class="u">' . e(preg_replace('~^https?://~', '', base_url())) . '/blog/<span id="sSlug">' . e($r['slug'] ?: 'your-post') . '</span></div><div class="t" id="sTitle"></div><div class="d" id="sDesc"></div></div>'
        . '<label>SEO title <span class="count" data-for="seo_title" data-max="60"></span><input name="seo_title" maxlength="255" value="' . e($r['seo_title']) . '" placeholder="Leave empty to use the post title"></label>'
        . '<label>Meta description <span class="count" data-for="seo_desc" data-max="155"></span><textarea name="seo_desc" rows="2" maxlength="255" placeholder="Leave empty to use the summary">' . e($r['seo_desc']) . '</textarea></label>'
        . '<label>Web address<input name="slug" value="' . e($r['slug']) . '" placeholder="made from the title"><small>Lower-case words joined by hyphens. Changing it later breaks old links, so add a redirect if you do.</small></label></div>'
        . '</div><div>'
        . '<div class="card form"><label>Status<select name="status"><option value="draft">Draft (hidden)</option><option value="published"' . ($r['status'] === 'published' ? ' selected' : '') . '>Published</option></select></label>'
        . '<label>Publish date<input type="datetime-local" name="published_at" value="' . e($pubVal) . '"><small>Set a future date to schedule.</small></label>'
        . '<label>Category<input name="category" list="pcats" value="' . e($r['category']) . '" maxlength="80"><datalist id="pcats">' . $dl . '</datalist></label>'
        . '<button class="btn" type="submit">Save</button></div>'
        . '<div class="card form"><label>Cover image<input type="file" name="cover" accept="image/jpeg,image/png,image/webp" data-preview="pcov"><small>1600 × 900 px works best. Also used when shared on WhatsApp and Facebook.</small></label>'
        . '<img id="pcov" class="img-prev" src="' . e($r['cover']) . '" alt=""' . ($r['cover'] ? '' : ' hidden') . '>'
        . ($r['cover'] ? '<label class="check"><input type="checkbox" name="remove_cover" value="1"> Remove cover</label>' : '') . '</div></div></form>';
    if ($id) echo '<form method="post" onsubmit="return confirm(\'Delete this post permanently?\')">' . csrf_field() . '<input type="hidden" name="act" value="delete"><button class="btn danger sm">Delete post</button></form>';
    adm_foot(); exit;
}

$st = get('status');
$w = '1=1'; $a = [];
if (in_array($st, ['draft', 'published'], true)) { $w .= ' AND status = ?'; $a[] = $st; }
if ($q = get('q')) { $w .= ' AND (title LIKE ? OR excerpt LIKE ?)'; array_push($a, "%$q%", "%$q%"); }
$list = rows("SELECT * FROM posts WHERE $w ORDER BY COALESCE(published_at, created_at) DESC LIMIT 300", $a);
$counts = array_column(rows('SELECT status, COUNT(*) n FROM posts GROUP BY status'), 'n', 'status');
adm_head('Blog', 'posts');
adm_top('Blog', '<a class="btn line" href="/blog" target="_blank" rel="noopener">' . ico('ext') . 'View blog</a><a class="btn" href="' . adm_url('post') . '">' . ico('plus') . 'New post</a>', 'Helpful articles bring visitors from Google. Aim for one a week.');
echo '<nav class="tabs"><a href="' . adm_url('posts') . '"' . ($st === '' ? ' class="on"' : '') . '>All <b>' . array_sum($counts) . '</b></a><a href="' . adm_url('posts', ['status' => 'published']) . '"' . ($st === 'published' ? ' class="on"' : '') . '>Published <b>' . ($counts['published'] ?? 0) . '</b></a><a href="' . adm_url('posts', ['status' => 'draft']) . '"' . ($st === 'draft' ? ' class="on"' : '') . '>Drafts <b>' . ($counts['draft'] ?? 0) . '</b></a></nav>';
if (!$list) echo '<div class="tbl-wrap"><p class="empty">No posts yet. <a href="' . adm_url('post') . '">Write the first one</a>.</p></div>';
else {
    echo '<div class="tbl-wrap"><table class="tbl"><thead><tr><th></th><th>Title</th><th class="hide-sm">Category</th><th>Status</th><th class="hide-sm">Date</th></tr></thead><tbody>';
    foreach ($list as $r) {
        $sched = $r['status'] === 'published' && strtotime((string) $r['published_at']) > time();
        echo '<tr><td>' . ($r['cover'] ? '<img class="thumb" src="' . e($r['cover']) . '" alt="" loading="lazy">' : '') . '</td><td><a class="row-link" href="' . adm_url('post', ['id' => $r['id']]) . '">' . e($r['title']) . '</a>' . (in_array($r['source'] ?? '', ['ai', 'pack'], true) ? ' <span class="bdg">Auto</span>' : '') . '<br><span class="muted small">/blog/' . e($r['slug']) . '</span></td><td class="hide-sm">' . e($r['category']) . '</td><td>' . ($sched ? bdg('quoted', 'Scheduled') : bdg($r['status'])) . '</td><td class="hide-sm">' . fmt_date($r['published_at'] ?: $r['created_at'], 'd M Y') . '</td></tr>';
    }
    echo '</tbody></table></div>';
}
adm_foot();

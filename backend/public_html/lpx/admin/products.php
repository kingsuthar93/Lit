<?php
declare(strict_types=1);
$cats = rows('SELECT * FROM categories ORDER BY sort, id');
$catName = array_column($cats, 'name', 'id');

function unique_slug(string $table, string $slug, int $id): string
{
    $base = slugify($slug); $s = $base; $i = 2;
    while (row("SELECT id FROM $table WHERE slug = ? AND id <> ?", [$s, $id])) $s = $base . '-' . $i++;
    return $s;
}

/* ---------- categories ---------- */
if ($p === 'categories') {
    adm_head('Categories', 'categories');
    adm_top('Categories', '<a class="btn" href="' . adm_url('category') . '">' . ico('plus') . 'Add category</a>', 'Categories group the products on the <a href="/catalogue" target="_blank">online catalogue</a>, in this order.');
    $n = array_column(rows('SELECT category_id, COUNT(*) n FROM products GROUP BY category_id'), 'n', 'category_id');
    echo '<div class="tbl-wrap"><table class="tbl"><thead><tr><th></th><th>Category</th><th class="hide-sm">Range page</th><th>Products</th><th>Order</th></tr></thead><tbody>';
    foreach ($cats as $c) echo '<tr><td>' . ($c['image'] ? '<img class="thumb" src="' . e($c['image']) . '" alt="">' : '') . '</td><td><a class="row-link" href="' . adm_url('category', ['id' => $c['id']]) . '">' . e($c['name']) . '</a><br><span class="muted small">' . e($c['subtitle']) . '</span></td><td class="hide-sm small">' . e($c['url']) . '</td><td>' . (int) ($n[$c['id']] ?? 0) . '</td><td>' . (int) $c['sort'] . '</td></tr>';
    echo '</tbody></table></div>';
    adm_foot(); exit;
}
if ($p === 'category') {
    $id = (int) get('id');
    $c = $id ? row('SELECT * FROM categories WHERE id = ?', [$id]) : null;
    if ($id && !$c) go(adm_url('categories'));
    $err = '';
    if (is_post()) {
        if (post('act') === 'delete' && $c) {
            if ((int) val('SELECT COUNT(*) FROM products WHERE category_id = ?', [$id])) { flash('Move or delete the products in this category first.', 'bad'); go(adm_url('category', ['id' => $id])); }
            q('DELETE FROM categories WHERE id = ?', [$id]); audit('category.delete', $c['name']); clear_cache(); flash('Category deleted.'); go(adm_url('categories'));
        }
        $d = ['name' => mb_substr(post('name'), 0, 120), 'subtitle' => mb_substr(post('subtitle'), 0, 190), 'description' => mb_substr(post('description'), 0, 1000), 'url' => mb_substr(post('url'), 0, 255), 'sort' => (int) post('sort', '0')];
        if ($d['name'] === '') $err = 'Name is required.';
        else {
            try { if ($img = handle_upload('image', 'categories')) $d['image'] = $img; } catch (RuntimeException $ex) { $err = $ex->getMessage(); }
            if (!$err) {
                $d['slug'] = $c ? $c['slug'] : unique_slug('categories', post('slug') ?: $d['name'], 0);
                if ($c) update('categories', $d, $id); else $id = insert('categories', $d + ['image' => $d['image'] ?? '']);
                audit('category.save', $d['name']); clear_cache(); flash('Category saved.'); go(adm_url('category', ['id' => $id]));
            }
        }
        $c = array_merge($c ?? ['image' => '', 'slug' => ''], $d);
    }
    $c = $c ?? ['name' => '', 'slug' => '', 'subtitle' => '', 'description' => '', 'url' => '', 'image' => '', 'sort' => count($cats) + 1];
    adm_head($id ? $c['name'] : 'Add category', 'categories');
    adm_top($id ? e($c['name']) : 'Add category', '<a class="btn line" href="' . adm_url('categories') . '">All categories</a>');
    if ($err) echo '<p class="note bad">' . e($err) . '</p>';
    echo '<form class="split" method="post" enctype="multipart/form-data">' . csrf_field() . '<div class="card form">'
        . '<div class="g2"><label>Name *<input name="name" value="' . e($c['name']) . '" required maxlength="120"></label><label>Short line<input name="subtitle" value="' . e($c['subtitle']) . '" maxlength="190" placeholder="Electric scooter & bike batteries"></label></div>'
        . '<label>Description<textarea name="description" rows="3" maxlength="1000">' . e($c['description']) . '</textarea></label>'
        . '<div class="g2"><label>Range page link<input name="url" value="' . e($c['url']) . '" placeholder="/products/e-mobility"></label><label>Order<input name="sort" type="number" value="' . (int) $c['sort'] . '"></label></div>'
        . ($id ? '<p class="muted small" style="margin:0">Catalogue anchor: <code>/catalogue#cat-' . e($c['slug']) . '</code></p>' : '')
        . '</div><div class="card form"><label>Header image<input type="file" name="image" accept="image/jpeg,image/png,image/webp" data-preview="cimg"><small>Wide photo, at least 1200 px. JPG, PNG or WebP, up to 6 MB.</small></label>'
        . '<img id="cimg" class="img-prev" src="' . e($c['image']) . '" alt=""' . ($c['image'] ? '' : ' hidden') . '>'
        . '<button class="btn" type="submit">Save category</button></div></form>';
    if ($id) echo '<form method="post" onsubmit="return confirm(\'Delete this category?\')">' . csrf_field() . '<input type="hidden" name="act" value="delete"><button class="btn danger sm">Delete category</button></form>';
    adm_foot(); exit;
}

/* ---------- one product ---------- */
if ($p === 'product') {
    $id = (int) get('id');
    $r = $id ? row('SELECT * FROM products WHERE id = ?', [$id]) : null;
    if ($id && !$r) { flash('Product not found.', 'bad'); go(adm_url('products')); }
    $err = '';
    if (is_post()) {
        if (post('act') === 'delete' && $r && can('settings')) {
            q('DELETE FROM products WHERE id = ?', [$id]); audit('product.delete', $r['name']); clear_cache(); flash('Product deleted.'); go(adm_url('products'));
        }
        $specs = [];
        $lab = is_array($_POST['spec_k'] ?? null) ? $_POST['spec_k'] : []; $vals = is_array($_POST['spec_v'] ?? null) ? $_POST['spec_v'] : [];
        foreach ($lab as $i => $k) {
            $k = mb_substr(trim((string) $k), 0, 60); $v = mb_substr(trim((string) ($vals[$i] ?? '')), 0, 120);
            if ($k !== '' || $v !== '') $specs[] = [$k, $v];
        }
        $cid = (int) post('category_id');
        $d = [
            'name' => mb_substr(post('name'), 0, 190), 'category_id' => isset($catName[$cid]) ? $cid : null, 'sku' => mb_substr(post('sku'), 0, 80),
            'badge' => mb_substr(post('badge'), 0, 40), 'application' => mb_substr(post('application'), 0, 255), 'url' => mb_substr(post('url'), 0, 255),
            'specs' => json_encode(array_slice($specs, 0, 20), JSON_UNESCAPED_UNICODE), 'status' => post('status') === 'hidden' ? 'hidden' : 'published',
            'sort' => (int) post('sort', '0'), 'updated_at' => now(),
        ];
        if ($d['name'] === '') $err = 'Product name is required.';
        elseif (!$d['category_id']) $err = 'Choose a category.';
        elseif ($d['url'] !== '' && !preg_match('~^(/|https?://)~', $d['url'])) $err = 'The page link should start with / (for example /products/inverter-battery-12-8v).';
        else {
            try { if ($img = handle_upload('image', 'products')) $d['image'] = $img; } catch (RuntimeException $ex) { $err = $ex->getMessage(); }
            if (!$err && isset($_POST['remove_image'])) $d['image'] = '';
            if (!$err) {
                $d['slug'] = unique_slug('products', post('slug') ?: $d['name'], $id);
                if ($r) update('products', $d, $id); else $id = insert('products', $d + ['image' => $d['image'] ?? '']);
                audit('product.save', $d['name']); clear_cache();
                flash('Product saved. The catalogue is updated.'); go(adm_url('product', ['id' => $id]));
            }
        }
        $r = array_merge($r ?? ['image' => ''], $d);
    }
    $r = $r ?? ['name' => '', 'slug' => '', 'category_id' => (int) get('cat'), 'sku' => '', 'badge' => '', 'application' => '', 'url' => '', 'image' => '', 'specs' => '[["Chemistry",""],["Capacity","Multiple Ah options"],["Warranty",""]]', 'status' => 'published', 'sort' => 0];
    $specs = json_decode((string) $r['specs'], true) ?: [];
    adm_head($id ? $r['name'] : 'Add product', 'products');
    adm_top($id ? e($r['name']) . ' ' . bdg($r['status']) : 'Add product', ($r['url'] ? '<a class="btn line" href="' . e($r['url']) . '" target="_blank" rel="noopener">' . ico('ext') . 'Product page</a>' : '') . '<a class="btn line" href="/catalogue#cat-' . e((string) val('SELECT slug FROM categories WHERE id = ?', [(int) $r['category_id']])) . '" target="_blank" rel="noopener">' . ico('ext') . 'In catalogue</a>');
    if ($err) echo '<p class="note bad">' . e($err) . '</p>';
    $catOpt = '<option value="">Choose…</option>'; foreach ($cats as $c) $catOpt .= '<option value="' . $c['id'] . '"' . ((int) $r['category_id'] === (int) $c['id'] ? ' selected' : '') . '>' . e($c['name']) . '</option>';
    $rowsHtml = ''; foreach ($specs ?: [['', '']] as $s) $rowsHtml .= '<div class="spec-row"><input name="spec_k[]" value="' . e($s[0] ?? '') . '" placeholder="Label, e.g. Capacity" aria-label="Spec label"><input name="spec_v[]" value="' . e($s[1] ?? '') . '" placeholder="Value, e.g. Multiple Ah options" aria-label="Spec value"><button type="button" class="spec-del" aria-label="Remove row">×</button></div>';
    echo '<form class="split" method="post" enctype="multipart/form-data">' . csrf_field() . '<div>'
        . '<div class="card form"><div class="g2"><label>Product name *<input name="name" value="' . e($r['name']) . '" required maxlength="190"></label><label>Category *<select name="category_id" required>' . $catOpt . '</select></label></div>'
        . '<div class="g3"><label>Model / SKU<input name="sku" value="' . e($r['sku']) . '" maxlength="80" placeholder="LITPAX-48V"></label><label>Badge on image<input name="badge" value="' . e($r['badge']) . '" maxlength="40" placeholder="48V"></label><label>Order<input name="sort" type="number" value="' . (int) $r['sort'] . '"></label></div>'
        . '<label>Used for<input name="application" value="' . e($r['application']) . '" maxlength="255" placeholder="Electric scooters & bikes"></label>'
        . '<label>Product page link<input name="url" value="' . e($r['url']) . '" maxlength="255" placeholder="/products/electric-bike-battery-48v"><small>The designed product page this card opens. Leave empty to link to the category’s range page.</small></label></div>'
        . '<div class="card"><h2>Key specs <span class="count">· shown on the catalogue card (first 6)</span></h2><div class="specs" id="specs">' . $rowsHtml . '</div><button type="button" class="btn line sm" id="specAdd" style="margin-top:10px">' . ico('plus') . 'Add row</button><p class="muted small">Tip: for capacity, write “Multiple Ah options” rather than a single Ah figure.</p></div>'
        . '</div><div><div class="card form"><label>Status<select name="status"><option value="published">Shown on catalogue</option><option value="hidden"' . ($r['status'] === 'hidden' ? ' selected' : '') . '>Hidden</option></select></label>'
        . '<label>Photo<input type="file" name="image" accept="image/jpeg,image/png,image/webp" data-preview="pimg"><small>Product on a plain background, about 900 × 700 px.</small></label>'
        . '<img id="pimg" class="img-prev" src="' . e($r['image']) . '" alt=""' . ($r['image'] ? '' : ' hidden') . '>'
        . ($r['image'] ? '<label class="check"><input type="checkbox" name="remove_image" value="1"> Remove photo (show a battery placeholder)</label>' : '')
        . '<button class="btn" type="submit">Save product</button></div>'
        . '<p class="note small">The catalogue page is rebuilt from these records. Each product’s own designed page is a separate file; to change its text or photos there, ask your web developer.</p></div></form>';
    if ($id && can('settings')) echo '<form method="post" onsubmit="return confirm(\'Delete this product from the catalogue?\')">' . csrf_field() . '<input type="hidden" name="act" value="delete"><button class="btn danger sm">Delete product</button></form>';
    adm_foot(); exit;
}

/* ---------- list ---------- */
$cf = (int) get('cat');
$w = '1=1'; $a = [];
if ($cf) { $w .= ' AND category_id = ?'; $a[] = $cf; }
if ($q = get('q')) { $w .= ' AND (name LIKE ? OR sku LIKE ? OR application LIKE ?)'; $l = "%$q%"; array_push($a, $l, $l, $l); }
$list = rows("SELECT * FROM products WHERE $w ORDER BY category_id, sort, id", $a);
adm_head('Products', 'products');
adm_top('Products', '<a class="btn line" href="/catalogue" target="_blank" rel="noopener">' . ico('ext') . 'View catalogue</a><a class="btn" href="' . adm_url('product', $cf ? ['cat' => $cf] : []) . '">' . ico('plus') . 'Add product</a>', count($list) . ' products · changes appear on the online catalogue straight away');
$tabs = '<a href="' . adm_url('products') . '"' . (!$cf ? ' class="on"' : '') . '>All</a>';
foreach ($cats as $c) $tabs .= '<a href="' . adm_url('products', ['cat' => $c['id']]) . '"' . ($cf === (int) $c['id'] ? ' class="on"' : '') . '>' . e($c['name']) . '</a>';
echo '<nav class="tabs">' . $tabs . '</nav>';
echo '<div class="tbl-wrap"><table class="tbl"><thead><tr><th></th><th>Product</th><th class="hide-sm">Category</th><th class="hide-sm">Key specs</th><th>Status</th><th class="hide-sm">Updated</th></tr></thead><tbody>';
foreach ($list as $r) {
    $sp = json_decode((string) $r['specs'], true) ?: [];
    $spt = implode(' · ', array_map(fn($s) => ($s[1] ?? ''), array_slice($sp, 0, 3)));
    echo '<tr><td>' . ($r['image'] ? '<img class="thumb" src="' . e($r['image']) . '" alt="" loading="lazy">' : '<span class="thumb" style="display:grid;place-items:center;background:#061c38;color:#fff;font-size:11px;font-weight:700">' . e($r['badge']) . '</span>') . '</td>'
        . '<td><a class="row-link" href="' . adm_url('product', ['id' => $r['id']]) . '">' . e($r['name']) . '</a><br><span class="muted small">' . e($r['sku'] ?: '—') . '</span></td>'
        . '<td class="hide-sm">' . e($catName[$r['category_id']] ?? '—') . '</td><td class="hide-sm small">' . e(mb_strimwidth($spt, 0, 80, '…')) . '</td>'
        . '<td>' . bdg($r['status'], $r['status'] === 'published' ? 'Shown' : 'Hidden') . '</td><td class="hide-sm">' . ago($r['updated_at']) . '</td></tr>';
}
echo '</tbody></table></div>';
adm_foot();

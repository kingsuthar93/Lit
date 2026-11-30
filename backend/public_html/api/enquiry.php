<?php
/** POST endpoint the website forms call (via assets/forms.js) before opening WhatsApp. */
declare(strict_types=1);
require_once dirname(__DIR__) . '/lpx/bootstrap.php';
header('Content-Type: application/json; charset=UTF-8');
header('Cache-Control: no-store');
header('X-Content-Type-Options: nosniff');
if ($_SERVER['REQUEST_METHOD'] !== 'POST') { http_response_code(405); exit('{"ok":false,"error":"POST only"}'); }
if (!lpx_installed()) exit('{"ok":false,"error":"not installed"}');
// same-site requests only
$origin = (string) ($_SERVER['HTTP_ORIGIN'] ?? '');
if ($origin !== '' && parse_url($origin, PHP_URL_HOST) !== parse_url('http://' . ($_SERVER['HTTP_HOST'] ?? ''), PHP_URL_HOST)) { http_response_code(403); exit('{"ok":false,"error":"forbidden"}'); }
require dirname(__DIR__) . '/lpx/intake.php';
$in = $_POST;
if (!$in) { $raw = file_get_contents('php://input', false, null, 0, 20000); $in = json_decode((string) $raw, true) ?: []; }
try {
    $r = lpx_save_enquiry(is_array($in) ? $in : []);
    if (!$r['ok']) http_response_code(422);
    echo json_encode($r);
} catch (Throwable $ex) {
    error_log('[litpax enquiry] ' . $ex->getMessage());
    http_response_code(500);
    echo '{"ok":false,"error":"server"}';
}

<?php
/** Counts call / WhatsApp / email clicks (no personal data). */
declare(strict_types=1);
require_once dirname(__DIR__) . '/lpx/bootstrap.php';
header('Cache-Control: no-store');
if ($_SERVER['REQUEST_METHOD'] !== 'POST' || !lpx_installed()) { http_response_code(204); exit; }
$in = $_POST ?: (json_decode((string) file_get_contents('php://input', false, null, 0, 4000), true) ?: []);
$type = (string) ($in['type'] ?? '');
if (!in_array($type, ['call', 'whatsapp', 'email', 'directions', 'share', 'pdf'], true)) { http_response_code(204); exit; }
try {
    $since = date('Y-m-d H:i:s', time() - 600);
    if ((int) val("SELECT COUNT(*) FROM events WHERE label LIKE ? AND created_at > ?", ['%#' . substr(sha1(client_ip()), 0, 10), $since]) < 60) {
        insert('events', ['type' => $type, 'label' => mb_substr(preg_replace('/\s+/', ' ', (string) ($in['label'] ?? '')), 0, 200) . ' #' . substr(sha1(client_ip()), 0, 10),
            'page' => mb_substr((string) ($in['page'] ?? ''), 0, 255), 'created_at' => now()]);
    }
} catch (Throwable $ex) { error_log('[litpax event] ' . $ex->getMessage()); }
http_response_code(204);

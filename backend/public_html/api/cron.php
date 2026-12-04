<?php
/** Web trigger for hosts without cron: https://yourdomain/api/cron.php?key=CRON_KEY (key in Admin → Blog autopilot). */
declare(strict_types=1);
require_once dirname(__DIR__) . '/lpx/bootstrap.php';
header('Content-Type: application/json; charset=UTF-8');
header('Cache-Control: no-store');
if (!lpx_installed()) { http_response_code(503); exit('{"ok":false}'); }
require_once LPX_DIR . '/ai.php';
lpx_migrate();
$key = (string) ($_GET['key'] ?? '');
if ($key === '' || !hash_equals(setting('cron_key'), $key)) { http_response_code(403); exit('{"ok":false,"error":"bad key"}'); }
ignore_user_abort(true);
echo json_encode(['ok' => true] + ai_tick(), JSON_UNESCAPED_UNICODE);

<?php
/**
 * Scheduled jobs. Add in cPanel → Cron Jobs, once an hour:
 *   php /home/YOUR_CPANEL_USER/public_html/lpx/cron.php
 * It writes at most one AI article per day, on the days and up to the weekly
 * number set in Admin → AI writer.
 */
declare(strict_types=1);
if (PHP_SAPI !== 'cli') { http_response_code(404); exit; }
require_once __DIR__ . '/bootstrap.php';
if (!lpx_installed()) exit("Not installed.\n");
require_once __DIR__ . '/ai.php';
$r = ai_tick();
echo date('Y-m-d H:i') . ' ' . json_encode($r, JSON_UNESCAPED_UNICODE) . "\n";

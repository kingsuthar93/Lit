<?php
/**
 * Scheduled jobs. Add in cPanel → Cron Jobs, once an hour:
 *   php /home/YOUR_CPANEL_USER/public_html/lpx/cron.php
 * It checks the GitHub article source for new article packs (every 6 hours) and
 * emails the team when scheduled articles go live. Articles publish on their own.
 */
declare(strict_types=1);
if (PHP_SAPI !== 'cli') { http_response_code(404); exit; }
require_once __DIR__ . '/bootstrap.php';
if (!lpx_installed()) exit("Not installed.\n");
require_once __DIR__ . '/ai.php';
$r = ai_tick();
echo date('Y-m-d H:i') . ' ' . json_encode($r, JSON_UNESCAPED_UNICODE) . "\n";

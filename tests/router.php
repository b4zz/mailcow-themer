<?php
// For PHP's own web server: mailcow's /css, /img and /fonts, and the app below /themer/.
$p = strtok($_SERVER['REQUEST_URI'], '?');
if (preg_match('#^/(css|img|fonts)/#', $p)) return false;
if ($p === '/themer/colours.css') { require '/themer/app/auth.php'; function themer_chosen() { return (string)(new FakeRedis())->get('UI_THEME'); } require '/themer/app/colours.php'; return true; }
if ($p === '/themer/logo') { require '/themer/app/auth.php'; function themer_redis($k) { return (new FakeRedis())->get($k); } require '/themer/app/logo.php'; return true; }
if (str_starts_with($p, '/themer/')) { require '/themer/app/app.php'; return true; }
http_response_code(404); echo 'Not found';

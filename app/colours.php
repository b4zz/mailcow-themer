<?php
// The colours of the look that mailcow shows now, as CSS variables, for other pages on this server (Insights, Recover).
// Open to everybody, like mailcow's own stylesheets: the sign-in page shows the same colours. Without a theme it is empty,
// and those pages keep their own colours.

require __DIR__ . '/themer.php';
header_remove('X-Powered-By');
header('Content-Type: text/css; charset=utf-8');
header('Cache-Control: no-cache');
header('X-Content-Type-Options: nosniff');
try {
  // A theme chosen in mailcow's own list goes before Themer.
  if (function_exists('themer_chosen')) $chosen = themer_chosen();
  else {
    $redis = new Redis();
    $host = getenv('REDIS_SLAVEOF_IP');
    $redis->connect($host ?: 'redis-mailcow', $host ? (int)getenv('REDIS_SLAVEOF_PORT') : 6379, 1);
    $redis->auth(getenv('REDISPASS'));
    $chosen = (string)$redis->get('UI_THEME');
  }
  $theme = $chosen !== '' ? $chosen : strtok(substr(themer_ui_theme(), strlen('themer/')), '-');
  $file = THEMER_LOOKS . "/$theme/colours.css";
  if (isset((themer_catalog()['themes'] ?? array())[$theme]) && is_file($file)) readfile($file);
} catch (Throwable $e) { error_log('themer: ' . $e->getMessage()); }

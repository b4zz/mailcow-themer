<?php
// The Themer page, for mailcow administrators only. nginx sends everything below /themer/ here; nothing is served, not
// even the stylesheet, before the sign-in check.

require __DIR__ . '/themer.php';
require __DIR__ . '/clean.php';
require __DIR__ . '/auth.php';

header_remove('X-Powered-By');
header('Cache-Control: no-store');
header('X-Content-Type-Options: nosniff');
$path = (string)strtok((string)($_SERVER['REQUEST_URI'] ?? ''), '?');
$post = ($_SERVER['REQUEST_METHOD'] ?? '') === 'POST';
$api = str_starts_with($path, '/themer/api/');

function send($code, $data) {
  http_response_code($code); header('Content-Type: application/json');
  echo json_encode($data, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE | JSON_INVALID_UTF8_SUBSTITUTE);
  exit;
}

try { [$role, $token, $redis] = themer_auth(); }
catch (Throwable $e) {
  error_log('themer: ' . $e->getMessage());
  if ($api) send(503, array('error' => 'mailcow is not ready. Try again in a moment.'));
  http_response_code(503); exit('mailcow is not ready. Try again in a moment.');
}
if ($role !== 'admin') {
  if ($api) send($role === '' ? 401 : 403, array('error' => $role === '' ? 'You are signed out. Sign in to mailcow as an administrator again.' : 'Only administrators can use Themer.'));
  if ($role === '') { header('Location: /admin', true, 302); exit; }
  http_response_code(403); header('Content-Type: text/plain; charset=utf-8'); exit('Only mailcow administrators can use Themer.');
}

if ($path === '/themer/preview') { require __DIR__ . '/preview.php'; exit; }
if (!$api) {
  $files = array('/themer/' => array('index.html', 'text/html; charset=utf-8'), '/themer/app.css' => array('app.css', 'text/css'),
    '/themer/app.js' => array('app.js', 'text/javascript'), '/themer/theme.js' => array('theme.js', 'text/javascript'), '/themer/icon.svg' => array('icon.svg', 'image/svg+xml'));
  if (!isset($files[$path])) { http_response_code(404); exit('Not found'); }
  header("Content-Security-Policy: default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self'; connect-src 'self'; frame-src 'self'; form-action 'none'; base-uri 'none'; frame-ancestors 'none'");
  header('Referrer-Policy: no-referrer');
  header('Content-Type: ' . $files[$path][1]);
  // Only names from the list above.
  // nosemgrep: php.lang.security.injection.tainted-filename.tainted-filename
  readfile(__DIR__ . '/static/' . $files[$path][0]);
  exit;
}

$cat = themer_catalog();
if (!$cat) send(500, array('error' => 'The themes are missing. Run install.sh again.'));

function state($cat, $token, $redis) {
  $cfg = themer_config();
  if (($cfg['timezone'] ?? '') === '') $cfg['timezone'] = in_array(getenv('TZ'), DateTimeZone::listIdentifiers(), true) ? getenv('TZ') : 'UTC';
  return array('config' => $cfg, 'catalog' => $cat, 'token' => $token, 'zones' => DateTimeZone::listIdentifiers(),
    'override' => (string)$redis->get('UI_THEME')) + forecast($cfg, $cat);
}
// What shows now, in the coming days, and when the calendar changes during the next year.
function forecast($cfg, $cat) {
  $now = new DateTimeImmutable('now', themer_zone($cfg)); $brief = fn($a) => array('event' => $a['event']['id'] ?? null, 'look' => $a['look']);
  $days = array(); $periods = array(); $noon = $now->setTime(12, 0);
  for ($i = 0; $i < 366; $i++) {
    $t = $noon->modify("+$i days"); $day = $t->format('Y-m-d');
    if ($i < 14) $days[] = array('day' => $day) + $brief(themer_at($cfg, $cat, $t));
    $e = themer_event($cfg, $day)['id'] ?? null; $last = count($periods) - 1;
    if ($last >= 0 && $periods[$last]['event'] === $e) $periods[$last]['to'] = $day;
    else $periods[] = array('event' => $e, 'from' => $day, 'to' => $day);
  }
  return array('now' => $brief(themer_at($cfg, $cat, $now)) + array('time' => $now->format('Y-m-d H:i')), 'days' => $days, 'periods' => $periods);
}

if (!$post) {
  if ($path === '/themer/api/state') send(200, state($cat, $token, $redis));
  send(404, array('error' => 'Not found'));
}
// Changes only from our own page: mailcow's token of this session, and not from another site.
if (!hash_equals($token, (string)($_SERVER['HTTP_X_THEMER_TOKEN'] ?? '')) || !in_array($_SERVER['HTTP_SEC_FETCH_SITE'] ?? 'same-origin', array('same-origin'), true))
  send(403, array('error' => 'This page is out of date. Reload it and try again.'));
$body = json_decode((string)file_get_contents('php://input', false, null, 0, 65536), true);
try {
  switch ($path) {
    case '/themer/api/forecast':
      send(200, forecast(themer_clean($body, $cat), $cat));
    case '/themer/api/save':
      $cfg = themer_clean($body, $cat); $tmp = THEMER_CONFIG . '.' . bin2hex(random_bytes(4));
      if (file_put_contents($tmp, json_encode($cfg, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE | JSON_THROW_ON_ERROR)) === false || !rename($tmp, THEMER_CONFIG))
        send(500, array('error' => 'The settings could not be saved. Run install.sh again.'));
      send(200, state($cat, $token, $redis));
    case '/themer/api/takeover':     // the same as choosing "Default" in mailcow's own theme list
      $redis->del('UI_THEME');
      send(200, state($cat, $token, $redis));
  }
} catch (InvalidArgumentException $e) { send(422, array('error' => $e->getMessage())); }
send(404, array('error' => 'Not found'));

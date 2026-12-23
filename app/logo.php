<?php
// mailcow's own logo (System > Configuration > Customize) in the colours of a theme, for the looks' stylesheets:
//   /themer/logo?light-MAIN-ON-MUTED     (or dark-...; the three colours as six hex digits)
// Open to everybody, because the sign-in page shows the same logo. The logo in mailcow is only read, never changed. Only an SVG can
// take other colours; a PNG or JPEG is given out as it is, and without a logo of your own mailcow's cow stays.

// Greys become MUTED and white becomes ON. Every other colour becomes MAIN, as much lighter or darker than MAIN as it was compared
// to the logo's own main colour, so that shades and gradients stay. Text that is nearly black or nearly white stays that way, whichever can
// be read next to MAIN. Black stays, it is used for shadows.
function themer_logo($svg, $main, $on, $muted) {
  $hsl = function ($hex) {
    [$r, $g, $b] = array_map(fn($x) => hexdec($x) / 255, str_split($hex, 2)); $a = max($r, $g, $b); $i = min($r, $g, $b); $d = $a - $i; $l = ($a + $i) / 2;
    if ($d == 0) return array(0, 0, $l);
    $h = $a === $r ? fmod(($g - $b) / $d + 6, 6) : ($a === $g ? ($b - $r) / $d + 2 : ($r - $g) / $d + 4);
    return array($h, $d / (1 - abs(2 * $l - 1)), $l);
  };
  $hex = function ($h, $s, $l) {
    $f = function ($n) use ($h, $s, $l) { $k = fmod($n + $h * 2, 12); return $l - $s * min($l, 1 - $l) * max(-1, min($k - 3, 9 - $k, 1)); };
    return sprintf('#%02x%02x%02x', round(255 * $f(0)), round(255 * $f(8)), round(255 * $f(4)));
  };
  $six = fn($c) => strtolower(strlen($c) === 3 ? preg_replace('/./', '$0$0', $c) : $c);
  $paint = '/\b(fill|stroke|stop-color)(\s*[:=]\s*["\']?\s*)#([0-9a-f]{6}|[0-9a-f]{3})(?![0-9a-f])/i';
  $kind = function ($c) use ($hsl) { [, $s, $l] = $hsl($c); return $l > .97 ? 'white' : ($l < .03 ? 'black' : ($s < .25 ? 'grey' : 'colour')); };
  preg_match_all($paint, $svg, $m, PREG_SET_ORDER); $used = array();
  foreach ($m as $x) if ($kind($c = $six($x[3])) === 'colour') $used[$c] = ($used[$c] ?? 0) + (strtolower($x[1]) === 'stop-color' ? 1 : 10);
  arsort($used); $own = $used ? $hsl((string)array_key_first($used))[2] : 0; [$h, $s, $l] = $hsl($main); $bright = $hsl($on)[2] < .5;   // a colour that dark text is written on
  return preg_replace_callback($paint, function ($x) use ($six, $kind, $hsl, $hex, $own, $h, $s, $l, $bright, $on, $muted) {
    $c = $six($x[3]);
    switch ($kind($c)) {
      case 'white': $n = "#$on"; break;
      case 'grey': $n = "#$muted"; break;
      case 'colour': $k = $hsl($c)[2]; $d = $k - $own; $n = $k > .85 || $k < .15 ? $hex($h, $s, $bright ? .93 : .11) : $hex($h, $s, max(.05, min(.95, $l + ($bright ? -abs($d) : $d)))); break;   // a bright colour has no room to get brighter
      default: $n = "#$c";
    }
    return $x[1] . $x[2] . $n;
  }, $svg) ?? $svg;
}

if (defined('THEMER_TEST')) return;
header_remove('X-Powered-By');
header('X-Content-Type-Options: nosniff');
header("Content-Security-Policy: default-src 'none'; style-src 'unsafe-inline'; img-src data:; sandbox");   // it is somebody's file: nothing in it may run
$data = '';
try {
  if (!preg_match('/^(light|dark)-([0-9a-f]{6})-([0-9a-f]{6})-([0-9a-f]{6})$/', $_SERVER['QUERY_STRING'] ?? '', $q)) { http_response_code(404); return; }
  $key = $q[1] === 'dark' ? 'MAIN_LOGO_DARK' : 'MAIN_LOGO';
  if (function_exists('themer_redis')) $data = (string)themer_redis($key);
  else {
    $redis = new Redis(); $host = getenv('REDIS_SLAVEOF_IP');
    $redis->connect($host ?: 'redis-mailcow', $host ? (int)getenv('REDIS_SLAVEOF_PORT') : 6379, 1);
    $redis->auth(getenv('REDISPASS')); $data = (string)$redis->get($key);
  }
} catch (Throwable $e) { error_log('themer: ' . $e->getMessage()); }
if (!preg_match('#^data:(image/[a-z0-9.+-]+);base64,#i', $data, $t) || ($body = base64_decode(substr($data, strlen($t[0])), true)) === false) {
  header('Cache-Control: no-cache'); header('Location: /img/cow_mailcow.svg', true, 302); return;
}
if (strtolower($t[1]) === 'image/svg+xml') $body = themer_logo($body, $q[2], $q[3], $q[4]);
$tag = '"' . md5($body) . '"';
header("Content-Type: $t[1]"); header('Cache-Control: no-cache'); header("ETag: $tag");
if (($_SERVER['HTTP_IF_NONE_MATCH'] ?? '') === $tag) { http_response_code(304); return; }
echo $body;

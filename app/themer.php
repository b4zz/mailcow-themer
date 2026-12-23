<?php
// Themer: decides which look mailcow shows right now. Included by mailcow's vars.local.inc.php on every page, so it is
// small, reads two JSON files and never writes. No database, no network, no output.

const THEMER_LOOKS = '/web/css/themes/themer';
const THEMER_CONFIG = '/themer/data/config.json';

function themer_read($file) {
  $a = is_file($file) ? json_decode((string)file_get_contents($file), true) : null;
  return is_array($a) ? $a : null;
}
function themer_catalog() { return themer_read(THEMER_LOOKS . '/catalog.json'); }
function themer_config() { return themer_read(THEMER_CONFIG) ?? themer_read(__DIR__ . '/defaults.json'); }

function themer_zone($cfg) {
  try { return new DateTimeZone($cfg['timezone'] ?: 'UTC'); } catch (Throwable $e) { return new DateTimeZone('UTC'); }
}

// First day of Easter (Gregorian), as Y-m-d.
function themer_easter($y) {
  $a = $y % 19; $b = intdiv($y, 100); $c = $y % 100; $h = (19 * $a + $b - intdiv($b, 4) - intdiv($b - intdiv($b + 8, 25) + 1, 3) + 15) % 30;
  $l = (32 + 2 * ($b % 4) + 2 * intdiv($c, 4) - $h - $c % 4) % 7; $m = intdiv($a + 11 * $h + 22 * $l, 451); $n = $h + $l - 7 * $m + 114;
  return sprintf('%04d-%02d-%02d', $y, intdiv($n, 31), $n % 31 + 1);
}
// The period of an event that covers the day, as [first, last], or null. Both days count.
function themer_period($e, $day) {
  $y = (int)substr($day, 0, 4);
  if ($e['type'] === 'once') return $e['from'] <= $day && $day <= $e['to'] ? [$e['from'], $e['to']] : null;
  foreach ([$y - 1, $y, $y + 1] as $s) {
    if ($e['type'] === 'easter') {
      $z = new DateTimeImmutable(themer_easter($s) . ' 12:00', new DateTimeZone('UTC'));
      $p = [$z->modify("-{$e['before']} days")->format('Y-m-d'), $z->modify("+{$e['after']} days")->format('Y-m-d')];
    }
    else $p = ["$s-{$e['from']}", ($e['to'] < $e['from'] ? $s + 1 : $s) . "-{$e['to']}"];
    // 29 February also ends a period in years without one, because dates are compared as text.
    if ($p[0] <= $day && $day <= $p[1]) return $p;
  }
  return null;
}
// The event of the day: of several, the shortest one counts, so Christmas goes before winter.
function themer_event($cfg, $day) {
  if (empty($cfg['calendar'])) return null;
  $best = null; $len = PHP_INT_MAX;
  foreach ($cfg['events'] as $e) {
    if (empty($e['on']) || !($p = themer_period($e, $day))) continue;
    $n = strtotime($p[1] . ' UTC') - strtotime($p[0] . ' UTC');
    if ($n < $len) { $len = $n; $best = $e; }
  }
  return $best;
}

// Goes through the whole list in a mixed order before anything comes back.
function themer_pick($list, $i, $key) {
  $n = count($list);
  if ($n < 2) return $list[0] ?? null;
  if ($n === 2) return $list[$i % 2];
  $mixed = function ($round) use ($list, $key) {
    usort($list, fn($a, $b) => strcmp(md5("$key|$round|$a"), md5("$key|$round|$b")));
    return $list;
  };
  $round = intdiv($i, $n); $now = $mixed($round);
  if ($round > 0 && $mixed($round - 1)[$n - 1] === $now[0]) [$now[0], $now[1]] = [$now[1], $now[0]];
  return $now[$i % $n];
}

// Which look: array(theme, background), or null for mailcow's standard look.
function themer_look($cfg, $cat, $show, $i, $key) {
  if ($show['kind'] === 'standard') return null;
  $themes = array($show['theme'] ?? '');
  if ($show['kind'] === 'group') {
    $themes = array();
    foreach ($cfg['groups'] as $g) if ($g['id'] === $show['group']) $themes = $g['themes'];
  }
  $themes = array_values(array_filter($themes, fn($t) => isset($cat['themes'][$t])));
  if (!$themes) return null;
  $theme = themer_pick($themes, $i, $key);
  $have = $cat['themes'][$theme]['backgrounds'];
  $bg = $show['kind'] === 'group' ? 'any' : $show['background'];
  if ($bg === 'any') {
    $liked = array_values(array_intersect($have, $cfg['backgrounds'][$theme] ?? $have));
    $bg = themer_pick($liked ?: array('own'), $i, "$key|$theme");
  }
  return array($theme, in_array($bg, $have, true) ? $bg : 'own');
}
function themer_folder($look) { return $look[1] === 'own' ? $look[0] : "$look[0]-$look[1]"; }

// Everything about one moment. $visitor only matters when every visitor gets a look of their own.
function themer_at($cfg, $cat, $time, $visitor = '') {
  $day = $time->format('Y-m-d'); $n = intdiv(strtotime("$day UTC"), 86400);
  $e = themer_event($cfg, $day);
  switch ($cfg['every']) {
    case 'hour': $i = $n * 24 + (int)$time->format('G'); break;
    case 'week': $i = intdiv($n + 3, 7); break;     // changes on Mondays
    case 'visitor': $i = hexdec(substr(md5("$visitor|$day"), 0, 7)); break;
    default: $i = $n;
  }
  return array('event' => $e, 'look' => themer_look($cfg, $cat, $e ? $e['show'] : $cfg['everyday'], $i, $e['id'] ?? 'everyday'));
}

// For $UI_THEME: the folder below css/themes, or '' to leave mailcow as it is.
function themer_ui_theme() {
  $cfg = themer_config(); $cat = themer_catalog();
  if (!$cfg || !$cat) return '';
  $look = themer_at($cfg, $cat, new DateTimeImmutable('now', themer_zone($cfg)), ($_SERVER['REMOTE_ADDR'] ?? '') . ($_SERVER['HTTP_USER_AGENT'] ?? ''))['look'];
  if (!$look) return '';
  $f = themer_folder($look);
  // Letters and dashes only.
  // nosemgrep: php.lang.security.injection.tainted-filename.tainted-filename
  return preg_match('/^[a-z-]+$/', $f) && is_file(THEMER_LOOKS . "/$f/theme.css") ? "themer/$f" : '';
}

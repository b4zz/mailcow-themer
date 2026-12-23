<?php
// Checks settings that come from the browser and keeps only what Themer knows. Throws a message for the administrator.

function themer_clean($in, $cat) {
  $fail = function ($m) { throw new InvalidArgumentException($m); };
  $list = fn($v) => is_array($v) ? array_values($v) : array();
  $text = function ($v, $what) use ($fail) {
    $v = is_string($v) ? trim(preg_replace('/[\x00-\x1f\x7f]+/u', ' ', $v) ?? '') : '';
    if ($v === '') $fail("Give $what a name.");
    if (mb_strlen($v) > 60) $fail("The name of $what is too long.");
    return $v;
  };
  $id = fn($v) => is_string($v) && preg_match('/^[a-z0-9]{1,24}$/', $v) ? $v : $fail('Something went wrong. Reload the page and try again.');
  if (!is_array($in)) $fail('No settings were sent.');
  $out = array('calendar' => !empty($in['calendar']));
  $out['timezone'] = in_array($in['timezone'] ?? '', DateTimeZone::listIdentifiers(), true) ? $in['timezone'] : $fail('Choose a time zone.');
  $out['every'] = in_array($in['every'] ?? '', array('hour', 'day', 'week', 'visitor'), true) ? $in['every'] : 'day';

  $groups = array();
  foreach (array_slice($list($in['groups'] ?? null), 0, 40) as $g) {
    $name = $text($g['name'] ?? '', 'every group');
    $themes = array_values(array_unique(array_filter($list($g['themes'] ?? null), fn($t) => is_string($t) && isset($cat['themes'][$t]))));
    if (!$themes) $fail("Choose at least one theme for the group \"$name\".");
    $groups[$id($g['id'] ?? '')] = array('id' => $g['id'], 'name' => $name, 'themes' => $themes);
  }
  $out['groups'] = array_values($groups);

  $out['backgrounds'] = array();
  foreach ($cat['themes'] as $t => $c) {
    if (count($c['backgrounds']) < 2 || !isset($in['backgrounds'][$t])) continue;
    $liked = array_values(array_intersect($c['backgrounds'], $list($in['backgrounds'][$t])));
    if (!$liked) $fail("Choose at least one background for {$c['name']}.");
    if (count($liked) < count($c['backgrounds'])) $out['backgrounds'][$t] = $liked;
  }

  $show = function ($s, $what) use ($cat, $groups, $fail) {
    $kind = $s['kind'] ?? '';
    if ($kind === 'standard') return array('kind' => 'standard');
    if ($kind === 'group' && is_string($s['group'] ?? null) && isset($groups[$s['group']])) return array('kind' => 'group', 'group' => $s['group']);
    if ($kind === 'theme' && is_string($s['theme'] ?? null) && isset($cat['themes'][$s['theme']])) {
      $bg = $s['background'] ?? 'any';
      return array('kind' => 'theme', 'theme' => $s['theme'], 'background' => in_array($bg, $cat['themes'][$s['theme']]['backgrounds'], true) ? $bg : 'any');
    }
    $fail("Choose what to show for $what.");
  };
  $out['everyday'] = $show($in['everyday'] ?? null, 'every day');

  $date = function ($v, $year, $what) use ($fail) {
    $d = is_string($v) ? ($year ? $v : "2024-$v") : '';     // 2024 has a 29 February
    $p = preg_match('/^(\d{4})-(\d\d)-(\d\d)$/D', $d, $m) && checkdate((int)$m[2], (int)$m[3], (int)$m[1]);
    return $p ? $v : $fail("Fill in the dates of $what.");
  };
  $out['events'] = array(); $seen = array();
  foreach (array_slice($list($in['events'] ?? null), 0, 60) as $e) {
    $name = $text($e['name'] ?? '', 'every date'); $q = "\"$name\""; $i = $id($e['id'] ?? '');
    if (isset($seen[$i])) $fail('Something went wrong. Reload the page and try again.');
    $seen[$i] = 1;
    $o = array('id' => $i, 'name' => $name, 'on' => !empty($e['on']), 'type' => $e['type'] ?? '');
    if ($o['type'] === 'easter') {
      foreach (array('before', 'after') as $k) $o[$k] = max(0, min(60, (int)(is_scalar($e[$k] ?? 0) ? $e[$k] ?? 0 : 0)));
    }
    elseif ($o['type'] === 'yearly' || $o['type'] === 'once') {
      $once = $o['type'] === 'once';
      $o['from'] = $date($e['from'] ?? '', $once, $q); $o['to'] = $date($e['to'] ?? '', $once, $q);
      if ($once && $o['to'] < $o['from']) $fail("$q ends before it starts.");
    }
    else $fail("Choose how often $q comes back.");
    $o['show'] = $show($e['show'] ?? null, $q);
    $out['events'][] = $o;
  }
  return $out;
}

<?php
// php tests/unit.php, inside a container that has the app at /themer/app and the looks in /web/css/themes/themer
require '/themer/app/themer.php'; require '/themer/app/clean.php';
$n = 0; function is($a, $b, $what) { global $n; $n++; if ($a !== $b) { echo "FAILED $what: ", json_encode($a), ' is not ', json_encode($b), "\n"; exit(1); } }
$cat = themer_catalog(); $def = themer_read('/themer/app/defaults.json'); $def['timezone'] = 'Europe/Copenhagen';
foreach (array(2024 => '03-31', 2025 => '04-20', 2026 => '04-05', 2027 => '03-28', 2028 => '04-16', 2038 => '04-25') as $y => $d) is(themer_easter($y), "$y-$d", 'Easter');
$cfg = themer_clean($def, $cat); is(themer_clean($cfg, $cat), $cfg, 'clean twice');
is(themer_event($cfg, '2026-12-24'), null, 'calendar off'); $cfg['calendar'] = true;
foreach (array('2026-12-24' => 'christmas', '2026-12-27' => 'winter', '2026-12-31' => 'newyear', '2027-01-02' => 'newyear', '2027-01-03' => 'winter', '2027-02-28' => 'winter', '2028-02-29' => 'winter', '2027-03-01' => null, '2027-03-25' => 'easter', '2027-03-29' => 'easter', '2027-03-30' => null, '2027-08-31' => 'summer', '2027-09-01' => null, '2026-11-30' => null) as $d => $e) is(themer_event($cfg, $d)['id'] ?? null, $e, $d);
$at = fn($c, $t, $v = '') => themer_at($c, $cat, new DateTimeImmutable($t, themer_zone($c)), $v)['look'];
is($at($cfg, '2027-04-10'), null, 'standard'); is($at($cfg, '2026-12-24')[0], 'winterpost', 'one theme');
// random: a fair round, and never the same theme twice in a row
$c = $cfg; $c['calendar'] = false; $c['everyday'] = array('kind' => 'group', 'group' => 'calm'); $last = ''; $count = array();
for ($i = 0; $i < 400; $i++) { $l = $at($c, date('Y-m-d', strtotime("2026-01-01 +$i days"))); if ($l[0] === $last) is($l[0], '', "twice in a row on day $i"); $last = $l[0]; $count[$l[0]] = ($count[$l[0]] ?? 0) + 1; }
is(count($count), 4, 'all of the group'); is(min($count) >= 99, true, 'fair');
$c['backgrounds'] = array('fold' => array('rush'), 'fern' => array('own'), 'slate' => array('mail'), 'airmail' => array('planes')); $seen = array();
for ($i = 0; $i < 30; $i++) $seen[themer_folder($at($c, date('Y-m-d', strtotime("2026-01-01 +$i days"))))] = 1;
ksort($seen); is(array_keys($seen), array('airmail-planes', 'fern', 'fold-rush', 'slate-mail'), 'liked backgrounds only');
is($at($c, '2026-05-05 00:10') === $at($c, '2026-05-05 23:50'), true, 'the same all day');
$c['every'] = 'visitor'; $v = array(); for ($i = 0; $i < 60; $i++) $v[$at($c, '2026-05-05', "visitor $i")[0]] = 1; is(count($v), 4, 'visitors differ'); is($at($c, '2026-05-05', 'a'), $at($c, '2026-05-05 20:00', 'a'), 'a visitor keeps the look');
$c['every'] = 'week'; is($at($c, '2026-05-04'), $at($c, '2026-05-10'), 'Monday to Sunday');
$c['every'] = 'hour'; is($at($c, '2026-05-05 10:00')[0] === $at($c, '2026-05-05 11:00')[0], false, 'every hour');
// what must be refused
$bad = function ($change, $what) use ($cfg, $cat) { $x = $cfg; $change($x); try { themer_clean($x, $cat); } catch (InvalidArgumentException $e) { is(1, 1, ''); return; } is('accepted', 'refused', $what); };
$bad(function (&$x) { $x['everyday'] = array('kind' => 'theme', 'theme' => '../../etc'); }, 'path'); $bad(function (&$x) { $x['everyday'] = array('kind' => 'group', 'group' => 'nope'); }, 'group'); $bad(function (&$x) { $x['events'][0]['from'] = '02-30'; }, '30 February'); $bad(function (&$x) { $x['events'][0]['id'] = 'A B'; }, 'id'); $bad(function (&$x) { $x['events'][0]['name'] = array(); }, 'name'); $bad(function (&$x) { $x['timezone'] = 'Mars'; }, 'zone'); $bad(function (&$x) { $x['groups'][0]['themes'] = array('x'); }, 'empty group'); $bad(function (&$x) { $x = 'text'; }, 'no settings');
$x = $cfg; $x['everyday'] = array('kind' => 'theme', 'theme' => 'fold', 'background' => '/../x'); is(themer_clean($x, $cat)['everyday']['background'], 'any', 'background');
foreach ($cat['themes'] as $t => $c2) foreach ($c2['backgrounds'] as $b) is(is_file(THEMER_LOOKS . '/' . themer_folder(array($t, $b)) . '/dark.css'), true, "$t $b");
file_put_contents('/tmp/config.json', '{broken'); is(themer_read('/tmp/config.json'), null, 'broken file');
// the logo
define('THEMER_TEST', 1); require '/themer/app/logo.php';
$svg = '<svg><stop stop-color="#1E40AF"/><stop stop-color="#3B82F6"/><path fill="#1E40AF"/><path fill="#fff" stroke=\'#64748B\'/><path style="fill: #000" fill="url(#fade12)"/></svg>';
is(themer_logo($svg, 'b3262e', 'fffeee', '666777'), '<svg><stop stop-color="#b3262e"/><stop stop-color="#dd6067"/><path fill="#b3262e"/><path fill="#fffeee" stroke=\'#666777\'/><path style="fill: #000000" fill="url(#fade12)"/></svg>', 'logo');
is(preg_match('/stop-color="#(\w+)".*?stop-color="#(\w+)"/', themer_logo($svg, 'ffd07a', '2b1a00', '666777'), $m) && $m[1] === 'ffd07a' && $m[2] < 'ffd07a', true, 'logo, bright');
is(themer_logo('<svg fill="#2563EB"><path fill="#e2e8f0"/></svg>', 'ffd07a', '2b1a00', '666777'), '<svg fill="#ffd07a"><path fill="#fff2db"/></svg>', 'logo, light text');
is(themer_logo('<svg fill="#2563EB"><path fill="#e2e8f0"/></svg>', '4be36a', '031a08', '666777'), '<svg fill="#4be36a"><path fill="#e0fae5"/></svg>', 'logo, light text on green');
is(themer_logo('<svg><path d="M0 0"/></svg>', 'b3262e', 'ffffff', '666777'), '<svg><path d="M0 0"/></svg>', 'logo without colours');
echo "$n checks passed\n";

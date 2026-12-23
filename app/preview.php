<?php
// A sign-in page that does nothing, with mailcow's own stylesheets and logo, to look at a theme before it is used.
// The real one cannot be shown to somebody who is signed in. Loaded by app.php, after the sign-in check.

$cat = themer_catalog(); $look = (string)($_GET['look'] ?? ''); $dark = ($_GET['dark'] ?? '') === '1';
[$theme, $bg] = explode('-', $look, 2) + array('', 'own');
$known = in_array($bg, $cat['themes'][$theme]['backgrounds'] ?? array(), true);
$css = array('/css/themes/lumen-bootstrap.css');
foreach (glob('/web/css/build/*.css') as $f) $css[] = substr($f, 4);
$css[] = '/css/site/index.css';
if ($known) $css[] = '/css/themes/themer/' . themer_folder(array($theme, $bg)) . '/theme.css';
if ($dark) { $css[] = '/css/themes/mailcow-darkmode.css'; if ($known) $css[] = '/css/themes/themer/' . themer_folder(array($theme, $bg)) . '/dark.css'; }
$logo = (string)(($dark ? $redis->get('MAIN_LOGO_DARK') : '') ?: $redis->get('MAIN_LOGO') ?: '/img/cow_mailcow.svg');
$name = (string)($redis->get('MAIN_NAME') ?: 'mailcow UI');
header('Content-Type: text/html; charset=utf-8');
header("Content-Security-Policy: default-src 'none'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; font-src 'self' data:; form-action 'none'; base-uri 'none'; frame-ancestors 'self'");
$h = fn($s) => htmlspecialchars($s, ENT_QUOTES);
?>
<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Preview</title>
<?php foreach ($css as $f) echo '<link rel="stylesheet" href="' . $h($f) . '?t=' . (int)@filemtime("/web$f") . "\">\n"; ?>
</head><body inert>
<div class="container flex-grow-1 my-4"><div class="row mb-4" style="margin-top:60px"><div class="col-12 col-md-7 col-lg-6 col-xl-5 ms-auto me-auto">
<div class="card login-card login-user"><div class="card-header d-flex align-items-center text-break"><i class="bi bi-person-fill me-2"></i> User Login
<div class="ms-auto form-check form-switch my-auto d-flex align-items-center"><label class="form-check-label"><i class="bi bi-moon-fill"></i></label><input class="form-check-input ms-2" type="checkbox"<?= $dark ? ' checked' : '' ?>></div></div>
<div class="card-body"><div class="text-center mailcow-logo mb-4"><img src="<?= $h($logo) ?>" alt=""></div><legend><?= $h($name) ?></legend><hr>
<div class="d-flex mt-3"><div class="input-group"><div class="input-group-text"><i class="bi bi-person-fill"></i></div><input class="form-control" placeholder="Email address"></div></div>
<div class="d-flex mt-3"><div class="input-group"><div class="input-group-text"><i class="bi bi-lock-fill"></i></div><input class="form-control" placeholder="Password"></div></div>
<div class="d-flex justify-content-between mt-4"><button type="button" class="btn btn-xs-lg btn-success w-100 mt-2 mx-auto" style="max-width:400px">Login</button></div>
<div class="my-4"></div><legend><i class="bi bi-link-45deg"></i> Apps</legend><hr><div class="my-2 apps"><div class="m-2"><a class="btn btn-primary btn-block">Webmail</a></div></div>
</div></div><p class="text-center mt-3 text-muted" style="font-size:.9rem">This is a preview</p></div></div></div>
</body></html>

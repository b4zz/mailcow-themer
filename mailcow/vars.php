// BEGIN themer (mailcow-themer/install.sh)
// Themer picks the default theme. If anything is wrong with it, mailcow keeps its standard look.
try {
  if (is_file('/themer/app/themer.php')) {
    include_once '/themer/app/themer.php';
    if ($themer_theme = themer_ui_theme()) $UI_THEME = $themer_theme;
  }
} catch (\Throwable $e) { error_log('themer: ' . $e->getMessage()); }
// In the Apps menu on the pages that mailcow opens for administrators only; never on a sign-in page.
if (preg_match('#^/admin/(dashboard|system|mailbox|queue)\b#', $_SERVER['REQUEST_URI'] ?? '')) {
  $MAILCOW_APPS[] = array('name' => 'Themer', 'link' => '/themer/', 'user_link' => '/themer/', 'description' => 'Choose how mailcow looks, by date or at random', 'hide' => true);
}
// END themer

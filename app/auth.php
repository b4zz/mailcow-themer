<?php
// Who is asking? Reuses mailcow's own session code (cookie name, lifetime, user-agent binding), so somebody is an
// administrator here exactly when they are one in the mailcow UI. Returns array(role, token, redis).

function themer_auth() {
  global $pdo, $redis;
  $none = array('', '', null);
  require '/web/inc/vars.inc.php';
  if (is_file('/web/inc/vars.local.inc.php')) include '/web/inc/vars.local.inc.php';
  if (empty($_COOKIE[$SESSION_NAME])) return $none;
  // sessions.inc.php and what it calls expect these as globals.
  $GLOBALS['SESSION_LIFETIME'] = $SESSION_LIFETIME;
  $pdo = new PDO("$database_type:unix_socket=$database_sock;dbname=$database_name", $database_user, $database_pass,
    array(PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION, PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC, PDO::ATTR_EMULATE_PREPARES => false));
  $redis = new Redis();
  if (getenv('REDIS_SLAVEOF_IP')) $redis->connect(getenv('REDIS_SLAVEOF_IP'), (int)getenv('REDIS_SLAVEOF_PORT'));
  else $redis->connect('redis-mailcow', 6379);
  $redis->auth(getenv('REDISPASS'));

  require_once '/web/inc/sessions.inc.php';
  $role = $_SESSION['mailcow_cc_role'] ?? ''; $user = $_SESSION['mailcow_cc_username'] ?? '';
  $token = (string)($_SESSION['CSRF']['TOKEN'] ?? '');
  // An API key is no person, and somebody who still has to do 2FA or a new password is not signed in yet.
  $ok = $user !== '' && $token !== '' && empty($_SESSION['mailcow_cc_api']) && empty($_SESSION['pending_tfa_setup']) && empty($_SESSION['pending_pw_update']) && session_check() === true;
  session_write_close();
  if (!$ok) return $none;
  if ($role === 'admin') {
    $q = $pdo->prepare('SELECT 1 FROM `admin` WHERE `username` = ? AND `superadmin` = 1 AND `active` = 1');
    $q->execute(array($user));
    if (!$q->fetch()) return $none;
  }
  return array($role, $token, $redis);
}

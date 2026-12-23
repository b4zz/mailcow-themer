#!/bin/sh
# Installs or refreshes mailcow-themer. Safe to run again; changes nothing it has already done.
#   ./install.sh [MAILCOW_DIR]     the folder of mailcow-dockerized, /opt/mailcow-dockerized if left out
#
# Touches mailcow only through places that mailcow's git and updates leave alone:
#   data/web/css/themes/themer/             the looks, plain stylesheets
#   data/web/inc/vars.local.inc.php         a marked block: the default theme and the entry in the Apps menu
#   data/conf/nginx/site.themer.custom      the page /themer/, and the colours of the webmail
#   docker-compose.override.yml             two mounts
set -eu
BASE=$(cd "$(dirname "$0")" && pwd -P); cd "$BASE"
die() { echo "install.sh: $*" >&2; exit 1; }
[ "$(id -u)" = 0 ] || die "run as root"
umask 022      # mailcow's containers read some of the files made here
case "$BASE" in *[!A-Za-z0-9/._-]*) die "install Themer in a folder without spaces or special characters" ;; esac
for cmd in docker python3; do command -v $cmd >/dev/null || die "$cmd is required"; done
# data/ belongs to mailcow's PHP, so nothing that this script reads or runs may come from there. What root needs to remember
# is in state/, which nobody else can open.
mkdir -p data state; chown 0:0 state; chmod 700 state
MAILCOW=${1:-$(cat state/mailcow-dir 2>/dev/null || echo /opt/mailcow-dockerized)}
[ -f "$MAILCOW/mailcow.conf" ] || die "no mailcow found in $MAILCOW; give its folder: ./install.sh /path/to/mailcow-dockerized"
rm -f data/mailcow-dir data/php.sum data/site.previous data/vars.previous data/override.previous     # where they were before
grep -q 'theme selected in admin UI' "$MAILCOW/data/web/inc/prerequisites.inc.php" || die "this mailcow is too old: Themer needs the theme folders of mailcow 2026-10 or newer"
echo "$MAILCOW" > state/mailcow-dir
WEB=$MAILCOW/data/web; VARS=$WEB/inc/vars.local.inc.php; NGINX=$MAILCOW/data/conf/nginx/site.themer.custom; OVERRIDE=$MAILCOW/docker-compose.override.yml
mc() { (cd "$MAILCOW" && docker compose "$@"); }
php() { mc exec -T php-fpm-mailcow php "$@"; }

chmod 755 . app app/static mailcow; chmod 644 app/*.php app/*.json app/static/*
chown 82:82 data; chmod 750 data     # 82: php-fpm in mailcow's container, which saves the settings there
python3 -B themes/build.py "$WEB/css/themes/themer"
# The webmail: SOGo's own colour rules, written again with the theme's colours. Made from the SOGo that runs here.
if ! grep -qi '^SKIP_SOGO=y' "$MAILCOW/mailcow.conf"; then
  SOGO=$(mktemp -d)
  for f in theme-default styles; do mc exec -T nginx-mailcow cat "/usr/local/lib/GNUstep/SOGo/WebServerResources/css/$f.css" > "$SOGO/$f.css" || true; done
  if [ -s "$SOGO/theme-default.css" ] && python3 -B themes/sogo.py "$SOGO" "$SOGO/webmail.css"; then mv "$SOGO/webmail.css" "$WEB/css/themes/themer/webmail.css"
  else echo "The webmail keeps its own colours: could not read SOGo's stylesheets."; rm -f "$WEB/css/themes/themer/webmail.css"; fi
  rm -rf "$SOGO"
fi
find "$WEB/css/themes/themer" -type d -exec chmod 755 {} +; find "$WEB/css/themes/themer" -type f -exec chmod 644 {} +

# ------------------------------------------------------------ the page
TMP=$(mktemp); sed "s|__BASE__|$BASE|g" mailcow/site.themer.custom > "$TMP"
if ! cmp -s "$TMP" "$NGINX"; then
  rm -f state/site.previous; [ ! -f "$NGINX" ] || cp -p "$NGINX" state/site.previous
  install -m 644 "$TMP" "$NGINX"
  if ! mc exec -T nginx-mailcow nginx -t 2>/dev/null; then
    if [ -f state/site.previous ]; then cp -p state/site.previous "$NGINX"; else rm -f "$NGINX"; fi
    die "nginx does not accept the new page; it is taken out again"
  fi
  RELOAD=1
fi
rm -f "$TMP"

# ------------------------------------------------------------ default theme and Apps menu
for f in app/*.php; do php -l < "$f" >/dev/null || die "$f is damaged"; done
[ -f "$VARS" ] || printf '<?php\n' > "$VARS"
NEW=$(mktemp); sed '/BEGIN themer/,/END themer/d' "$VARS" > "$NEW"
[ -z "$(tail -c1 "$NEW")" ] || echo >> "$NEW"
cat mailcow/vars.php >> "$NEW"
CHANGED=0
# The block does nothing until php-fpm has the mounts, so it can go in first and one restart is enough.
if ! cmp -s "$NEW" "$VARS"; then
  php -l < "$NEW" >/dev/null || die "$VARS would not be valid PHP (does it end with ?>), so it was left as it is"
  cp -p "$VARS" state/vars.previous; cat "$NEW" > "$VARS"; CHANGED=1
fi
rm -f "$NEW"

# ------------------------------------------------------------ mounts
mc config -q || die "mailcow's docker-compose files have a mistake; nothing was changed there"
rm -f state/override.previous; [ ! -f "$OVERRIDE" ] || cp -p "$OVERRIDE" state/override.previous
RC=0; ./mailcow/override.py add "$OVERRIDE" "$BASE" || RC=$?
case $RC in
  0) ;;
  3) if ! mc config -q; then
       if [ -f state/override.previous ]; then cp -p state/override.previous "$OVERRIDE"; else rm -f "$OVERRIDE"; fi
       die "could not add the mounts to $OVERRIDE; it is as it was"
     fi
     mc up -d --no-deps php-fpm-mailcow ;;
  *) die "could not add the mounts to $OVERRIDE" ;;
esac

# mailcow's opcache never looks at files again, so changed PHP needs a restart of php-fpm (a new container has it already).
# A file that is new to it needs none.
sha256sum -c --status state/php.sum 2>/dev/null || CHANGED=1
if [ $CHANGED = 1 ] && [ $RC = 0 ]; then mc restart php-fpm-mailcow; fi
sha256sum app/*.php mailcow/vars.php > state/php.sum
if [ $CHANGED = 1 ] || [ $RC = 3 ]; then
  echo "Waiting for mailcow's web pages to come back..."
  for _ in $(seq 60); do mc exec -T php-fpm-mailcow sh -c 'nc -z 127.0.0.1 9002' 2>/dev/null && break; sleep 1; done
  RELOAD=1
fi
# php-fpm may have a new address after it was recreated.
[ -z "${RELOAD:-}" ] || mc exec -T nginx-mailcow nginx -s reload 2>/dev/null
HOST=$(sed -n 's/^MAILCOW_HOSTNAME=//p' "$MAILCOW/mailcow.conf" | tr -dc 'A-Za-z0-9.-')
echo "Themer is installed: https://$HOST/themer/ (sign in as an administrator first)"
echo "Nothing looks different until you choose something there."

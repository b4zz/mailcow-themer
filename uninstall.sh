#!/bin/sh
# Takes Themer out of mailcow. mailcow gets its standard look back, or the one chosen in its own theme list.
# This folder, with your settings in data/, stays.
set -eu
BASE=$(cd "$(dirname "$0")" && pwd -P); cd "$BASE"
[ "$(id -u)" = 0 ] || { echo "run as root" >&2; exit 1; }
# From state/, which only root can change; never from data/, which belongs to mailcow's PHP.
MAILCOW=${1:-$(cat state/mailcow-dir 2>/dev/null || echo /opt/mailcow-dockerized)}
[ -f "$MAILCOW/mailcow.conf" ] || { echo "no mailcow found in $MAILCOW; give its folder: ./uninstall.sh /path/to/mailcow-dockerized" >&2; exit 1; }
mc() { (cd "$MAILCOW" && docker compose "$@"); }
V=$MAILCOW/data/web/inc/vars.local.inc.php
[ ! -f "$V" ] || sed -i '/BEGIN themer/,/END themer/d' "$V"
rm -f "$MAILCOW/data/conf/nginx/site.themer.custom" state/php.sum
RC=0; ./mailcow/override.py remove "$MAILCOW/docker-compose.override.yml" || RC=$?
[ $RC = 0 ] || [ $RC = 3 ] || exit $RC
[ -s "$MAILCOW/docker-compose.override.yml" ] || rm -f "$MAILCOW/docker-compose.override.yml"
mc up -d --no-deps php-fpm-mailcow
mc restart php-fpm-mailcow
mc exec -T nginx-mailcow nginx -s reload
rm -rf "$MAILCOW/data/web/css/themes/themer"
echo "Themer is removed from mailcow."

#!/bin/sh
# sh tests/scripts.sh: install.sh and uninstall.sh run as root, and must take nothing from data/, which belongs to mailcow's PHP.
# Runs the real uninstall.sh on a made-up mailcow, with stand-ins for docker and the like.
set -eu
HERE=$(cd "$(dirname "$0")/.." && pwd -P); T=$(cd "$(mktemp -d)" && pwd -P); trap 'rm -rf "$T"' EXIT
fail() { echo "FAILED: $*" >&2; exit 1; }
mkdir -p "$T/bin"
printf '#!/bin/sh\necho 0\n' > "$T/bin/id"
printf '#!/bin/sh\necho "$PWD: $*" >> "%s/log"\n' "$T" > "$T/bin/docker"
printf '#!/bin/sh\n[ "$1" = -i ] || exec /usr/bin/sed "$@"\n/usr/bin/sed "$2" "$3" > "$3.new" && mv "$3.new" "$3"\n' > "$T/bin/sed"    # -i is not the same everywhere
chmod +x "$T/bin/"*
mailcow() { mkdir -p "$1/data/web/inc" "$1/data/conf/nginx" "$1/data/web/css/themes/themer"; touch "$1/mailcow.conf" "$1/data/conf/nginx/site.themer.custom"
  printf '<?php\n$mine = 1;\n// BEGIN themer\n$x = 1;\n// END themer\n' > "$1/data/web/inc/vars.local.inc.php"; }
run() { : > "$T/log"; (cd "$T/themer" && PATH="$T/bin:$PATH" sh ./uninstall.sh "$@"); }
mkdir -p "$T/themer/data" "$T/themer/state"; cp -R "$HERE/uninstall.sh" "$HERE/mailcow" "$T/themer/"

# a planted folder in data/ is not used
mailcow "$T/real"; mailcow "$T/planted"
echo "$T/planted" > "$T/themer/data/mailcow-dir"; echo "$T/real" > "$T/themer/state/mailcow-dir"
run >/dev/null
[ -d "$T/planted/data/web/css/themes/themer" ] || fail "the planted folder was used"
! grep -q planted "$T/log" || fail "docker ran in the planted folder"
[ ! -e "$T/real/data/web/css/themes/themer" ] || fail "the look is still there"
[ ! -e "$T/real/data/conf/nginx/site.themer.custom" ] || fail "the page is still there"
[ "$(cat "$T/real/data/web/inc/vars.local.inc.php")" = "$(printf '<?php\n$mine = 1;')" ] || fail "vars.local.inc.php was not cleaned, or lost other lines"

# without a remembered folder it stops, unless it is told
rm "$T/themer/state/mailcow-dir"; mailcow "$T/other"
if [ ! -e /opt/mailcow-dockerized ]; then ! run 2>/dev/null || fail "it went on without a mailcow"; [ ! -s "$T/log" ] || fail "docker ran without a mailcow"; fi
run "$T/other" >/dev/null; [ ! -e "$T/other/data/web/css/themes/themer" ] || fail "the given folder was not used"

# nothing but the settings is read from or written to data/
! grep -nE '(cat|cp|mv|sha256sum|--status|<|>) *"?data/' "$HERE/install.sh" "$HERE/uninstall.sh" || fail "a root script uses data/"
echo "scripts: ok"

#!/bin/sh
# Runs Themer on your own computer at http://localhost:8793/themer/ without a mailcow, as a signed-in administrator.
#   tests/demo.sh MAILCOW_WEB     a copy of mailcow's data/web folder, for its stylesheets
#   tests/demo.sh MAILCOW_WEB test     runs the checks instead
set -eu
WEB=$(cd "$1" && pwd); cd "$(dirname "$0")/.."; T="$PWD/.demo"; mkdir -p "$T/data"; chmod 777 "$T/data"
python3 -B themes/build.py "$T/looks"
mkdir -p "$WEB/css/themes/themer"     # an empty folder where the looks appear; Docker cannot make it in a read-only one
RUN="docker run --rm -v $WEB:/web:ro -v $T/looks:/web/css/themes/themer:ro -v $PWD/app:/themer/app:ro -v $PWD/tests:/tests:ro -v $PWD/tests/fake-auth.php:/themer/app/auth.php:ro"
docker rm -f themer-demo >/dev/null 2>&1 || true
if [ "${2:-}" = test ]; then exec $RUN php:8.4-cli-alpine php /tests/unit.php; fi
exec $RUN -v "$T/data:/themer/data" -e TZ=Europe/Copenhagen -e ROLE="${ROLE:-admin}" -e PHP_CLI_SERVER_WORKERS=6 -p 127.0.0.1:8793:80 --name themer-demo php:8.4-cli-alpine php -S 0.0.0.0:80 -t /web /tests/router.php

#!/bin/bash
# Alle Prüfungen: bash checks/run_all.sh   (mit Browser-Test: bash checks/run_all.sh --ui)
set -e; cd "$(dirname "$0")/.."
node --check src/core.js; node --check src/app.js; python3 build.py; python3 checks/content_check.py; node tests/core.test.js
[ "$1" = "--ui" ] && python3 tests/ui_test.py && python3 tests/play_test.py && python3 tests/extra_test.py
echo "ALLES BESTANDEN"

#!/bin/sh
# Runs every check, also with python -O, and four controls that must be rejected.
# Exits non-zero if a check fails or a control is accepted. About 30 seconds.
# small_values.py needs the package python-sat; the rest uses the standard library.
set -eu
cd "$(dirname "$0")"
PY="${PYTHON:-python3}"
mkdir -p logs
run() {  # log name, then the command
  log="logs/$1.log"; shift
  if "$PY" -B "$@" > "$log" 2>&1; then echo "ok        $*"; else echo "FAIL      $*"; cat "$log"; exit 1; fi
}
control() {
  log="logs/$1.log"; shift
  if "$PY" -B "$@" > "$log" 2>&1; then echo "CONTROL ACCEPTED: $*"; exit 1; fi
  if ! grep -q "^FAILED:" "$log"; then echo "CONTROL DIED FOR ANOTHER REASON: $*"; cat "$log"; exit 1; fi
  echo "rejected  $*"
}
run check_statement code/check_statement.py
run check_statement-O -O code/check_statement.py
run check_lemmas code/check_lemmas.py 120
run check_lemmas-O -O code/check_lemmas.py 20
run check_two_colours code/check_two_colours.py 6
run check_two_colours-O -O code/check_two_colours.py 2
run small_values code/small_values.py
control control-range code/check_statement.py control-range
control control-grid code/check_statement.py control-grid
control control-construction code/check_statement.py control-construction
control control-sat code/small_values.py control-sat
for f in check_statement check_lemmas check_two_colours small_values; do grep -q "^OK $f" "logs/$f.log"; done
echo "ALL PASSED"

#!/bin/sh
# Checks what the article says. No agent runs here: their programs are in agents/.
set -e
cd "$(dirname "$0")"
command -v python3 >/dev/null 2>&1 || { echo "python3 not found" >&2; exit 1; }
t=$(mktemp); trap 'rm -f "$t"' EXIT
python3 cross.py > "$t"
diff -u results/cross.txt "$t" && echo "ok: who can read whose files is what results/cross.txt says"
python3 encodings.py > "$t"
diff -u results/encodings.txt "$t" && echo "ok: 30,240 numberings pass their own test, and one fits"

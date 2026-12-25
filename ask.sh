#!/bin/sh
# ask.sh MODEL NAME: one agent looks for what specs/2-table.md leaves open and
# closes it. Its document goes to specs/NAME.md. Needs Claude Code.
set -e
cd "$(dirname "$0")"; here=$PWD
work=$(mktemp -d "${WORK:-/tmp}/gym.XXXXXX")
cp specs/2-table.md "$work/SPEC.md"; cd "$work"
claude -p "$(cat "$here/ASK.md")" --model "$1" --setting-sources project \
  --strict-mcp-config --permission-mode acceptEdits \
  --allowedTools "Bash(python3:*) Bash(diff:*) Bash(cat:*) Bash(printf:*) Bash(echo:*)" \
  --max-turns 40 --output-format json > session.json 2> err.txt || true
cp SPEC.md "$here/specs/$2.md"; mkdir -p "$here/asked"
python3 -c 'import json; print(json.load(open("session.json"))["result"])' > "$here/asked/$2.md"
echo "asked $1 $2"

#!/bin/sh
# run.sh SPEC MODEL N: one agent, in an empty directory with only SPEC.md.
# Needs Claude Code. Keeps gym.py and the agent's last message in agents/.
set -e
cd "$(dirname "$0")"; here=$PWD
work=$(mktemp -d "${WORK:-/tmp}/gym.XXXXXX")
cp "specs/$1.md" "$work/SPEC.md"
out="$here/agents/$1/$2-$3"; mkdir -p "$out"
cd "$work"
claude -p "$(cat "$here/PROMPT.md")" --model "$2" --setting-sources project \
  --strict-mcp-config --permission-mode acceptEdits \
  --allowedTools "Bash(python3:*) Bash(diff:*) Bash(cat:*) Bash(printf:*) Bash(echo:*)" \
  --max-turns 40 --output-format json > session.json 2> err.txt || true
cp gym.py "$out/gym.py"
python3 - "$out" <<'P'
import json, sys
d = json.load(open("session.json"))
open(sys.argv[1] + "/last-message.md", "w").write(d["result"] + "\n")
json.dump({"turns": d["num_turns"], "seconds": round(d["duration_ms"] / 1000), "usd": d.get("total_cost_usd"),
           "models": sorted(d.get("modelUsage", {}))}, open(sys.argv[1] + "/run.json", "w"), indent=1)
P
echo "done $1 $2 $3"

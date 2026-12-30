#!/usr/bin/env bash
# A full Regression or a manual Lyra comparison runs independently of
# Nightly. Import the latest completed records once, at their original time.
set -euo pipefail
sim=$1
case "$sim" in
  verilator) artifact=verilator-regression; file=verilator-regression ;;
  lyra) artifact=lyra-comparison; file=lyra ;;
  *) exit 2 ;;
esac
found=$(gh api "repos/$GITHUB_REPOSITORY/actions/artifacts?name=$artifact&per_page=30" \
  --jq '[.artifacts[] | select((.expired | not) and .workflow_run.head_branch == "main")][0]
        | select(. != null) | "\(.workflow_run.id) \(.workflow_run.head_sha)"')
if [ -z "$found" ]; then
  echo "No $artifact record is available."
  exit 0
fi
read -r run sha <<< "$found"
url="$GITHUB_SERVER_URL/$GITHUB_REPOSITORY/actions/runs/$run"
if [ -f history/history.json ] && grep -qF "\"$url\"" history/history.json; then
  echo "The history already holds $artifact run $run."
  exit 0
fi
dir="import-$sim"
suite="$dir-suite"
gh run download "$run" -n "$artifact" -D "$dir"
official="$dir/$file.json"
fixed="$dir/$file-fix.json"
python3 - "$official" "$sim" <<'PY'
import json, sys
record = json.load(open(sys.argv[1]))
if record["simulator"] != sys.argv[2] or record["configuration"]["uvm"] != json.load(open("third_party/uvm.lock"))["version"]:
    sys.exit("The record is for another simulator or UVM release.")
PY
git fetch -q --depth 1 origin "$sha"
git worktree add -q --detach "$suite" "$sha"
records=("$official")
args=()
if [ -f "$fixed" ] && python3 tools/check_uvm_pair.py --suite "$suite" "$official" "$fixed"; then
  records+=("$fixed")
elif [ "$sim" = lyra ]; then
  echo "::warning::No verified Lyra comparison in $run."
  exit 0
elif [ -f "$fixed" ]; then
  echo "::warning::Unverified comparison in Regression $run. Importing Accellera only."
fi
if [ "$sim" = lyra ]; then
  commit=$(python3 -c 'import json, sys; print(json.load(open(sys.argv[1]))["configuration"]["revision"])' "$official")
  version=$(python3 -c 'import json; print(json.load(open("third_party/kirima-uvm-fix.lock"))["version"])')
  args=(--source manual --build "lyra=$commit" --build "lyra@$version=$commit")
fi
time=$(python3 -c 'import json, sys; print(max(json.load(open(p))["generated_at"] for p in sys.argv[1:]))' "${records[@]}")
python3 tools/results_history.py update --history history --suite "$suite" \
  --run-url "$url" --time "$time" "${args[@]}" "${records[@]}" >> "$GITHUB_STEP_SUMMARY"

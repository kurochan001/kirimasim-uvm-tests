#!/usr/bin/env bash
# Nightly uses this for both iverilog-uvm and Xezim, once per library and seed.
set -euo pipefail
sim=$1
library=$2
seed=$3
shift 3
mkdir -p seeds
out="seeds/$sim-$library-seed-$seed"
runner=()
case "$library" in
  uvm) ;;
  kirima-uvm-fix) runner=(tools/run_with_uvm.py --lock third_party/kirima-uvm-fix.lock) ;;
  *) echo "::error::Unknown UVM library $library"; exit 2 ;;
esac
status=0
python3 "${runner[@]}" "$@" --seed "$seed" --timeout 900 -j "$(nproc)" \
  --json "$out.json" > "$out.log" || status=$?
cat "$out.log"
echo "$sim / $library / seed $seed: $(tail -n 1 "$out.log")" >> "$GITHUB_STEP_SUMMARY"
if [ "$status" -gt 1 ] || [ ! -s "$out.json" ]; then
  rm -f "$out.json"
  echo "::error::The runner of $sim ($library, seed $seed) ended with status $status and no valid results."
  exit 1
fi

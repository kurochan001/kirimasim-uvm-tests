"""Temporary probe: prints what Xezim does with a few tests (branch to be deleted)."""
import subprocess, sys, tempfile, time
from pathlib import Path
sys.path.insert(0, "tools")
import run_xezim, suite_results

xezim = str(Path(sys.argv[1]).resolve())
for name in sys.argv[2:]:
    test = Path(name).resolve()
    cmd = run_xezim.command(test, xezim, 1)
    start = time.monotonic()
    with tempfile.TemporaryDirectory() as tmp:
        r = subprocess.run(cmd, capture_output=True, text=True, errors="replace", cwd=tmp,
                           stdin=subprocess.DEVNULL, timeout=600)
    print(f"===== {name}  exit {r.returncode}  {time.monotonic() - start:.1f} s")
    print("--- stdout (head 30, tail 10)")
    out = r.stdout.splitlines()
    print("\n".join(out[:30] + (["..."] + out[-10:] if len(out) > 40 else out[30:])))
    print("--- stderr (head 30)")
    print("\n".join(r.stderr.splitlines()[:30]))
    print("--- verdict", run_xezim.run(test, xezim, run_xezim.load_declarations(), seed=1))

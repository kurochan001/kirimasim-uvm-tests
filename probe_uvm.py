# Temporary probe: which library evidence texts of the known causes change in 2020.3.2.
import json, sys, pathlib, collections
new = pathlib.Path(sys.argv[1])
causes = json.load(open("coverage/known_causes.json"))["causes"]
gone = collections.Counter(); tests_gone = []
lib = [c for c in causes if c["cause"] == "library"]
for c in lib:
    ev = c["evidence"].get("library", [])
    missing = [e for e in ev if not (new / e["file"]).is_file()
               or e["text"] not in (new / e["file"]).read_text(errors="replace")]
    if missing:
        tests_gone.append(c["test"]); gone[ev[0]["file"]] += 1
print("library entries with an evidence text changed in 2020.3.2:", len(tests_gone), "of", len(lib))
print("by file:", gone.most_common(40))
for t in tests_gone: print("CHANGED", t)

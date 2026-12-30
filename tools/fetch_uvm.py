#!/usr/bin/env python3
"""Fetches the pinned UVM library and checks that it is the one the lock names.

Usage:
    python3 tools/fetch_uvm.py              fetch it if missing, then check it
    python3 tools/fetch_uvm.py --check      check the copy that is there
    python3 tools/fetch_uvm.py --digest DIR print the digest of an extracted tree
    python3 tools/fetch_uvm.py --lock FILE  the same for another locked release

third_party/uvm.lock names the release (version), where it comes from
(repository, tag and commit, or the archive and its archive_sha256) and
content_sha256, a digest of every file of the release: its path below the
top directory and the SHA-256 of its bytes. The pinned UVM 2020.3.2 is
published only as an archive on accellera.org, so its commit is empty. The
check is made on the extracted files rather than on the archive, whose
compressed bytes the host may change. The library goes to
third_party/uvm/<version>/, which is not committed.

--lock names another lock of the same form, such as
third_party/uvm-2020.3.1.lock, the release pinned until December 13, 2026,
which tools/run_with_uvm.py can run the suite with for a comparison.
For third_party/kirima-uvm-fix.lock, verify the release archive before
enabling the fixes, then check the prepared tree just like every cache hit.
"""

import argparse
import hashlib
import io
import json
import shutil
import sys
import tarfile
import tempfile
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOCK = ROOT / "third_party" / "uvm.lock"


def digest(tree: Path) -> tuple[str, int]:
    """The content digest of a tree and its number of files."""
    files = sorted(p for p in tree.rglob("*") if p.is_file())
    h = hashlib.sha256()
    for path in files:
        h.update(path.relative_to(tree).as_posix().encode() + b"\0")
        h.update(hashlib.sha256(path.read_bytes()).digest())
    return h.hexdigest(), len(files)


def extract(data: bytes, into: Path) -> Path:
    """Extract an archive with one top directory and return that directory."""
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as archive:
        tops = set()
        for member in archive.getmembers():
            name = Path(member.name)
            if name.is_absolute() or ".." in name.parts or not (member.isfile() or member.isdir()):
                raise ValueError(f"unsafe archive member: {member.name}")
            if name.parts:
                tops.add(name.parts[0])
            if member.isfile() and len(name.parts) < 2:
                raise ValueError("the archive does not hold exactly one top directory")
        if len(tops) != 1:
            raise ValueError("the archive does not hold exactly one top directory")
        archive.extractall(into)
    return into / tops.pop()


def extract_locked(data: bytes, into: Path, lock: dict) -> Path:
    """Prepare the exact library used by the runners in a fresh directory."""
    if "mode" not in lock:
        return extract(data, into)
    if lock["mode"] != "fix" or lock.get("macros") != ["KIRIMA_UVM_FIX_ALL"]:
        raise ValueError("unsupported UVM build mode")
    if hashlib.sha256(data).hexdigest() != lock["archive_sha256"]:
        raise ValueError("Kirima UVM archive differs from the lock")
    top = extract(data, into)
    meta = json.loads((top / "KIRIMA.json").read_text(encoding="utf-8"))
    if (meta["name"] != "kirima-uvm" or "v" + meta["version"] != lock["tag"]
            or meta["official"]["content_sha256"] != lock["base_content_sha256"]
            or meta["build_content_sha256"] != lock["build_content_sha256"]):
        raise ValueError("Kirima UVM manifest differs from the lock")

    # Mirror kirima-uvm's prepare_build.py --mode fix. Keep the runner,
    # test inputs and compiler flags identical to the Accellera run.
    mode = top / "src/kirima/mode.svh"
    source = mode.read_bytes()
    guard = b"`define KIRIMA_UVM_MODE_SVH\n"
    if source.count(guard) != 1:
        raise ValueError("unexpected Kirima UVM mode header")
    mode.write_bytes(source.replace(guard, guard + b"`define KIRIMA_UVM_FIX_ALL\n"))
    return top


def check(target: Path, lock: dict) -> str:
    """Why the copy at target is not the locked release, or "" if it is."""
    if not target.is_dir():
        return f"{target.relative_to(ROOT)} is missing"
    have, count = digest(target)
    if have != lock["content_sha256"] or count != lock["files"]:
        return f"{target.relative_to(ROOT)} differs from the lock ({count} files, {have})"
    return ""


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="only check the copy that is there")
    ap.add_argument("--digest", type=Path, help="print the digest of an extracted tree")
    ap.add_argument("--lock", type=Path, default=LOCK,
                    help="the lock of the release (default: third_party/uvm.lock)")
    args = ap.parse_args()
    if args.digest:
        value, count = digest(args.digest)
        print(json.dumps({"content_sha256": value, "files": count}))
        return 0
    lock = json.loads(args.lock.read_text(encoding="utf-8"))
    target = ROOT / "third_party" / "uvm" / lock["version"]
    if not args.check and not target.is_dir():
        try:
            with urllib.request.urlopen(lock["archive"], timeout=120) as response:
                data = response.read()
        except OSError as problem:
            print(f"cannot download {lock['archive']}: {problem}", file=sys.stderr)
            return 1
        with tempfile.TemporaryDirectory() as tmp:
            try:
                top = extract_locked(data, Path(tmp), lock)
            except (ValueError, KeyError) as problem:
                print(f"cannot prepare UVM {lock['version']}: {problem}", file=sys.stderr)
                return 1
            except (tarfile.TarError, OSError, EOFError) as problem:
                # A host can answer with a page instead of the archive.
                print(f"the download is not the archive ({problem}; it begins with "
                      f"{data[:16]!r})", file=sys.stderr)
                return 1
            value, count = digest(top)
            if value != lock["content_sha256"] or count != lock["files"]:
                print(f"the fetched archive differs from the lock ({count} files, {value})",
                      file=sys.stderr)
                return 1
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(top), str(target))
    problem = check(target, lock)
    if problem:
        print(problem, file=sys.stderr)
        return 1
    origin = lock["commit"][:12] or lock["archive"]
    print(f"UVM {lock['version']} ({origin}) is in {target.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

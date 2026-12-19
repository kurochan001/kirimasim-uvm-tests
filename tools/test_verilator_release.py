"""Checks of tools/verilator_release.py: the warning about a newer Verilator release."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import run_verilator
import verilator_release

TOOL = Path(__file__).resolve().parent / "verilator_release.py"


def listing(*tags):
    return "".join(f"{'a' * 40}\trefs/tags/{tag}\n" for tag in tags)


def run_tool(url):
    return subprocess.run([sys.executable, str(TOOL), "--url", str(url)],
                          capture_output=True, text=True, timeout=120)


class NewestRelease(unittest.TestCase):
    def test_releases_are_compared_as_numbers_in_any_order(self):
        self.assertEqual(verilator_release.newest(listing("v5.100", "v5.054", "v5.099")), "5.100")
        self.assertEqual(verilator_release.newest(listing("v5.054", "v10.002", "v6.000")), "10.002")

    def test_only_release_tags_count(self):
        tags = listing("v5.054", "v5.054^{}", "v5.060-rc1", "v5.060.1", "nightly-9.999", "stable")
        self.assertEqual(verilator_release.newest(tags), "5.054")
        self.assertIsNone(verilator_release.newest(listing("stable")))


class Report(unittest.TestCase):
    def test_a_newer_release_is_a_warning_that_names_both(self):
        text = verilator_release.report("5.054", listing("v5.054", "v5.056"))
        self.assertTrue(text.startswith("::warning "))
        self.assertIn("5.056", text)
        self.assertIn("5.054", text)

    def test_the_newest_or_a_later_pin_is_no_warning(self):
        for tags in (listing("v5.052", "v5.054"), listing("v5.052")):
            self.assertNotIn("::warning", verilator_release.report("5.054", tags))

    def test_a_listing_without_releases_is_a_warning(self):
        self.assertTrue(verilator_release.report("5.054", "").startswith("::warning "))


class CommandLine(unittest.TestCase):
    """main() against local repositories; no network is used."""

    def repository(self, tmp, *tags):
        def git(*args):
            subprocess.run(["git", "-C", tmp, "-c", "user.name=test", "-c", "user.email=test@example.com",
                            "-c", "commit.gpgsign=false", "-c", "tag.gpgsign=false", *args],
                           check=True, capture_output=True)
        git("init", "-q")
        git("commit", "-q", "--allow-empty", "-m", "base")
        for tag in tags:
            git("tag", "-a", tag, "-m", tag)
        return tmp

    def test_a_newer_tag_warns_and_the_pinned_one_does_not(self):
        pinned = run_verilator.RELEASE
        major = int(pinned.split(".")[0])
        for tags, warns in (([f"v{pinned}"], False), ([f"v{pinned}", f"v{major + 1}.000"], True)):
            with self.subTest(tags=tags), tempfile.TemporaryDirectory() as tmp:
                done = run_tool(self.repository(tmp, *tags))
                self.assertEqual((done.returncode, done.stderr), (0, ""))
                self.assertEqual("::warning" in done.stdout, warns)

    def test_an_unreadable_repository_warns_and_does_not_fail(self):
        with tempfile.TemporaryDirectory() as tmp:
            done = run_tool(Path(tmp) / "absent")
        self.assertEqual((done.returncode, done.stderr), (0, ""))
        self.assertIn("Could not read", done.stdout)


if __name__ == "__main__":
    unittest.main()

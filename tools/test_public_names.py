"""Checks that the files of this public repository name only public things.

- A link to a repository of the owner's account names one of PUBLIC, the
  repositories that anyone can open.
- A word that ends in "sim" is one of SIMULATOR_WORDS. The suite uses no
  result of a commercial simulator, and Ghost is named by its alias alone
  (docs/faq.md, Q11 and the reporting policy).

A new public repository or word is added to its list here in the change that
first uses it. A failure gives the file and the line and leaves out the word,
as the log of Check is public.
"""

import re
import subprocess
import unittest

import suite_results

ROOT = suite_results.ROOT
PUBLIC = {"kirima-meta", "kirima-uvm", "kirimasim", "kirimasim-ams", "kirimasim-bench", "kirimasim-fmi",
          "kirimasim-formal", "kirimasim-formal-native", "kirimasim-formal-tests",
          "kirimasim-regress", "kirimasim-tests", "kirimasim-unr", "kirimasim-uvm-tests",
          "kirimasim-vscode", "kirimaspice", "lsi-verification-handbook", "slang"}
SIMULATOR_WORDS = {"kirimasim", "sim"}
OWN_REPOSITORY = re.compile(
    r"(?:github\.com|raw\.githubusercontent\.com|api\.github\.com/repos)/kurochan001/([\w.-]+)",
    re.IGNORECASE)
# An underscore separates words, so that run_kirimasim counts as kirimasim.
SIMULATOR_WORD = re.compile(r"[A-Za-z0-9]*sim(?![A-Za-z0-9])", re.IGNORECASE)


def private_name_lines(text: str) -> list[int]:
    """The numbers of the lines that break one of the two rules."""
    found = []
    for number, line in enumerate(text.splitlines(), 1):
        repositories = {name.lower().removesuffix(".git").rstrip(".")
                        for name in OWN_REPOSITORY.findall(line)}
        words = {word.lower() for word in SIMULATOR_WORD.findall(line)}
        if repositories - PUBLIC or words - SIMULATOR_WORDS:
            found.append(number)
    return found


class PublicNames(unittest.TestCase):
    def test_the_files_of_the_repository_name_only_public_things(self):
        listed = subprocess.run(
            ["git", "-C", str(ROOT), "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
            capture_output=True, text=True)
        if listed.returncode != 0:
            self.skipTest("not a Git checkout")
        places = []
        for name in filter(None, listed.stdout.split("\0")):
            path = ROOT / name
            if not path.is_file():   # deleted in the working tree
                continue
            try:
                text = path.read_text(encoding="utf-8")
            except UnicodeDecodeError:   # an image
                continue
            places += [f"{name}:{number}" for number in private_name_lines(text)]
        self.assertFalse(places, "names outside the lists of tools/test_public_names.py: "
                                 + ", ".join(places))

    def test_public_names_pass(self):
        for text in ("kirimasim-tests and run_kirimasim.py, `sim.vvp`",
                     "https://github.com/kurochan001/kirimasim/issues/1.",
                     "git clone https://github.com/kurochan001/kirimasim-uvm-tests.git",
                     "see https://github.com/kurochan001/slang. Simulation results"):
            with self.subTest(text=text):
                self.assertEqual(private_name_lines(text), [])

    def test_other_simulator_names_and_private_repositories_are_found(self):
        # Joined here, so that this file passes its own check.
        other, owner = "example" + "sim", "kurochan001/"
        for text in (f"fixed in {other} #12", f"{other.title()}固有の差分", f"run_{other}",
                     f"https://github.com/{owner}example/issues/12",
                     f"https://raw.githubusercontent.com/{owner}example/main/a.svg"):
            with self.subTest(text=text):
                self.assertEqual(private_name_lines("first line\n" + text), [2])


if __name__ == "__main__":
    unittest.main()

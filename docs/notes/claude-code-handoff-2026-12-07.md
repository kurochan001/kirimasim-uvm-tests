# Handoff of 2026-12-07

[日本語](claude-code-handoff-2026-12-07.ja.md)

Written on 2026-12-07 at the maintainer's request, at commit `0a16d71`, by a Claude Opus 5.5 session in a cloud workspace. It follows a review of the public repositories of the kirimasim series, for which the maintainer chose the recommended direction ("おすすめで") and asked for the changes to be pushed. The dated log in [HANDOFF.md](../../HANDOFF.md) is still the place of the work in progress; this note adds what the review left.

## What the review changed here

- The README has a table of the kirimasim series, which links every repository of the series and kirimasim's [Revisions run together](https://github.com/kurochan001/kirimasim/blob/main/docs/COMPATIBILITY.md). That table names the full source run of kirimasim `5fc42115` at suite revision `e80f62d1` as this repository's latest.
- New files: `CODE_OF_CONDUCT.md`, the Contributor Covenant 2.1 as kirimasim has it, with its official Japanese translation; `SECURITY.md`; their Japanese versions; and this note.
- Not done: private vulnerability reporting, which `SECURITY.md` asks for, is still off. The session could not change the repository's settings; the maintainer turns it on there, under Code security.
- Left as it is, by the maintainer's decision of 2026-12-07: the real name of the simulator called Ghost, in the files that need it. Do not rename or remove it.
- No check was run: the change touches no test, metadata or tool.

## What is left

- U1: there is no `CONTRIBUTING.md`. The rules are in the README's "Reporting issues", in [the FAQ's posting policy](../faq.md#commercial-simulator-and-issue-reporting-policy) and in the issue form. Propose a `CONTRIBUTING.md` with its Japanese version that gathers them, as the other repositories of the series have, and wait for the maintainer to approve its text.
- U2 (done on 2026-12-12): the README's results table names `f4013f2c` "kirimasim 0.5.0 release". It is the commit "Release kirimasim 0.5.0", but the tag `v0.5.0` points to `ec31382c`, its descendant. Say so in the row, so that a reader who checks out the tag knows the difference.
- U3: when a full run with kirimasim 0.6.0 or later is made, change the row of kirimasim-uvm-tests in kirimasim's compatibility table, or ask for it.
- U4: the documents in `docs/` use lower-case names (`faq.md`, `glossary.md`) where kirimasim, kirimaspice and the others use `FAQ.md` and `GLOSSARY.md`. Renaming them breaks links from elsewhere; propose it only together with the reorganization in kirimasim-tests, if the maintainer wants the names to match.

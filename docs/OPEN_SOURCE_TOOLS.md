# Approved open-source tools and uses for kirimasim-uvm-tests

[日本語](OPEN_SOURCE_TOOLS.ja.md) · [README](../README.md) · [AI policy](../AI_POLICY.md)

Cite IEEE 1800.2 for each expectation. The `spec` tag identifies the standard as its basis. A later match in Nightly does not automatically change `:oracle:`.

The table distinguishes minimum requirements (≥), pinned versions and examples of tested configurations. Use each tool only for the purpose shown.

| Tool | Approved use | Conditions and limits | Evidence |
| --- | --- | --- | --- |
| Verilator 5.054 | Reproduce eligible two-state expectations with the pinned release. | Use `verilator@5.054` only under the suite rules. Keep X/Z-dependent tests spec-only. | [Glossary](glossary.md) · [Testing](testing.md) |
| Accellera UVM, Kirima UVM | Compare library behavior under the same simulator. | Record release, compatibility or fix mode and seed. Retain the denominator and reasons for skips. | [README](../README.md) |
| kirimasim, iverilog-uvm, Xezim, Lyra | Measure simulator support and investigate differences. | Distinguish the UVM fork of Icarus from upstream and manual Lyra runs from Nightly. | [nightly.yml](../.github/workflows/nightly.yml) · [lyra-comparison.yml](../.github/workflows/lyra-comparison.yml) |
| Python ≥ 3.12, unittest | Check requirements, metadata and runners. | Report these checks separately from execution on a simulator. | [check.yml](../.github/workflows/check.yml) |

## Other uses and source access

For an unlisted tool or a different use, [ask the maintainers](https://github.com/kurochan001/kirimasim-uvm-tests/issues/new/choose) first. Include the name, version, purpose and proposed evidence. Prior use in CI does not qualify a result as an expected value.

Running a tool grants no permission to inspect or port its source. Keep GPL or LGPL source out of implementation sessions. Follow the [commercial EDA restrictions and approval process](../AI_POLICY.md).

# kirimasim-uvm-tests が認めているオープンソースツールと用途

[English](OPEN_SOURCE_TOOLS.md) · [README](../README.ja.md) · [AI 開発方針](../AI_POLICY.ja.md)

期待値ごとに IEEE 1800.2 の条項を示します。`spec` は規格を根拠とする記録です。後日 Nightly で一致しても `:oracle:` は自動で変わりません。

表では最低要件（≥）、固定版、動作確認例を区別します。ツールは記載した用途に限って使います。

| ツール | 認められている用途 | 利用条件と制限 | 根拠 |
| --- | --- | --- | --- |
| Verilator 5.054 | 固定版で対象の 2 状態の期待値を再現します。 | 試験群の条件を満たす場合だけ `verilator@5.054` を記録します。X や Z に依存するテストは規格のみを根拠とします。 | [用語集](glossary.ja.md) · [検査手順](testing.ja.md) |
| Accellera UVM、Kirima UVM | 同じシミュレータでライブラリの動作を照合します。 | リリース、互換・修正モード、シードを記録し、集計の分母とスキップ理由を維持します。 | [README](../README.ja.md) |
| kirimasim、iverilog-uvm、Xezim、Lyra | シミュレータの対応範囲を測定し、差分を調べます。 | Icarus の UVM フォークを上流と区別し、Lyra の手動実行を Nightly と分けて記録します。 | [nightly.yml](../.github/workflows/nightly.yml) · [lyra-comparison.yml](../.github/workflows/lyra-comparison.yml) |
| Python ≥ 3.12、unittest | 要求、メタデータ、ランナーを検査します。 | シミュレータ上の実行とは分けて報告します。 | [check.yml](../.github/workflows/check.yml) |

## 一覧にない用途とソースコードの扱い

一覧にないツールや用途は、名前、版、目的、根拠にしたい情報を添えて事前に[保守者に確認](https://github.com/kurochan001/kirimasim-uvm-tests/issues/new/choose)してください。CI で使用した実績だけで、出力を期待値の根拠にはできません。

ツールの実行許可はソースの閲覧や移植の許可を含みません。実装担当には GPL・LGPL のソースを渡しません。[商用 EDA ツールの制限と承認手順](../AI_POLICY.ja.md)に従ってください。

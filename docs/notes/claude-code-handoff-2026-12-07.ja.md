# 2026-12-07 のハンドオフ

[English](claude-code-handoff-2026-12-07.md)

2026-12-07 に保守者の依頼で、コミット `0a16d71` の時点で、クラウドの作業環境の Claude Opus 5.5 のセッションが書きました。kirimasim シリーズの公開リポジトリのレビューを受けたもので、保守者はおすすめの方針を選び（「おすすめで」）、変更のプッシュを依頼しました。進行中の作業は引き続き [HANDOFF.md](../../HANDOFF.md) の日付ごとの記録にあります。このノートはレビューが残したことを加えます。

## レビューがここで変えたこと

- README に kirimasim シリーズの表を足しました。シリーズのすべてのリポジトリと、kirimasim の[一緒に動かした版](https://github.com/kurochan001/kirimasim/blob/main/docs/COMPATIBILITY.ja.md)へリンクします。その表は、このリポジトリの最新の実行として、スイートの版 `e80f62d1` での kirimasim `5fc42115` のソースからの全件実行を示しています。
- 新しいファイル：`CODE_OF_CONDUCT.md`（kirimasim と同じ Contributor Covenant 2.1 と、その公式の日本語訳）、`SECURITY.md`、それらの日本語版、このノート。
- 未実施：`SECURITY.md` が求める非公開の脆弱性報告は、まだ無効です。このセッションはリポジトリの設定を変えられなかったので、保守者が設定の Code security で有効にします。
- 2026-12-07 の保守者の判断で、そのままにしたもの：Ghost と呼んでいるシミュレータの、それを必要とするファイルにある実名。名前を変えたり消したりしないでください。
- 検査は実行していません。テスト、メタデータ、ツールのどれにも触れていないためです。

## 残っていること

- U1：`CONTRIBUTING.md` がありません。規則は README の「変更・質問の報告」、[FAQ の投稿方針](../faq.ja.md)、Issue フォームにあります。シリーズのほかのリポジトリと同じように、それをまとめた `CONTRIBUTING.md` とその日本語版を提案し、本文について保守者の承認を待ちます。
- U2（2026-12-12 に対応済み）：README の結果の表は `f4013f2c` を「kirimasim 0.5.0 release」と呼んでいます。これはコミット「Release kirimasim 0.5.0」ですが、タグ `v0.5.0` はその子孫の `ec31382c` を指します。タグを取り出す読者が違いを知れるよう、その行に書き添えます。
- U3：kirimasim 0.6.0 以降で全件を実行したら、kirimasim の互換表の kirimasim-uvm-tests の行を直すか、直すよう依頼します。
- U4：`docs/` の文書は小文字の名前（`faq.md`、`glossary.md`）ですが、kirimasim や kirimaspice などは `FAQ.md` と `GLOSSARY.md` です。名前を変えるとほかからのリンクが切れるので、保守者が名前をそろえたい場合に限り、kirimasim-tests の整理と合わせて提案します。

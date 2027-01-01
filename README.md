# knowledge-sources

外部の知識源（Anthropic の記事、yori、その他の情報源）の登録簿と評価記録を置くリポジトリ。
知識は「読んだ」だけでは取り込まず、評価と試行を経てから私たちの環境に取り入れる。その判断の証跡をここに残す。

- 所有: 機械アカウント `ksk-muse-bot`
- 公開範囲: private
- 最終更新: 2026-10-27

## 構成

| パス | 内容 |
| --- | --- |
| `data/sources.json` | 知識源の登録簿（1件ごとに日付・カテゴリ・状態・置き換え関係を持つ） |
| `evaluations/` | 評価記録。`YYYY-MM-DD-<slug>.md`、調査レポートの形式（結論／根拠／未確認事項／前提）に固定の評価観点を加えたもの |
| `docs/project-record.md` | このプロジェクトの記録 |
- CI（`.github/workflows/checks.yml`）: GitHub-hosted runner（`ubuntu-latest`）上で実行し、秘密情報スキャンは gitleaks CLI を版と SHA-256 固定で取得して直接実行し、ライセンス判定を持つ Action 経由は使わない。また、actionlint、semgrep、Pysa 等のツール実行時に一時ディレクトリの保護（`$RUNNER_TEMP` の利用や既存仮想環境の活用）を行い、muse-template の最新仕様に追随している。版更新手順は checks.yml のコメントが正

## 運用の流れ

1. 知識源を登録簿に登録する（状態は「未評価」）
2. 固定の評価観点で評価し、評価記録を evaluations/ に残す
3. 採用候補は最小の範囲（雛形か低リスクの1プロジェクト）で試行し、成功条件を先に定義する
4. 採用は、取り込む側のプロジェクト記録への決定の記録をもって行う

手順の正本はカスタムスキル `source-evaluation`（~/workspace/custom-skills/source-evaluation/）。

## 規約の正本

コミット規約や構成の決まりごとは `ksk-muse-bot/muse-workspace` の README が正本。

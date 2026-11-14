# AGENTS.md（常駐命令）：外部知識源の登録簿と評価

このリポジトリで作業するすべてのエージェントへの常駐命令。状態と決定の正本はプロジェクト記録であり、ここには複写しない。

## 最初に読むもの

- `docs/project-record.md`: このプロジェクトの正本記録。作業前に必ず読むこと。
- 手順の正本: カスタムスキル `source-evaluation`（~/workspace/custom-skills/source-evaluation/）。

## 適用フローの指定

- 適用フロー: 調査（知識源の登録簿＋評価・試行のパイプライン）

この指定が固定するのは進め方の手順だけであり、判断の所在は従来どおり変わらない。

## 常駐命令

- 知識源は読み取り専用の参照である。とりわけ yori を含むユーザーのリポジトリ（Yoshi-Dai-1 配下）には一切手を加えない。
- このリポジトリで行うのは登録と評価まで。採用は、取り込む側のプロジェクトで評価記録と決定の記録をもって行う。
- 登録簿 `data/sources.json` のスキーマ（id, title, url, publisher, published, updated, category, status, supersedes, note）を変えない。
- 情報源の助言と私たちの実測が衝突したら、実測を優先する。

## 参照

- プロジェクト記録: `docs/project-record.md`
- 規約の正本: `ksk-muse-bot/muse-workspace` の README

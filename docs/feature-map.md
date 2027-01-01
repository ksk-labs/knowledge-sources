# feature map（機能地図）

このファイルは生成物である。生成は `scripts/generate_feature_map.py` がリポジトリの構造と README・docs から機械的に行う。手で編集しない。
再生成: `python3 scripts/generate_feature_map.py`、照合のみ: 同スクリプトに `--check`。
生成が決定的であるため、コードベースが変化したら再生成して差分を確認する（変化駆動）。あわせて日次確認（lauren-tan-toolstack-freshness-daily）が`--check` で鮮度を点検する。

- 対象リポジトリ: knowledge-sources
- 収録ファイル数: 71

## 主要機能（README の節見出し）

- 構成（所在: README.md）
- 運用の流れ（所在: README.md）
- 規約の正本（所在: README.md）

## 機能の一覧（所在別）

### .github

| 機能名 | 所在 | 説明 |
| --- | --- | --- |
| actionlint.yaml | `.github/actionlint.yaml` | actionlint の設定。 |
| dependabot.yml | `.github/dependabot.yml` | Dependabot の設定 |
| checks.yml | `.github/workflows/checks.yml` | 検査ワークフロー |

### .pysa-models

| 機能名 | 所在 | 説明 |
| --- | --- | --- |
| models.pysa | `.pysa-models/models.pysa` | （説明の抽出対象外） |

### data

| 機能名 | 所在 | 説明 |
| --- | --- | --- |
| sources.json | `data/sources.json` | 配列（58件） |

### docs

| 機能名 | 所在 | 説明 |
| --- | --- | --- |
| decision-record-template.md | `docs/decision-record-template.md` | 決定記録テンプレート |
| project-record-template.md | `docs/project-record-template.md` | プロジェクト記録テンプレート |
| project-record.md | `docs/project-record.md` | プロジェクト記録：外部知識源の登録簿と評価 |
| readme-template.md | `docs/readme-template.md` | <プロジェクト名> |
| research-capture-template.md | `docs/research-capture-template.md` | 調査取得の雛形（research-capture-template） |
| research-report-template.md | `docs/research-report-template.md` | 調査レポートテンプレート |

### evaluations

| 機能名 | 所在 | 説明 |
| --- | --- | --- |
| 2026-10-27-yori.md | `evaluations/2026-10-27-yori.md` | 評価記録：yori |
| 2026-10-28-anthropic-building-effective-agents.md | `evaluations/2026-10-28-anthropic-building-effective-agents.md` | 評価記録：Building effective agents（Anthropic） |
| 2026-10-28-anthropic-effective-context-engineering.md | `evaluations/2026-10-28-anthropic-effective-context-engineering.md` | 評価記録：Effective context engineering for AI agents（Anthropic） |
| 2026-10-28-anthropic-effective-harnesses.md | `evaluations/2026-10-28-anthropic-effective-harnesses.md` | 評価記録：Effective harnesses for long-running agents（Anthropic） |
| 2026-10-28-claude-fold-subagents-into-main-agent-loop.md | `evaluations/2026-10-28-claude-fold-subagents-into-main-agent-loop.md` | 評価記録：Building agents: When to fold subagents into your main agent loop（Anthropic / Claude） |
| 2026-10-31-anthropic-sandbox-runtime.md | `evaluations/2026-10-31-anthropic-sandbox-runtime.md` | @anthropic-ai/sandbox-runtime（Anthropic）評価記録ドラフト |
| 2026-10-31-brainmaxxing.md | `evaluations/2026-10-31-brainmaxxing.md` | brainmaxxing 評価記録（ドラフト） |
| 2026-10-31-cline.md | `evaluations/2026-10-31-cline.md` | Cline 評価記録（ドラフト） |
| 2026-10-31-copilotkit-opendots.md | `evaluations/2026-10-31-copilotkit-opendots.md` | OpenDots（CopilotKit）評価記録 |
| 2026-10-31-cursor.md | `evaluations/2026-10-31-cursor.md` | Cursor（Anysphere）評価記録 |
| 2026-10-31-goose.md | `evaluations/2026-10-31-goose.md` | goose 評価記録 |
| 2026-10-31-hermes-agent.md | `evaluations/2026-10-31-hermes-agent.md` | Hermes Agent（Nous Research）評価記録 |
| 2026-10-31-ironclaw.md | `evaluations/2026-10-31-ironclaw.md` | IronClaw（NEAR AI）評価記録 |
| 2026-10-31-khoj.md | `evaluations/2026-10-31-khoj.md` | Khoj（khoj-ai）評価記録 |
| 2026-10-31-langfuse.md | `evaluations/2026-10-31-langfuse.md` | Langfuse 評価記録ドラフト |
| 2026-10-31-leon.md | `evaluations/2026-10-31-leon.md` | Leon（leon-ai）評価記録 |
| 2026-10-31-letta.md | `evaluations/2026-10-31-letta.md` | Letta 評価記録（ドラフト） |
| 2026-10-31-litellm.md | `evaluations/2026-10-31-litellm.md` | LiteLLM 評価記録 |
| 2026-10-31-mem0.md | `evaluations/2026-10-31-mem0.md` | Mem0（mem0ai）評価記録ドラフト |
| 2026-10-31-modelcontextprotocol.md | `evaluations/2026-10-31-modelcontextprotocol.md` | Model Context Protocol（MCP）評価記録 |
| 2026-10-31-moltis.md | `evaluations/2026-10-31-moltis.md` | Moltis（moltis-org）評価記録 |
| 2026-10-31-n8n.md | `evaluations/2026-10-31-n8n.md` | n8n 評価記録ドラフト |
| 2026-10-31-nanobot.md | `evaluations/2026-10-31-nanobot.md` | nanobot（HKUDS）評価記録 |
| 2026-10-31-nanoclaw.md | `evaluations/2026-10-31-nanoclaw.md` | NanoClaw（NanoCo）評価記録 |
| 2026-10-31-openbot.md | `evaluations/2026-10-31-openbot.md` | OpenBot（openbot.run）評価記録 |
| 2026-10-31-openclaw.md | `evaluations/2026-10-31-openclaw.md` | OpenClaw 評価記録 |
| 2026-10-31-opencode.md | `evaluations/2026-10-31-opencode.md` | OpenCode 評価記録 |
| 2026-10-31-openrouter.md | `evaluations/2026-10-31-openrouter.md` | OpenRouter 評価記録 |
| 2026-10-31-picoclaw.md | `evaluations/2026-10-31-picoclaw.md` | PicoClaw（Sipeed）評価記録 |
| 2026-10-31-pipali.md | `evaluations/2026-10-31-pipali.md` | Pipali（khoj-ai）評価記録 |
| 2026-10-31-qwenpaw.md | `evaluations/2026-10-31-qwenpaw.md` | QwenPaw（AgentScope）評価記録 |
| 2026-10-31-zeroclaw.md | `evaluations/2026-10-31-zeroclaw.md` | ZeroClaw（ZeroClaw Labs）評価記録 |
| 2026-11-02-google-antigravity.md | `evaluations/2026-11-02-google-antigravity.md` | Google Antigravity（Google）評価記録 |
| 2026-11-02-jules.md | `evaluations/2026-11-02-jules.md` | Jules（Google）評価記録 |
| 2026-11-02-pstack.md | `evaluations/2026-11-02-pstack.md` | pstack 評価 |
| 2026-11-12-verification-depth.md | `evaluations/2026-11-12-verification-depth.md` | 検証の深さの評価（e2e／pstack の検証スキル、thermos） |
| 2026-11-13-verification-depth-trial2-prep.md | `evaluations/2026-11-13-verification-depth-trial2-prep.md` | 検証の深さ・試行2（thermos 型監査）準備作業の下書き |
| 2026-11-13-verification-depth-trial3-prep.md | `evaluations/2026-11-13-verification-depth-trial3-prep.md` | 検証の深さ・試行3（形式検証）準備作業の下書き |

### scripts

| 機能名 | 所在 | 説明 |
| --- | --- | --- |
| check-suppressions.sh | `scripts/check-suppressions.sh` | !/bin/sh |
| check_doc_accompaniment.py | `scripts/check_doc_accompaniment.py` | 差分連動の文書更新チェック（仕組みの変更に文書の同伴を求める機械検査）。 |
| check_line_counts.py | `scripts/check_line_counts.py` | ファイル行数の決定的チェック（読み手負荷の規約の機械検査）。 |
| check_trial_wiring.py | `scripts/check_trial_wiring.py` | （docstring なし） |
| generate_feature_map.py | `scripts/generate_feature_map.py` | リポジトリの構造と README・docs から feature map（機能地図）を生成する。 |
| commit-msg | `scripts/hooks/commit-msg` | （説明の抽出対象外） |
| pre-commit | `scripts/hooks/pre-commit` | （説明の抽出対象外） |
| pre-push | `scripts/hooks/pre-push` | （説明の抽出対象外） |
| install-hooks.sh | `scripts/install-hooks.sh` | !/bin/sh |
| line-count-baseline.json | `scripts/line-count-baseline.json` | キー: exceptions, excluded, hard_cap, over_cap, soft_target, version |
| setup-env.sh | `scripts/setup-env.sh` | !/usr/bin/env bash |
| test_line_counts.py | `scripts/test_line_counts.py` | 行数チェック（scripts/check_line_counts.py）の恒常テスト。 |
| test_trial_wiring.py | `scripts/test_trial_wiring.py` | 試行の状態行と試行N+1の未発動検出（scripts/check_trial_wiring.py）の恒常テスト。 |

### （ルート）

| 機能名 | 所在 | 説明 |
| --- | --- | --- |
| .editorconfig | `.editorconfig` | （説明の抽出対象外） |
| .env.example | `.env.example` | （説明の抽出対象外） |
| .gitignore | `.gitignore` | （説明の抽出対象外） |
| .pyre_configuration | `.pyre_configuration` | （説明の抽出対象外） |
| .python-version | `.python-version` | （説明の抽出対象外） |
| AGENTS.md | `AGENTS.md` | AGENTS.md（常駐命令）：外部知識源の登録簿と評価 |
| README.md | `README.md` | knowledge-sources |
| pyproject.toml | `pyproject.toml` | Python の標準ツール設定（ruff）。 |
| requirements.txt | `requirements.txt` | （説明の抽出対象外） |

## docs の見出し索引

- 決定記録テンプレート（所在: `docs/decision-record-template.md`）
- プロジェクト記録テンプレート（所在: `docs/project-record-template.md`）
- プロジェクト記録：外部知識源の登録簿と評価（所在: `docs/project-record.md`）
- <プロジェクト名>（所在: `docs/readme-template.md`）
- 調査取得の雛形（research-capture-template）（所在: `docs/research-capture-template.md`）
- 調査レポートテンプレート（所在: `docs/research-report-template.md`）

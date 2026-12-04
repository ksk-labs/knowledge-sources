# プロジェクト記録：外部知識源の登録簿と評価

外部の知識源を取り込むかどうかを、登録・評価・試行・採用の手順で判断し、その証跡を残すプロジェクト。知識源そのものの置き場ではなく、判断の記録の置き場である。

- 作成日: 2026-10-27
- 最終更新: 2026-12-02
- セキュリティレベル: 標準
- 雛形バージョン: v2.5.0

## 読み方

常駐指示は、冒頭のメタ情報と「目的」「範囲」「構成」「運用ルール」の4節である。作業の開始時は、この節から「運用ルール」の終わりまでを読めば、常駐指示をすべて拾える。これより後の節は履歴と現在地（決定・進捗・課題・次のアクションの記録）であり、常駐指示は置かない。例外は、記録の様式のうち「次のアクション」の項目の書き方に関するもの（保留事項の配線の様式、発動条件の定義）であり、適用対象の節と同一の場所に置くため、その節の冒頭に置く。継続して効く決定を記録するときは、「決定履歴」に加えて「運用ルール」へ要約を置くこと。

## 目的

Anthropic の記事や yori のような外部知識源を、空気で取り込まず、固定の観点で評価し、小さく試し、実測で有用と分かったものだけを本番に取り入れる。その判断を後から検証できる形で残す。

## 範囲

### 対象

- 知識源の登録簿（data/sources.json）の維持
- 評価記録（evaluations/）の作成と保管
- 月次の新着・改訂確認（cron: knowledge-sources-monthly-check）

### 対象外

- 知識源そのものへの変更（yori を含むユーザーのリポジトリは読み取り専用）
- このリポジトリでの「採用」の実施。採用は取り込む側のプロジェクトで、評価記録と決定の記録をもって行う
- 評価を経ない知識の取り込み

## 構成

<!-- structure-top: .editorconfig, .env.example, .github, .gitignore, .pyre_configuration, .pysa-models, .python-version, AGENTS.md, README.md, data, docs, evaluations, pyproject.toml, requirements.txt, scripts -->

- `data/sources.json`: 知識源の登録簿（スキーマは AGENTS.md の常駐命令を参照）
- `evaluations/`: 評価記録。`YYYY-MM-DD-<slug>.md`、調査レポートの形式＋固定の評価観点
- `docs/`: この記録と、雛形から受け継いだテンプレート類
- `scripts/`: 雛形のフックとセットアップ（土台）
- `.pyre_configuration`: Pysa（データフロー解析、評価関数 ci-pysa）の設定
- `.pysa-models/`: Pysa のリポジトリ内 taint モデル
- `.python-version`、`pyproject.toml`、`requirements.txt`: Python バンドル（muse-workspace の ecosystems/python から取り込み。対象の Python ファイルは scripts/check_trial_wiring.py で、標準ライブラリのみを使う）

配置ルール:

- 新しい知識源は data/sources.json に登録する（評価記録に直接書かない）
- 評価は evaluations/ に1知識源1ファイルで置く
- 採用の記録は、このリポジトリではなく取り込む側のプロジェクト記録に置く

## 運用ルール

- 知識源は読み取り専用の参照である。情報源側には一切手を加えない
- 採用は、評価記録と、取り込む側のプロジェクトでの決定の記録を経てのみ行う
- 情報源の助言と私たちの実測が衝突したら、実測を優先する
- 月次確認（cron）は登録と状態更新までを行い、評価や採用は行わない
- 登録簿の状態語彙と遷移（未評価 → 評価済み → 採用候補 → 試行中 → 採用済み／不採用）の正は source-evaluation スキル。採用・完了のときは、登録簿の note に証跡へのポインタを追記する

## 決定履歴

| 日付 | 決定 | 根拠 | 置き換えた決定 |
| --- | --- | --- | --- |
| 2026-10-27 | 外部知識源の取り込みを、専用リポジトリの登録簿＋ source-evaluation スキルの評価・試行の手順に一元化する | 判断の再現性と、改訂される情報源への追随のため。既存リポジトリに混ぜると記録の関心事が混ざる | なし |
| 2026-10-27 | yori の評価を最初の評価記録とし、部品3件を採用候補・1件を保留とする | 一次情報での調査（~/workspace/research_notes/agents-md-yori-anthropic-20261027/report.md） | なし |
| 2026-10-29 | 登録簿の状態遷移（状態語彙と、採用・完了時の note へのポインタ追記）を source-evaluation スキルに定義し、仕組みとして固定する | 網羅調査の指摘（採用・完了後の登録簿の追随ルールが未定義で、yori と文脈エンジニアリング評価の note が古いままだった）への対応。定義の本文はスキルに置き、この記録には複写しない | 状態遷移が未定義だった従来の運用 |
| 2026-11-13 | 試行1の開始点の文言を精密化する（発動はアプリの新規制作が始まる時点、生成と駆動の実行は最初に駆動可能な面ができた時点）。「アプリ型」の定義を評価記録の試行1の箇所に置く | 2026-11-12 のユーザー決定（検証の深さの3試行の機械的保証）と、同日のユーザー確認によるアプリ型の定義。評価記録 evaluations/2026-11-12-verification-depth.md が正 | 2026-11-12 の試行1の開始点の文言（「ユーザーが触るアプリの新規制作が始まること」） |
| 2026-11-12 | 検証の深さに関する3試行を登録する: 試行1＝アプリ向け検証スキル（e2e 版を第一候補、pstack 版は比較対象）、試行2＝thermos 型監査（セキュリティ／正しさ特化の監査軸）、試行3＝形式検証（対象は関門ガードのマージ判定ロジック）。あわせて e2e と thermos を登録簿へ新規登録する。Devin Review は不採用とし、登録も試行もしない | 2026-11-12 のユーザー決定（検証の深さの4点へ「全て推奨どおり進める」）。発端は検証の深さの棚卸しで、e2e 型の検証・形式検証・レビュー内のセキュリティ監査軸の欠落が確認されたことと、今後はユーザーが触るアプリを積極的に作るという方針の明言。評価と試行の定義は evaluations/2026-11-12-verification-depth.md が正 | 2026-11-02 の pstack 評価における、検証スキルを裏付け・形式検証スキルを保留とした判定（検証系に関する部分） |

## 実装状況

### 実装済み

- リポジトリ作成（雛形から生成、脆弱性アラートと自動セキュリティ修正を有効化）
- 登録簿に6件を登録し、5件の評価が済んでいる（Anthropic 記事3件、Claude の記事1件、yori）。残る未評価1件は Anthropic Engineering の一覧ストリームで、これは評価対象の記事ではなく新着・改訂の検出対象である（設計どおりの状態）
- 評価記録5件（evaluations/2026-10-27-yori.md、2026-10-28-anthropic-building-effective-agents.md、2026-10-28-anthropic-effective-context-engineering.md、2026-10-28-anthropic-effective-harnesses.md、2026-10-28-claude-fold-subagents-into-main-agent-loop.md）
- 試行の状態（定義と配線先宣言の正は各評価記録。ここは状態の要約）:
  - 試行1（yori 候補2＝秘密パターンの単一正化）: 2026-10-28 に試行し、採用済み。決定の記録は muse-workspace のプロジェクト記録
  - 試行2（yori 候補1＝伝播方針）: 保留中。発動条件は bot アカウントのリポジトリ数が8件に達したとき、または週次監査が伝播に関するドリフトを報告したとき。時間枠は持たない（週次監査の棚卸し対象。下記の次のアクション参照）
  - 試行3（yori 候補3＝セッション開始オリエンテーションの最小形）: 保留中。発動条件は新しいプロジェクトの開始が発生したとき、または再開したセッションが再入時にプロジェクト記録からずれたと記録されたとき。時間枠は持たない（棚卸し対象）
  - 試行4（yori 候補4＝レビューゲートの形態設計）: 保留中。発動条件は main に入った変更が後から不備と判明した、または差し戻し（revert）が必要になったとき。時間枠は持たない（棚卸し対象）
  - 剪定試行（文脈エンジニアリング評価の判定1＝ ~/AGENTS.md の高度点検と剪定）: 2026-10-28 に実施済み（完了）。記録は muse-workspace のプロジェクト記録
  - ACI 試行（building-effective-agents 評価の判定1）: 保留中。発動条件は新規のヘルパー／コネクタを作成するとき（その作成物自体を試行対象とする）。時間枠は 2026-12-31
  - features.json 試行（ハーネス評価の判定1）: 保留中。メディアの配信確認・図書館連携プロジェクトの第2段階の着手前に開始する。時間枠は 2026-12-31（それまでに第2段階へ着手していない場合は対象プロジェクトを見直す）
  - 検証の深さの3試行（検証スキル、thermos 型監査、形式検証。定義と配線先宣言の正は evaluations/2026-11-12-verification-depth.md）: 2026-11-12 に登録し、採用候補、未開始。2026-11-13 に試行1の開始点の文言を精密化した（発動はアプリの新規制作が始まる時点、生成と駆動の実行は最初に駆動可能な面ができた時点）。2026-11-13 に試行2・試行3の発動検出（項目B5）を実施した（評価記録へ試行ごとの機械可読な状態行の様式を定め、3試行とも初期状態「未発動 (2026-11-12)」を置き、scripts/check_trial_wiring.py を拡張して「試行N の評価完了なのに試行N+1 が未発動」を検出する。故障ケース 15/15、CI で実走確認）。試行1はアプリ制作の発動待ち、試行2・試行3は実施順序の開始点待ちであり、準備作業は開始点を待たずに行う。時間枠は持たない（棚卸し対象）

### 未実装

- 保留中の試行5件（試行2・試行3・試行4、ACI 試行、features.json 試行）はいずれも発動条件待ちであり、条件が満たされるまで着手しない設計である

## 進捗

- 2026-12-02: 月次確認（knowledge-sources-monthly-check、2026-12-01 実施分）を完了した。登録簿へ新着 10 件を未評価で追加し、jules を「評価済み」から「改訂あり」へ更新（終了予定 2026-12-31 を note へ追記）。着地はコミット 74372e41b83c73e064772ebf8a8dc6d5a290a702。pstack の差分確認と試行の結論を evaluations/2026-11-02-pstack.md へ転記（コミット 64ea671cf4ab8b9fb4a00476eae878d99fe160c4。計数は第207回までの実測へ更新：累計 2175件／境界除き 2160件、近い事例 34件、適用 0件。試行は 3項目とも継続）。対応表の見直しは muse-workspace PR #126 で着地（マージコミット 70d447e8979e5aa2ff82fea9cb6d75b7a8749354）。スキル evals の月次実行（benchmark-checklist 盲検実行）は muse-workspace PR #127 で着地（マージコミット 8aca68baf2fdca683c10b907d1424e9b7b9f4ef9）。「その他の調査・評価の完了」の判定（手順 11）は未完了（AIE 講演の全編解析は未実施のまま、4 層が「一部完了」のまま、検証層の TLA+／Lean 評価は未着手、新着 10 件と jules 改訂は評価未着手）。対象の 5 件への着手は行わない。詳細は確認ログ check-2026-12-01.md（知識源ゴールの hidden_files）。
- 2026-11-13: 試行1の開始点の文言精密化を実施した（検証の深さの3試行の機械的保証の項目A）。評価記録 evaluations/2026-11-12-verification-depth.md の試行1の発動条件を「発動はアプリの新規制作が始まる時点、生成と駆動の実行は最初に駆動可能な面（画面・経路）ができた時点」へ直し、旧文言からの変更点と「アプリ型」の定義（2026-11-12 のユーザー確認）を同記録の試行1の箇所に置いた。本記録の決定履歴と試行の状態の要約へも実施を記録した。着地は land.py 経由で main へ直接（コミット 25478b64bb5c569e64d0ba42f16455934a8e96c2）。checks の workflow run 43263179740 は completed・success。2026-11-12 のユーザー決定による。
  検証記録: ~/workspace/pocock-flow-adoption/work-vd-a/verification-log.md（対象: 試行1の開始点の文言精密化）
- 2026-11-13: 試行2・試行3の発動検出を実施した（検証の深さの3試行の機械的保証の項目B5）。評価記録 evaluations/2026-11-12-verification-depth.md へ試行ごとの機械可読な状態行の様式（`- 試行状態: 試行N=<状態> (<日付>)`、状態は未発動／発動済み／評価完了）を定めて3試行とも初期状態「未発動 (2026-11-12)」を置き、scripts/check_trial_wiring.py を拡張して「試行N の評価完了なのに試行N+1 が未発動」を検出するようにした。故障ケース 15/15、CI で実走確認。着地は land.py 経由で main へ直接（コミット 81f497f2ca189873f4ea97af471d7e23efd38fd4）。checks の workflow run 43269600475 は completed・success で、check-run 3件（checks・environment・taint）はいずれも completed・success。2026-11-12 のユーザー決定による。
  検証記録: ~/workspace/pocock-flow-adoption/work-vd-b5/verification-log.md（対象: 試行2・試行3の発動検出）
- 2026-11-12: 検証の深さの評価（evaluations/2026-11-12-verification-depth.md）を作成し、登録簿へ e2e と thermos を新規登録（いずれも採用候補）、pstack の note へ検証系の再評価へのポインタを追記した。2026-11-12 のユーザー決定に基づく3試行（検証スキル、thermos 型監査、形式検証）を宣言し、実施順序は試行1→試行2→試行3、全試行で枠消費を測定項目に含める。試行の定義と配線先宣言は評価記録が正。深さの要求水準の正本化（Q4）は muse-workspace の README「検証の深さの設計」として並行して実施する（記録は muse-workspace のプロジェクト記録）
  検証記録: ~/workspace/pocock-flow-adoption/evidence/verification-depth-decision.md（対象: 検証の深さの決定の記録と土台の整備）
- 2026-11-08: プロジェクト記録の常駐指示と履歴を分離した（Pocock フロー導入・段階3の展開）。冒頭に「読み方」節を置き、常駐指示の範囲（冒頭メタと目的・範囲・構成・運用ルールの4節）を明示した。規則の実質は変更していない。形の決定と根拠は ~/workspace/pocock-flow-adoption/STAGE3.md が正。
検証記録: ~/workspace/goals/stalled-work-self-audit/hidden_files/aq-183-split-verification.md（対象: knowledge-sources プロジェクト記録の常駐指示と履歴の分離）
- 2026-11-07: brainmaxxing 試行 #2（書き込み時の振り分け＋耐久性テストの取り込み）を開始した（着手判断。2026-11-01 のユーザー決定と 2026-11-03 の6論点決定により前提は揃っており、AQ-109 の処理として開始する）。判定文を ~/AGENTS.md へ設置した（問いと行き先の順序だけ）。試行 #2 の振り分け手順は muse-workspace README「仕事の開始と書き戻し」の「書き戻しの作法」へ追加した（muse-workspace PR #15、コミット 048c559c。2026-11-02 に正本化済みの同節の振り分け・耐久性テストの記述だけでは試行 #2 の行き先体系が不足していたため、群れ検証の指摘を受けて追加した）。試行運用期間は 2026-11-07〜2026-12-07（評価記録の「試験的に1か月運用する」による。時間枠 2027-01-31 は項目の期限のまま）。運用の記録は、書き込みごとの判定と行き先を当日ログへ（README の定めどおり）、試行期間中の振り分け結果の定型要約と試行末の集計（行き先ごとの件数・是正の有無）を本記録の試行 #2 の記録へ残す。登録簿 brainmaxxing の status を「試行中」へ進めた。（2026-11-08 追記: 仕組み化の到達層は (4) 文書のみ。判定の全文は本記録の試行 #2 の記録へ）
  検証記録: ~/workspace/goals/stalled-work-self-audit/hidden_files/aq-134-verify-record-2026-11-08.md（対象: brainmaxxing 試行 #2 の開始）
- 2026-11-06: 雛形 v2.5.0 を取り込んだ（行数チェックの伝播。checks.yml へ行数チェックのステップを追加し、scripts/check_line_counts.py・scripts/test_line_counts.py・scripts/line-count-baseline.json（version 2、実測生成）を追加。宣言の雛形バージョンを v2.3.8→v2.5.0 へ更新。AQ-034）。
- 2026-11-04: Python 契約を 3.12.16 へ更新した（`.python-version` を 3.12.3 から変更）。理由: ubuntu-latest が Ubuntu 26.04 へ移行し、actions/python-versions のマニフェストに 3.12.3 の Ubuntu 26.04 向けビルドが無いため、checks の environment ジョブ（python-version-file で .python-version を参照）が「Python のセットアップ」で失敗する状態だった。muse-workspace で先行実施した修正（コミット e0a77267。3.12 系で 26.04 向けビルドがある最新パッチが 3.12.16）の伝播で、開始日 2026-11-09 の週次監査バッチから前倒しして実施した。リポジトリ内を grep し、3.12.3 の機能的な固定は .python-version のみであることを確認した（taint ジョブの浮動指定 "3.12" は対象外、過去の経緯の文面は書き換えない）。検証結果は muse-workspace のプロジェクト記録の伝播記録へ集約する。
- 2026-10-31: 前倒しした評価として Letta（id `letta`）を評価し、評価記録 `evaluations/2026-10-31-letta.md` を作成、登録簿の status を「評価済み」へ進めた。判定は見送り3件・保留1件で採用候補は無い。メモリの正本を MemFS に置く案の見送りの決め手は、MemFS がエージェント自身の記憶であり、自律書換えと dreaming（背景のサブエージェントによる記憶統合）が人間の承認なしに適用される設計が中核にあること（公式文書が明記）で、書き手と承認の設計が私たちのメモリ運用と正面衝突する。Letta Code の第2ハーネス導入と MemFS の設計取り込みも見送り（後者は既存形とほぼ平行で増分が小さく、git 同期は個人メモリを GitHub へ上げない恒常ルールと衝突）。隔離した下請け「学習役」としての限定利用は保留（継続学習する常駐ペルソナの具体的な仕事の発生が発動条件）。一次事実として、旧世代の Python サーバーは退役し現行は letta-code であること、ローカルでは OpenCode Go が名前付きプロバイダとして使えることを確認した。検証では両リポジトリのスター数・ライセンス・作成日を GitHub メタデータでスポットチェックし一致した。これで層マップの残りの評価10件（brainmaxxing、cline、goose、mem0、letta、langfuse、n8n、litellm、openrouter、cursor）はすべて完了した。

- 2026-10-31: 前倒しした評価として OpenRouter（id `openrouter`）を評価し、評価記録 `evaluations/2026-10-31-openrouter.md` を作成、登録簿の status を「採用候補」へ進めた。判定は3軸: (a) 主供給として OpenCode Go から乗り換える案は見送り（届くモデル群が Go と重なり実質の差が無く、購入時手数料5.5%、前払いクレジットの失効・返金制限、データ経路の拡大が重なる）。(b) 無料モデルだけを使う補助供給は採用候補（試行へ）: 価値は主供給の代替ではなく、Go の枠枯渇時の非常口と無料モデルの試用経路で、条件はクレジット購入なし・自動トップアップ無効・データポリシー最厳・モデル固定・機微でない委任タスクのみ。プロンプトの送信先が増える境界変更のため akapen 整合が前提、時間枠は 2027-01-31。(c) BYOK は見送り（キーを提供元ホストへ預ける形で資格情報の正本と衝突し、そもそも持ち込める直接のプロバイダアカウントが無い）。一次事実として、無料枠は1日50回までで1,000回への増枠は累計10ドル以上の購入歴が条件であること、OpenRouter 自身はプロンプトを既定で保存・学習しない一方で上流プロバイダ側の方針はエンドポイントごとに異なること、2026-08-19 に Stripe が買収に合意したこと（完了の公式発表は未確認として分離）を確認した。

- 2026-10-31: 前倒しした評価として goose（id `goose`）を評価し、評価記録 `evaluations/2026-10-31-goose.md` を作成、登録簿の status を「評価済み」へ進めた。判定は見送り4件・保留2件で採用候補は無い。本体の全面導入の見送りは、エージェントループからスケジューリングまでの全面重複に加え、組み込みメモリ・セッション DB・組み込みスケジューラが正本の一元化と衝突するため。ヘッドレス実行（`goose run`）の下請けとしての限定導入は保留とした: goose のヘッドレスは公式に設計された第一級の面で、私たちの実測で使えない `opencode run` とは対照的に、私たちの欠けている非対話経路に当たる。ただし枠は OpenCode 評価の駆動方式変更（serve／API／ACP）と共通で1つしかなく、発動条件も共通（TUI 駆動がボトルネックになったとき）で、どちらを先に試すかは発動時点の akapen 整合事項として記録した。コマンドベース認証（資格情報を外部コマンドで都度取得する方式）の設計参照も保留。一次事実として、運営は Block から Linux Foundation 配下の Agentic AI Foundation（AAIF）へ移ったこと、権限の既定が完全自律（削除を含む）であること、テレメトリが opt-in であることを確認した。検証ではスター数・ライセンス・作成日を GitHub メタデータでスポットチェックし一致した。なお本評価の「重複」を理由とする部分は相対比較であり、2026-10-31 のユーザーの前提変更（現環境は確定した前提ではない）により、基盤そのものの比較では絶対の却下理由にはならない。

- 2026-10-31: 前倒しした評価として Langfuse（id `langfuse`）を評価し、評価記録 `evaluations/2026-10-31-langfuse.md` を作成、登録簿の status を「採用候補」へ進めた。判定は採用候補1件・保留1件・見送り4件。中心の結論は、Langfuse が現行構成に足すのは委任実行の内部（モデル呼び出し単位の入出力・リトライ・トークン消費）の観測の一点のみで、検証の担保にはならないこと（提供元自身が telemetry であって enforcement ではないと明記）。その一点の価値と実資源消費は机上で決着しないため、常駐導入ではなく、期間限定のセルフホスト検証試行（OpenCode 公式プラグイン連携、対象は個人情報を含まない定型タスクのみ、テレメトリ無効・資源上限・中止条件つき、成功条件5項目）だけを採用候補とした。試行は VM の資源配分とセッション捕捉の境界に触れるため akapen 整合が前提、時間枠は 2027-03-31。本番常駐と Cloud 無料枠（トレース全文を外部に置く形）は見送り、評価機能による決定的チェックの置換も見送り。一次事実として、ライセンスは大半が MIT で ee/ 配下のみ商用ライセンスであること、構成が6サービスで公式の最小ハードウェア仕様の明示が無いこと、2026-01-16 に ClickHouse が買収を発表し MIT とセルフホストの継続を公約したことを確認した。検証ではライセンス表示（NOASSERTION）と作成日を GitHub メタデータでスポットチェックし一致した。

- 2026-10-31: 前倒しした評価として n8n（id `n8n`）を評価し、評価記録 `evaluations/2026-10-31-n8n.md` を作成、登録簿の status を「評価済み」へ進めた。判定は5軸に分離し、見送り3件・保留2件で採用候補は無い。Cron の主経路としての全面導入は見送り（私たちの定期工程の大半はエージェントの判断を含む実行であり決定的エンジンでは代替不能で、定型部分のためだけにスケジュールの正本と資格情報の保管場所を二重化する利益が無く、常駐保守と版追随の負荷だけが恒常化する）。決定的な定型連携の実行部品としての限定導入は、その固有の値打ち（決定的な再現性、ステップ単位の実行履歴、公開 REST API で Muse から駆動可能）を認めたうえで保留（移管に値する定型工程の具体需要が立ったことが発動条件で、資格情報に触れるため akapen 整合を前提に置いた）。n8n Cloud と AI ノードの調整役・実行役利用は見送り。将来の収益化プロダクトの内部エンジンとしての利用は保留（将来判断）。一次事実として、ライセンスの実物は Sustainable Use License v1.0（fair-code でオープンソースではない）であり、内部利用は無償の範囲内だが、エンドユーザーにワークフローを構築させる製品組み込みは不可と公式 FAQ が明記していること、セルフホストでもテレメトリが既定有効であることを確認した。検証ではライセンス表示（NOASSERTION）と作成日を GitHub メタデータでスポットチェックし一致した。

- 2026-10-31: 前倒しした評価として LiteLLM（id `litellm`）を評価し、評価記録 `evaluations/2026-10-31-litellm.md` を作成、登録簿の status を「評価済み」へ進めた。判定は見送り2件・保留1件で採用候補は無い。プロキシをモデル供給の中央ルーターとして常時導入する案の見送りの理由は3つ: (1) 現構成では供給が単一主体で、Muse 自身の供給は製品内蔵でルーターの外にあり、OpenCode Go は内蔵プロバイダで完結するため、一元化できる範囲が原理的に部分的で解決する問題が無い。(2) 予算の強制は Postgres の消費記録が土台で、DB 無しでは予算チェック自体が素通りする（公式ドキュメント明記）ため、効かせるにはプロキシと DB の常時運用が前提になる。(3) 供給網の侵害が2026年に2度あり、2度目（2026-10-21、v1.107.0）は3月の改革の後に公式リリース工程を通過する形で再発した。SDK のみの利用は保留（自前スクリプトからモデル API を直接叩く消費者が現存しない）。Enterprise 機能は見送り。一次事実として、ライセンスは MIT と enterprise/ 配下の商用ライセンスの二重構造であること、資格情報の置き場に Secure Vault を読む口が無く導入すれば正本が二重化することを確認した。検証ではライセンス表示（NOASSERTION）と作成日を GitHub メタデータでスポットチェックし一致した（スター数は時点差で僅差）。

- 2026-10-31: 前倒しした評価として Mem0（id `mem0`）を評価し、評価記録 `evaluations/2026-10-31-mem0.md` を作成、登録簿の status を「評価済み」へ進めた。判定は見送り3件・保留1件で採用候補は無い。本体導入の見送りの理由は、保存形式が LLM の抽出・言い換えた事実と埋め込みであり、原文・帰属・置き換え履歴を持つ私たちのファイル正本の性質と両立しないこと（正本の二重化ではなく正本の喪失になる）。Platform 無料枠は、提供元自身のプライバシーポリシーが無料利用者のインタラクションの学習利用を明記しているため、個人メモリを出す先として不適と判断した。セルフホストを「ファイル正本から作る派生の意味検索索引」として使う案は正本論点を回避できるが、既存メモリ検索の不足が実測されておらず、意味索引の試行は Khoj が先行しているため保留（再評価条件6件を事象依存で記録）。一次事実として、グラフメモリ等の核が OSS から Platform 専用へ移っていること、テレメトリが既定有効であること、料金ページ内部で無料枠の記述が食い違うことを確認した。検証ではスター数・ライセンス・作成日を GitHub メタデータでスポットチェックし一致した。

- 2026-10-31: 前倒しした評価として Cursor（id `cursor`）を評価し、評価記録 `evaluations/2026-10-31-cursor.md` を作成、登録簿の status を「評価済み」へ進めた。判定: 実行役としての導入は見送り。理由は、無料枠が量非公開の試用枠であり Cloud Agents／Automations は Premium（月額 $30）以上で完全無料の制約と衝突すること、GUI 中心で私たちの VM 駆動の原則と合わないこと、全リクエストが提供元のバックエンド経由で BYOK が自律面（Cloud Agents、Automations、CLI、API）に届かず既契約の OpenCode Go の枠を持ち込めないこと、OpenCode と全面重複すること。設計思想の取り込みは保留（既存路線と同方向のため新規試行は作らない）、SDK／Cloud Agents API の部品利用は保留（実行役の能力不足の実測が発動条件）。あわせて「なぜ彼女は Cursor を使うのか」を事実と推測に分けて記録した: 部品レベルの理由表明はあるが製品選定理由の直接の表明は未確認のままであり、彼女の利用実績は市場選定の証拠として使えないことを判定に反映した。一次事実として、Cursor は 2026-08-14 に SpaceX による買収が完了し SpaceXAI に統合されたこと（彼女の現在の所属と同一グループになった）、料金が 2026-10-12 から The X Subscription へ移行したこと、OpenAI がモデル供給終了の意向と 2026-11-12 の期限を提案していること（未実施・未確定）を確認した。検証では買収完了と供給問題を独立した報道でスポットチェックし一致した。

- 2026-10-31: 前倒しした評価として brainmaxxing（id `brainmaxxing`）を評価し、評価記録 `evaluations/2026-10-31-brainmaxxing.md` を作成、登録簿の status を「採用候補」へ進めた。本体導入は見送り（Claude Code の機構に全面依存し私たちの基盤と衝突するうえ、`brain/` が第二のメモリ正本となり正本の一元化に反する）。採用候補は設計取り込みの2件で、いずれも置き場を増やさず既存の記録行為へ判定基準を足す形: (i) 書き込み時の振り分け＋耐久性テストの取り込み（時間枠 2027-01-31）、(ii) meditate 型メモリ監査の取り込み（5分類の棚卸しと蒸留の3条件、時間枠 2027-02-28）。保留は索引の機械的再生成と ruminate 型の過去会話発掘で、いずれも不整合・取りこぼしの実測が発動条件。一次資料で確認した彼女の原則「繰り返す修正は指示文でなく機構に符号化する」は、私たちの仕組み化の層と独立に同方向の設計だった。彼女が現在もこれを使っているかは未確認として分離した。検証ではスター数・ライセンス・作成日・最終 push 日を GitHub メタデータでスポットチェックし一致した（本人のリポジトリは読み取りのみで変更していない）。

- 2026-10-31: 前倒しした評価として Cline（id `cline`）を評価し、評価記録 `evaluations/2026-10-31-cline.md` を作成、登録簿の status を「評価済み」へ進めた。判定: 本体の実行役採用は見送り。理由は能力不足ではなく OpenCode との役割の完全重複で、加えて、権限の決定的な層が OSS には無い（コマンドの安全判定はモデルが付けるフラグ依存で公式が保証外と明記し、CLI の自動承認の既定は on、シェルの許可／拒否リスト自体が存在しない）、テレメトリが既定オン（自分のキーだけでも送信される）、OpenCode Go の専用プロバイダが無く互換経由の到達も未確認、という実測が重なった。ヘッドレス代替候補としての保持は保留（発動条件は OpenCode の TUI 駆動のボトルネック化・破綻、または機械可読な受け渡しの具体的必要。再評価時に測る5項目を評価記録に定義済み）。Cline プロバイダ／ClinePass は見送り。承認設計の思想参照は保留（OpenCode 権限表の設計時点が発動条件）。一次事実として、CLI はヘッドレスが第一級用途に変わっており「VS Code 前提」の旧像は現行では崩れていることを確認した。検証ではライセンス・スター数・作成日を GitHub メタデータでスポットチェックし一致した。

- 2026-10-31: ユーザーの指示（調査・評価・検証を先延ばしにしないこと。開始点は着手してよい日ではなく遅くとも着手する日として扱い、前倒しして次々と進めること。目的は私たちの環境を整えること）を受け、層マップの残りの評価9件（brainmaxxing、cline、goose、mem0、letta、langfuse、n8n、litellm、openrouter）の開始をすべて 2026-10-31 へ前倒しした。あわせて、ユーザーの問いを受けて Cursor（Anysphere）を登録簿へ新規登録し（33件）、実行役の層の比較対象として評価を開始する。Cursor は彼女の主力ハーネスだが、私たちの基盤候補としての評価は未実施だったもの。

- 2026-10-31: 第1陣の評価その3として @anthropic-ai/sandbox-runtime（srt、id `anthropic-sandbox-runtime`）を評価し、評価記録 `evaluations/2026-10-31-anthropic-sandbox-runtime.md` を作成、登録簿の status を「採用候補」へ進めた。判定: srt 本体を封じ込め手段として限定導入し、Pipali の試行（サンドボックス権限モデルの設計取り込み）の実施手段とする案が採用候補（試行へ）。試行は Pipali 側と一本化し、成功条件は本評価の試行案（7項目）が正、akapen 整合が前提、時間枠は Pipali と同じ 2027-02-28。保留は3件（資格情報 mask の適用は Secure Vault との接続が未設計、OpenCode TUI 全体のラップは Linux での pty の扱いが未明、ライブラリ／単体プロキシの組み込みは組み込み先が現存しない）。見送りは3件（承認ゲートの代替化、macOS／Windows 利用、設定なし既定での利用）。一次事実として、Apache-2.0、現行版 0.0.81、位置づけは Beta Research Preview で、Linux では bubblewrap＋seccomp で封じ込める。決定的な注意点は、設定なしの既定では読み取りが無制限になることで、機密保護は私たちの設定ファイルが実体を決める。私たちの VM では bubblewrap が未導入で、導入と userns 制限への対処が試行の前提条件（後者は VM の姿勢変更として akapen の対象）。検証ではライセンス・スター数・最新リリースを GitHub メタデータでスポットチェックし一致した。

- 2026-10-31: 第1陣の評価その2として Model Context Protocol（MCP、id `modelcontextprotocol`）を評価し、評価記録 `evaluations/2026-10-31-modelcontextprotocol.md` を作成、登録簿の status を「採用候補」へ進めた。判定は3軸。(a) コネクタ設計の規格としての取り込みは採用候補（試行へ）。取り込むのは実装ではなく設計規律（操作の型付け、読み書き区別の明示、ツール説明を信頼しない前提、同意と境界の書き方、トークン素通し禁止等の資格情報の原則、状態の明示ハンドル、版の固定）で、試行は既存の ACI 机上点検と同じ発動点に束ねる。認可フロー（OAuth リソースサーバー型）自体の移植は Secure Vault＋仲介モデルと競合するため見送り。(b) 公開 MCP サーバーの利用は保留（第三者サーバーは登録が自己申告・審査なしで、stdio 実行は任意コード実行に等しいため現時点で見送り）。(c) 自前の道具の MCP サーバー化は、ローカル・読み取り専用 stdio に限って採用候補（試行へ）。リモート公開と Registry 登録は見送り。一次事実として、現行仕様は 2026-07-28 版（セッションとハンドシェイクを廃止しステートレス化）、運営は 2025-12-09 に Anthropic が Linux Foundation 配下の Agentic AI Foundation（Anthropic・Block・OpenAI 共同設立）へ寄贈済み、ライセンスの現行方針はコードと仕様が Apache-2.0（「MCP は MIT」とだけ書くのは不正確）を確認した。検証では AAIF 寄贈を Linux Foundation のプレスリリースと MCP 公式ブログでスポットチェックし一致した。評価ファイルの次のアクションのチェックボックス記法は監査の走査対象の形へ正規化した。

- 2026-10-31: opencode の評価を完了した（評価記録は evaluations/2026-10-31-opencode.md）。判定： 本体の全面導入ではなく現行の実行役としての継続利用を根拠つきで明文化し、権限設定の最小導入と版の現行化のみ採用候補（試行へ。akapen 整合が前提、時間枠 2026-11-30。登録簿は「採用候補」）。グローバル設定が無く deny ゼロの状態で実行役が動いていることが最大の発見で、試行の動機になっている。
- 2026-10-31: ユーザーの指示（その他の調査・評価をどんどん進めること。エージェント層の評価だけでは全体の運用・設計を検討できないこと）を受け、評価対象を層ごとに拡張した。層の範囲と各層の状態の正は基盤計画（ゴール文書 ai-base-and-adoption-plan.md）の層マップ。新規登録11件（opencode、modelcontextprotocol、brainmaxxing、cline、goose、mem0、letta、langfuse、n8n、litellm、openrouter）で登録簿は32件になった。あわせて anthropic-sandbox-runtime の評価の開始点を、Pipali のサンドボックス設計取り込み試行の着手判断時から 2026-10-31 へ前倒しした（評価は情報収集であり、試行の扱いは変えない）。第1陣として anthropic-sandbox-runtime、modelcontextprotocol、opencode の評価を開始した。
- 2026-10-31: pipali の評価を完了した（評価記録は evaluations/2026-10-31-pipali.md）。判定： 本体の全面導入は見送り、サンドボックス権限モデルの設計取り込みのみ採用候補（試行へ。akapen 整合が前提、時間枠 2027-02-28。登録簿は「採用候補」）。既定のモデル供給が Pipali Platform の従量課金で完全無料と衝突することが最重要の発見。あわせて、評価中に発見した @anthropic-ai/sandbox-runtime（Anthropic、Apache-2.0）を知識源レジストリへ新規登録した（登録簿は21件）。これで当初候補と追加候補の評価は一巡した。
- 2026-10-31: openbot の評価を完了した（評価記録は evaluations/2026-10-31-openbot.md。当初のドラフトは切断で不完全だったため補完を行い、45,296 バイト・切断マーカー無しを実物で確認してから統合した）。判定： 採用候補は無く、本体導入等はすべて見送り、設計思想の参照のみ保留（再評価は事象依存で時間枠を持たない。登録簿は「評価済み」）。ライセンス PolyForm Noncommercial 1.0.0 が収益化と両立しないことが決め手の一つ。運営主体 Synthetify Labs を一次確認し登録簿の publisher を更新した。
- 2026-10-31: leon の評価を完了した（評価記録は evaluations/2026-10-31-leon.md）。判定： 本体の全面導入は見送り、VM 常駐の限定導入・Satellite・設計思想は保留（採用候補は無く試行は提案しない。再評価は 2.0 正式リリース等の事象依存で時間枠を持たない。登録簿は「評価済み」）。補完調査で未確認だった BYOK を一次確認した（OpenCode Go の専用プロバイダは無い）。テレメトリ既定有効と SECURITY.md 不在、実質単独保守を記録した。
- 2026-10-31: khoj の評価を完了した（評価記録は evaluations/2026-10-31-khoj.md）。判定： 本体の全面導入とクラウド版は見送り、知識検索・回答の部品としての限定導入が採用候補（試行へ。先行試行の判定後に着手判断、akapen 整合が前提、時間枠 2027-01-31。登録簿は「採用候補」）。ライセンス AGPL-3.0 を一次確認した。あわせて、評価中に発見した同じ提供元の Pipali（Apache-2.0、パーソナルAIエージェントそのものの性格）を知識源レジストリへ新規登録した（登録簿は20件）。
- 2026-10-31: openclaw と copilotkit-opendots の評価を完了した（評価記録は evaluations/2026-10-31-openclaw.md と evaluations/2026-10-31-copilotkit-opendots.md）。判定： 両者とも本体の全面導入は見送り。openclaw はゲートウェイ到達経路が保留（Hermes 試行失敗時の代替候補。LINE 対応が Hermes との実質的な差。再判定は Hermes 試行の判定後、時間枠 2026-11-29。登録簿は「評価済み」）。copilotkit-opendots はテンプレート採用が見送り（Alpha のテンプレートで保守の所在が全面的に自分たちになることと、必須の会話基盤 Intelligence を自分の側に置けず会話が提供元クラウドに残ることが決め手）で、設計思想と AG-UI は保留（再評価は事象依存で時間枠を持たない。登録簿は「評価済み」）。両者ともライセンス MIT と BYOK を一次確認し、openclaw では登録時の前提（自分のデバイスが公式の前提）を改訂した。
- 2026-10-31: picoclaw の評価を完了した（評価記録は evaluations/2026-10-31-picoclaw.md）。判定： 採用候補は無く、本体導入は見送り（提供元が v1.0 前の本番投入を禁止。登録簿は「評価済み」）。再評価条件の検出を knowledge-sources-monthly-check の手順7へ組み込み、保存済み定義の読み戻しで確認した（配線先: mechanism:knowledge-sources-monthly-check、時間枠は持たない）。
- 2026-10-31: ironclaw と moltis の評価を完了した（評価記録は evaluations/2026-10-31-ironclaw.md と evaluations/2026-10-31-moltis.md）。判定： 両者とも本体の全面導入は見送り。ironclaw は隔離実行役としての限定導入が採用候補（試行へ。Hermes 試行の判定後に着手判断、akapen 整合が前提、時間枠 2027-01-15。登録簿は「採用候補」）。moltis は到達経路の代替候補として保留（発動条件は Hermes 試行の不採用・失敗、時間枠は持たない。登録簿は「評価済み」）。
- 2026-10-31: zeroclaw と nanoclaw の評価を完了した（評価記録は evaluations/2026-10-31-zeroclaw.md と evaluations/2026-10-31-nanoclaw.md）。判定： 両者とも本体の全面導入は見送り。zeroclaw はゲートウェイ拡張が保留（LINE チャネルが第二段に残る理由。登録簿は「評価済み」）。nanoclaw は資格情報ゲートウェイの設計思想の取り込みが採用候補（試行へ。akapen 整合が前提、時間枠 2026-12-20。登録簿は「採用候補」）で、本体は Claude Code 必須の前提が私たちの基盤と衝突するため見送り。
- 2026-10-31: qwenpaw と nanobot の評価を完了した（評価記録は evaluations/2026-10-31-qwenpaw.md と evaluations/2026-10-31-nanobot.md）。判定： 両者とも本体の全面導入は見送り。qwenpaw はキー不要のローカル実行の下請けが、nanobot は API／SDK 経由の実行部品としての組み込みが、それぞれ採用候補（試行へ）となった。両試行とも Hermes 試行の判定後に着手判断をし、akapen 整合が前提（時間枠は qwenpaw が 2026-12-13、nanobot が 2026-12-15）。登録簿の両者は「採用候補」へ進めた。
- 2026-10-31: パーソナルAIエージェント候補の評価を開始し、筆頭候補 hermes-agent の評価を同日完了した（当初予定の 2026-11-01 から前倒し）。評価記録は evaluations/2026-10-31-hermes-agent.md。判定： 本体の全面導入（第二の常駐エージェント化）は見送り、メッセージングゲートウェイの限定導入は採用候補（試行へ）、学習ループの思想・Honcho・サーバーレス実行は保留。試行は akapen 整合が前提で、時間枠は 2026-11-22。登録簿の hermes-agent は「採用候補」へ進めた。
- 2026-10-31: パーソナルAIエージェントの補完調査（Hermes Agent の分類と候補の漏れの確認）を受け、候補10件を追加登録した（hermes-agent、nanobot、nanoclaw、zeroclaw、ironclaw、moltis、qwenpaw、picoclaw、周辺候補として leon、khoj）。登録簿は合計19件。Hermes Agent は Nous Research のエージェント実行ソフトウェアで、MIT・BYOK 可（キーはローカル保管）と一次情報で確認され、筆頭候補とされた。追加候補はいずれも公式リポジトリでオープンソースと BYOK が確認できたもの。Manus は無料枠のあるホスト型として別枠（未登録）、Instinct は一次情報で無料性が未確認のため登録していない。調査の正本は ~/workspace/research_notes/personal-ai-agent-category-survey-supple-20261031-1053/report.md。

- 2026-10-29: 雛形 v2.0.2 を取り込んだ（patch。内容は muse-template の release.yml の BREAKING CHANGE フッタ判定の是正であり、patch はそのまま伝える区分のため取り込んだ）

- 2026-10-29: 雛形 v2.0.1 を取り込んだ（v2.0.0 はリリース分類器の誤分類によるもので実質的な破壊的変更は無いことを変更内容で確認した。v1.5.0 からの伝播）
- 2026-10-28: 雛形 v1.5.0 を取り込んだ（内容はプロジェクト記録テンプレートへの評価関数の記入欄の追加）

- 2026-10-29: 網羅調査の修正バッチC チェックポイント1（knowledge-sources の記録是正）: 本記録を実態へ更新した（評価済み5件・未評価1件はストリームで設計どおり、各試行の状態と時間枠、最終更新）。あわせて登録簿の状態遷移を source-evaluation スキルに定義し（C2）、登録簿の yori と effective-context-engineering の note に採用・完了へのポインタを追記した
- 2026-10-28: 雛形 v1.3.3 → v1.4.0 を取り込んだ（内容はプロジェクト記録テンプレートへの「保留事項の配線」注記の追加。この記録の「次のアクション」にも同注記を反映）
- 2026-10-27: リポジトリ作成、登録簿の初期登録、yori の評価まで完了

## brainmaxxing 試行 #2 の記録

試行運用期間 2026-11-07〜2026-12-07。振り分け結果の定型要約と試行末の集計（行き先ごとの件数・是正の有無）をここへ残す。試行の定義と成功条件の正本は evaluations/2026-10-31-brainmaxxing.md の試行 #2 の節。着手判断の記録は 2026-11-07 の進捗行。

仕組み化の到達層: (4) 文書のみ。試行期間中は常時層文書（~/AGENTS.md の判定文）と正本手順（muse-workspace README「書き戻しの作法」）による運用のみで、振り分けの実施を強制する仕組み（層 (1)）・決定的に検出する仕組み（層 (2)）・定期的に検出する仕組み（層 (3)）はない。格上げは試行末の評価（2026-12-07）での判断事項として未決（次のアクションへ登録。AQ-138）。

## 課題・問題

- Anthropic Engineering の一覧ページはテキスト取得で描画されず、新着の網羅的な検出には限界がある（月次確認で補う）
- docs/ に雛形由来のテンプレートファイル4件（decision-record-template.md、project-record-template.md、readme-template.md、research-report-template.md）が残っている。雛形リポジトリ側にも同名ファイルがあり、このリポジトリに置く意図は未確認である（2026-10-29 に記録。削除はせず、意図が判明するまで残す）

## 次のアクション

- 保留事項の配線（雛形 v1.4.0 で追加）: 発動条件や期限（時間枠）を持つ保留事項は、その行に「配線先: <種別>:<対象>」（種別は mechanism／repo-doc／local-doc）の宣言を書き、発動時点で構造的に読まれる文書に、この記録のファイル名と「配線先:」ラベルを同じ行に含むポインタ行を置く。期限は「時間枠: YYYY-MM-DD」で同じ行に宣言する。条件を書いただけでは配線したことにならない。
- 時間枠を持たない保留試行（試行2・試行3・試行4）は、週次監査が情報行で棚卸しする対象である（source-evaluation スキルの時間枠の原則による）。棚卸しで長期間発動しないことが続けば、対象や条件の見直しを検討する
- [x] 月次確認（knowledge-sources-monthly-check、初回 2026-11-01）の結果を確認する（2026-11-05 に確認済み。結果: 登録簿33件→34件、追加1件＝Anthropic「Redesigning source control at Anthropic」（published 2026-10-13、updated 2026-10-20）、改訂0件、PicoClaw 再評価条件は未達。追補で Anthropic Engineering 一覧全27件を確認し、2026-10-18 より新しい記事はなく追加は同1件で確定。持ち越しは Claude 記事一覧の後方ページと Web サイトのみの発行元の改訂確認。詳細は 2026-11-01 ログの「知識源の月次確認」節と確認ログ check-2026-11-01.md（知識源ゴールの hidden_files）。結果は 2026-11-01 にユーザーへチャットで報告済み。次回は 2026-12-01）
- [x] Jules（Google）の登録・評価は完了した（evaluations/2026-11-02-jules.md。提供元の終了発表により再評価は行わない。この行は同評価記録の次のアクションの棚卸し先である。配線先: repo-doc:knowledge-sources/docs/project-record.md）（2026-11-05、ユーザーが閉じてよいと決定したため本項目を閉じる。残る作業はない）
- [x] 試行1の開始点の文言精密化（2026-11-13 に実施済み。評価記録 evaluations/2026-11-12-verification-depth.md の試行1を参照。2026-11-12 のユーザー決定による検証の深さの3試行の機械的保証の項目A）
  検証記録: ~/workspace/pocock-flow-adoption/work-vd-a/verification-log.md（対象: 試行1の開始点の文言精密化）
- [x] 試行2・試行3の発動検出（2026-11-13 に実施済み。評価記録 evaluations/2026-11-12-verification-depth.md へ試行ごとの機械可読な状態行の様式を定めて3試行とも初期状態「未発動 (2026-11-12)」を置き、scripts/check_trial_wiring.py を拡張して「試行N の評価完了なのに試行N+1 が未発動」を検出する。故障ケース 15/15、CI で実走確認。着地コミット 81f497f2ca189873f4ea97af471d7e23efd38fd4、checks の workflow run 43269600475 は completed・success、check-run 3件とも completed・success。2026-11-12 のユーザー決定による検証の深さの3試行の機械的保証の項目B5）
  検証記録: ~/workspace/pocock-flow-adoption/work-vd-b5/verification-log.md（対象: 試行2・試行3の発動検出）
- [ ] パーソナルAIエージェント候補の評価を行う。登録済みは13件（openclaw、copilotkit-opendots、openbot、hermes-agent、nanobot、nanoclaw、zeroclaw、ironclaw、moltis、qwenpaw、picoclaw）と周辺候補2件（leon、khoj）。hermes-agent、qwenpaw、nanobot、zeroclaw、nanoclaw、ironclaw、moltis、picoclaw、openclaw、copilotkit-opendots、leon、openbot は評価済み、khoj、pipali は採用候補（評価済み）で、その他は未評価。補完調査の示唆では hermes-agent と qwenpaw が「完全無料運用」の公式裏付けが最も明確で優先候補。openclaw は BYOK が二次情報のみ、copilotkit-opendots と openbot は BYOK が未確認のため、各評価で最初に確認する。評価の論点は各登録項目の note が正本で、ここには複写しない。採用先の想定は共有環境であり、試行に進む場合は source-evaluation スキルの guardrail（重い採用は akapen でユーザーと整合してから）に従う。評価は 2026-10-31 に前倒しして開始し、hermes-agent、qwenpaw、nanobot、zeroclaw、nanoclaw、ironclaw、moltis、picoclaw、openclaw、copilotkit-opendots、khoj、leon、openbot、pipali は同日評価済み（パーソナルAIエージェント候補の評価は一巡した。残りは評価中に新規登録した anthropic-sandbox-runtime で、評価は 2026-10-31 に前倒しして開始した（当初の開始点は pipali のサンドボックス設計取り込み試行の着手判断時だった）。以後も順次進める。ユーザーの指示により、評価の途中で得た有益な情報は新規登録して評価対象に加える）
- [ ] IronClaw の隔離実行役としての限定導入の試行を開始する（評価記録 evaluations/2026-10-31-ironclaw.md の試行案が正本。配線先: repo-doc:knowledge-sources/docs/project-record.md。Hermes 試行の判定後に着手判断をし、試行前に akapen でユーザーと整合することが前提。時間枠: 2027-01-15）
- [ ] ZeroClaw のゲートウェイ試行（LINE チャネル限定）を開始する（評価記録 evaluations/2026-10-31-zeroclaw.md の試行案が正本。配線先: repo-doc:knowledge-sources/docs/project-record.md。Hermes 試行の判定で到達経路拡張の価値が確認できた場合に開始し、試行前に akapen でユーザーと整合することが前提。時間枠: 2026-12-06）
- [ ] NanoClaw の資格情報ゲートウェイ設計思想の取り込み試行を開始する（評価記録 evaluations/2026-10-31-nanoclaw.md の試行案が正本。配線先: repo-doc:knowledge-sources/docs/project-record.md。試行前に akapen でユーザーと整合することが前提。時間枠: 2026-12-20）
- [ ] QwenPaw のローカル実行の下請け試行を開始する（評価記録 evaluations/2026-10-31-qwenpaw.md の試行案が正本。配線先: repo-doc:knowledge-sources/docs/project-record.md。Hermes 試行の判定後に着手判断をし、試行前に akapen でユーザーと整合することが前提。時間枠: 2026-12-13）
- [ ] nanobot の実行部品としての組み込み試行を開始する（評価記録 evaluations/2026-10-31-nanobot.md の試行案が正本。配線先: repo-doc:knowledge-sources/docs/project-record.md。Hermes 試行の判定後に着手判断をし、試行前に akapen でユーザーと整合することが前提。時間枠: 2026-12-15）
- [ ] Khoj の知識検索・回答部品としての限定導入の試行を開始する（評価記録 evaluations/2026-10-31-khoj.md の試行案が正本。配線先: repo-doc:knowledge-sources/docs/project-record.md。先行試行の判定後に着手判断をし、試行前に akapen でユーザーと整合することが前提。時間枠: 2027-01-31）
- [ ] Pipali のサンドボックス権限モデルの設計取り込み試行を開始する（評価記録 evaluations/2026-10-31-pipali.md の試行案が正本。配線先: repo-doc:knowledge-sources/docs/project-record.md。先行試行の判定後に着手判断をし、試行前に akapen でユーザーと整合することが前提。時間枠: 2027-02-28）。実施手段は sandbox-runtime 評価（evaluations/2026-10-31-anthropic-sandbox-runtime.md）で srt 本体に確定し、試行は一本化した（成功条件は同評価の試行案が正）
- [x] @anthropic-ai/sandbox-runtime の評価を行う（2026-10-31 に前倒しで開始し同日完了。評価記録 evaluations/2026-10-31-anthropic-sandbox-runtime.md。判定は採用候補（試行へ）1件で、試行は Pipali の設計取り込み試行と一本化した）
- [x] Model Context Protocol（MCP）を連携規格として評価する（開始日: 2026-10-31。評価記録 evaluations/2026-10-31-modelcontextprotocol.md。判定は3軸で、設計規律の取り込みとローカル読み取り専用 stdio サーバー化が採用候補（試行へ）、公開サーバーの利用は保留）
- [ ] MCP 試行その1（コネクタ設計への MCP 規律の取り込み）: 発動条件は「次の新規コネクタ／ヘルパーの作成時」で、その作成自体を試行対象とし、既存の ACI 机上点検に MCP 由来の点検項目を束ねて適用する。成功条件・範囲は評価記録 evaluations/2026-10-31-modelcontextprotocol.md の試行 #1 が正。時間枠: 2027-03-31（配線先: repo-doc:knowledge-sources/docs/project-record.md）
- [x] MCP 試行その2（読み取り専用 MCP サーバーの試作）: 正本データ1件（media-taste の JSON を想定）への読み取り専用 stdio サーバー1本と手持ちの MCP クライアントからの接続確認まで。成功条件・範囲は評価記録 evaluations/2026-10-31-modelcontextprotocol.md の試行 #5 が正。公開（リモート／Registry 登録）は範囲に含めない。時間枠: 2027-04-30（配線先: repo-doc:knowledge-sources/docs/project-record.md）（2026-11-02 に環境構築の段4 T6 として試行完了。実施時の対象は Muse の作業用台帳3件で、テスト 19/19 合格。本行は完了として閉じる）
- [ ] MCP の再評価は、評価記録 evaluations/2026-10-31-modelcontextprotocol.md の再評価条件（公式 MCP サーバーのみのサービス出現、次の仕様改訂または 2026-07-28 移行の一巡、Registry の GA、自前の道具の消費者の具体化）のいずれかが満たされた場合に開始する。配線先: repo-doc:knowledge-sources/docs/project-record.md 時間枠: 持たない（発動条件が事象依存のため）
- [x] OpenCode（opencode）の評価を行う（2026-10-31 完了。評価記録 evaluations/2026-10-31-opencode.md）
- [x] OpenCode の権限設定の最小導入と版の現行化の試行を開始する（評価記録 evaluations/2026-10-31-opencode.md の試行案が正本。配線先: local-doc:~/AGENTS.md。版の変更を含むため、試行前に akapen でユーザーと整合することが前提。時間枠: 2026-11-30）（2026-11-01 に実施済み。結果は評価記録の「試行結果（2026-11-01 実施）」節が正。本行は完了として閉じる）
- [x] OpenCode の契約プラン名と Extra Usage の現在設定を確認する（評価記録 evaluations/2026-10-31-opencode.md の未確認事項への対応で、資源の月次確認の場で Console の実測として行う。配線先: repo-doc:muse-workspace/docs/project-record.md。時間枠: 2026-11-30）（2026-11-06 に Console API（/api/go/status）の実測で確認。契約プランは Go（product: go、renewalProduct: go。Go Plus ではない）、Extra Usage はオフ（useBalance: false）。当期は 2026-10-18〜2026-11-18。評価の判定 #3c「Extra Usage の有効化は見送り」と一致し、設定の変更は不要。本行は完了として閉じる）
- [ ] brainmaxxing 試行 #2（書き込み時の振り分け＋耐久性テストの取り込み）を行う: 最小範囲と成功条件は evaluations/2026-10-31-brainmaxxing.md の試行案が正。配線先: repo-doc:knowledge-sources/docs/project-record.md 時間枠: 2027-01-31（2026-11-03 決定: 取り込み前に決めるべき事項6論点は、ai-base 側の残件前倒しスプリントで決定済み。実施主体と記録先は「分けて一本化」（定義の正本は本評価記録、進捗の記録先は build-state に一本化、測定と棚卸しは環境構築側）。ゲートの置き場所は「判定文は AGENTS.md、詳細手順は手順側に置き複写しない」。原則のマージは「提案段階では提案せず、適用段階では部分集合・特殊適用が証拠で示された場合に限り統合可」。決定の詳細は ai-base ゴール hidden_files/remaining-work-sprint-2026-11-03.md の B 節が記録先）開始点: 発動条件は着手判断（知識源プロジェクト記録で行う。2026-11-01 のユーザー決定で実物の仕様確認の完了後に取り込みへ進むことが決まり、2026-11-03 の決定で取り込み前の6論点は決定済みのため、着手判断の前提は揃っている）。（着手: 2026-11-07。試行運用期間 2026-11-07〜2026-12-07。判定文は ~/AGENTS.md へ設置済み。詳細手順は muse-workspace README「仕事の開始と書き戻し」の「書き戻しの作法」。着手判断の記録は本記録の 2026-11-07 の進捗行）
- [ ] brainmaxxing 試行 #2 の仕組み化の格上げを試行末の評価で判断する: 試行期間中は層 (4) 文書のみで運用し、振り分けの実施を強制・検出する仕組みはない。試行末（2026-12-07）の評価で、層 (3) の定期的検出または層 (2) の決定的チェックへの格上げの要否を判断する（AQ-138）。開始点: 2026-12-07（試行末の評価時）。
- [ ] brainmaxxing 試行 #3（meditate 型のメモリ監査の取り込み）を行う: 最小範囲と成功条件は evaluations/2026-10-31-brainmaxxing.md の試行案が正。配線先: repo-doc:knowledge-sources/docs/project-record.md 時間枠: 2027-02-28（2026-11-03 決定: 削除・改変の適用経路は「分類と提案までに留め、適用は通常の記録判断の経路に乗せる」。監査の測定は月次資源確認へ相乗りし、監査の実施は本試行として月次起点（毎月1日。2026-11-06 に確定し、定義の正本は評価記録の試行 #3 の節。制御室の受け皿 CR-031）でまず1回行い実績で見直す。担い手は読み取り専用の監査役とメインの分担。常時層の文書も入口管理・測定・監査の対象に含める（私たち側の設計拡大として明記）。個々の削除・改変の適用はユーザーの判断事項として残る。決定の詳細は ai-base ゴール hidden_files/remaining-work-sprint-2026-11-03.md の B 節が記録先）開始点: 発動条件は月次起点（毎月1日）での監査実施（同行の 2026-11-03 決定のとおり）。着手判断は知識源プロジェクト記録で行う（評価記録 evaluations/2026-10-31-brainmaxxing.md L148）。
- [ ] Langfuse の期間限定セルフホスト検証試行を行う: 最小範囲と成功条件は evaluations/2026-10-31-langfuse.md の試行案が正。試行前に akapen でユーザーと整合する。配線先: repo-doc:knowledge-sources/docs/project-record.md 時間枠: 2027-03-31
- [ ] OpenRouter の無料モデルのみの補助供給の試行を行う: 最小範囲と成功条件は evaluations/2026-10-31-openrouter.md の試行案が正。試行前に akapen でユーザーと整合する。配線先: repo-doc:knowledge-sources/docs/project-record.md 時間枠: 2027-01-31
- [x] 層マップの残りの評価を行う（2026-10-31 に全件前倒しで開始し、同日中に10件すべて完了。brainmaxxing、cline、goose、cursor は実行役・知識／メモリの各層、mem0、letta は知識／メモリ、langfuse は検証／観測可能性、n8n は自動化、litellm、openrouter はモデル供給の評価。各評価記録は evaluations/2026-10-31-*.md、層の状態は基盤計画の層マップが正）
- [x] Cursor を実行役の層の比較対象として評価する（開始: 2026-10-31。ユーザーの問いを受けて新規登録。論点は登録簿の note が正本。配線先: repo-doc:knowledge-sources/docs/project-record.md）（評価完了: 2026-10-31。評価記録 evaluations/2026-10-31-cursor.md。判定は見送り（実行役としての導入・Free 枠の試用・選定根拠への利用）と保留（設計思想の取り込みは新規試行なし）。登録簿 status は「評価済み」）
- [ ] OpenClaw のゲートウェイ到達経路の再判定を行う（評価記録 evaluations/2026-10-31-openclaw.md の試行案が正本。配線先: repo-doc:knowledge-sources/docs/project-record.md。Hermes 試行の判定（2026-11-22）を受けた後に行い、試行へ進める場合は試行前に akapen でユーザーと整合することが前提。時間枠: 2026-11-29）
- [ ] Hermes Agent のゲートウェイ限定試行を開始する（評価記録 evaluations/2026-10-31-hermes-agent.md の試行案が正本。配線先: repo-doc:knowledge-sources/docs/project-record.md。試行前に akapen でユーザーと整合することが前提。時間枠: 2026-11-22）
- [ ] 保留中の試行は発動条件が満たされたら開始する（各試行の発動条件と配線先宣言は評価記録が正であり、ここには複写しない）

- [ ] pstack 部分導入の試行と差分確認を行う（取り込み元 0.15.36。知識源の月次確認では版番号と取り込み済みファイルの blob sha の変化を検出して報告し、差分の採否はメインが判断する。試行と評価の定義は evaluations/2026-11-02-pstack.md が正。配線先: repo-doc:knowledge-sources/docs/project-record.md。時間枠: 2026-12-31。差分確認の対象ファイル: pstack/skills/principle-attack-the-premise/SKILL.md、pstack/skills/principle-explain-the-number/SKILL.md、pstack/skills/benchmark-checklist/SKILL.md。各ファイルの blob sha は evaluations/2026-11-02-pstack.md の第2節が正）（開始日: 2026-11-02。段4 T5 の試行開始に伴い原則2件を COORDINATOR_CRITERIA.md v1.1 へ取り込んだ日。差分確認は知識源の月次確認の実施時で、初回判定は 2026-11-05 に実施済み、確定は 2026-12-01 の月次確認）
- [ ] pstack R-16 試行群（試行2、試行3、試行4、試行5、試行6、試行7、試行8、試行9、試行10）を、発動条件に当たる場面の発生時に実施し、評価記録の試行欄へ記録する（定義は evaluations/2026-11-02-pstack.md が正。配線先: repo-doc:knowledge-sources/docs/project-record.md。時間枠: 2027-01-31）
- [ ] Cline の再評価は、評価記録 evaluations/2026-10-31-cline.md の再評価条件が満たされた場合に開始する。配線先: repo-doc:knowledge-sources/docs/project-record.md 時間枠: 持たない（発動条件が事象依存のため）
- [ ] CopilotKit／OpenDots の再評価は、評価記録 evaluations/2026-10-31-copilotkit-opendots.md の再評価条件が満たされた場合に開始する。配線先: repo-doc:knowledge-sources/docs/project-record.md 時間枠: 持たない（発動条件が事象依存のため）
- [ ] Cursor の再評価は、評価記録 evaluations/2026-10-31-cursor.md の再評価条件が満たされた場合に開始する。配線先: repo-doc:knowledge-sources/docs/project-record.md 時間枠: 持たない（発動条件が事象依存のため）
- [ ] Goose の保留事項（アイデア #2、#5）と再評価は、評価記録 evaluations/2026-10-31-goose.md の発動条件・再評価条件が正本。配線先: repo-doc:knowledge-sources/docs/project-record.md 時間枠: 持たない（発動条件が事象依存のため）
- [ ] Leon の再評価は、評価記録 evaluations/2026-10-31-leon.md の発動条件が満たされた場合に行う。配線先: repo-doc:knowledge-sources/docs/project-record.md 時間枠: 持たない（発動条件が事象依存のため）
- [ ] 試行1（アプリ向け検証スキル）を開始する（評価記録 evaluations/2026-11-12-verification-depth.md の試行1が正本。発動条件はユーザーが触るアプリの新規制作の開始であり、時間枠は持たない（事象依存）。配線先: repo-doc:muse-workspace/README.md）
- [ ] 試行2（thermos 型監査）を開始する（同評価記録の試行2が正本。開始点は試行1の評価の完了時点であり、準備作業は開始点を待たずに行う。時間枠は持たない。配線先: local-doc:~/COORDINATOR_CRITERIA.md）（準備作業は 2026-11-13 に実施済み。測定集合の下書き（差し戻し実例7件、故障埋め込み案8件）と thermos 原文の精読。記録は evaluations/2026-11-12-verification-depth.md「準備作業の記録（2026-11-13）」と evaluations/2026-11-13-verification-depth-trial2-prep.md）
- [ ] 試行3（形式検証）を開始する（同評価記録の試行3が正本。開始点は試行2の評価の完了時点であり、準備作業は開始点を待たずに行う。時間枠は持たない。配線先: local-doc:~/workspace/custom-connectors/custom.github-ksk-bot/CONNECTOR.md）（準備作業は 2026-11-13 に実施済み。道具候補5件の一次情報確認と判定の性質56件の列挙。記録は evaluations/2026-11-12-verification-depth.md「準備作業の記録（2026-11-13）」と evaluations/2026-11-13-verification-depth-trial3-prep.md）
- [ ] Letta の保留事項（保留 #3）の再評価は、評価記録 evaluations/2026-10-31-letta.md の再評価条件が満たされた場合に開始する。配線先: repo-doc:knowledge-sources/docs/project-record.md 時間枠: 持たない（発動条件が事象依存のため）
- [ ] LiteLLM の再評価（2件）は、評価記録 evaluations/2026-10-31-litellm.md の再評価条件が満たされた場合に開始する。配線先: repo-doc:knowledge-sources/docs/project-record.md 時間枠: 持たない（発動条件が事象依存のため）
- [ ] Mem0 の再評価は、評価記録 evaluations/2026-10-31-mem0.md の再評価条件が満たされた場合に開始する。配線先: repo-doc:knowledge-sources/docs/project-record.md 時間枠: 持たない（発動条件が事象依存のため）
- [ ] Moltis の再評価は、評価記録 evaluations/2026-10-31-moltis.md の再評価条件が満たされた場合に開始する。配線先: repo-doc:knowledge-sources/docs/project-record.md 時間枠: 持たない（発動条件が事象依存のため）
- [ ] n8n の再評価（判定 #2、#5）は、評価記録 evaluations/2026-10-31-n8n.md の再評価条件が満たされた場合に開始する。配線先: repo-doc:knowledge-sources/docs/project-record.md 時間枠: 持たない（発動条件が事象依存のため）
- [ ] OpenBot の再評価は、評価記録 evaluations/2026-10-31-openbot.md の再評価のトリガが満たされた場合に行う。配線先: repo-doc:knowledge-sources/docs/project-record.md 時間枠: 持たない（発動条件が事象依存のため）
- [ ] PicoClaw の再評価は、評価記録 evaluations/2026-10-31-picoclaw.md の再評価条件が満たされた場合に開始する。検出は知識源の月次確認が担う。配線先: repo-doc:knowledge-sources/docs/project-record.md 時間枠: 持たない（発動条件が事象依存のため）
- [ ] Google Antigravity の再評価は、評価記録 evaluations/2026-11-02-google-antigravity.md の再評価条件が満たされた場合に開始する。配線先: repo-doc:knowledge-sources/docs/project-record.md 時間枠: 持たない（発動条件が事象依存のため）

## ファイルパス

- 登録簿: data/sources.json
- 評価記録: evaluations/
- 手順の正本: ~/workspace/custom-skills/source-evaluation/
- 調査レポート: ~/workspace/research_notes/agents-md-yori-anthropic-20261027/report.md

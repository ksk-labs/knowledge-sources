# 検証の深さ・試行3（形式検証）準備作業の下書き

- 作成日: 2026-11-13
- 位置づけ: 下書き。評価記録 `evaluations/2026-11-12-verification-depth.md` の試行3の準備作業 (a)(b) の調査結果。読み取り専用の調査であり、リポジトリ・キュー・チケットへの変更は行っていない。
- 対象: `~/workspace/custom-connectors/custom.github-ksk-bot/bin/gh_api.py`（全 3010 行。調査時点のローカル写し）
- 試行3の定義（評価記録より）: gh_api.py の PR 関門のマージ判定ロジックの写しを作り、性質の集合として記述して、選定した道具で検証する。本番のガードへの反映は試行の過程では行わない。成功条件 (1) は「判定の性質が列挙され、写しの上で検証が完走する」こと。
- 表記: 行番号はすべて調査時点のローカル写しにおけるもの。一次情報に基づかない主張には「未確認」と明記した。

## (1) 道具候補の一次情報確認

### (1-0) 方法の参照: pstack の形式検証スキル（原文確認済み）

- 取得方法: 公開リポジトリ `cursor/plugins` を 2026-11-13 に git clone（`--depth 1 --filter=blob:none --sparse`）し、該当パスを読み取った。
- コミット: `6e359ce0aba9e927914d8a940510aa2ef66a8f23`（2026-11-12 18:13:17 -0800）
- URL（原文の所在）:
  - `https://github.com/cursor/plugins/blob/main/pstack/skills/create-formal-verification-skill/SKILL.md`
  - `https://github.com/cursor/plugins/blob/main/pstack/skills/maintain-formal-verification-skill/SKILL.md`
  - 関連: `https://github.com/cursor/plugins/blob/main/pstack/skills/statechart/SKILL.md`（TLC の結果の読み取り）
- `create-formal-verification-skill` の要点（原文より）:
  - 問いに道具を合わせる。出来事が悪い順序で起きうるかはモデル検査器（TLA+ が既定、どの言語でも）。コード自体が全入力でどう振る舞うかは、コードに直接走る検証器（SMT 基盤を含む）。上限では足りず全サイズでの成立が必要な性質は証明が必要。
  - その言語で走る検証器が無ければ、その旨を言い、実コードを生成入力でテストする。手書きのモデルで関数を代用しない。
  - リポジトリの開発者が導入・実行できる道具を優先する。
  - 検証は失敗できなければならない（壊した変種で失敗することを示す）。性質やモデルを弱めて通してはならない。検証範囲・上限・仮定を正直に述べる。再実行は1コマンドで安く。対象ファイル・関数と同期コミットを記録する。
  - TLA+ モデルの場合は、結果の読み取りに `/statechart` スキルを使う。
- `maintain-formal-verification-skill` の要点（原文より）:
  - 判定は check ごとに in sync / updated / bug / blocked のいずれか。
  - 検証だけを編集し、製品コードは編集しない。性質が現行コードで失敗したら弱めず報告する。
  - 変更前後で check を実行し、失敗が検証のドリフトかコードのバグかを切り分ける。同期コミットを更新する（blocked の check では動かさない）。
- 試行3への含意: 関門の判定は「出来事の順序」ではなく「1回のマージ要求に対する純粋な判定」に近いので、スキル原文の分類ではコードに直接走る検証器が第一候補、モデル検査器は判定の分岐構造を写す場合の第二候補になる。ただし最終判断は道具選定で決める（未確認事項へ）。

### (1-1) SMT 系: Z3

- 候補名: Z3（Microsoft Research の SMT ソルバー。Python バインディング `z3-solver`）
- 一次情報 URL:
  - 公式ドキュメント（Python API）: `http://z3prover.github.io/api/html/z3.html`
  - PyPI: `https://pypi.org/project/z3-solver/`（最新は 5.4.1.0、2026-11-11 公開。manylinux x86-64 / aarch64、macOS、Windows の wheel あり）
  - 公式リポジトリ: `https://github.com/Z3Prover/z3`
- 無料枠: 無料。ライセンスは MIT（リポジトリ内の `LICENSE.txt` を直接読んで確認。`MIT License`、Copyright (c) Microsoft Corporation）。ローカル実行で課金枠・利用上限は無い。
- Python の判定ロジックへの適合:
  - 適合する面: 判定の純粋な部分（sha の一致、時刻の比較、ページ数の上限、最新 run の選択、真理値の組み合わせ）を SMT の制約として符号化できる。Python API が公式にあり `pip install z3-solver` で入る。
  - 適合しない・工夫が要る面: ガードの判定は正規表現（Python `re`）に強く依存する。SMT-LIB の正規表現と Python `re` の機能は一致しない（例: 合格記録の sha 照合で使う否定後読み `(?<![0-9a-fA-F])` は SMT-LIB の正規表現の範囲外とみられる）。正規表現の意味を写す段階で、写しと実コードの等価性自体が別途の検証対象になる。
  - ガードは GitHub API への I/O（PR・check runs・コメントの読み取り）を含むため、Z3 が直接検証できるのは I/O を切り離した純粋な判定関数の写しに限る。
- 所見: 符号化の自由度が最も高く、写しの検証の基盤として有力。ただし「写しが実コードと同じ判定か」の対応付けは手作業で残る（pstack のいう「コードに真実であること」の保証は別途要る）。

### (1-2) プロパティベース: Hypothesis

- 候補名: Hypothesis（Python のプロパティベーステストライブラリ）
- 一次情報 URL:
  - 公式ドキュメント: `https://hypothesis.readthedocs.io/`（例: `https://hypothesis.readthedocs.io/en/latest/tutorial/introduction.html`）
  - 公式リポジトリ: `https://github.com/HypothesisWorks/hypothesis/`（ドキュメント内に記載）
- 無料枠: 無料。ライセンスは MPL-2.0（公式ドキュメント内に「MPL-2.0 license like the rest of Hypothesis」と明記）。ローカル実行で課金枠は無い。
- Python の判定ロジックへの適合:
  - 適合する面: 純粋な判定関数（合格記録の形式判定、自己申告行の有無、最新 run の選択など）に対し、生成した入力（PR 本文・コメント・check runs の payload）で性質を反例探索できる。`@given` と strategy で入力を生成し、性質が成り立つかを調べる。`hypothesis.extra.ghostwriter`（`hypothesis write`）でテスト関数の雛形を生成できる。
  - 適合しない面: 検証ではなくテストである。通っても「全入力で成り立つ」の証明にはならない（pstack のいう形式検証の「すべての場合」には届かない）。反例が出れば性質の誤りを暴けるが、成功条件 (1) の「検証が完走する」との関係では、Hypothesis 単体では証明の強さが一段弱い。
- 所見: 性質の誤りの発見（反例探し）には最も手軽で、試行の初期段階の道具として有力。形式検証の本命というより、性質の列挙の正しさを洗う前段階・併用候補。

### (1-3) Python コード検証器: CrossHair

- 候補名: CrossHair（Python の記号実行＋SMT による契約検証ツール。`crosshair-tool`）
- 一次情報 URL:
  - 公式ドキュメント: `https://crosshair.readthedocs.io/`
  - PyPI: `https://pypi.org/project/crosshair-tool/`（最新は 0.0.113。`pip install crosshair-tool`）
  - 公式リポジトリ: `https://github.com/pschanely/CrossHair`
- 無料枠: 無料。ライセンスは既定で MIT（リポジトリ内の `LICENSE` を直接読んで確認。「Except when indicated otherwise, all source files are MIT-licensed」。同ファイルは Apache・PSF ライセンスの部分も含む複合構成）。ローカル実行で課金枠は無い。
- Python の判定ロジックへの適合:
  - 適合する面: コードに直接走る検証器で、pstack が優先する系統に当たる。型注釈付きの関数に PEP 316 風の契約（事前条件・事後条件）を書き、`crosshair check` で反例を探索する。純粋な判定ヘルパー（合格記録の形式判定 `_is_pass_record`、自己申告行の有無 `_pr_body_has_declaration`、節の不足 `_pr_body_missing_sections`、フロー種別の解析 `_parse_flow_type` など）が検証の対象になりうる。Z3 を内部で使う（CrossHair は Z3 4.13.0.0 以降を要求）。
  - 適合しない・工夫が要る面: 公式 README 自身が「experimental な状態」と述べている。CPython 3.7 以降のみ対応。検証には型注釈と契約の記述が要る（gh_api.py の現行コードは大半が無注釈の動的コードであり、注釈・契約の追加が前提になる）。GitHub API への I/O を含むガード関数本体は記号実行の対象外で、純粋部分の切り出しが要る。
  - 未確認: 文字列・正規表現まわりの記号実行の対応範囲。PyPI の README と二次情報だけでは、Python `re` のパターンを CrossHair がどこまで記号的に扱えるかは確認できていない（未確認事項へ）。
- 所見: 「コードに直接走る」という点で試行3の趣旨に最も近い。ただし実験段階である点と、正規表現まわりの対応範囲の未確認が選定の留保点。

### (1-4) Python コード検証器: Nagini

- 候補名: Nagini（ETH Zurich の Python 静的検証器。Viper 基盤）
- 一次情報 URL:
  - 公式ページ（ETH Zurich Programming Methodology Group）: `https://www.pm.inf.ethz.ch/research/nagini.html`
  - 公式リポジトリ: `https://github.com/marcoeilers/nagini`
  - 仕様・チュートリアル: 同リポジトリの Wiki（`https://github.com/marcoeilers/nagini/wiki`）
- 無料枠: 無料。ライセンスは MPL-2.0（ETH の公式ページと、Zenodo の成果物 README に「Nagini is available open source under the Mozilla Public License 2.0」と明記）。ローカル実行で課金枠は無い。PyPI から導入できる（ETH 公式ページに記載）。
- Python の判定ロジックへの適合:
  - 適合する面: 健全なモジュール単位の検証器で、メモリ安全性・機能的性質・終了性などを証明できる。Viper の2つのバックエンド（記号実行 Silicon、検証条件生成 Carbon）を使う。
  - 適合しない・工夫が要る面: 入力プログラムは PEP 484 の静的・名目型システム（mypy 相当）に準拠していることが前提で、型検査を通らないプログラムは拒否される。gh_api.py の現行コードは動的コード（dict payload、正規表現、API 呼び出し）が中心で、Nagini の対象にするには静的型付けへの書き換えと仕様注釈の追加が大きく要る。JVM と Viper バックエンド（同梱の JAR）が必要で、導入は pip 1つでは済まない。
  - 未確認: 保守状態（最終更新日・対応 Python バージョンの現況）は今回確認していない。
- 所見: 証明の強さは高いが、対象コードへの要求が最も重い。試行3の写し（純粋な判定関数の抜き出し）を Nagini の入力形に合わせる作業量が大きく、第一候補にはなりにくい。

### (1-5) モデル検査器: TLA+ / TLC

- 候補名: TLA+ / TLC（TLA+ Foundation のモデル検査器）
- 一次情報 URL:
  - 公式ツール配布: `https://github.com/tlaplus/tlaplus/releases`（`tla2tools.jar`）
  - 公式 Wiki（TLC の起動方法）: `https://docs.tlapl.us/using:tlc:start`
  - 公式リポジトリ: `https://github.com/tlaplus/tlaplus`
- 無料枠: 無料。ライセンスは MIT（リポジトリ内の `LICENSE` を直接読んで確認。`MIT License`、Copyright (c) 199? HP Corporation）。ローカル実行で課金枠は無い。実行には Java 11 以降が必要。
- Python の判定ロジックへの適合:
  - 適合する面: pstack の既定（出来事の順序の問いに対するモデル検査器）であり、pstack の `statechart` スキルが TLC の結果の読み取りを担う。pstack の実運用では `mise` で Java と TLC を用意する。マージ判定の分岐構造（時代区分、読み取り失敗時の拒否、pin による TOCTOU 防止）を状態機械として写し、到達可能な状態を網羅的に調べるのには向く。
  - 適合しない面: 検証するのは手書きの TLA+ モデルであり、Python コードそのものではない。モデルとコードの対応付けがずれると、通った検証が別物を証明することになる（`maintain-formal-verification-skill` のいうドリフトの問題）。正規表現の細部（合格記録の形式の境界条件など）はモデルの抽象化で落ちやすく、性質の集合のうち文字列照合の部分には向かない。
  - 補足（未確認の詳細）: 記号的な検査器 Apalache（Z3 基盤）も同じ `.tla` で使えることが二次情報で示されているが、今回 Apalache の公式情報は確認していない。
- 所見: 判定の分岐・時代区分・読み取り失敗の組み合わせの網羅には向くが、コード直結ではない。CrossHair/Z3 系との組み合わせ（分岐構造は TLA+、文字列照合の細部は別道具）の検討材料。

### (1-6) 系統のまとめ

| 系統 | 候補 | 無料 | Python への適合の要点 |
|---|---|---|---|
| SMT | Z3 | 無料・MIT | 純粋判定の符号化に強い。正規表現の写しが課題 |
| プロパティベース | Hypothesis | 無料・MPL-2.0 | 反例探索に手軽。証明にはならない |
| Python 検証器 | CrossHair | 無料・MIT（既定） | コード直結で趣旨に最も近い。実験段階 |
| Python 検証器 | Nagini | 無料・MPL-2.0 | 証明は強いが静的型付けの要求が重い |
| モデル検査器 | TLA+ / TLC | 無料・MIT | 分岐構造の網羅に強い。手書きモデル |

- いずれもローカル実行で課金枠は無く、完全無料の制約に抵触しない。費用の観点では5候補は同等で、選定は適合と作業量で決まる。
- pstack の指針（コードに直接走る検証器を優先し、手書きのモデルは必要な部分だけに限る）に照らすと、第一候補は CrossHair、第二候補は Z3（写しの符号化）、補完として Hypothesis（反例探し）と TLA+（分岐構造のモデル）という並びが素直だが、道具の選定自体は未決定（未確認事項へ）。

## (2) 判定の性質の列挙の下書き

範囲: PR 関門のマージ判定ロジック。対象は `enforce_guards` から呼ばれる次の関数群と、その配線。性質は「マージ要求の入力に対し、ガードが通す／拒否する条件」として書いた。各性質の末尾に根拠（関数名・行番号）を付ける。

共通の前提（配線と拒否の仕組み）:

- P0-1: `enforce_guards` は、いかなる要求も外へ出す前に検査する。最初に失敗したガードがその場で拒否し、後続のガードは走らない。根拠: `enforce_guards`（L357）、呼び出し順（L600、L646-L657）。
- P0-2: 拒否は標準エラーへ理由を出し、プロセスを終了コード 3 で落とす（例外ではなく終了）。根拠: `guard_refuse`（L349-L356）。
- P0-3: マージ経路でのガードの呼び出し順は、迂回経路の拒否 → cron 帰属の照合 → デフォルトブランチへのブランチマージの拒否 → PR 本文の検査 → PR マージの照合（checks・合格記録・自己申告） → アプリ型の検証状態の照合、である。根拠: `enforce_guards`（L600、L646-L650）。
- P0-4: 読み取り（PR・check runs・コメント・デフォルトブランチ・AGENTS.md など）が完了しない場合、原則として拒否する（fail-closed）。ただしアプリ型そのものが読み取れない場合だけ関門は無影響とする（fail-open の例外）。根拠: 各ガード関数の拒否分岐（後述の P-E2、P-E3、P-E5、P-E7、P-C2、P-C3、P-B4、P-G3、P-G4）。

A. マージ対象ヘッドの解決（`_merge_head`、L976-L1026）:

- P-A1: PR マージ経路（`PUT /repos/{owner}/{repo}/pulls/{n}/merge`）では、要求本文の `sha` が40桁の16進数である場合に限り、そのコミットがマージ対象になる。そうでなければ PR の現行ヘッドが対象になる。根拠: `_merge_head`（L976-L1026）。
- P-A2: ブランチマージ経路（`POST /repos/{owner}/{repo}/merges`）では、要求本文の `head` が40桁の16進数ならそれが対象コミットになり、そうでなければブランチ名として `GET /repos/{owner}/{repo}/git/ref/heads/{head}` で解決した sha が対象になる。根拠: `_merge_head`（L976-L1026）。
- P-A3: 対象ヘッドのコミットメッセージはヘルパー自身の `call()` 経由で読み戻され、読めなければ解決は失敗（`None`）になる。根拠: `_merge_head`（L976-L1026）。
- P-A4: ヘッドの帰属値は、コミットメッセージの `Executor:` トレーラー行からのみ取り出される（`Verifier:`・`Integrator:` 行は帰属値として数えない）。根拠: `_executor_values`（L963-L974）、`_TRAILER_RE`（L869）。

B. cron 帰属の照合（`_refuse_on_cron_merge_mismatch`、L1071-L1140）:

- P-B1: cron 帰属値は、要求本文の `commit_message`・`commit_title` 両欄の `Executor:` 値のうち `^cron:[A-Za-z0-9][A-Za-z0-9._-]*$` に一致するものだけである。根拠: `_refuse_on_cron_merge_mismatch`（L1071-L1140）、`_CRON_EXECUTOR_RE`（L868）。
- P-B2: cron 帰属値が1つも無ければ、この照合は何もしない（通す）。根拠: `_refuse_on_cron_merge_mismatch`（L1071-L1140）。
- P-B3: PR マージで要求本文の `sha` が40桁の16進数でない場合、cron 帰属値があれば拒否する（どのコミットに pin するか分からないため）。根拠: `_refuse_on_cron_merge_mismatch`（L1071-L1140）。
- P-B4: cron 帰属値があるのにマージ対象ヘッドが読み戻せなければ拒否する。根拠: `_refuse_on_cron_merge_mismatch`（L1071-L1140）。
- P-B5: cron 帰属値はすべて、マージ対象ヘッドのコミットの `Executor:` 値に含まれていなければならない。1つでも含まれなければ拒否する。根拠: `_refuse_on_cron_merge_mismatch`（L1071-L1140）。
- P-B6: 照合に通った場合、PR マージでは要求本文に `sha` が無ければ解決したヘッド sha を書き込み、ブランチマージでは `head` が解決した sha と違えば sha へ置き換える（検証と実行の間のすり替え防止）。根拠: `_refuse_on_cron_merge_mismatch`（L1071-L1140）。

C. デフォルトブランチへのブランチマージの拒否（`_refuse_on_default_branch_merge`、L1028-L1070）:

- P-C1: この拒否は `POST /repos/{owner}/{repo}/merges` にだけ適用される。PR マージ経路には適用されない。根拠: `_refuse_on_default_branch_merge`（L1028-L1070）。
- P-C2: `base` が指定されていない・文字列でない・空である場合、デフォルトブランチへの着地かどうか判定できないため拒否する。根拠: `_refuse_on_default_branch_merge`（L1028-L1070）。
- P-C3: リポジトリのデフォルトブランチが読み取れない場合、判定できないため拒否する。根拠: `_refuse_on_default_branch_merge`（L1028-L1070）。
- P-C4: `base` がデフォルトブランチと等しい場合、拒否する。`base` がデフォルトブランチと異なる場合、拒否しない（非デフォルトブランチ間の同期は許される）。根拠: `_refuse_on_default_branch_merge`（L1028-L1070）。

D. PR 本文の検査（`_refuse_on_bad_pr_body`、L1214-L1245）:

- P-D1: この検査は PR の作成（`POST /repos/{owner}/{repo}/pulls`）と PR の編集（`PATCH /repos/{owner}/{repo}/pulls/{n}`）に適用される。編集で要求本文に `body` が無い場合は検査しない。根拠: `_refuse_on_bad_pr_body`（L1214-L1245）。
- P-D2: 本文が無い・文字列でない・空白だけの場合、拒否する。根拠: `_refuse_on_bad_pr_body`（L1214-L1245）。
- P-D3: 3つの節（目的・変更範囲・完了条件）は、それぞれ見出し（`#` 1〜6個＋節名）または太字ラベル（`**節名**`）として現れなければならない。1つでも欠ければ拒否する。根拠: `_refuse_on_bad_pr_body`（L1214-L1245）、`_pr_body_missing_sections`（L1202-L1212）、`_PR_BODY_SECTIONS`（L1169）。
- P-D4: 自己申告行は、行頭の空白・箇条書き記号を除き `フロー分岐: <分岐名>` の形で現れなければならず、分岐名は空でないこと。コードフェンスの中の行は数えない。根拠: `_refuse_on_bad_pr_body`（L1214-L1245）、`_pr_body_has_declaration`（L1189-L1200）、`_FLOW_DECLARATION_RE`（L1185-L1187）。
- P-D5: コードは分岐名の値が登録済みの語彙に属するかを検査しない（形だけを見る）。語彙の正本は muse-workspace README の「PR 本文の様式（分岐の自己申告）」にある。根拠: `_FLOW_DECLARATION_RE`（L1185-L1187）に語彙の照合が無いこと。語彙の所在はコード内コメント（L1173-L1183）による。
- P-D6: 作成・編集時の検査には時代区分が無い（いつ作られた PR でも自己申告行を要求する）。根拠: `_refuse_on_bad_pr_body`（L1214-L1245）に作成時刻の参照が無いこと。

E. PR マージの照合（`_refuse_on_unverified_pr_merge`、L1554-L1680）:

- P-E1: この照合は `PUT /repos/{owner}/{repo}/pulls/{n}/merge` にだけ適用される。根拠: `_refuse_on_unverified_pr_merge`（L1554-L1680）。
- P-E2: PR が読み取れない場合、またはヘッドコミットの sha が無い場合は拒否する。根拠: `_refuse_on_unverified_pr_merge`（L1554-L1680）。
- P-E3: PR の `created_at` が読み取れない・解析できない場合、自己申告の要否が判定できないため拒否する。根拠: `_refuse_on_unverified_pr_merge`（L1554-L1680）。
- P-E4: 自己申告行は、PR の作成時刻が `2026-11-11T19:30:00+09:00` 以後の場合に限りマージ時に要求される。それより前に作られた PR はマージ時の自己申告の検査を受けない。根拠: `_refuse_on_unverified_pr_merge`（L1554-L1680）、`_DECLARATION_EFFECTIVE`（L1184）。
- P-E5: ヘッドコミットの check runs はページ単位（100件ずつ、最大10ページ）で読み取られ、読めない・形が想定と違う・総件数（`total_count`）と読み取れた件数が合わない・0件のいずれかの場合、拒否する。根拠: `_refuse_on_unverified_pr_merge`（L1554-L1680）。
- P-E6: 同じ名前の check run が複数ある場合は id が最大のものだけを最新とみなす。最新の run が1つでも `status` が `completed` でない、または `conclusion` が `success` でない場合、拒否する。根拠: `_refuse_on_unverified_pr_merge`（L1554-L1680）。
- P-E7: PR のコメントはページ単位（100件ずつ、最大10ページ）で読み取られ、読めない場合は拒否する。根拠: `_refuse_on_unverified_pr_merge`（L1554-L1680）。
- P-E8: コメントのうち1件でも、ヘッドコミットに対する合格記録（F 群の形式）に当たるものが無ければ拒否する。根拠: `_refuse_on_unverified_pr_merge`（L1554-L1680）。
- P-E9: 照合に通った場合、要求本文の `sha` へ検証済みのヘッド sha を書き込む（検証後に PR ブランチへ push が着地しても、未検証のコミットがマージされないようにする）。根拠: `_refuse_on_unverified_pr_merge`（L1554-L1680）。

F. 合格記録の形式（`_is_pass_record`、L1249-L1270）:

- P-F1: 標題行は、行を strip したものが `独立レビュー合格記録` で始まり、残りが空か、丸括弧で囲まれた接尾辞だけであること。根拠: `_is_pass_record`（L1249-L1270）、`_PASS_RECORD_TITLE`（L1243）。
- P-F2: 判定行は `判定: 合格` の後に丸括弧の注記と句読点だけが続く形でなければならない。`判定: 合格ではない` のような行は合格にならない。根拠: `_is_pass_record`（L1249-L1270）、`_PASS_RECORD_VERDICT`（L1245-L1247）。
- P-F3: ヘッドコミットの sha（全文、または先頭8文字）が、単独のトークンとして現れなければならない。より長い16進文字列の一部分としての出現は数えない（前後が16進数字でないこと）。根拠: `_is_pass_record`（L1249-L1270）。
- P-F4: 標題行・判定行・sha の記載の3つがすべて揃った場合に限り合格記録とみなす（AND 条件）。根拠: `_is_pass_record`（L1249-L1270）。
- P-F5: 標題行・判定行の走査はコメント全文を対象とし、コードフェンスの中の行も数える（自己申告行の検査 P-D4 とは異なり、フェンスの除外が無い）。根拠: `_is_pass_record`（L1249-L1270）にフェンス処理が無いこと。
- P-F6: 合格記録の判定はコメント本文だけを見て行い、投稿者の制限は無い（コード内に投稿者の照合は無い）。根拠: `_is_pass_record`（L1249-L1270）と、その呼び出し元の `any(...)`（`_refuse_on_unverified_pr_merge` 内）に投稿者の参照が無いこと。

G. アプリ型の検証状態の照合（`_refuse_on_unverified_app_verification`、L1465-L1553）:

- P-G1: この照合は `PUT /repos/{owner}/{repo}/pulls/{n}/merge` にだけ適用される。根拠: `_refuse_on_unverified_app_verification`（L1465-L1553）。
- P-G2: PR が読み取れない場合は拒否する（ただし配線順により、この分岐には通常到達しない。E 群の照合が先に同じ読み取り失敗で拒否するため）。根拠: `_refuse_on_unverified_app_verification`（L1465-L1553）、コード内コメント（L1489-L1491）。
- P-G3: ヘッドツリーの `AGENTS.md` が無い・読めない場合は、この照合は何もしない（アプリ型かどうか自体が読めないため、関門は無影響）。根拠: `_refuse_on_unverified_app_verification`（L1465-L1553）。
- P-G4: フロー種別は、`AGENTS.md` の「適用フロー」節に種別の行がちょうど1行だけ残っている場合に限り読める。0行または2行以上の場合は種別は読めず、関門は無影響とする。種別の綴りは `アプリ型`・`アプリ`・`コード`・`調査`・`文書・運用`で、`アプリ型` は `アプリ` として数える。根拠: `_parse_flow_type`（L1342-L1378）、`_section_lines`（L1315-L1340）。
- P-G5: 種別が `アプリ` でない場合、この照合は何もしない。根拠: `_refuse_on_unverified_app_verification`（L1465-L1553）。
- P-G6: 種別が `アプリ` の場合、`docs/project-record.md` が読めない・「検証状態」節が無い・「駆動可能な面の有無」が読めない・`対象外` のいずれかであれば拒否する。根拠: `_refuse_on_unverified_app_verification`（L1465-L1553）、`_parse_verification_state`（L1394-L1432）。
- P-G7: 「駆動可能な面の有無」が `なし` の場合、この照合は何もしない（通す）。根拠: `_refuse_on_unverified_app_verification`（L1465-L1553）。
- P-G8: 「駆動可能な面の有無」が `あり` の場合、記録された所在の verify-* スキルと Feature Map の両方がヘッドツリーに存在しなければならない。所在の記録が無い・所在のパスがツリーに無い・所在の読み取りが完了しないいずれかの場合、拒否する。根拠: `_refuse_on_unverified_app_verification`（L1465-L1553）、`_contents_entry`（L1434-L1463）。
- P-G9: 所在の値は正規化され、空・`<...>` 形・`パス`・`-`・`なし`・`対象外`・`未定`・`未記入` などのプレースホルダーは「記録無し」として扱われる。根拠: `_clean_location`（L1379-L1392）、`_PLACEHOLDER_LOCATIONS`（L1370-L1372）。
- P-G10: 節の切り出しはコードフェンスの中身を除いて行う（フェンス内の見出しは節の開始とみなさない）。根拠: `_section_lines`（L1315-L1340）、`_strip_fenced_code`（L1292-L1313）。

H. 迂回経路の拒否（`_refuse_on_unguarded_merge_routes`、L1682-L1725）:

- P-H1: PR ブランチの更新（`PUT /pulls/{n}/update-branch`）は拒否する（サーバー側で既定メッセージのマージコミットが作られ、帰属・cron 照合を迂回するため）。根拠: `_refuse_on_unguarded_merge_routes`（L1682-L1725）。
- P-H2: フォークの同期（`POST .../merge-upstream`）は拒否する（同上）。根拠: `_refuse_on_unguarded_merge_routes`（L1682-L1725）。
- P-H3: GraphQL の mutation は拒否する。判定は、文字列リテラル（ブロック文字列を含む）とコメントを除去したうえで、 bare の `mutation` という語が現れるかどうかで行う。読み取りの query は通す。無名の shorthand は定義上 query であるため拒否されない。根拠: `_refuse_on_unguarded_merge_routes`（L1682-L1725）、`_graphql_is_mutation`（L1726-L1745）。

I. 写しの範囲外（コードから確認できる、関門が検査しないこと）:

- P-I1: PR マージの照合は、GitHub 側の `mergeable` 状態やブランチ保護・必須レビューを見ない（checks の結論と合格記録だけを見る）。根拠: `_refuse_on_unverified_pr_merge`（L1554-L1680）全文に `mergeable` の参照が無いこと（`grep mergeable` で 0 件）。
- P-I2: PR マージの照合は、PR がドラフトかどうかを見ない。根拠: 同上（`grep draft` で 0 件）。
- P-I3: チェックの結論の照合は、ヘッドコミットの check runs だけを見る（PR のマージコミットや、他のコミットの checks は見ない）。根拠: `_refuse_on_unverified_pr_merge`（L1554-L1680）の読み取り対象が `/commits/{head}/check-runs` であること。
- P-I4: 自己申告行の分岐名の語彙、合格記録の標題の接尾辞の内容、フロー種別の語彙の正本はコードの外（muse-workspace README など）にあり、コードは形だけを検査する。根拠: P-D5、P-G4、およびコード内コメント（L1173-L1183、L1294-L1300 付近の注記）。

## (3) 未確認事項

### 道具選定で決めきれなかった点

- U-1: 道具の選定そのもの。本下書きは候補の一次情報の確認までであり、どの道具でどの性質群を検証するかは決まっていない。pstack の指針ではコードに直接走る検証器が優先だが、CrossHair の正規表現まわりの対応範囲が未確認のため、CrossHair 単体で F 群・D 群まで覆えるかは分からない。
- U-2: CrossHair の文字列・正規表現の記号実行の対応範囲。公式ドキュメント（`https://crosshair.readthedocs.io/`）の詳細は今回読み切っておらず、Python `re` のパターン（特に否定後読み・先読み）を CrossHair が記号的に扱えるかは未確認。
- U-3: Nagini の保守状態。最終更新日、対応する Python バージョンの現況、PyPI の最新版は今回確認していない。選定の判断材料として不足している。
- U-4: Apalache（TLA+ の記号的検査器）の公式情報。TLA+ との組み合わせの検討材料として挙げたが、今回は確認していない。
- U-5: この VM での実行可能性。Python のバージョン、Z3・Hypothesis・CrossHair の導入可否、Java（TLC・Nagini 用）の有無は今回確認していない。試行の実施時に実測が必要。
- U-6: TLA+ の版の固定。TLC の版として v1.7.1 と v1.8.0（プレリリース）が情報として現れたが、どちらを固定するかは決まっていない。pstack の `statechart` スキルは `mise` で Java と TLC を用意すると述べており、版の固定方法は同スキルの原文に委ねる形になる。

### 性質の列挙でコードから確認できなかった点

- U-7: フロー分岐の語彙。登録済みの分岐名の一覧とその正本は muse-workspace README の「PR 本文の様式（分岐の自己申告）」にあり、gh_api.py のコードからは確認できない（P-D5）。写しで語彙を扱う場合は README 側の一次情報の確認が別途要る。
- U-8: GitHub API の `status`・`conclusion` の取りうる値の全体。コードは `completed`・`success` との等価性だけを検査しており、それ以外の値（`cancelled`、`neutral`、`skipped` など）が API から返りうるかは GitHub の公式ドキュメントで確認していない。性質 P-E6 の完全性（取りうる値の列挙）は GitHub API の一次情報が要る。
- U-9: `sha` による pin の GitHub 側の挙動。コードのコメントは「GitHub 自身が、現行ヘッドと異なる sha へのマージを拒否する」と述べているが、GitHub API の公式ドキュメントでの確認は今回行っていない。性質 P-E9・P-B6 の前提として、API 側の確認が残る。
- U-10: check runs の `total_count` とページングの上限（最大10ページ＝1000件）の組み合わせで、1000件を超える check runs を持つヘッドが実際に拒否されることの実測。コードからはそう読める（P-E5）が、実測はしていない。
- U-11: アプリ型の判定で使う `AGENTS.md`・`docs/project-record.md` の様式の正本（muse-template の文言）。コードはテンプレートの文言を前提として解析しており（P-G4、P-G6）、テンプレート側の一次情報の確認は今回行っていない。
- U-12: 性質 P-F5 と P-D4 の非対称（合格記録はフェンス内も数え、自己申告行はフェンス内を数えない）が意図したものかどうか。コードからは非対称であることは確認できるが、意図の記録（決定履歴・検証報告）は今回確認していない。写しでは性質として残し、意図の確認は別途要る。
- U-13: ガード関数の呼び出し順（P0-3）が、将来のガード追加で変わらないことの保証。現行コードの順序は確認済みだが、順序自体を固定する仕組み（テスト・評価関数）の有無は今回確認していない。

### その他

- 本下書きは性質の列挙であり、写しの作成・検証の実行は行っていない。成功条件 (1) の後半「写しの上で検証が完走する」は未実施。
- 行番号は調査時点（2026-11-13）のローカル写しのものであり、gh_api.py が更新されればずれる。写しの作成時に再確認が必要。

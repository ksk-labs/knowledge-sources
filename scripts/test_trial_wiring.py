#!/usr/bin/env python3
"""試行の状態行と試行N+1の未発動検出（scripts/check_trial_wiring.py）の恒常テスト。

評価記録の試行ごとの機械可読な状態行（試行状態: 試行N=<状態> (<日付>)）に
対する検出を、実物のスクリプトを合成ツリーで実行して測る。検出の対象は
「試行N の評価完了なのに試行N+1 が未発動」であり、あわせて状態行の様式の
誤り・重複・宣言の無い状態行・状態行の欠落も測る（黙って検出が外れる形に
しないため）。状態行が1行も無い記録は対象外であること（既存の評価記録へ
遡及して要求しない）も正常系で確認する。

使い方: python3 scripts/test_trial_wiring.py
pytest でも test_fault_cases として同じケース群を走らせる。
標準ライブラリのみ・システム Python で動かす。
"""
import subprocess
import sys
import tempfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / "check_trial_wiring.py"

HEADER = "## 次のアクション\n\n"
FOOTER = "\n## 試行の記録\n\n"


def decl(num):
    return (
        f"- [ ] 試行{num}: 保持する試行。発動条件: テスト条件。"
        " 配線先: local-doc:~/SOMEWHERE.md 時間枠: 持たない\n"
    )


def state(num, value, date="2026-11-12"):
    return f"- 試行状態: 試行{num}={value} ({date})\n"


def record(decls, states, extra=""):
    return HEADER + "".join(decls) + FOOTER + "".join(states) + extra


CASES = [
    ("ok-all-untriggered",
     {"2026-01-01-dummy.md": record(
         [decl(1), decl(2), decl(3)],
         [state(1, "未発動"), state(2, "未発動"), state(3, "未発動")])},
     0, []),
    ("ok-next-triggered",
     {"2026-01-01-dummy.md": record(
         [decl(1), decl(2), decl(3)],
         [state(1, "評価完了", "2026-11-13"), state(2, "発動済み"), state(3, "未発動")])},
     0, []),
    ("ok-next-completed",
     {"2026-01-01-dummy.md": record(
         [decl(1), decl(2), decl(3)],
         [state(1, "評価完了"), state(2, "評価完了"), state(3, "発動済み")])},
     0, []),
    ("ok-format-mention-ignored",
     {"2026-01-01-dummy.md": record(
         [decl(1), decl(2)],
         [state(1, "未発動"), state(2, "未発動")],
         extra="\n様式は `試行状態: 試行N=<状態> (<日付>)` の箇条書きである。\n")},
     0, []),
    ("ok-last-completed",
     {"2026-01-01-dummy.md": record(
         [decl(1), decl(2)],
         [state(1, "評価完了"), state(2, "評価完了")])},
     0, []),
    ("ok-no-state-lines",
     {"2026-01-01-dummy.md": record([decl(1), decl(2), decl(3)], [])},
     0, []),
    ("ok-fenced-state-ignored",
     {"2026-01-01-dummy.md": record(
         [decl(1), decl(2)],
         [state(1, "未発動"), state(2, "未発動")],
         extra="\n```\n- 試行状態: 試行1=評価完了 (2026-11-12)\n```\n")},
     0, []),
    ("fault-next-untriggered",
     {"2026-01-01-dummy.md": record(
         [decl(1), decl(2), decl(3)],
         [state(1, "評価完了", "2026-11-13"), state(2, "未発動"), state(3, "未発動")])},
     1, ["試行1 が評価完了", "試行2 が未発動"]),
    ("fault-second-gap",
     {"2026-01-01-dummy.md": record(
         [decl(1), decl(2), decl(3)],
         [state(1, "評価完了"), state(2, "評価完了", "2026-11-14"), state(3, "未発動")])},
     1, ["試行2 が評価完了", "試行3 が未発動"]),
    ("fault-missing-next-state",
     {"2026-01-01-dummy.md": record(
         [decl(1), decl(2), decl(3)],
         [state(1, "評価完了"), state(3, "未発動")])},
     1, ["試行2 の状態行がありません"]),
    ("fault-malformed-status",
     {"2026-01-01-dummy.md": record(
         [decl(1), decl(2)],
         [state(1, "未発動"), "- 試行状態: 試行2=進行中 (2026-11-12)\n"])},
     1, ["様式が読み取れません"]),
    ("fault-bad-date",
     {"2026-01-01-dummy.md": record(
         [decl(1), decl(2)],
         [state(1, "評価完了", "2026-13-40"), state(2, "未発動")])},
     1, ["日付が解釈できません"]),
    ("fault-duplicate-state",
     {"2026-01-01-dummy.md": record(
         [decl(1), decl(2)],
         [state(1, "未発動"), state(1, "発動済み"), state(2, "未発動")])},
     1, ["試行1 の状態行が重複"]),
    ("fault-orphan-state",
     {"2026-01-01-dummy.md": record(
         [decl(1), decl(2)],
         [state(1, "未発動"), state(2, "未発動"), state(4, "未発動")])},
     1, ["試行4 の状態行がありますが", "宣言がありません"]),
    ("fault-two-digit",
     {"2026-01-01-dummy.md": record(
         [decl(1), decl(2)],
         [state(1, "評価完了"), state(2, "未発動"), state(10, "評価完了")])},
     1, ["試行1 が評価完了", "試行2 が未発動"]),
]


def run_case(evaluations):
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        eval_dir = root / "evaluations"
        eval_dir.mkdir()
        for name, text in evaluations.items():
            (eval_dir / name).write_text(text, encoding="utf-8")
        out = subprocess.run(
            [sys.executable, str(SCRIPT), str(root)],
            capture_output=True, text=True)
        return out.returncode, out.stdout


def check_case(case_id, evaluations, expect_code, expect_fragments):
    code, stdout = run_case(evaluations)
    ok = code == expect_code and all(f in stdout for f in expect_fragments)
    return ok, code, stdout


def main():
    failures = []
    for case_id, evaluations, expect_code, expect_fragments in CASES:
        ok, code, stdout = check_case(case_id, evaluations, expect_code, expect_fragments)
        print(f"{'OK ' if ok else 'NG '} {case_id}: 終了コード {code}（期待 {expect_code}）")
        if not ok:
            failures.append((case_id, code, expect_code, stdout))
    print(f"故障ケース: {len(CASES)} 件中 {len(CASES) - len(failures)} 件が期待どおり")
    return 1 if failures else 0


def test_fault_cases():
    for case_id, evaluations, expect_code, expect_fragments in CASES:
        ok, code, stdout = check_case(case_id, evaluations, expect_code, expect_fragments)
        assert ok, f"{case_id}: 終了コード {code}（期待 {expect_code}）\n{stdout}"


if __name__ == "__main__":
    sys.exit(main())

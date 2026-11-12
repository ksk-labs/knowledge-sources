import datetime
import re
import sys
from pathlib import Path

SELF_REPO = "knowledge-sources"
WIRING_DECL_RE = re.compile(r"配線先[:：]\s*(mechanism|repo-doc|local-doc)[:：](\S+)")
WIRING_DEADLINE_RE = re.compile(r"時間枠[:：]\s*(\d{4})[-/](\d{2})[-/](\d{2})")
WIRING_DEADLINE_START_RE = re.compile(r"時間枠[:：]\s*\d")
WIRING_KEYWORDS = ("試行", "発動条件", "時間枠")
LIST_ITEM_RE = re.compile(r"^\s*[-*] ")
HEADING_RE = re.compile(r"^(#{1,6})\s*")
TRIAL_NUM_RE = re.compile(r"試行\s*(\d+)")
TRIAL_STATE_RE = re.compile(
    r"^\s*[-*]\s+試行状態[:：]\s*試行\s*(\d+)\s*[=＝]\s*"
    r"(未発動|発動済み|評価完了)\s*\((\d{4})-(\d{2})-(\d{2})\)"
)
TRIAL_STATE_HINT_RE = re.compile(r"^\s*[-*]\s+試行状態[:：]")
CHECKBOX_RE = re.compile(r"^\s*[-*] \[[ xX]\]")


def trial_pointer_re(num):
    return re.compile(rf"試行\s*{re.escape(str(num))}(?!\d)")


def without_fenced_lines(lines):
    out = []
    in_fence = False
    for line in lines:
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            out.append("")
            continue
        out.append("" if in_fence else line)
    return out


def indent_of(line):
    return len(line) - len(line.lstrip(" \t"))


def collect_item_block(lines, i):
    block = [lines[i]]
    parent_indent = indent_of(lines[i])
    j = i + 1
    while j < len(lines):
        nxt = lines[j]
        if HEADING_RE.match(nxt):
            break
        if not nxt.strip():
            k = j
            while k < len(lines) and not lines[k].strip():
                k += 1
            if k >= len(lines) or HEADING_RE.match(lines[k]):
                break
            if indent_of(lines[k]) <= parent_indent:
                break
            block.extend(lines[j:k])
            j = k
            continue
        if LIST_ITEM_RE.match(nxt):
            if indent_of(nxt) > parent_indent:
                block.append(nxt)
                j += 1
                continue
            break
        block.append(nxt)
        j += 1
    return block, j


def pending_items(lines):
    lines = without_fenced_lines(lines)
    raw = []
    in_next_actions = False
    section_level = None
    i = 0
    while i < len(lines):
        line = lines[i]
        hm = HEADING_RE.match(line)
        if hm:
            level = len(hm.group(1))
            if "次のアクション" in line:
                if not in_next_actions:
                    in_next_actions = True
                    section_level = level
                elif level <= section_level:
                    section_level = level
            elif section_level is not None and level <= section_level:
                in_next_actions = False
                section_level = None
            i += 1
            continue
        start = None
        if LIST_ITEM_RE.match(line) and "[ ]" in line:
            start = "checkbox"
        elif LIST_ITEM_RE.match(line) and ("[x]" in line or "[X]" in line):
            start = "done"
        elif (
            in_next_actions
            and LIST_ITEM_RE.match(line)
            and "[ ]" not in line
            and "[x]" not in line
            and "[X]" not in line
        ):
            start = "bullet"
        if start is None:
            i += 1
            continue
        block, j = collect_item_block(lines, i)
        raw.append((start, "\n".join(block)))
        i = j
    checkbox_nums = set()
    for start, text in raw:
        if start in ("checkbox", "done"):
            first_line = text.splitlines()[0] if text else ""
            m_rep = TRIAL_NUM_RE.search(first_line)
            if m_rep:
                checkbox_nums.add(m_rep.group(1))
    items = []
    for start, text in raw:
        if start == "done":
            continue
        if start == "bullet":
            mentioned = set(TRIAL_NUM_RE.findall(text))
            if mentioned and mentioned <= checkbox_nums:
                continue
        items.append(text)
    return items


class Checker:
    def __init__(self, root, today):
        self.root = root
        self.today = today
        self.dest_cache = {}
        self.problems = []
        self.infos = []

    def destination(self, kind, target):
        key = (kind, target)
        if key not in self.dest_cache:
            self.dest_cache[key] = self.resolve_destination(kind, target)
        return self.dest_cache[key]

    def resolve_destination(self, kind, target):
        if kind == "repo-doc":
            if "/" not in target:
                return ("unreadable", None)
            repo, path = target.split("/", 1)
            if repo != SELF_REPO:
                return ("external", None)
            try:
                return ("ok", (self.root / path).read_text(encoding="utf-8"))
            except OSError:
                return ("unreadable", None)
        if kind == "mechanism":
            base = target.rsplit("/", 1)[-1]
            if "." not in base:
                return ("unreadable", None)
            return ("external", None)
        return ("external", None)

    def check_item(self, fname, item):
        label = item.strip().splitlines()[0][:60]
        prefix = f"{SELF_REPO}/{fname}"
        problems_before = len(self.problems)
        decls = WIRING_DECL_RE.findall(item)
        if not decls:
            self.problems.append(
                f"{prefix}: 未完了の保留事項に配線先の宣言がありません: {label}"
            )
        rep_match = TRIAL_NUM_RE.search(item)
        trial_nums = {rep_match.group(1)} if rep_match else set()
        external_noted = False
        for kind, target in decls:
            state, dest = self.destination(kind, target)
            if state == "unreadable":
                self.problems.append(
                    f"{prefix}: 配線先を読み取れません（{kind}:{target}）: {label}"
                )
            elif state == "external":
                if not external_noted:
                    self.infos.append(
                        f"{prefix}: 配線先（{kind}:{target}）はこのリポジトリ外のため"
                        f"宣言の形式のみ確認した（宣言先の内容の照合は週次監査が担う）: {label}"
                    )
                    external_noted = True
            elif trial_nums and not any(
                fname in line
                and "配線先" in line
                and any(trial_pointer_re(n).search(line) for n in trial_nums)
                for line in dest.splitlines()
            ):
                self.problems.append(
                    f"{prefix}: 配線先に、試行番号まで一致する『配線先:』ラベルつきの"
                    f"ポインタ行がありません（{kind}:{target}）: {label}"
                )
            elif not trial_nums and not any(
                fname in line and "配線先" in line for line in dest.splitlines()
            ):
                self.problems.append(
                    f"{prefix}: 配線先に『配線先:』ラベルつきのポインタ行がありません"
                    f"（{kind}:{target}）: {label}"
                )
        m_dead = WIRING_DEADLINE_RE.search(item)
        if not m_dead and WIRING_DEADLINE_START_RE.search(item):
            self.problems.append(
                f"{prefix}: 時間枠の期限が読み取れません（判定不能）: {label}"
            )
        if m_dead:
            try:
                deadline = datetime.date(*(int(x) for x in m_dead.groups()))
            except ValueError:
                deadline = None
            if deadline is None:
                self.problems.append(
                    f"{prefix}: 時間枠の日付が解釈できません（{m_dead.group(0)}、判定不能）: {label}"
                )
            elif deadline < self.today:
                self.problems.append(
                    f"{prefix}: 未完了の試行が宣言された時間枠（{deadline.isoformat()}）を過ぎています: {label}"
                )
        elif "発動条件" in item or "試行" in item:
            if len(self.problems) == problems_before:
                self.infos.append(
                    f"{prefix}: 期限を持たない保留事項（棚卸し対象）: {label}"
                )

    def check_trial_states(self, fname, lines):
        # 試行ごとの機械可読な状態行（`- 試行状態: 試行N=<状態> (<日付>)` の
        # 箇条書き）を読む。箇条書きの形に限定するのは、様式を説明する散文
        # の中で同じ文字列に言及しても、状態行として誤読しないためである。
        # 状態行が1行も無い記録は対象外とし、既存の評価記録へ遡及して
        # 要求しない。状態行がある記録では、様式の誤り・重複・宣言の無い
        # 状態行も問題とし、黙って検出が外れる形にしない。
        prefix = f"{SELF_REPO}/{fname}"
        clean = without_fenced_lines(lines)
        states = {}
        seen_state_line = False
        for line in clean:
            if not TRIAL_STATE_HINT_RE.search(line):
                continue
            seen_state_line = True
            label = line.strip()[:60]
            m = TRIAL_STATE_RE.search(line)
            if not m:
                self.problems.append(
                    f"{prefix}: 試行状態行の様式が読み取れません（判定不能）: {label}"
                )
                continue
            num = m.group(1)
            try:
                when = datetime.date(int(m.group(3)), int(m.group(4)), int(m.group(5)))
            except ValueError:
                self.problems.append(
                    f"{prefix}: 試行状態行の日付が解釈できません（判定不能）: {label}"
                )
                continue
            if num in states:
                self.problems.append(f"{prefix}: 試行{num} の状態行が重複しています")
                continue
            states[num] = (m.group(2), when)
        if not seen_state_line:
            return
        declared = set()
        for line in clean:
            if CHECKBOX_RE.match(line):
                m_rep = TRIAL_NUM_RE.search(line)
                if m_rep:
                    declared.add(m_rep.group(1))
        for num in sorted(states, key=int):
            if num not in declared:
                self.problems.append(
                    f"{prefix}: 試行{num} の状態行がありますが、試行{num} の宣言がありません"
                )
        for num in sorted(declared | set(states), key=int):
            if num not in states or states[num][0] != "評価完了":
                continue
            nxt = str(int(num) + 1)
            if nxt not in declared and nxt not in states:
                continue
            if nxt not in states:
                self.problems.append(
                    f"{prefix}: 試行{num} が評価完了なのに、"
                    f"試行{nxt} の状態行がありません（判定不能）"
                )
            elif states[nxt][0] == "未発動":
                self.problems.append(
                    f"{prefix}: 試行{num} が評価完了"
                    f"（{states[num][1].isoformat()}）なのに、試行{nxt} が未発動です"
                )

    def run(self):
        eval_dir = self.root / "evaluations"
        try:
            entries = sorted(eval_dir.iterdir(), key=lambda p: p.name)
        except OSError:
            self.problems.append(
                "保留試行の配線照合ができませんでした（knowledge-sources の evaluations 一覧を読み取れません）"
            )
            return 1
        for entry in entries:
            if not entry.name.endswith(".md"):
                continue
            try:
                text = entry.read_text(encoding="utf-8")
            except OSError:
                self.problems.append(
                    f"保留試行の配線照合ができませんでした（評価記録 {entry.name} を読み取れません）"
                )
                continue
            for item in pending_items(text.splitlines()):
                if not any(k in item for k in WIRING_KEYWORDS):
                    continue
                self.check_item(entry.name, item)
            self.check_trial_states(entry.name, text.splitlines())
        return 1 if self.problems else 0


def main(argv):
    if len(argv) > 1:
        root = Path(argv[1]).resolve()
    else:
        root = Path(__file__).resolve().parent.parent
    checker = Checker(root, datetime.date.today())
    code = checker.run()
    for problem in checker.problems:
        print(f"問題: {problem}")
    for info in checker.infos:
        print(f"情報: {info}")
    print(f"試行配線の検査: 問題 {len(checker.problems)} 件、情報 {len(checker.infos)} 件")
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv))

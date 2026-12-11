#!/usr/bin/env python3
"""纯逻辑自测：identity / compare / roster / problem。

不碰 isolate、不需要 sudo、不改任何状态，随时可以跑：

    python3 judge/tools/selftest_logic.py
"""

from __future__ import annotations

import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from judge import config, db  # noqa: E402
from judge.compare import compare, normalize  # noqa: E402
from judge.problem import list_problems, load_problem  # noqa: E402
from judge.roster import Roster  # noqa: E402

SID = "26803070224"

_failures: list[str] = []
_passed = 0


def check(label: str, got, want) -> None:
    global _passed
    if got == want:
        _passed += 1
    else:
        _failures.append(f"{label}\n    期望: {want!r}\n    实际: {got!r}")


# ---------------------------------------------------------------- 输出比对

def test_compare() -> None:
    # 这些写法上的差异都不该判错
    check("比对 · 完全相同", compare("8\n", "8\n").matched, True)
    check("比对 · 末尾少换行", compare("8", "8\n").matched, True)
    check("比对 · 末尾多换行", compare("8\n\n\n", "8\n").matched, True)
    check("比对 · 行末空格", compare("8   \n", "8\n").matched, True)
    check("比对 · 行末制表符", compare("8\t\n", "8\n").matched, True)
    check("比对 · 行末全角空格", compare("8　\n", "8\n").matched, True)
    check("比对 · Windows 换行", compare("8\r\n", "8\n").matched, True)
    check("比对 · 裸 CR", compare("8\r9\r", "8\n9\n").matched, True)
    check("比对 · 多行", compare("3 5\n8\n", "3 5\n8\n").matched, True)

    # 这些是真不同
    check("比对 · 数值不同", compare("9\n", "8\n").matched, False)
    check("比对 · 少输出一行", compare("8\n", "3 5\n8\n").matched, False)
    check("比对 · 多输出一行", compare("3 5\n8\n", "8\n").matched, False)
    check("比对 · 行首缩进算不同", compare("  8\n", "8\n").matched, False)
    check("比对 · 大小写算不同", compare("abc\n", "ABC\n").matched, False)

    # 差异提示要能直接念给学生听
    d = compare("-5\n", "5\n").diff
    check("比对 · 差异行号", d.line, 1)
    check("比对 · 差异内容", (d.expected, d.actual), ("5", "-5"))
    check("比对 · 差异提示", d.describe(), "第 1 行：期望 `5`，你输出的是 `-5`")
    check(
        "比对 · 缺行提示",
        compare("8\n", "8\n9\n").diff.describe(),
        "第 2 行：期望 `9`，你没有输出这一行",
    )
    check(
        "比对 · 多行提示",
        compare("8\n9\n", "8\n").diff.describe(),
        "第 2 行：多输出了 `9`",
    )

    # 归一化
    check("归一化 · 丢末尾空行", normalize("a\nb\n\n\n"), ["a", "b"])
    check("归一化 · 空输出", normalize(""), [])
    check("归一化 · 只有换行", normalize("\n\n"), [])


# ---------------------------------------------------------------- 花名册

def test_roster() -> None:
    ro = Roster(config.ROSTER_PATH)
    check("花名册 · 人数", ro.reload(), 74)
    check("花名册 · 能查到", ro.lookup("26113050003"), "曹奕伦")
    check("花名册 · 间隔号姓名", ro.lookup("26300980016"), "伊木然·阿合买提江")
    check("花名册 · 查不到", ro.lookup("99999999999"), None)
    check("花名册 · 教师已剔除", ro.lookup("04356"), None)


# ---------------------------------------------------------------- 阅读登记

def test_reads() -> None:
    """登记、查状态、按页收集学号。用临时库，不碰 judge/data/ 里的生产数据。"""
    with tempfile.TemporaryDirectory() as tmp:
        conn = db.connect(Path(tmp) / "t.sqlite3")
        db.init_db(conn)

        first, at = db.mark_read(conn, page="linux-cli", student_id=SID)
        check("登记 · 第一次算新增", first, True)
        check("登记 · 只有一行", db.read_ids(conn, "linux-cli"), {SID})

        # 幂等：重复登记不新增，也不改动首次时间
        again, at2 = db.mark_read(conn, page="linux-cli", student_id=SID)
        check("登记 · 重复不算新增", again, False)
        check("登记 · 重复不改时间", at2, at)
        check("登记 · 重复后仍是一行", db.read_ids(conn, "linux-cli"), {SID})

        # 换一页是另一条记录
        other, _ = db.mark_read(conn, page="git-github", student_id=SID)
        check("登记 · 换一页算新增", other, True)
        check("登记 · 两页互不影响", db.read_at(conn, "linux-cli", SID), at)

        check("登记 · 查得到", db.read_at(conn, "linux-cli", SID), at)
        check("登记 · 没登记过的页", db.read_at(conn, "make", SID), None)
        check("登记 · 没登记过的人", db.read_at(conn, "linux-cli", "26803070225"), None)

        db.mark_read(conn, page="linux-cli", student_id="26803070225")
        check("登记 · 按页收集学号", db.read_ids(conn, "linux-cli"), {SID, "26803070225"})
        check("登记 · 没人登记的页", db.read_ids(conn, "make"), set())
        conn.close()


# ------------------------------------------------------------ 按学号查完成情况

def test_done() -> None:
    """侧边栏标记用的 passed_homeworks：从「学号 → 通过过的作业」这个方向查。"""
    with tempfile.TemporaryDirectory() as tmp:
        conn = db.connect(Path(tmp) / "t.sqlite3")
        db.init_db(conn)

        def submit(homework: str, sid: str, verdict: str) -> None:
            sub = db.create_submission(
                conn,
                homework=homework,
                student_id=sid,
                name="张三",
                source="int main(void){return 0;}",
                client_ip=None,
            )
            db.finish(conn, sub, verdict=verdict, passed=1, total=1)

        submit("作业1", SID, "AC")
        submit("作业2", SID, "WA")
        submit("作业3", SID, "AC")
        submit("作业1", "26803070225", "AC")

        check("完成 · 通过过的作业", db.passed_homeworks(conn, SID), {"作业1", "作业3"})
        check("完成 · 只算 AC", db.passed_homeworks(conn, SID) == {"作业2"}, False)
        check("完成 · 别人不受影响", db.passed_homeworks(conn, "26803070225"), {"作业1"})
        check("完成 · 没交过的人", db.passed_homeworks(conn, "26803070226"), set())

        # 同一题通过两次只算一次
        submit("作业1", SID, "AC")
        check("完成 · 去重", db.passed_homeworks(conn, SID), {"作业1", "作业3"})
        conn.close()


def test_read_pages() -> None:
    """侧边栏标记已读文档用的 read_pages：从「学号 → 登记过的页面」这个方向查。"""
    with tempfile.TemporaryDirectory() as tmp:
        conn = db.connect(Path(tmp) / "t.sqlite3")
        db.init_db(conn)

        check("已读 · 没登记过", db.read_pages(conn, SID), set())

        db.mark_read(conn, page="linux-cli", student_id=SID)
        db.mark_read(conn, page="chapter-3", student_id=SID)
        db.mark_read(conn, page="linux-cli", student_id="26803070225")

        check("已读 · 登记过的页面", db.read_pages(conn, SID), {"linux-cli", "chapter-3"})
        check("已读 · 别人不受影响", db.read_pages(conn, "26803070225"), {"linux-cli"})
        conn.close()


# ---------------------------------------------------------------- 题目

def test_problem() -> None:
    prob = load_problem("作业1")
    check("题目 · 测试点数", prob.total_cases, 5)
    check("题目 · 第一组输入", prob.cases[0].stdin, "3 5\n")
    check("题目 · 第一组期望", prob.cases[0].expected, "8\n")
    check("题目 · 索引从 1 开始", [c.index for c in prob.cases], [1, 2, 3, 4, 5])
    check("题目 · 都还没隐藏", all(not c.hidden for c in prob.cases), True)
    check("题目 · 编译参数", "-std=gnu23" in prob.compile_flags, True)
    check("题目 · 运行内存倍于 cg-mem", prob.run_limits.mem_kb, 2 * prob.run_limits.cg_mem_kb)
    check(
        "题目 · 题目列表",
        [p.slug for p in list_problems()],
        [
            "作业1", "作业2", "作业3", "作业4", "作业5", "作业6", "作业7", "作业8", "作业9",
            "作业10", "作业11", "作业12", "作业13", "作业14", "作业15", "作业16", "作业17",
            "作业18", "作业19", "作业20", "作业21", "作业22", "作业23",
            "作业24", "作业25", "作业26", "作业27", "作业28", "作业29",
        ],
    )


# ---------------------------------------------------------------- main

def main() -> int:
    for fn in (test_compare, test_roster, test_reads, test_read_pages, test_done, test_problem):
        fn()

    print(f"通过 {_passed} 项")
    if _failures:
        print(f"\n失败 {len(_failures)} 项：\n")
        for f in _failures:
            print(f"  · {f}\n")
        return 1
    print("全部通过")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

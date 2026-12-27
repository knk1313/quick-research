"""verify.py を、架空の出典と答えで確かめる（ネットワークを使わない）。"""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "skills/quick-research/scripts/verify.py"

SOURCE = """架空言語ミナトは、2019年に港北大学の研究室が公開したプログラミング言語である。
標準ライブラリーには42個のモジュールがあり、設計者はアオイ・サトウである。
"""

ANSWER = """**一言**：ミナトは、2019年に港北大学の研究室が公開したプログラミング言語である。

**要点**
- 標準ライブラリーには42個のモジュールがある
- 設計者はアオイ・サトウである
- 2021年に版2が出た

**出典**
1. ○ 架空の出典 — 例（2026-01-01）https://example.com/1999
"""


def run(answer: str, source: str) -> subprocess.CompletedProcess:
    work = Path(tempfile.mkdtemp())
    (work / "sources").mkdir()
    (work / "sources" / "1.txt").write_text(source)
    (work / "sources.json").write_text(
        json.dumps([{"id": 1, "url": "https://example.com", "domain": "example.com", "site": "example.com", "published": "2026-01-01", "has_references": False}])
    )
    (work / "answer.md").write_text(answer)
    return subprocess.run(
        [sys.executable, str(SCRIPT), "--answer", str(work / "answer.md"), "--work", str(work)],
        capture_output=True,
        text=True,
    )


class VerifyTest(unittest.TestCase):
    def test_unconfirmed_year_fails(self):
        r = run(ANSWER, SOURCE)
        self.assertEqual(r.returncode, 1, r.stdout)
        self.assertIn("未確認\t年\t2021", r.stdout)
        self.assertIn("OK\t年\t2019\t[1]", r.stdout)
        self.assertIn("OK\t数値\t42\t[1]", r.stdout)
        self.assertIn("OK\t人名\tアオイ・サトウ\t[1]", r.stdout)

    def test_sources_section_is_skipped(self):
        # 出典の節の URL や日付は照合しない
        r = run(ANSWER, SOURCE)
        self.assertNotIn("1999", r.stdout)

    def test_all_confirmed_passes(self):
        answer = ANSWER.replace("- 2021年に版2が出た\n", "")
        r = run(answer, SOURCE)
        self.assertEqual(r.returncode, 0, r.stdout)

    def test_number_inside_another_number_is_unconfirmed(self):
        source = "2019年に公開され、版は3.15、利用者は1,420人である。"
        for wrong in ("19個", "15個", "420人", "42個", "3.1"):
            with self.subTest(wrong):
                r = run(f"**一言**：ミナトの数は{wrong}である。\n", source)
                self.assertEqual(r.returncode, 1, r.stdout)

    def test_same_number_in_another_notation_is_confirmed(self):
        source = "2026.12.15に版3.14.2を公開した。利用者は１３，０００人、拠点は10,15,20の3案。範囲は2019-2021年。①1998年に始まる。速さは1.5倍"
        for right in ("2026年12月15日", "3.14", "3.14.2", "13000人", "13,000人", "20案", "2021年", "1998年", "1.5倍"):
            with self.subTest(right):
                r = run(f"**一言**：ミナトの数は{right}である。\n", source)
                self.assertEqual(r.returncode, 0, r.stdout)

    def test_latin_name_inside_another_word_is_unconfirmed(self):
        source = "人工知能（artificial intelligence）を使うJavaScriptのエンジンで、metadataとGPT-41を扱う。"
        for wrong in ("Intel", "Java", "Meta", "Script", "GPT-4"):
            with self.subTest(wrong):
                r = run(f"**一言**：ミナトは{wrong}を使う。\n", source)
                self.assertEqual(r.returncode, 1, r.stdout)
                self.assertIn(f"未確認\t固有名詞\t{wrong}", r.stdout)

    def test_same_latin_name_in_another_form_is_confirmed(self):
        source = "Python3とLLMsとNode.jsとＡｐｐｌｅのチップで動く。Visual\nStudio Code、github、GPT-4.1、C++に対応する。"
        for right in ("Python", "LLM", "Node", "Node.js", "Apple", "Visual Studio Code", "GitHub", "GPT-4", "GPT-4.1", "C++"):
            with self.subTest(right):
                r = run(f"**一言**：ミナトは{right}に対応する。\n", source)
                self.assertEqual(r.returncode, 0, r.stdout)

    def test_text_right_after_url_is_checked(self):
        # URL の直後に空白なしで続く文を、URL の一部として捨てない
        source = "ミナトのURLは`minato://`で始まり、既定のポートは8042である。"
        for url in ("`https://`", "https://example.com/1999", "（https://example.com/）", "[公式](https://example.com/?v=1999)"):
            with self.subTest(url):
                r = run(f"**一言**：{url}で始まり、既定のポートは9999で、2021年に公開された。\n", source)
                self.assertEqual(r.returncode, 1, r.stdout)
                self.assertIn("未確認\t数値\t9999", r.stdout)
                self.assertIn("未確認\t年\t2021", r.stdout)
                # URL の中の数は照合しない
                self.assertNotIn("1999", r.stdout.split("## 一言・要点の支え")[0])


if __name__ == "__main__":
    unittest.main()

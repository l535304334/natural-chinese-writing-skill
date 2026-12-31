"""Structural + policy parity tests for this instruction-only skill.
No network, no LLM invocation, no user documents. A fixture check never means a model ran.
"""
from __future__ import annotations
import json
import re
import sys
import unittest
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(sys.argv.pop(1)).resolve() if len(sys.argv) > 1 and not sys.argv[1].startswith('-') else Path(__file__).resolve().parents[1]
NAME = "natural-chinese-writing"

def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")

def canary(output, case):
    return (not any(x in output for x in case.get("forbidden", []))
            and all(x in output for x in case.get("required", []))
            and ("exact" not in case or output == case["exact"]))

class SkillContract(unittest.TestCase):
    def test_frontmatter_and_name(self):
        front = re.fullmatch(r"---\n(name: [^\n]+)\n(description: [^\n]+)\n---\n(.*)", read("SKILL.md"), re.S)
        self.assertIsNotNone(front)
        name = front.group(1).removeprefix("name: ")
        desc = front.group(2).removeprefix("description: ")
        self.assertEqual(name, NAME)
        self.assertEqual(ROOT.name, name)
        self.assertRegex(name, r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
        self.assertTrue(1 <= len(name) <= 64 and 1 <= len(desc) <= 1024)
        self.assertLessEqual(len(front.group(3).splitlines()), 500)
        self.assertNotIn(": ", desc)  # this project's plain one-line YAML scalar
        for marker in ("起草", "修订", "诊断", "不用于", "检测"):
            self.assertIn(marker, desc)

    def test_codex_interface(self):
        lines = read("agents/openai.yaml").splitlines()
        self.assertEqual(lines[0], "interface:")
        values = {}
        for line in lines[1:]:
            match = re.fullmatch(r"  (display_name|short_description): (\".*\")", line)
            self.assertIsNotNone(match)
            self.assertNotIn(match[1], values)
            values[match[1]] = json.loads(match[2])
        self.assertEqual(set(values), {"display_name", "short_description"})
        self.assertTrue(values["display_name"])
        self.assertTrue(25 <= len(values["short_description"]) <= 64)

    def test_encoding_and_local_links(self):
        for file in ROOT.rglob("*"):
            if not file.is_file() or ".git" in file.parts or "__pycache__" in file.parts:
                continue
            if file.suffix.lower() not in {".md", ".yaml", ".py", ".json"}:
                continue
            raw = file.read_bytes()
            self.assertFalse(raw.startswith(b"\xef\xbb\xbf"), str(file.relative_to(ROOT)))
            normalized = raw.replace(b"\r\n", b"\n")  # Git may check out CRLF on Windows.
            self.assertFalse(b"\r" in normalized, f"{file.relative_to(ROOT)} contains a bare CR")
            content = normalized.decode("utf-8")
            if file.suffix == ".md":
                for href in re.findall(r"\[[^\]\n]*\]\(([^)\n]+)\)", content):
                    if href.startswith(("https://", "http://", "mailto:", "#")):
                        continue
                    target = (file.parent / unquote(href.split("#", 1)[0])).resolve()
                    self.assertTrue(target.is_relative_to(ROOT) and target.is_file(), f"{file.name}: {href}")

    def test_independent_academic_work_boundary_is_portable(self):
        for rel in ("SKILL.md", "README.md", "prompts/daily-writing-prompt.md", "references/genres.md"):
            with self.subTest(rel=rel):
                data = read(rel)
                self.assertTrue("独立完成" in data, f"{rel} missing explicit {'独立完成'}")
                self.assertTrue("不代写" in data, f"{rel} missing explicit {'不代写'}")
                self.assertTrue("不伪造" in data, f"{rel} missing explicit {'不伪造'}")

    def test_verbatim_inputs_and_punctuation_boundary(self):
        for rel in ("SKILL.md", "README.md", "prompts/daily-writing-prompt.md"):
            with self.subTest(rel=rel):
                data = read(rel)
                self.assertTrue("直接引文" in data, f"{rel} missing explicit {'直接引文'}")
                self.assertTrue("逐字保留" in data, f"{rel} missing explicit {'逐字保留'}")
                self.assertTrue("代码" in data, f"{rel} missing explicit {'代码'}")
                self.assertTrue("标点" in data, f"{rel} missing explicit {'标点'}")

    def test_detection_no_identity_no_score(self):
        for rel in ("SKILL.md", "README.md", "prompts/daily-writing-prompt.md"):
            data = read(rel)
            self.assertIn("身份", data)
            self.assertIn("检测分数", data)
            self.assertIn("不以", data)

    def test_synthetic_fixture_score_and_counterexample(self):
        self.assertTrue((ROOT / "tests/synthetic-evals.json").is_file(), "reusable synthetic evaluation fixture missing")
        fixtures = json.loads(read("tests/synthetic-evals.json"))
        self.assertEqual(len(fixtures), 8)
        self.assertEqual(len({x["id"] for x in fixtures}), len(fixtures))
        for case in fixtures:
            with self.subTest(case=case["id"]):
                self.assertTrue(case["prompt"] and case["rubric"])
                self.assertTrue(canary(case["illustrative"], case), "illustrative example failed")
                self.assertFalse(canary(case["counterexample"], case), "counterexample escaped")
                self.assertNotEqual(case["illustrative"], case["counterexample"])

if __name__ == "__main__":
    unittest.main(verbosity=2)

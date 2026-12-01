#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Guides stay outside the case schema and render as their own preview pages."""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_preview as bp


GUIDE_MD = """# 示例图解指南

这是一句话摘要。后面还有第二句，不应当进卡片。

![封面](images/cover.jpg)

正文保留，包括这一段。

https://example.com/bare-url
"""


class GuidePreviewTests(unittest.TestCase):
    def test_title_and_one_sentence_summary(self):
        title, summary = bp.guide_title_summary(GUIDE_MD)
        self.assertEqual(title, "示例图解指南")
        self.assertEqual(summary, "这是一句话摘要。")

    def test_body_keeps_intro_and_only_lifts_h1(self):
        body = bp.guide_body_markdown(GUIDE_MD)
        self.assertNotIn("# 示例图解指南", body)
        self.assertIn("这是一句话摘要。后面还有第二句，不应当进卡片。", body)
        html_body = bp.guide_body_html(body)
        self.assertIn("images/cover.jpg", html_body)
        self.assertIn('href="https://example.com/bare-url"', html_body)
        self.assertNotIn("<h1>", html_body)

    def test_guides_are_not_cases(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            guide = root / "guides" / "demo"
            (guide / "images").mkdir(parents=True)
            (guide / "README.md").write_text(GUIDE_MD, encoding="utf-8")
            (guide / "images" / "cover.jpg").write_bytes(b"jpg")
            cases = root / "cases" / "x"
            cases.mkdir(parents=True)
            (cases / "2026-01-01-sample.md").write_text(
                "---\n"
                "title: 示例案例\n"
                "slug: sample\n"
                "group: x\n"
                "author: 作者\n"
                "source_url: https://example.com/post\n"
                "source_label: 原文\n"
                "published: '2026-01-01'\n"
                "summary: 案例摘要\n"
                "tags: []\n"
                "---\n\n"
                "# 示例案例\n\n"
                "**一句话要点：** 要点\n",
                encoding="utf-8",
            )
            loaded_cases = bp.load_cases(cases_dir=root / "cases")
            loaded_guides = bp.load_guides(guides_dir=root / "guides")
            self.assertEqual([c["slug"] for c in loaded_cases], ["sample"])
            self.assertEqual([g["slug"] for g in loaded_guides], ["demo"])
            self.assertEqual(loaded_guides[0]["summary"], "这是一句话摘要。")

            home = bp.build_home(loaded_cases, guides=loaded_guides)
            self.assertIn("当前共 1 条", home)
            self.assertIn('href="index.html#guides">指南</a>', home)
            self.assertIn('href="guides/demo/index.html"', home)
            self.assertIn('src="guides/demo/images/cover.jpg"', home)
            self.assertIn("这是一句话摘要。", home)
            self.assertNotIn("不应当进卡片", home)

            preview = root / "preview"
            bp.publish_guides(loaded_guides, preview)
            page = (preview / "guides" / "demo" / "index.html").read_text(encoding="utf-8")
            self.assertIn("../../assets/styles.css", page)
            self.assertIn("images/cover.jpg", page)
            self.assertTrue((preview / "guides" / "demo" / "images" / "cover.jpg").is_file())
            self.assertIn("示例图解指南", page)
            self.assertIn("后面还有第二句", page)

    def test_home_without_guides_omits_guide_nav(self):
        item = {
            "group": "x",
            "title": "示例",
            "slug": "example",
            "summary": "s",
            "author": "a",
            "tags": [],
            "published": "2026-01-01",
            "use_cases": "",
            "cover": "",
            "video": "",
        }
        home = bp.build_home([item], guides=[])
        self.assertIn("当前共 1 条", home)
        self.assertNotIn("#guides", home)
        self.assertNotIn(">指南</a>", home)


if __name__ == "__main__":
    unittest.main()

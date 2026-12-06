#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Public catalog keeps only cases with a reusable prompt and a real cover."""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_preview as bp


def case_md(body: str, *, cover: str = "") -> dict:
    return {
        "title": "示例",
        "slug": "sample",
        "group": "x",
        "author": "作者",
        "source_url": "https://example.com/post",
        "source_label": "原文",
        "published": "2026-01-01",
        "summary": "摘要里写了有提示词，但这不算正文。",
        "tags": [],
        "cover": cover,
        "body": body,
        "rel": "cases/x/sample.md",
        "use_cases": "",
        "video": "",
    }


PROMPT = """
## 可复制的提示词或关键步骤

下面是原文：

```text
Build a seaside quay in Blender. Step 1 lock the concept image. Step 2 model every prop. Step 3 export glTF and check the camera.
```
"""

SUMMARY_ONLY = """
## 可复制的提示词或关键步骤

整理没有完整提示词原文，下面不编造。

```text
关键做法：把模型拆成若干零件，分成几个装配阶段，从地面往上装。
```
"""

STEPS = """
## 可复制的提示词或关键步骤

```text
① 把参考图和平面图交给模型，用它们决定尺寸、材质和光。图像只锁定气氛，尺寸以平面图为准。
```

```text
② 按部位分开制作，改一处就只重跑那一段，不要整场景推倒重来。灯光和相机留到最后统一。
```
"""

HEADING_INSIDE = """
## 可复制的提示词或关键步骤

```text
Build a night park.

## Delivery

Work only inside the output folder and render one deterministic frame at a time for the final clip.
```

## 备注

没有把这段算丢。
"""


class CatalogVisibilityTests(unittest.TestCase):
    def test_summary_mention_is_not_a_prompt(self):
        item = case_md("## 可复制的提示词或关键步骤\n\n原文没有抄出提示词。\n")
        self.assertFalse(bp.has_reusable_prompt(item["body"]))

    def test_fenced_prompt_counts(self):
        self.assertTrue(bp.has_reusable_prompt(PROMPT))

    def test_labeled_summary_block_does_not_count(self):
        self.assertFalse(bp.has_reusable_prompt(SUMMARY_ONLY))

    def test_short_step_blocks_count_together(self):
        self.assertTrue(bp.has_reusable_prompt(STEPS))

    def test_heading_inside_fence_does_not_end_the_section(self):
        self.assertTrue(bp.has_reusable_prompt(HEADING_INSIDE))
        section = bp.prompt_section(HEADING_INSIDE)
        self.assertIn("Work only inside the output folder", section)
        self.assertNotIn("没有把这段算丢", section)

    def test_install_command_alone_does_not_count(self):
        body = """
## 可复制的提示词或关键步骤

```text
npx mojulo init
```
"""
        self.assertFalse(bp.has_reusable_prompt(body))

    def test_real_cover_file_is_required(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            media = root / "preview" / "media" / "sample"
            media.mkdir(parents=True)
            cover = media / "cover.jpg"
            cover.write_bytes(b"\xff\xd8\xff\xe0" + b"x" * 9000)
            item = case_md(PROMPT, cover="preview/media/sample/cover.jpg")
            old = bp.ROOT
            bp.ROOT = root
            try:
                bp.annotate_visibility([item])
            finally:
                bp.ROOT = old
            self.assertTrue(item["has_cover"])
            self.assertTrue(item["public"])

    def test_missing_cover_keeps_the_page_out_of_the_catalog(self):
        item = case_md(PROMPT, cover="")
        bp.annotate_visibility([item])
        self.assertTrue(item["has_prompt"])
        self.assertFalse(item["has_cover"])
        self.assertFalse(item["public"])
        self.assertEqual(item["withheld_reason"], "缺效果图")

    def test_placeholder_cover_does_not_count(self):
        item = case_md(PROMPT, cover="preview/media/sample/placeholder.jpg")
        self.assertFalse(bp.has_real_cover(item))


if __name__ == "__main__":
    unittest.main()

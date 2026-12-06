#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate preview/ static site and refresh README.md index from case markdown.

Standalone guides under guides/<slug>/README.md are rendered separately.
They are ordinary GitHub Markdown and are not counted as cases.
"""
from __future__ import annotations

import datetime
import json
import html
import re
import shutil
from pathlib import Path

import markdown
import yaml

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "cases"
GUIDES = ROOT / "guides"
PREVIEW = ROOT / "preview"
_BARE_URL = re.compile(r"(?<![\(\<\"'])(https?://[^\s<>)\]]+)")

GROUP_LABEL = {"x": "X（原 Twitter）", "zhihu": "知乎", "xiaohongshu": "小红书", "bilibili": "B站", "other": "其他来源"}
GROUP_ORDER = ["x", "zhihu", "xiaohongshu", "bilibili", "other"]
TZ = "Asia/Shanghai"


def today_in_shanghai() -> str:
    """Calendar date for the preview footer, in Asia/Shanghai."""
    tz = datetime.timezone(datetime.timedelta(hours=8))
    try:
        from zoneinfo import ZoneInfo

        tz = ZoneInfo(TZ)
    except Exception:
        pass
    return datetime.datetime.now(tz).date().isoformat()


TODAY = today_in_shanghai()

# Prefer these tags as filter chips, then fill with the rest by frequency.
PINNED_TAGS = [
    "提示词", "Blender", "室内", "建筑", "场景", "角色",
    "Three.js", "Godot", "Unity", "工具链", "城市生成", "验收",
]


def load_cases(cases_dir: Path | None = None) -> list[dict]:
    base = CASES if cases_dir is None else cases_dir
    items = []
    for path in sorted(base.rglob("*.md")):
        raw = path.read_text(encoding="utf-8")
        if not raw.startswith("---"):
            raise SystemExit(f"missing front matter: {path}")
        _, fm, body = raw.split("---", 2)
        meta = yaml.safe_load(fm)
        meta["body"] = body.strip()
        meta["path"] = path
        try:
            meta["rel"] = path.relative_to(ROOT).as_posix()
        except ValueError:
            meta["rel"] = path.as_posix()
        meta["slug"] = meta.get("slug") or path.stem
        items.append(meta)
    items.sort(key=lambda m: (GROUP_ORDER.index(m["group"]) if m["group"] in GROUP_ORDER else 9,
                              m.get("published") or "9999",
                              m["title"]), reverse=False)
    # actually we want newest first within a group
    items.sort(key=lambda m: (
        GROUP_ORDER.index(m["group"]) if m["group"] in GROUP_ORDER else 9,
        -(int((m.get("published") or m.get("collected") or "1970-01-01").replace("-", "") or 0)),
        m["title"],
    ))
    return items


def md_to_html(text: str) -> str:
    # Drop the duplicate H1 and the one-liner already shown in the page header.
    lines = text.splitlines()
    if lines and lines[0].startswith("# "):
        lines = lines[1:]
        if lines and lines[0].strip() == "":
            lines = lines[1:]
    if lines and lines[0].startswith("**一句话要点：**"):
        lines = lines[1:]
        if lines and lines[0].strip() == "":
            lines = lines[1:]
    text = "\n".join(lines)
    return markdown.markdown(
        text,
        extensions=["fenced_code", "tables", "sane_lists"],
    )


def guide_title_summary(text: str) -> tuple[str, str]:
    """Title from the leading H1, card summary from the first sentence after it."""
    lines = text.splitlines()
    title = ""
    index = 0
    if lines and lines[0].startswith("# "):
        title = lines[0][2:].strip()
        index = 1
    while index < len(lines) and not lines[index].strip():
        index += 1
    paragraph: list[str] = []
    while index < len(lines) and lines[index].strip() and not lines[index].startswith(("#", "!", ">", "-", "|")):
        paragraph.append(lines[index].strip())
        index += 1
    summary = " ".join(paragraph).strip()
    if "。" in summary:
        summary = summary.split("。", 1)[0] + "。"
    return title, summary


def guide_body_markdown(text: str) -> str:
    """Lift only the leading H1. Keep the intro paragraph in the article body."""
    lines = text.splitlines()
    if lines and lines[0].startswith("# "):
        lines = lines[1:]
        if lines and lines[0].strip() == "":
            lines = lines[1:]
    return "\n".join(lines).strip() + "\n"


def linkify_bare_urls(text: str) -> str:
    """Turn bare http(s) URLs into Markdown autolinks, leaving existing links alone."""
    def repl(match: re.Match) -> str:
        raw = match.group(1)
        url = raw.rstrip(".,;，。")
        return f"<{url}>{raw[len(url):]}"
    return _BARE_URL.sub(repl, text)


def guide_body_html(text: str) -> str:
    rendered = markdown.markdown(
        linkify_bare_urls(text),
        extensions=["fenced_code", "tables", "sane_lists"],
    )
    return rendered.replace("<table>", '<div class="table-scroll"><table>').replace("</table>", "</table></div>")


def load_guides(guides_dir: Path | None = None) -> list[dict]:
    """Read guides/<slug>/README.md without the case YAML schema."""
    base = GUIDES if guides_dir is None else guides_dir
    if not base.is_dir():
        return []
    items = []
    for readme in sorted(base.glob("*/README.md")):
        raw = readme.read_text(encoding="utf-8")
        title, summary = guide_title_summary(raw)
        items.append({
            "slug": readme.parent.name,
            "title": title or readme.parent.name,
            "summary": summary,
            "body": raw,
            "readme": readme,
        })
    return items


def date_label(item: dict) -> str:
    if item.get("published"):
        return f"{item['published']} 发布"
    if item.get("collected"):
        return f"{item['collected']} 收录"
    return ""


_FENCE = re.compile(r"```[^\n]*\n(.*?)```", re.S)
_QUOTE = re.compile(r"(?:^|\n)((?:>[^\n]*(?:\n|$))+)")
_INSTALL_LINE = re.compile(
    r"^(?:git clone|npx |pip[0-9]? |npm |pnpm |yarn |uv |curl |codex mcp|codex plugin|/plugin )",
    re.I,
)
_SUMMARY_PREFIXES = ("关键做法", "提示词原文要点")
_IMAGE_MAGIC = (b"\xff\xd8", b"\x89PNG", b"GIF8", b"RIFF")
_MIN_COVER_BYTES = 8 * 1024
# A copied prompt or step block shorter than this is only a mention, not reusable body.
_MIN_PROMPT_CHARS = 80


def prompt_section(body: str) -> str:
    """Return the reusable-prompt section, ignoring headings inside code fences."""
    lines = body.splitlines()
    start = None
    for index, line in enumerate(lines):
        if line.startswith("## 可复制的提示词或关键步骤"):
            start = index + 1
            break
    if start is None:
        return ""
    in_fence = False
    end = len(lines)
    for index in range(start, len(lines)):
        if lines[index].startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence and lines[index].startswith("## "):
            end = index
            break
    return "\n".join(lines[start:end])


def _is_install_block(text: str) -> bool:
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    return bool(lines) and all(_INSTALL_LINE.match(line) for line in lines)


def reusable_prompt_texts(body: str) -> list[str]:
    """Copied prompt or step text inside the prompt section.

    Counts fenced code and contiguous blockquotes. Does not count the YAML
    summary, install-only commands, or blocks the page itself labels as a
    summary because the full prompt was not copied.
    """
    section = prompt_section(body)
    texts: list[str] = []
    for raw in _FENCE.findall(section):
        text = raw.strip()
        if not text or text.startswith(_SUMMARY_PREFIXES) or _is_install_block(text):
            continue
        texts.append(text)
    outside_fences = _FENCE.sub("", section)
    for raw in _QUOTE.findall(outside_fences):
        text = re.sub(r"^> ?", "", raw, flags=re.M).strip()
        if text and not text.startswith(_SUMMARY_PREFIXES):
            texts.append(text)
    return texts


def has_reusable_prompt(body: str) -> bool:
    texts = reusable_prompt_texts(body)
    return sum(len(text) for text in texts) >= _MIN_PROMPT_CHARS


def has_real_cover(item: dict) -> bool:
    """True when the catalog card can show a real cover file.

    Cards render item['cover']. An empty field becomes the placeholder
    「原帖未附结果图」, so a media file that is not wired to cover does not count.
    """
    cover = item.get("cover") or ""
    if not cover or any(token in cover.lower() for token in ("placeholder", "missing", "todo")):
        return False
    path = ROOT / cover
    if not path.is_file():
        return False
    if path.suffix.lower() not in {".jpg", ".jpeg", ".png", ".webp", ".gif"}:
        return False
    if path.stat().st_size < _MIN_COVER_BYTES:
        return False
    head = path.read_bytes()[:12]
    return head.startswith(_IMAGE_MAGIC)


def annotate_visibility(items: list[dict]) -> None:
    for item in items:
        item["has_prompt"] = has_reusable_prompt(item.get("body") or "")
        item["has_cover"] = has_real_cover(item)
        item["public"] = bool(item["has_prompt"] and item["has_cover"])
        if item["public"]:
            item["withheld_reason"] = ""
        elif not item["has_prompt"] and not item["has_cover"]:
            item["withheld_reason"] = "缺提示词和效果图"
        elif not item["has_prompt"]:
            item["withheld_reason"] = "缺提示词"
        else:
            item["withheld_reason"] = "缺效果图"


def media_list(item: dict) -> list[str]:
    images = item.get("images") or []
    if isinstance(images, str):
        images = [images]
    images = [p for p in images if p]
    cover = item.get("cover") or ""
    if cover and cover not in images:
        images = [cover, *images]
    return images


def site_media(path: str, prefix: str) -> str:
    rel = path[len("preview/"):] if path.startswith("preview/") else path
    return prefix + rel


def card_media_html(item: dict) -> str:
    cover = item.get("cover") or ""
    if not cover:
        label = GROUP_LABEL.get(item["group"], item["group"])
        return f"""<div class="card-media card-media-empty">
              <span class="ph-source">{html.escape(label)}</span>
              <span class="ph-note">原帖未附结果图</span>
            </div>"""
    play = '<span class="card-play">有视频</span>' if item.get("video") else ""
    return f"""<div class="card-media">
              <img class="card-cover" src="{html.escape(site_media(cover, ""))}" alt="">
              {play}
            </div>"""


def case_media_html(item: dict) -> str:
    images = media_list(item)
    video = item.get("video") or ""
    src = item.get("source_url") or ""
    if not images and not video:
        link = f'<a href="{html.escape(src)}">打开原文</a>' if src else "打开原文"
        return f'<p class="result-missing">这条原帖没有可放入页面的结果图。请{link}查看作者发布的内容。</p>'
    gallery = ""
    if images:
        imgs = "".join(
            f'<img src="{html.escape(site_media(p, "../"))}" alt="{html.escape(item["title"])}">'
            for p in images
        )
        gallery = f'<div class="result-gallery">{imgs}</div>'
    vid = ""
    if video:
        poster = f' poster="{html.escape(site_media(images[0], "../"))}"' if images else ""
        vid = f"""<video class="result-video" controls playsinline preload="metadata"{poster}>
            <source src="{html.escape(site_media(video, "../"))}" type="video/mp4">
          </video>"""
    author = item.get("author") or "原作者"
    who = f'<a href="{html.escape(src)}">{html.escape(author)}</a>' if src else html.escape(author)
    note = f"效果来自 {who} 的公开原帖。"
    if video:
        note += "页面里的视频是短预览，完整成片请打开原文。"
    return f"""<figure class="result-media">
        {gallery}
        {vid}
        <figcaption>{note}</figcaption>
      </figure>"""


def page_shell(
    title: str,
    main: str,
    extra_nav: str = "",
    is_home: bool = False,
    *,
    depth: int | None = None,
    show_guides: bool = False,
) -> str:
    if depth is None:
        depth = 0 if is_home else 1
    prefix = "../" * depth
    guides_link = f'<a href="{prefix}index.html#guides">指南</a>' if show_guides else ""
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)}</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@400;500;600;700&family=Noto+Serif+SC:wght@600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{prefix}assets/styles.css">
</head>
<body>
  <header class="site-header">
    <div class="inner wrap">
      <a class="logo" href="{prefix}index.html">AI 建模案例库</a>
      <nav class="nav">
        {extra_nav}{guides_link}
        <a href="{prefix}index.html#how">怎么用</a>
        <a href="{prefix}index.html#catalog">浏览案例</a>
      </nav>
    </div>
  </header>
  {main}
  <footer class="site-footer">
    <div class="wrap">
      <p>案例均整理自原作者的公开内容，供学习参考，不是本库作者的作品。转载或商用请遵守原作者和平台许可。</p>
      <p>预览页生成于 {TODAY}（{TZ}）。打开本文件夹中的 index.html 即可浏览，无需启动服务器。</p>
    </div>
  </footer>
  <script src="{prefix}assets/app.js"></script>
</body>
</html>
"""


def guide_card_html(guide: dict) -> str:
    # No data-card: catalog filters must not hide or count guide entries.
    slug = html.escape(guide["slug"])
    cover = guide["readme"].parent / "images" / "cover.jpg"
    if cover.is_file():
        media = f"""<div class="card-media">
              <img class="card-cover" src="guides/{slug}/images/cover.jpg" alt="">
            </div>"""
    else:
        media = """<div class="card-media card-media-empty">
              <span class="ph-source">指南</span>
              <span class="ph-note">暂无封面</span>
            </div>"""
    return f"""
            <a class="card" href="guides/{slug}/index.html">
              {media}
              <div class="card-body">
                <div class="card-meta">
                  <span class="badge badge-guide">指南</span>
                </div>
                <h3>{html.escape(guide["title"])}</h3>
                <p>{html.escape(guide.get("summary") or "")}</p>
              </div>
            </a>"""


def guides_home_html(guides: list[dict]) -> str:
    if not guides:
        return ""
    cards = "".join(guide_card_html(guide) for guide in guides)
    return f"""
    <section class="guides" id="guides">
      <div class="wrap">
        <h2>图解指南</h2>
        <p>这些是独立的阅读页，不计入下面的案例条数。配图来自原作者公开教程，仅供学习对照。</p>
        <div class="cards">
          {cards}
        </div>
      </div>
    </section>
"""


def build_home(items: list[dict], guides: list[dict] | None = None) -> str:
    guides = guides or []
    by_group: dict[str, list] = {}
    for it in items:
        by_group.setdefault(it["group"], []).append(it)

    tag_count: dict[str, int] = {}
    for it in items:
        for t in it.get("tags") or []:
            tag_count[t] = tag_count.get(t, 0) + 1
    chips = [t for t in PINNED_TAGS if t in tag_count]
    rest = sorted((t for t in tag_count if t not in chips), key=lambda t: (-tag_count[t], t))
    chips += rest[:8]

    def pill(kind, value, label, on=False):
        cls = "pill is-on" if on else "pill"
        return f'<button type="button" class="{cls}" data-filter-kind="{kind}" data-filter="{html.escape(value)}">{html.escape(label)}</button>'

    groups_html = []
    for key in GROUP_ORDER:
        if key not in by_group:
            continue
        rows = by_group[key]
        cards = []
        for it in rows:
            tags = it.get("tags") or []
            hay = " ".join([
                it["title"], it.get("summary") or "", it.get("author") or "",
                " ".join(tags), it.get("use_cases") or "",
            ]).lower()
            tag_html = "".join(f'<span class="tag">{html.escape(t)}</span>' for t in tags[:6])
            cards.append(f"""
            <a class="card" href="cases/{html.escape(it['slug'])}.html"
               data-card
               data-group="{html.escape(it['group'])}"
               data-tags="{'|'.join(html.escape(t) for t in tags)}"
               data-hay="{html.escape(hay)}">
              {card_media_html(it)}
              <div class="card-body">
                <div class="card-meta">
                  <span class="badge badge-{html.escape(it['group'])}">{html.escape(GROUP_LABEL[it['group']])}</span>
                  <span>{html.escape(date_label(it))}</span>
                </div>
                <h3>{html.escape(it['title'])}</h3>
                <p>{html.escape(it.get('summary') or '')}</p>
                <div class="tags">{tag_html}</div>
              </div>
            </a>""")
        groups_html.append(f"""
        <section class="group" data-group="{html.escape(key)}">
          <h3 class="group-title">{html.escape(GROUP_LABEL[key])} <span>{len(rows)} 条</span></h3>
          <div class="cards">
            {''.join(cards)}
          </div>
        </section>""")

    n = len(items)
    nx = len(by_group.get("x", []))
    nz = len(by_group.get("zhihu", []))
    nxhs = len(by_group.get("xiaohongshu", []))
    nb = len(by_group.get("bilibili", []))
    main = f"""
  <main>
    <section class="hero">
      <div class="wrap">
        <p class="eyebrow">提示词与效果图 · 公开目录</p>
        <h1>把能复用的建模方法，放在一起慢慢看。</h1>
        <p class="lead">这是一个 AI 建模案例和知识库。公开目录只放同时写有可复用提示词、并附有原帖效果图的 3D / AI 建模案例。来源是已经整理过的 X 帖、知乎文章、小红书笔记、B站视频和相关公开长文。每条都写明原作者和出处，方便你对照原文学习，把提示词复制到自己的 Codex、Claude 或 Blender 工作里。</p>
      </div>
    </section>

    <section class="how" id="how">
      <div class="wrap">
        <h2>先看这四件事</h2>
        <div class="how-grid">
          <article class="how-card">
            <h3>这是什么</h3>
            <p>一份按案例拆开的方法库，不是效果图合集，也不是把别人的作品写成自己的。公开目录里的每一条都同时有可复制的提示词和原帖效果图。</p>
          </article>
          <article class="how-card">
            <h3>收哪些，不收哪些</h3>
            <p>公开目录只保留两样都齐的案例：页面里有可复用的提示词正文，并且卡片能显示真实效果图。只在摘要里提到提示词、或封面是占位符和缺图的，先不出现在目录里。找不到的提示词不会被编出来，缺封面也不会补图。</p>
          </article>
          <article class="how-card">
            <h3>怎么浏览和复制</h3>
            <p>可以用上方来源和主题筛选，或直接搜索标题、作者和要点。点进卡片阅读全文。提示词在深色代码块里，右上角可以一键复制。未进入目录的案例页仍可通过直链打开。</p>
          </article>
          <article class="how-card">
            <h3>以后怎么更新</h3>
            <p>X 建模帖助手、知乎助手、小红书助手和 B站视频分析助手还会按例行继续整理。新的达标案例会写成同样格式的 Markdown，再重新生成这个预览页。案例库已放在 GitHub 仓库 doctorFei/ai-modeling-kb。</p>
          </article>
        </div>
      </div>
    </section>
    {guides_home_html(guides)}
    <section class="catalog" id="catalog">
      <div class="wrap">
        <h2>案例目录</h2>
        <p>公开目录当前共 {n} 条：X {nx} 条，知乎 {nz} 条，小红书 {nxhs} 条，B站 {nb} 条。只列出同时有可复用提示词和真实效果图的案例，按发布或收录日期排列，新的在前。还缺提示词或效果图的条目仍保留在仓库里，可用直链打开，补齐后重新生成预览页就会回到目录。</p>
        <div class="toolbar">
          <input class="search" type="search" data-search placeholder="搜索标题、作者、要点或标签">
          <div class="pills" aria-label="按来源筛选">
            {pill('source', 'all', '全部来源', True)}
            {pill('source', 'x', 'X')}
            {pill('source', 'zhihu', '知乎')}
            {pill('source', 'xiaohongshu', '小红书')}
            {pill('source', 'bilibili', 'B站')}
          </div>
        </div>
        <div class="pills" aria-label="按主题筛选">
          {pill('tag', 'all', '全部主题', True)}
          {''.join(pill('tag', t, t) for t in chips)}
        </div>
        {''.join(groups_html)}
        <div class="empty" data-empty>没有符合条件的案例。可以清空搜索，或换一个来源、主题再试。</div>
      </div>
    </section>
  </main>
"""
    return page_shell("AI 建模案例库", main, is_home=True, show_guides=bool(guides))


def build_case(item: dict, *, show_guides: bool = False) -> str:
    body_html = md_to_html(item["body"])
    # The body already contains 一句话要点 and 来源信息. Lift the one-liner if present,
    # but keep the prose intact so nothing is lost.
    src = item.get("source_url") or ""
    actions = []
    if src:
        actions.append(f'<a class="btn btn-primary" href="{html.escape(src)}" target="_blank" rel="noopener">打开原文</a>')
    actions.append(f'<a class="btn" href="../index.html#catalog">返回目录</a>')
    main = f"""
  <main class="case-page">
    <div class="reading">
      <nav class="crumb">
        <a href="../index.html">案例库</a>
        <span>/</span>
        <a href="../index.html#catalog">{html.escape(GROUP_LABEL.get(item['group'], item['group']))}</a>
        <span>/</span>
        <span>{html.escape(item['title'])}</span>
      </nav>
      <p class="eyebrow">{html.escape(GROUP_LABEL.get(item['group'], ''))} · {html.escape(date_label(item))}</p>
      <h1>{html.escape(item['title'])}</h1>
      {case_media_html(item)}
      <p class="summary">{html.escape(item.get('summary') or '')}</p>
      <div class="case-actions">{''.join(actions)}</div>
      <div class="prose">
        {body_html}
      </div>
    </div>
  </main>
"""
    return page_shell(f"{item['title']} · AI 建模案例库", main, extra_nav="", show_guides=show_guides)


def build_guide(item: dict) -> str:
    body_html = guide_body_html(guide_body_markdown(item["body"]))
    title = html.escape(item["title"])
    slug = item["slug"]
    source = html.escape(
        f"https://github.com/doctorFei/ai-modeling-kb/blob/main/guides/{slug}/README.md"
    )
    main = f"""
  <main class="case-page guide-page">
    <div class="reading">
      <nav class="crumb">
        <a href="../../index.html">案例库</a>
        <span>/</span>
        <a href="../../index.html#guides">指南</a>
        <span>/</span>
        <span>{title}</span>
      </nav>
      <p class="eyebrow">图解指南</p>
      <h1>{title}</h1>
      <div class="case-actions">
        <a class="btn btn-primary" href="{source}">阅读仓库里的 Markdown</a>
        <a class="btn" href="../../index.html#guides">返回指南</a>
      </div>
      <div class="prose">
        {body_html}
      </div>
    </div>
  </main>
"""
    return page_shell(f"{item['title']} · AI 建模案例库", main, depth=2, show_guides=True)


def publish_guides(guides: list[dict], preview: Path) -> None:
    out_root = preview / "guides"
    if out_root.exists():
        shutil.rmtree(out_root)
    if not guides:
        return
    for guide in guides:
        dest = out_root / guide["slug"]
        dest.mkdir(parents=True, exist_ok=True)
        (dest / "index.html").write_text(build_guide(guide), encoding="utf-8")
        images = guide["readme"].parent / "images"
        if images.is_dir():
            shutil.copytree(images, dest / "images")


def write_readme(
    items: list[dict],
    guides: list[dict] | None = None,
    *,
    withheld: list[dict] | None = None,
) -> None:
    guides = guides or []
    withheld = withheld or []
    by_group: dict[str, list] = {}
    for it in items:
        by_group.setdefault(it["group"], []).append(it)
    n = len(items)
    nx = len(by_group.get("x", []))
    nz = len(by_group.get("zhihu", []))
    nxhs = len(by_group.get("xiaohongshu", []))
    nb = len(by_group.get("bilibili", []))

    def bullets(rows):
        lines = []
        for it in rows:
            date = it.get("published") or it.get("collected") or ""
            date_s = f"{date}" if date else "日期未核"
            lines.append(
                f"- [{it['title']}]({it['rel']})  \n"
                f"  来源：{it['author']} · [{it.get('source_label', '原文')}]({it['source_url']}) · {date_s}（{TZ}）  \n"
                f"  {it.get('summary') or ''}"
            )
        return "\n".join(lines)

    if guides:
        guide_lines = []
        for guide in guides:
            guide_lines.append(
                f"- [{guide['title']}](guides/{guide['slug']}/README.md)  \n"
                f"  预览阅读页：[`preview/guides/{guide['slug']}/index.html`](preview/guides/{guide['slug']}/index.html)。"
                f"在线：<https://doctorfei.github.io/ai-modeling-kb/guides/{guide['slug']}/>  \n"
                f"  {guide.get('summary') or ''}"
            )
        guides_block = (
            "## 图解指南\n\n"
            "这些是带配图的独立阅读页，不是案例 YAML，**不计入**案例条数。\n\n"
            + "\n".join(guide_lines)
            + "\n\n"
        )
    else:
        guides_block = ""

    parts = []
    for key in GROUP_ORDER:
        if key not in by_group:
            continue
        parts.append(f"### {GROUP_LABEL[key]}（{len(by_group[key])}）\n\n{bullets(by_group[key])}")

    text = f"""# AI 建模案例库

这是王鹏飞的 AI 建模提示词与流程案例库。它把已经在 X、知乎、小红书、B站等处整理过的 3D / AI 建模案例写成统一的 Markdown，并配一个方便阅读的预览页。公开目录只列出同时有可复用提示词和真实效果图的条目。

案例都注明原作者和出处，**不是本库作者的原创作品**。完整原文以源链接为准。

## 怎么浏览

- **推荐：** 用浏览器打开 [`preview/index.html`](preview/index.html)。公开目录每张卡片上方是原帖效果图，下面是标题和一句话简介。点进去可以看图，有视频的可以在页面里播放短预览，并复制提示词。
- 也可以直接阅读本目录里的 Markdown。每篇都包含：标题、来源链接、作者、日期、一句话要点、可复制的提示词或关键步骤、适用场景和标签。
- 案例库已经在这个 GitHub 仓库：[doctorFei/ai-modeling-kb](https://github.com/doctorFei/ai-modeling-kb)。本地阅读：用浏览器打开 [`preview/index.html`](preview/index.html)（可以直接双击该文件）。
- 在线预览：<https://doctorfei.github.io/ai-modeling-kb/>（打开后就是 `preview/index.html`）。要等仓库 [Settings → Pages](https://github.com/doctorFei/ai-modeling-kb/settings/pages) 里把 Source 设为 **GitHub Actions**，并且 `.github/workflows/pages.yml` 在 `main` 上成功跑完，这个地址才会打开。
- 图解指南单独放在 [`guides/`](guides/)，不计入下面的案例条数。打开预览页后，顶栏「指南」进入这些阅读页。

## 收录标准

仓库仍保存已经整理的案例页。预览页上的公开目录更严：必须同时满足下面两条，才会出现在目录卡片里。

1. **有可复用提示词。** 在「可复制的提示词或关键步骤」一节里，有围栏代码块或连续引用块抄下的提示词或步骤原文。安装命令，以及页面标明「没有完整提示词 / 只保留要点」的摘要块，不算。只在摘要里写「有提示词」也不算。
2. **有真实效果图。** YAML 的 `cover` 指向仓库里真实的封面图，目录卡片会显示这张图。占位符、缺图标记和打不开的路径不算。

不收进公开目录：纯效果展示、空泛推荐、没有可复制提示词正文，或没有真实封面的案例。提示词若没有在整理记录或原文中出现，本库不会编造，也不会为了上目录去补封面。

{guides_block}## 公开目录（{n} 条）

公开目录当前共 {n} 条：X {nx} 条，知乎 {nz} 条，小红书 {nxhs} 条，B站 {nb} 条。另有 {len(withheld)} 条已从公开目录撤下，案例页、素材和 Markdown 都还在仓库里。清单见 [`preview/removed-cases.json`](preview/removed-cases.json)。

恢复一条撤下的案例：补上可复用提示词正文，或补上真实封面并写入该案例的 `cover` 字段，然后重新运行 `scripts/build_preview.py`。公开与否由这两项重新计算，不需要单独改隐藏开关。

收录日期以 Asia/Shanghai 为准。下面每条都带标题、来源、日期和一句话要点。

{chr(10)+chr(10).join(parts)}

## 目录结构

```
ai-modeling-kb/
  README.md                 本说明与目录
  cases/x/                  来自 X 建模帖助手、X 助手整理的案例
  cases/zhihu/              来自知乎助手整理的案例
  cases/xiaohongshu/        来自小红书助手整理的案例
  cases/bilibili/           来自 B站视频分析助手整理的案例
  cases/other/              其他来源（本批未使用）
  guides/                   独立图解指南（普通 Markdown + images/，不计入案例）
  references/               较长的衍生文档，例如成都沙盘 Codex 任务书
  preview/                  静态预览页（打开 index.html）
  preview/guides/           指南阅读页（打开其中的 index.html）
  preview/media/            从原帖保存的封面、结果图和短视频
  scripts/build_preview.py  由案例 Markdown 重新生成预览页、指南页和本目录
```

文件名格式为 `YYYY-MM-DD-short-slug.md`。日期优先用原文发布日；若整理记录里没有发布日，则用收录日，并在文中注明。

## 以后如何更新

1. 把新的达标案例写成与现有文件相同的 Markdown（含 YAML 头信息）。
2. 在本目录运行 `scripts/build_preview.py`（需要 PyYAML 与 Markdown），更新预览页和本 README 目录。`guides/<名称>/README.md` 会另外生成 `preview/guides/<名称>/index.html`，仍然不计入案例条数。
3. X 建模帖助手的例行整理大约在每天 21:00（{TZ}）；知乎助手大约在每天 09:00（{TZ}）；小红书助手的例行整理大约每天 10:00（{TZ}）；B站视频分析助手的每日整理大约在每天 19:00（{TZ}）。例行交付后，再按同一标准把新案例补进来。

## 本批缺口

- 知乎助手 2026-11-28 首批 3 篇只记下了流程要点，没有抄录原文中的长提示词或 8 条规矩全文；专栏页在本批抓取时返回 403，因此那 3 篇需要打开原文才能复制完整提示词。2026-11-29 的每日整理另收了苏州园林、Reasonix / DeepSeek 地下城、Codex 城堡 3 篇；整理里没有抄出的水体、Nishita 与体积雾完整参数、uv 安装、config.toml、Online Access，以及 Blender 5.2 的 bpy 避坑代码，没有补写。2026-11-30 的每日整理另收了平面图可漫游建筑、Gemini Neon 三套资产模板、低模法师 3 篇。techcat 文中的风格参考、`--look` 光照切换、组装动画 / timeline.json、室内漫游、音效模板，以及套到户型图上的指令，整理只说明文中有，没有逐字抄出，因此没有补写；第 9 步英文提示词作者提示疑似误贴，也没有收录。老金那篇只保留「用官方方式安装 uv，不要 pip install uv」，没有补官方安装脚本或手写 mcp 配置正文。零一猴子回答的安装步骤更短，未写出的命令指向 GitHub，没有编造。
- X 建模帖助手已交付 2026-11-28 的首份整理。其中第 9 条（scenario-labs/skills 导览）被明确写成「不是逐步建模教程」，本批未收入。第 8 条作者声称 CLAUDE.md 在回复里，公开线程中未找到，故只保留已核对的 4 条验收标准。
- X 助手还有多篇每日「Codex 与 3D 好文精选」（例如神社参道、医院院区、霓虹夜市等）。这些篇目在对话里主要是导读，完整提示词或逐步原文多数仍在站外文章中，本批优先收入了已经抄出原文或步骤的案例，避免写成只有链接的空页。
- 书斋案例（[X 分享帖](https://x.com/shion_takk/status/2122269101586526213)）收录了已整理的方法要点；完整 65 条工夫仍以 [note 原文](https://note.com/its_kobataka/n/n67bb2f8c9ce4) 为准，本库没有逐条重抄。
- B站视频分析助手 2026-11-29 收了 2 条。Forge3d 那条的方法来自作者仓库的 README 与 SKILL，不是从 38 秒效果短片还原的步骤。笨蛋忍者那条只抄了简介可见部分；02:45 段落后仍有「展开更多」，其后章节可能未抄全，没有补写。
- B站视频分析助手 2026-11-30 收了 3 条。浮空纽约抄的是 UP 主评论里的 Three.js / GLSL 程序化体素与 12 秒循环交付提示词，不是 Blender 或 Maya 手工建模；视频本身是成片展示，简介只有「提示词在评论区」。丛雨发饰抄自简介，游戏目录和 Blender 工程路径是作者本机路径，需要替换，解包游戏素材作参考时需自行注意授权。霍格沃茨把简介约束和评论英文提示词分成两段，简介说来源是 X @givros，没有具体帖子链接。薛定谔船长 / BV1tg1SzUE6h，以及圣城、陆家嘴、Tripo H3.5，因页面上抄不到完整步骤或提示词，没有收录。
- 本批从 2026-11-29 整理收了 4 条小红书案例（千里江山两篇合一条）；附条短技巧以及抄不到方法的笔记未收；未写出的安装命令和接线步骤没有补写。
- X 建模帖助手「今晚的 3D 建模帖整理」2026-11-30 晚间收了第 1、2、3、5、6、7 条。第 4 条（@awe0_io，[arjun988/blender-skills](https://github.com/arjun988/blender-skills)）只有仓库指针和 blender-director 的高层顺序，没有可复制的安装命令或完整步骤，没有收录；它和 EL4CTEO 那套 28 个 Skill 不是同一个仓库。第 8 条（Kin，[原帖](https://x.com/KinGao476942/status/2127383620927262992)，[B 站实操视频](https://b23.tv/WFKdtor)）完整提示词在 B 站，整理写明「提示词以视频为准，不要自行补写」，没有收录，也没有按视频补写。第 9 条（@krienknight，[原帖](https://x.com/krienknight/status/2127291563747504610)，[只读画布](https://youart.ai/zh/canvas/c94c92c6-7341-41e2-ab17-c2dced9b08c5)）完整提示词在画布里，整理写明「这里不编造」，没有打开画布补写。Max 爪形护手提示词里 WORKING FOLDER 路径是空的，没有补工作目录。Terry L. 的 3 秒质检和自动 LOD 没有补写整理里缺失的贴图缩小 Blender 命令；@dawngames2017 的更正写进同一篇，不另立案例。这篇质检/LOD 与已收录的 52 个 Boss 绑骨质检、以及 tanp9jo 的 28 个 Skill 安装公告不是同一篇。cxp-character-forge 只保留原文「把 GitHub 链接扔给 Codex，让它按 README 安装 Skill 和依赖」，没有编造安装命令、README 步骤或 Houdini 做法。Sac 那条作者另有带 Tripo 促销的短帖，案例不引导购买。Tripo Studio MCP 生成资产仍消耗积分。mojulo 可选的 Blender、ComfyUI 或外部出模需要另装，复杂结果仍要美术和玩法验收。
- X 建模帖助手「今晚的 3D 建模帖整理」2026-12-01 晚间收了第 1、2、3、4、6、7 条。第 5 条（不叫韦恩，[原帖](https://x.com/VaneAILab/status/2127644355825676728)）只有仓库指针和岗位目录，没有可复制的安装步骤、命令或 brief，没有收录，也不把 @monokern 的介绍写成新条。第 8 条（Martin，[原帖](https://x.com/MartinM91217805/status/2127441214018588975)）整理写明帖里没有可复制的脚本或提示词，没有收录，也没有自行补写命令。本批章鱼8爪铺写的是 [arjun988/blender-skills](https://github.com/arjun988/blender-skills)（94 个技能，1.3.0），不要和已收录的 EL4CTEO/blender-skills（28 个技能）搞混。Tripo 官方这条的 MCP 安装片段请到 [studio.tripo3d.ai/mcp](https://studio.tripo3d.ai/mcp) 复制最新内容，不要手改地址。
- B站视频分析助手「今日 B 站建模流程整理（2026-12-02）」收了 2 条。第 1 条（课代表辛普森 / [BV18Q1kzqEhg](https://www.bilibili.com/video/BV18Q1kzqEhg/)）减面那一句的用户输入因页面上滚没有看清，没有补写；文字生成 3D、骨骼绑定、动画，以及可转换成其他格式导出，片中主要是字幕带过，没有抄到完整提示词，没有补写。第 2 条（紫火燎原V / [BV1Rf18zVERe](https://www.bilibili.com/video/BV1Rf18zVERe/)）Kimi 给生图模型的英文扩写提示词字体小、画面经过压缩，没有完整辨认，没有补写；中文扩写只保留可见片段「一只正脸站立的可爱三花猫，站在纯白背景前...」，没有把省略号补全。《Blender × Tripo｜制作秋日小熊猫场景》等只演示了图生 3D 的模式选择和场景拼装、没有完整提示词，或明显是工具推广的条目，本次没有收录。
- X 建模帖助手「今晚的 3D 建模帖整理」2026-12-02 晚间收了第 1、2、4、5、6、7 条。第 2 条把 @ai_for_success 的主帖与同日讲解帖并成一条，只抄公开指南里整理已写出的要点，后几章需邮箱解锁的内容没有补写。第 3 条（marfin，[原帖](https://x.com/marfinxx/status/2128106940123217957)）只介绍了 [scenario-labs/blender-plugin](https://github.com/scenario-labs/blender-plugin) 的八个角色和交接顺序，没有可复制的安装步骤、命令或 brief，与 2026-12-01 已跳过的同一仓库介绍一样没有收录。第 8 条（Steven，[原帖](https://x.com/stevenc81/status/2128103149642653910)）没有可复制的脚本或着色器，没有收录，也没有自行补写 Three.js 代码。备查的 sprite-stacking 未进主列表，没有单独写成案例。
- B站视频分析助手「今日 B 站建模流程整理（2026-12-03）」收了 2 条。第 1 条（Pancake_Reserve / [BV1MD16z8Ehn](https://www.bilibili.com/video/BV1MD16z8Ehn/)）简介还写「私信领取skill」，本次没有拿到该 skill，没有补写 skill 内容。第 2 条（Vulcan-Energia / [BV1HqkzzzEj5](https://www.bilibili.com/video/BV1HqkzzzEj5/)）脚本正文（如 make_mask.py）滚动太快，没有完整抄到，没有补写；片中没有讲解如何安装或配置 Grok Bot / DSH Desktop，只演示了已具备本地执行权限时的提示词和结果。完整模板要在评论区扣「尺子」进粉丝群的《不用会Blender操作！5步AI写代码建3D模型》，以及 Tripo 虚幻角色全流程、Higgsfield 智能体入门 Blender、Codex 操作 Grasshopper 等效果展示或只有流程大纲的条目，本次没有收录。
- X 建模帖助手「今晚的 3D 建模帖整理」2026-12-03 晚间收了第 1、2、3、4、6、7、10 条。第 6 条把 AJ Ghergich（@SEO）的主帖与同条回复并成一条，source_url 用主帖。第 5 条（Lucca Cerf，[原帖](https://x.com/luccacerf/status/2128151578058047730)）只有四步工具交接概述，过薄未收。第 8 条（Ai Arainz，[原帖](https://x.com/iam_mian7/status/2128368640739176768)）仍是 [scenario-labs/blender-plugin](https://github.com/scenario-labs/blender-plugin) 的八个角色和交接顺序，与此前一样因缺少安装步骤未收。第 9 条（Yuzzy Itaba，[原帖](https://x.com/yuzzy_ai/status/2128222665475596711)）只是数据集 [scenario-labs/3d-collection](https://huggingface.co/datasets/scenario-labs/3d-collection) 指针，没有可复制提示词未收，也没有去数据集里补写。两条备查（@samsom32450 [RGB MoCap](https://x.com/samsom32450/status/2128387848785244437)、@WrongNebula [Forma](https://x.com/WrongNebula/status/2128203228391395390)）未进主列表，没有单独写成案例。
- 小红书助手「每日小红书建模教程整理（2026-12-03）」收了 6 条（发布日均为 2026-12-02，收录日 2026-12-04）。司晨视觉那条图中某张截图的 File Name Format 未加 `{{render_pass}}/` 前缀，以正文建议为准；未写出的后期处理材质节点没有补写。guzhiy 那条整理未写 dsh blender plugin 的安装界面和软件版本，没有补写安装步骤。Qing 那条正文提到要写 Flow 提示词并训练 Codex，但这两部分原文都没有给出；图中节点和全部参数也因字小无法完整抄录，只保留能看清的数值（半径 32、半径 40、内部偏移 0.004、快速光线追踪分辨率 1:4、最大步数 16）；作者写「总消耗一个半总plus额度」。文科生学AI 那条是白模视频换写实角色的提示词，不是传统三维建模；正文未写「深度动作捕捉」的工具名与参数、Codex 画白色人偶四视图的提示词，以及所用生视频大模型的名称和参数，没有编造。一纸闲文那条四视图本身的出图提示词未给出；缝线制作和 UV 展开只有流程名，没有具体参数，没有补写；网站「3D Studio」界面显示「今日剩余生成次数：5」，是否长期免费需自行判断，没有写成已确认的长期免费工具。帧给你你来K 那条演示模型是《崩坏：星穹铁道》流萤官方 MMD（版权所属 miHoYo，模型编辑：神帝宇），仅作非商用 Blender 技术学习演示；整理只写「GitHub 同名仓库有源码」，没有编造具体仓库 URL。整理末尾打开但未收录的 12 条没有写成案例：零基础打通了 AI+3D 打印自动化工作流（Benson Ke）只有 Hi3D / P3C 五步口号，没有生成和打印参数；让Codex建模，居然能布线分图层了？（Lydia的AI笔记本）是评述他人测试，没有提示词和步骤；Codex接Rhino——建模出图排版(构件版）（刘师傅）只有成果概述，没有提示词或 Rhino 命令；用Codex做的出图技能，V4.1（江森｜墨民｜Jonathan）未给出技能文件、安装步骤和完整提示词；3DMAX建模，古风吊脚楼场景模型制作教学（momo（建模版））详细教程和源文件要在评论口令后领取，未领取；圆明园复刻 | GPT6自动建模（大红袍不是绿茶）只有四步点击入口，没有复刻用的提示词和建模参数；iPad SU导入dwg直接建模（软件小魔仙）没有导入菜单和选项；自制南京路步行街模型（江森｜墨民｜Jonathan）没有天地图贴图步骤；不会Blender，也能做3D了（零号脑洞）只介绍开源仓库 github.com/EL4CTEO/blender-skills，没有安装、调用和示例提示词；城市建模这个系列可以终结了（设计暴风眼）是口号级六步，素材库放在小黄车；不用手搓！5步用AI建3D模型照着做（Jerry康康AI）方法主要在视频里，正文没有命令和提示词；如何用GPT6完成景观设计建模?（建筑学长AI教程）方法主要在视频里，且为平台演示。
- B站视频分析助手「今日 B 站建模流程整理（2026-12-04）」收了 3 条。第 1 条（Kyrie的AI实验室 / [BV13tkpzrEV8](https://www.bilibili.com/video/BV13tkpzrEV8/)）原片是成片与制作片段展示，未见官方字幕，也没有逐步操作口播；可复用方法来自官方简介指向的开源仓库 [city-sandbox](https://github.com/Kyrie11123/city-sandbox)。没有编造 SKILL.md 全文、整理未抄出的提示词，或 Blender MCP 的具体安装步骤。第 2 条（AI指挥官Felix / [BV1EekHzmEaT](https://www.bilibili.com/video/BV1EekHzmEaT/)）官方简介为空，未见完整口播步骤；体积以仓库文档 1.7–1.8 MB 原生 / 约 0.8 MB WASM 为准，没有沿用片中「约 1MB」作为精确数字。同日相关短片 [不用打开 Blender，AI 也能建模开孔](https://www.bilibili.com/video/BV1HMk1zXE1y/) 方法重复，只在来源信息里提及，没有另建条目。整理只提到仓库还提供 Agent Skill（SKILL.md）、AGENTS.md 和 forma spec，没有编造这些文件的正文；此前 X 备查里的 Forma 提及不算已收录。第 3 条（eddieliugd / [BV13bk1zuEa8](https://www.bilibili.com/video/BV13bk1zuEa8/)）原片是四版成片对比，片中没有逐步操作；发送前需把 `{{{{FOLDER}}}}` 换成空输出目录；各次 harness 分别是 MiniMax M4（OpenCode）、Opus 5.5（Claude Code）、Gemini 4 Neon（Antigravity）、GPT-6.2 Astra（Codex）。没有与已有霍格沃茨案例合并或覆盖，也没有编造试玩页面以外的结果对比。其余多为效果展示、广告，或提示词在片中看不清，没有编条目凑数。
- X 建模帖助手「今晚的 3D 建模帖整理（2026-12-04）」十条全部收录（第 6 条蛋糕扫描版与动画对照版两帖合并为一条）。整理未给出确切发布日，文件名与 YAML published/collected 一律用收录日 2026-12-04。第 1 条（AdiiX）只抄安装命令和「提示词原文要点」，没有补写完整 PROMPT；其中 blender-skills 是 [arjun988/blender-skills](https://github.com/arjun988/blender-skills)，不要和第 2 条的 EL4CTEO/blender-skills 搞混。第 2 条（方知微）仓库是 [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills)，整理未给出安装或调用命令，没有补写；长文只作相关链接。第 3 条（ileri）六步与已写出的数值按整理抄录，没有编造规则文件正文或未给出的脚本。第 4 条（Weytant）着色器 4.2 及以上，可商用，不要再分发着色器本身；没有编造下载链接或未写出的节点参数。第 5 条（ナギ｜海外AIウォッチ）工序写成了带编号的 Python 脚本，但脚本正文未抄出，没有补写；代码 MIT，模型和贴图 CC BY-NC 4.0。第 6 条（Semichenko）蛋糕 7 步按流程原文抄录，动画对照版只有流程概述，没有补写全文 PROMPT。第 7 条（ReignSwords 整理 FiniYang）图标图集提示词与 `depthNorm = clamp(1.0 - exp(-vDepth * 2.55), 0.0, 1.0)` 按整理逐字抄录，没有编造其余 7 行着色器代码；FiniYang 原帖不另建条。第 8 条（WY）没有编造未写出的提示词。第 9 条（老金）提示词代码块按整理逐字抄录，回复只作相关链接；整理指出「镜像湖面」被前山挡住，只露出一角。第 10 条（Trent Log）只抄「提示词原文要点」，没有补写完整 PROMPT。
- B站视频分析助手「今日 B 站建模流程整理（2026-12-05）」收了 5 条。第 1 条（杰德哥Jed / [BV1UdkWz3EQy](https://www.bilibili.com/video/BV1UdkWz3EQy/)）四句提示词按片中对话框逐字抄录；官方单独发布的 Codex Skill 当时未找到，没有补写安装步骤，用的是 MCP 加载的 Blender 官方自带提示词；画面边角的会员充值提示没有写成付费墙。第 2 条（Happy佬 / [BV1oxk4ztE7g](https://www.bilibili.com/video/BV1oxk4ztE7g/)）未抄到修复后的完整插件源码（代码在手机截图里部分被裁切），只保留能看清的首条提示词和步骤；成品面板多出的滑动折痕和按 X/Y/Z 顶点对齐是模型额外加的，不在首条提示词里；DeepSeek 说明按「原文大意」转述，没有加引号扩写。第 3 条（不吃苹果的赫萝 / [BV1cukezWExU](https://www.bilibili.com/video/BV1cukezWExU/)）安装命令与 SKILL 调用按整理代码块逐字抄录；原片 brief 未出现，没有补写。第 4 条（刘榕易 / [BV1HWkhzjEY4](https://www.bilibili.com/video/BV1HWkhzjEY4/)）未抄到四轮实测完整提示词；仓库是 [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills)，不要写成 arjun988；库中已有同仓库的 X 案例（方知微，[配方坑](cases/x/2026-12-04-superfang-el4cteo-blender-skills-recipes.md)），安装命令以本条为准、配方坑以那条为准，没有合并或覆盖。第 5 条（赛博雪豹 / [BV1WskWzYErf](https://www.bilibili.com/video/BV1WskWzYErf/)）是当天整理对昨天漏检的补录，简介原文逐字抄录，没有当成普通文生视频提示词，也没有引入整理未写的生成式工具。
- X 建模帖助手「今晚的 3D 建模帖整理」2026-12-05 晚间收了第 1、2、3、5、6、7 条。第 4 条（Rayward，[goodspeed2011/step-to-glb](https://github.com/goodspeed2011/step-to-glb)）只有一句 `convert this .stp to glb`、仓库和丢面警告，整理未给出安装或调用命令，没有收录。第 8 条（黑箱之外）明确不是开箱即用管线，只是 13 个开源工具的工序地图，没有收录。备查 Forma 已有 B 站条目，不另开 X 条。m1ksa 的完整 CLAUDE.md 模板在长文配图里，没有补写。Alex 的完整 `render_8dir.py`、`pixelize.py` 和给 Tripo / 改脚本用的提示词在长文配图里，没有补写。Vidar 的 three.js 移植未给出仓库或着色器源码，没有补写。Lummox 没有完整 Fable 提示词，只保留分镜要点，没有编造完整 PROMPT。
- 知乎助手 2026-12-06 的每日整理标明 12 月 1 日以来没有同时写清流程和可抄提示词的新帖，补收了 3 篇此前未推过的 9 月免费全文。诺鸭船长那篇的餐厅参考图原始建模提示词文中没有完整给出，没有补写；官方 MCP 插件的完整安装包步骤若整理未逐步写出，也没有补写。Justin 那篇整理未给出 AI Art Engine 的完整安装命令，只保留已抄步骤和仓库指针，以 README 为准。比尔获客日记只收第五节音箱规格；前四节尚未实测的出图指令、以及改路径/按报错修脚本/改 Base Color 三条未逐字抄出的提示词，没有补写；文中没有直接贴出 `build_speaker.py`，也没有编造源码。
"""
    (ROOT / "README.md").write_text(text, encoding="utf-8")
    print("wrote README.md")


def write_removed(items: list[dict]) -> None:
    withheld = [it for it in items if not it.get("public")]
    by_reason: dict[str, int] = {}
    for it in withheld:
        reason = it.get("withheld_reason") or ""
        by_reason[reason] = by_reason.get(reason, 0) + 1
    payload = {
        "criteria": {
            "prompt": "「可复制的提示词或关键步骤」一节中，围栏代码块或连续引用块里的提示词/步骤原文合计不少于 80 字。不计 YAML 摘要、纯安装命令，以及以「关键做法」「提示词原文要点」开头的摘要块。",
            "cover": "YAML cover 指向仓库内真实图片（jpg/png/webp/gif，大于 8KB，文件头为图片），目录卡片会显示该图。占位符、缺图标记和打不开的路径不算。",
            "restore": "补上可复用提示词正文，或补上真实封面并写入 cover 后，重新运行 scripts/build_preview.py。公开与否会按上述规则重算。",
        },
        "counts": {
            "total": len(items),
            "public": len(items) - len(withheld),
            "withheld": len(withheld),
            "by_reason": by_reason,
        },
        "cases": [
            {
                "slug": it["slug"],
                "title": it["title"],
                "group": it["group"],
                "author": it.get("author"),
                "markdown": it["rel"],
                "page": f"preview/cases/{it['slug']}.html",
                "reason": it.get("withheld_reason") or "",
                "has_prompt": bool(it.get("has_prompt")),
                "has_cover": bool(it.get("has_cover")),
            }
            for it in withheld
        ],
    }
    (PREVIEW / "removed-cases.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def main() -> None:
    items = load_cases()
    guides = load_guides()
    if not items:
        raise SystemExit("no cases found")
    annotate_visibility(items)
    public_items = [it for it in items if it["public"]]
    withheld = [it for it in items if not it["public"]]
    (PREVIEW / "cases").mkdir(parents=True, exist_ok=True)
    (PREVIEW / "index.html").write_text(build_home(public_items, guides=guides), encoding="utf-8")
    show_guides = bool(guides)
    for it in items:
        out = PREVIEW / "cases" / f"{it['slug']}.html"
        out.write_text(build_case(it, show_guides=show_guides), encoding="utf-8")
    publish_guides(guides, PREVIEW)
    # machine-readable index for later updates; public is recomputed, not hand-edited
    index = [
        {
            "slug": it["slug"],
            "title": it["title"],
            "group": it["group"],
            "author": it.get("author"),
            "source_url": it.get("source_url"),
            "published": it.get("published"),
            "collected": it.get("collected"),
            "summary": it.get("summary"),
            "tags": it.get("tags") or [],
            "cover": it.get("cover") or "",
            "images": media_list(it),
            "video": it.get("video") or "",
            "markdown": it["rel"],
            "public": bool(it["public"]),
            "has_prompt": bool(it["has_prompt"]),
            "has_cover": bool(it["has_cover"]),
            "withheld_reason": it.get("withheld_reason") or "",
        }
        for it in items
    ]
    (PREVIEW / "cases.json").write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    write_removed(items)
    write_readme(public_items, guides, withheld=withheld)
    print(
        f"preview built: {len(public_items)} public / {len(items)} cases, "
        f"{len(withheld)} withheld, {len(guides)} guides"
    )


if __name__ == "__main__":
    main()

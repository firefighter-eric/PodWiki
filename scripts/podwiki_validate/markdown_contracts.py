"""Markdown summary, wiki index, and canonical platform URL validators."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]

BILIBILI_URL_RE = re.compile(r"https://www\.bilibili\.com/video/[^\s)\]\"']+")
CANONICAL_BILIBILI_URL_RE = re.compile(r"https://www\.bilibili\.com/video/BV[A-Za-z0-9]+/")
CANONICAL_BILIBILI_VIDEO_RE = re.compile(
    r"https://www\.bilibili\.com/video/(?P<bvid>BV[A-Za-z0-9]+)/"
)
XIAOYUZHOU_URL_RE = re.compile(r"https://www\.xiaoyuzhoufm\.com/(?:episode|podcast)/[^\s)\]\"']+")
CANONICAL_XIAOYUZHOU_URL_RE = re.compile(
    r"https://www\.xiaoyuzhoufm\.com/(?:episode|podcast)/[0-9a-f]{24}"
)
CANONICAL_XIAOYUZHOU_EPISODE_RE = re.compile(
    r"https://www\.xiaoyuzhoufm\.com/episode/(?P<eid>[0-9a-f]{24})"
)
YOUTUBE_URL_RE = re.compile(r"https://www\.youtube\.com/(?:watch\?v=|playlist\?list=)[^\s)\]\"']+")
CANONICAL_YOUTUBE_VIDEO_RE = re.compile(
    r"https://www\.youtube\.com/watch\?v=(?P<video_id>[A-Za-z0-9_-]{11})"
)
CANONICAL_YOUTUBE_PLAYLIST_RE = re.compile(
    r"https://www\.youtube\.com/playlist\?list=(?P<playlist_id>[A-Za-z0-9_-]{10,64})"
)
TRACKING_PARAMETERS = ("spm_id_from", "vd_source")

SUMMARY_HEADINGS = (
    "一句话总结",
    "为什么值得听",
    "核心观点",
    ("5 分钟读完", "整体总结"),
    "主题导航",
    "阅读边界",
    "编辑记录（不对读者展示）",
)
SUMMARY_EDITOR_COPY = (
    re.compile(
        r"(?:状态\s*(?:为|：)|当前为|仍是).{0,12}"
        r"(?:draft|reviewed|machine|草稿|未审核|待审核)",
        flags=re.IGNORECASE,
    ),
    re.compile(
        r"(?:\b(?:source_transcript|selection_status|lineage)\b|"
        r"SHA-256|[a-f\d]{64})",
        flags=re.IGNORECASE,
    ),
    re.compile(
        r"(?:qwen-asr-transformers|mlx-audio|transcript\.(?:zh-CN|en)\.md|"
        r"README(?:\.md)?)",
        flags=re.IGNORECASE,
    ),
    re.compile(r"(?:PodWiki|本稿|逐字稿|正式稿|\bASR\b)", flags=re.IGNORECASE),
    re.compile(r"机器(?:逐字稿|稿|初稿|转写|识别|翻译)"),
    re.compile(
        r"(?:草稿|未审核|待审核|待校对|待回听|待核听|人工(?:审核|复核)|"
        r"正式(?:审核|复核)|回听|核听|校对)"
    ),
    re.compile(r"`(?:draft|reviewed|machine|selected)`", flags=re.IGNORECASE),
    re.compile(r"frozen publisher metadata", flags=re.IGNORECASE),
)


def _relative(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def display_path(path: Path, repository_root: Path) -> str:
    return path.relative_to(repository_root).as_posix()


def parse_markdown_table_row(line: str) -> list[str]:
    stripped = line.strip()
    if not stripped.startswith("|") or not stripped.endswith("|"):
        return []
    return [cell.strip() for cell in re.split(r"(?<!\\)\|", stripped[1:-1])]


def markdown_link_targets(cell: str) -> list[str]:
    return re.findall(r"\[[^\]]+\]\(([^)]+)\)", cell)


def markdown_links(cell: str) -> list[tuple[str, str]]:
    return [
        (label.replace(r"\|", "|"), target)
        for label, target in re.findall(r"\[([^\]]+)\]\(([^)]+)\)", cell)
    ]


def markdown_table_after_heading(
    text: str, heading: str, *, label: str, errors: list[str]
) -> tuple[list[str], list[list[str]]]:
    lines = text.splitlines()
    try:
        start = lines.index(heading) + 1
    except ValueError:
        errors.append(f"{label} is missing {heading}")
        return [], []
    table_lines: list[str] = []
    for line in lines[start:]:
        if not table_lines and not line.strip():
            continue
        if not line.startswith("|"):
            break
        table_lines.append(line)
    if len(table_lines) < 2:
        errors.append(f"{label} {heading} must contain a Markdown table")
        return [], []
    return parse_markdown_table_row(table_lines[0]), [
        parse_markdown_table_row(line) for line in table_lines[2:]
    ]


def validate_summary_reader_contract(
    path: Path,
    text: str,
    errors: list[str],
) -> None:
    headings = re.findall(r"^##[ \t]+(.+?)[ \t]*$", text, flags=re.MULTILINE)
    structure_is_valid = len(headings) == len(SUMMARY_HEADINGS) and all(
        actual == expected if isinstance(expected, str) else actual in expected
        for actual, expected in zip(headings, SUMMARY_HEADINGS, strict=True)
    )
    if not structure_is_valid:
        actual = " → ".join(headings) or "无二级标题"
        errors.append(
            f"{_relative(path)} summary reader sections are missing or out of order: {actual}"
        )
        return

    reader_start = text.index("## 一句话总结")
    editor_start = text.index("## 编辑记录（不对读者展示）")
    reader_text = text[reader_start:editor_start].replace("ASR—LLM—TTS", "")
    for pattern in SUMMARY_EDITOR_COPY:
        match = pattern.search(reader_text)
        if match is not None:
            errors.append(
                f"{_relative(path)} reader content contains editor-only copy: {match.group(0)!r}"
            )
            break


def validate_core_point_logic_table(
    path: Path,
    text: str,
    errors: list[str],
) -> None:
    section = re.search(
        r"^## 核心观点[ \t]*\n(?P<body>.*?)(?=^###\s|\Z)",
        text,
        flags=re.MULTILINE | re.DOTALL,
    )
    if section is None:
        errors.append(f"{_relative(path)} is missing the 核心观点 section")
        return

    lines = [line for line in section.group("body").splitlines() if line.strip()]
    if len(lines) < 3:
        errors.append(f"{_relative(path)} 核心观点 must begin with a logic table")
        return

    columns = parse_markdown_table_row(lines[0])
    separator = parse_markdown_table_row(lines[1])
    rows = [parse_markdown_table_row(line) for line in lines[2:]]
    if not 2 <= len(columns) <= 4 or any(not column for column in columns):
        errors.append(f"{_relative(path)} 核心观点 logic table must have 2-4 named columns")
        return
    if len(separator) != len(columns) or any(
        re.fullmatch(r":?-{3,}:?", cell) is None for cell in separator
    ):
        errors.append(f"{_relative(path)} 核心观点 logic table has an invalid separator")
        return
    if len(rows) < 3:
        errors.append(f"{_relative(path)} 核心观点 logic table must have at least 3 rows")
    if any(len(row) != len(columns) or any(not cell for cell in row) for row in rows):
        errors.append(f"{_relative(path)} 核心观点 logic table rows must match its named columns")

    decorative_number = re.compile(r"^(?:0?\d+|第\s*\d+)$")
    if any(decorative_number.fullmatch(column) for column in columns) or any(
        decorative_number.fullmatch(cell) for row in rows for cell in row
    ):
        errors.append(f"{_relative(path)} 核心观点 logic table must not use decorative numbering")


def check_bilibili_urls(path: Path, text: str, errors: list[str]) -> int:
    for parameter in TRACKING_PARAMETERS:
        if parameter in text:
            errors.append(f"{_relative(path)} contains tracking parameter {parameter}")

    count = 0
    for match in BILIBILI_URL_RE.finditer(text):
        count += 1
        url = match.group(0)
        if CANONICAL_BILIBILI_URL_RE.fullmatch(url) is None:
            errors.append(f"{_relative(path)} contains non-canonical Bilibili URL: {url}")
    return count


def check_xiaoyuzhou_urls(path: Path, text: str, errors: list[str]) -> int:
    count = 0
    for match in XIAOYUZHOU_URL_RE.finditer(text):
        count += 1
        url = match.group(0)
        if CANONICAL_XIAOYUZHOU_URL_RE.fullmatch(url) is None:
            errors.append(f"{_relative(path)} contains non-canonical Xiaoyuzhou URL: {url}")
    return count


def check_youtube_urls(path: Path, text: str, errors: list[str]) -> int:
    count = 0
    for match in YOUTUBE_URL_RE.finditer(text):
        count += 1
        url = match.group(0)
        if (
            CANONICAL_YOUTUBE_VIDEO_RE.fullmatch(url) is None
            and CANONICAL_YOUTUBE_PLAYLIST_RE.fullmatch(url) is None
        ):
            errors.append(f"{_relative(path)} contains non-canonical YouTube URL: {url}")
    return count


def validate_wiki_indexes(
    *,
    repository_root: Path,
    shows: dict[str, dict[str, Any]],
    episodes: list[dict[str, Any]],
    errors: list[str],
) -> None:
    root_readme = repository_root / "README.md"
    root_text = root_readme.read_text(encoding="utf-8")
    show_columns, show_rows = markdown_table_after_heading(
        root_text, "## 收录播客", label="README.md", errors=errors
    )
    if show_columns != ["播客", "简介", "节目页"]:
        errors.append("README.md 收录播客 columns must be 播客、简介、节目页")
    seen_shows: set[str] = set()
    for row in show_rows:
        if len(row) != 3:
            errors.append("README.md 收录播客 row must contain 3 columns")
            continue
        local_targets = markdown_link_targets(row[2])
        match = re.fullmatch(r"\./shows/([a-z0-9]+)/?", local_targets[0]) if local_targets else None
        if match is None or match.group(1) not in shows:
            errors.append("README.md 收录播客 row has an invalid local show link")
            continue
        show_id = match.group(1)
        if show_id in seen_shows:
            errors.append(f"README.md 收录播客 duplicates show {show_id}")
            continue
        seen_shows.add(show_id)
        title_links = markdown_links(row[0])
        preferred = shows[show_id].get("preferred")
        preferred_url = preferred.get("url") if isinstance(preferred, dict) else None
        if title_links != [(shows[show_id]["title"], preferred_url)]:
            errors.append(f"README.md show {show_id} must link its preferred source")
    if seen_shows != set(shows):
        errors.append("README.md 收录播客 rows must exactly match show metadata")

    episode_columns, root_rows = markdown_table_after_heading(
        root_text, "## 单集索引", label="README.md", errors=errors
    )
    if episode_columns != ["标题", "访谈人物", "播客名称", "日期", "总结", "逐字稿"]:
        errors.append("README.md 单集索引 columns must match the six-column contract")
    expected_root = {episode["root_summary_link"]: episode for episode in episodes}
    seen_root: set[str] = set()
    root_dates: list[str] = []
    for row in root_rows:
        if len(row) != 6:
            errors.append("README.md 单集索引 row must contain 6 columns")
            continue
        summary_targets = markdown_link_targets(row[4])
        key = summary_targets[0] if summary_targets else ""
        episode = expected_root.get(key)
        if episode is None:
            errors.append(f"README.md 单集索引 has an unknown summary link: {key!r}")
            continue
        if key in seen_root:
            errors.append(f"README.md 单集索引 duplicates summary link: {key!r}")
            continue
        seen_root.add(key)
        root_dates.append(row[3])
        if markdown_links(row[0]) != [(episode["title"], episode["preferred_url"])]:
            errors.append(
                f"README.md row {key} title must equal metadata and link the preferred source"
            )
        if markdown_links(row[2]) != [(episode["show_title"], episode["root_show_link"])]:
            errors.append(f"README.md row {key} podcast must equal and link its show")
        root_transcript_targets = markdown_link_targets(row[5])
        if episode["root_transcript_link"] not in root_transcript_targets:
            errors.append(f"README.md row {key} must link the selected transcript")
        root_translation_link = episode.get("root_translation_link")
        if (
            isinstance(root_translation_link, str)
            and root_translation_link not in root_transcript_targets
        ):
            errors.append(f"README.md row {key} must link the zh-CN transcript translation")
        if row[3] != episode["date"]:
            errors.append(f"README.md row {key} has the wrong publication date")
        if row[1] != episode["guests"]:
            errors.append(f"README.md row {key} has the wrong verified guest list")
    if seen_root != set(expected_root):
        errors.append("README.md 单集索引 rows must exactly match publishable episodes")
    if root_dates != sorted(root_dates, reverse=True):
        errors.append("README.md 单集索引 must be sorted by date descending")

    for show_id in shows:
        show_readme = repository_root / "shows" / show_id / "README.md"
        columns, rows = markdown_table_after_heading(
            show_readme.read_text(encoding="utf-8"),
            "## 单集",
            label=display_path(show_readme, repository_root),
            errors=errors,
        )
        if columns != ["标题", "播客名称", "日期", "总结链接", "逐字稿链接"]:
            errors.append(
                f"shows/{show_id}/README.md 单集 columns must match the five-column contract"
            )
        show_episodes = [episode for episode in episodes if episode["show_id"] == show_id]
        expected = {episode["show_summary_link"]: episode for episode in show_episodes}
        seen: set[str] = set()
        dates: list[str] = []
        for row in rows:
            if len(row) != 5:
                errors.append(f"shows/{show_id}/README.md 单集 row must contain 5 columns")
                continue
            targets = markdown_link_targets(row[3])
            key = targets[0] if targets else ""
            episode = expected.get(key)
            if episode is None:
                errors.append(f"shows/{show_id}/README.md has an unknown summary link: {key!r}")
                continue
            if key in seen:
                errors.append(f"shows/{show_id}/README.md duplicates summary link: {key!r}")
                continue
            seen.add(key)
            dates.append(row[2])
            if markdown_links(row[0]) != [(episode["title"], episode["preferred_url"])]:
                errors.append(
                    f"shows/{show_id}/README.md row {key} title must equal metadata "
                    "and link the preferred source"
                )
            if row[1] != episode["show_title"]:
                errors.append(
                    f"shows/{show_id}/README.md row {key} podcast name must equal show title"
                )
            show_transcript_targets = markdown_link_targets(row[4])
            if episode["show_transcript_link"] not in show_transcript_targets:
                errors.append(
                    f"shows/{show_id}/README.md row {key} must link the selected transcript"
                )
            show_translation_link = episode.get("show_translation_link")
            if (
                isinstance(show_translation_link, str)
                and show_translation_link not in show_transcript_targets
            ):
                errors.append(
                    f"shows/{show_id}/README.md row {key} must link the zh-CN "
                    "transcript translation"
                )
            if row[2] != episode["date"]:
                errors.append(f"shows/{show_id}/README.md row {key} has the wrong publication date")
        if seen != set(expected):
            errors.append(f"shows/{show_id}/README.md rows must exactly match publishable episodes")
        if dates != sorted(dates, reverse=True):
            errors.append(f"shows/{show_id}/README.md 单集 must be sorted by date descending")

    for episode in episodes:
        if episode["show_id"] not in shows:
            errors.append(f"episode index record references unknown show {episode['show_id']!r}")


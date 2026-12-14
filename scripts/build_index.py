"""
Script: scripts/build_index.py
Purpose: Validate markdown links/wikilinks in docs/, generate docs/llms.txt and .vitepress/sidebar.generated.json.
"""

import argparse
import json
import os
import re
import sys
from pathlib import Path
from urllib.parse import unquote

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

ROOT_DIR = Path(__file__).resolve().parent.parent
DOCS_DIR = ROOT_DIR / "docs"
LLMS_TXT_PATH = DOCS_DIR / "llms.txt"
SIDEBAR_PATH = ROOT_DIR / ".vitepress" / "sidebar.generated.json"

EXCLUDED_DIRS = {"sources", "templates", "raw_csv", "json"}
CORE_ORDER = [
    "README.md",
    "KNOWLEDGE.md",
    "PROJECT_DOCUMENT_BASE.md",
    "USE_CASES.md",
    "REQUIREMENTS.md",
    "ARCHITECTURE.md",
    "PROGRESS.md",
]

FRONTMATTER_RE = re.compile(r"^---\s*\r?\n(.*?)\r?\n---\s*\r?\n?", re.DOTALL)
FENCE_RE = re.compile(r"(```[\s\S]*?```|~~~[\s\S]*?~~~)")
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")
HTML_COMMENT_RE = re.compile(r"<!--[\s\S]*?-->")
WIKILINK_RE = re.compile(r"\[\[[^\]\n]+\]\]")
MD_LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    match = FRONTMATTER_RE.match(text)
    if not match:
        return {}, text
    meta: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if ":" not in line:
            continue
        k, v = line.split(":", 1)
        meta[k.strip()] = v.strip().strip('"').strip("'")
    return meta, text[match.end() :]


def strip_non_prose(text: str) -> str:
    clean = FENCE_RE.sub("", text)
    clean = INLINE_CODE_RE.sub("", clean)
    clean = HTML_COMMENT_RE.sub("", clean)
    return clean


def extract_title_and_summary(body: str, fallback_stem: str) -> tuple[str, str]:
    clean_body = HTML_COMMENT_RE.sub("", body)
    title = ""
    summary = ""
    in_fence = False
    for raw_line in clean_body.splitlines():
        line = raw_line.strip()
        if line.startswith("```") or line.startswith("~~~"):
            in_fence = not in_fence
            continue
        if in_fence or not line:
            continue
        if not title and line.startswith("# "):
            title = line[2:].strip()
            continue
        if line.startswith("#") or line.startswith(">") or line.startswith("|") or line in ("---", "***"):
            continue
        if not summary:
            summary = re.sub(r"\s+", " ", line)
            if len(summary) > 160:
                summary = summary[:157].rstrip() + "..."
            break
    return title or fallback_stem, summary or "Project documentation."


def validate_authored_doc(md_path: Path, body: str) -> list[str]:
    errors: list[str] = []
    rel = md_path.relative_to(ROOT_DIR).as_posix()
    clean = strip_non_prose(body)

    if WIKILINK_RE.search(clean):
        errors.append(
            f"FAIL {rel}: phat hien [[wikilink]] -> doi sang relative markdown link ([ten](./file.md))"
        )

    for match in MD_LINK_RE.finditer(clean):
        raw_target = match.group(1).strip()
        if raw_target.startswith(("http://", "https://", "mailto:", "file://", "#")):
            continue
        target_no_anchor = raw_target.split("#", 1)[0].split("?", 1)[0]
        if not target_no_anchor or not target_no_anchor.endswith(".md"):
            continue
        decoded = unquote(target_no_anchor)
        resolved = (md_path.parent / decoded).resolve()
        if not resolved.exists():
            errors.append(
                f"FAIL {rel}: link '{raw_target}' tro toi file khong ton tai -> sua hoac xoa link"
            )
    return errors


def collect_docs() -> list[dict[str, str]]:
    records: list[dict[str, str]] = []
    for path in sorted(DOCS_DIR.rglob("*.md")):
        rel_parts = path.relative_to(DOCS_DIR).parts
        if any(part in EXCLUDED_DIRS for part in rel_parts):
            continue
        text = path.read_text(encoding="utf-8")
        meta, body = parse_frontmatter(text)
        title, summary = extract_title_and_summary(body, path.stem)
        records.append(
            {
                "path": path,
                "rel_docs": path.relative_to(DOCS_DIR).as_posix(),
                "rel_root": path.relative_to(ROOT_DIR).as_posix(),
                "title": meta.get("title") or title,
                "owner": meta.get("owner", ""),
                "status": meta.get("status", ""),
                "summary": summary,
                "body": body,
            }
        )
    return records


def vitepress_link(rel_docs: str) -> str:
    if rel_docs == "README.md":
        return "/"
    return "/" + rel_docs[:-3]


def sort_core(records: list[dict[str, str]]) -> list[dict[str, str]]:
    order_map = {name: i for i, name in enumerate(CORE_ORDER)}
    return sorted(records, key=lambda r: (order_map.get(r["rel_docs"], 999), r["rel_docs"]))


def sort_context(records: list[dict[str, str]]) -> list[dict[str, str]]:
    return sorted(
        records,
        key=lambda r: (0 if r["rel_docs"] == "context/CONTEXT_INDEX.md" else 1, r["rel_docs"]),
    )


def render_llms_txt(groups: dict[str, list[dict[str, str]]]) -> str:
    lines = [
        "# Omnify — Knowledge Base Index (Agent Ready)",
        "",
        "> Single source of truth for the Omnify Omnichannel project (HCMUT K261).",
        "> Start with [AGENTS.md](AGENTS.md) for repository rules and [docs/README.md](docs/README.md) for the document map.",
        "> Sync Google Sheets context with `python scripts/sync_sheets.py`.",
        "",
    ]
    sections = [
        ("Core Docs", groups["core"]),
        ("Architecture Decisions (ADR)", groups["decisions"]),
        ("Research", groups["research"]),
        ("Synced Project Context (Google Sheets)", groups["context"]),
    ]
    for heading, items in sections:
        if not items:
            continue
        lines.append(f"## {heading}")
        lines.append("")
        for item in items:
            tags = []
            if item["owner"]:
                tags.append(f"owner: {item['owner']}")
            if item["status"]:
                tags.append(f"status: {item['status']}")
            suffix = f" ({', '.join(tags)})" if tags else ""
            lines.append(f"- [{item['title']}]({item['rel_root']}){suffix}: {item['summary']}")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def render_sidebar(groups: dict[str, list[dict[str, str]]]) -> list[dict]:
    sidebar = []
    map_items = [r for r in groups["core"] if r["rel_docs"] == "README.md"]
    core_items = [r for r in groups["core"] if r["rel_docs"] != "README.md"]

    if map_items:
        sidebar.append(
            {
                "text": "Tổng quan & Bản đồ",
                "items": [{"text": "Bản đồ tài liệu", "link": "/"}],
            }
        )
    if core_items:
        sidebar.append(
            {
                "text": "Tài liệu cốt lõi",
                "items": [
                    {"text": r["title"], "link": vitepress_link(r["rel_docs"])}
                    for r in core_items
                ],
            }
        )
    if groups["decisions"]:
        sidebar.append(
            {
                "text": "Quyết định kiến trúc (ADR)",
                "items": [
                    {"text": r["title"], "link": vitepress_link(r["rel_docs"])}
                    for r in groups["decisions"]
                ],
            }
        )
    if groups["research"]:
        sidebar.append(
            {
                "text": "Nghiên cứu (Research)",
                "items": [
                    {"text": r["title"], "link": vitepress_link(r["rel_docs"])}
                    for r in groups["research"]
                ],
            }
        )
    if groups["context"]:
        sidebar.append(
            {
                "text": "Ngữ cảnh Sprint & Backlog",
                "collapsed": True,
                "items": [
                    {"text": r["title"], "link": vitepress_link(r["rel_docs"])}
                    for r in groups["context"]
                ],
            }
        )
    return sidebar


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate docs/ and build llms.txt + VitePress sidebar.")
    parser.add_argument("--check", action="store_true", help="Validate links and verify llms.txt is up to date.")
    args = parser.parse_args()

    records = collect_docs()
    errors: list[str] = []
    for rec in records:
        if rec["rel_docs"].startswith("context/"):
            continue
        errors.extend(validate_authored_doc(Path(rec["path"]), rec["body"]))

    if errors:
        for err in errors:
            print(err)
        return 1

    groups = {
        "core": sort_core([r for r in records if "/" not in r["rel_docs"]]),
        "decisions": [r for r in records if r["rel_docs"].startswith("decisions/")],
        "research": [r for r in records if r["rel_docs"].startswith("research/")],
        "context": sort_context([r for r in records if r["rel_docs"].startswith("context/")]),
    }

    expected_llms = render_llms_txt(groups)

    if args.check:
        if not LLMS_TXT_PATH.exists():
            print("FAIL docs/llms.txt: chua ton tai -> chay: python scripts/build_index.py")
            return 1
        current_llms = LLMS_TXT_PATH.read_text(encoding="utf-8").replace("\r\n", "\n")
        if current_llms != expected_llms:
            print("FAIL docs/llms.txt: chua cap nhat -> chay: python scripts/build_index.py")
            return 1
        print(f"OK docs index ({len(records)} files checked)")
        return 0

    LLMS_TXT_PATH.write_text(expected_llms, encoding="utf-8", newline="\n")
    SIDEBAR_PATH.parent.mkdir(parents=True, exist_ok=True)
    SIDEBAR_PATH.write_text(
        json.dumps(render_sidebar(groups), ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    print(f"OK generated {LLMS_TXT_PATH.relative_to(ROOT_DIR)} and {SIDEBAR_PATH.relative_to(ROOT_DIR)} ({len(records)} docs)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

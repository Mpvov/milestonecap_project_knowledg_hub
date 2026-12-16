"""
Script: scripts/build_index.py
Purpose: Validate markdown links/wikilinks and human-readability rules in docs/,
generate docs/llms.txt, .vitepress/sidebar.generated.json, and .vitepress/hub-meta.generated.json.
"""

import argparse
import json
import re
import subprocess
import sys
import unicodedata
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
HUB_META_PATH = ROOT_DIR / ".vitepress" / "hub-meta.generated.json"
REPO_URL = "https://github.com/Mpvov/milestonecap_project_knowledg_hub"

EXCLUDED_DIRS = {"sources", "templates", "raw_csv", "json", "public"}
CORE_ORDER = [
    "README.md",
    "KNOWLEDGE.md",
    "ARCHITECTURE.md",
    "USE_CASES.md",
    "REQUIREMENTS.md",
    "PROGRESS.md",
    "WORKFLOW_GUIDE.md",
]

BANNED_SLOP_PHRASES = (
    "trong kỷ nguyên",
    "một cách liền mạch",
    "tối ưu hóa vượt trội",
    "vấn đề nhức nhối",
    "bài toán hóc búa",
    "seamlessly",
    "delve into",
)

FRONTMATTER_RE = re.compile(r"^---\s*\r?\n(.*?)\r?\n---\s*\r?\n?", re.DOTALL)
FENCE_RE = re.compile(r"(```[\s\S]*?```|~~~[\s\S]*?~~~)")
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")
HTML_COMMENT_RE = re.compile(r"<!--[\s\S]*?-->")
WIKILINK_RE = re.compile(r"\[\[[^\]\n]+\]\]")
MD_LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
HEADING_RE = re.compile(r"^(#{1,4})\s+(.+?)(?:\s+\{#([a-zA-Z0-9_-]+)\})?\s*$")
CALLOUT_START_RE = re.compile(r"^:::\s*(?:warning|danger)\s+(CẦN CHỐT|BẤT ỔN|TODO)(.*)$")
INLINE_NOTE_RE = re.compile(r"^\*\*Điểm cần chốt:\*\*\s*(.+)$")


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


def slugify_heading(text: str) -> str:
    clean = re.sub(r"`([^`]+)`", r"\1", text).strip().lower()
    clean = "".join(
        ch for ch in unicodedata.normalize("NFD", clean) if unicodedata.category(ch) != "Mn"
    )
    clean = re.sub(r"[^\w\s-]", "", clean, flags=re.UNICODE)
    clean = re.sub(r"[\s_-]+", "-", clean).strip("-")
    if clean and clean[0].isdigit():
        clean = "_" + clean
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
        if in_fence or not line or line.startswith(":::") or line.startswith("<"):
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


def validate_authored_doc(md_path: Path, body: str) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    rel = md_path.relative_to(ROOT_DIR).as_posix()
    clean = strip_non_prose(body)

    if WIKILINK_RE.search(clean):
        errors.append(
            f"FAIL {rel}: phat hien [[wikilink]] -> doi sang relative markdown link ([ten](./file.md))"
        )

    heading_slugs: set[str] = set()
    h2_count = 0
    max_para_words = 0
    para_words = 0

    for raw_line in clean.splitlines():
        line = raw_line.strip()
        m_head = HEADING_RE.match(line)
        if m_head:
            if para_words > max_para_words:
                max_para_words = para_words
            para_words = 0
            if m_head.group(1) == "##":
                h2_count += 1
            heading_text = m_head.group(2).strip()
            heading_slugs.add(m_head.group(3) or slugify_heading(heading_text))
            alpha = "".join(ch for ch in heading_text if ch.isalpha())
            if len(alpha) >= 10 and alpha == alpha.upper():
                errors.append(
                    f"FAIL {rel}: heading IN HOA toan dong '{heading_text}' -> doi sang chu thuong/viet hoa chu cai dau"
                )
            continue

        if not line or line.startswith(("#", "|", "-", "*", ">", ":::", "<")) or re.match(r"^\d+\.\s", line):
            if para_words > max_para_words:
                max_para_words = para_words
            para_words = 0
        else:
            para_words += len(line.split())

    if para_words > max_para_words:
        max_para_words = para_words

    if max_para_words > 120:
        warnings.append(f"WARN {rel}: co doan van dai {max_para_words} tu (> 120 tu) -> nen ngat cho de doc")
    if len(clean.splitlines()) > 150 and h2_count == 0:
        warnings.append(f"WARN {rel}: tai lieu dai > 150 dong nhung khong co heading ## -> them muc de tao Muc luc")

    lower_clean = clean.lower()
    for phrase in BANNED_SLOP_PHRASES:
        if phrase in lower_clean:
            errors.append(
                f"FAIL {rel}: cum tu van mau AI '{phrase}' -> viet thang co che ky thuat cu the"
            )

    for match in MD_LINK_RE.finditer(clean):
        raw_target = match.group(1).strip()
        if raw_target.startswith("#"):
            anchor = unquote(raw_target[1:]).split("?", 1)[0]
            if anchor and anchor not in heading_slugs:
                errors.append(
                    f"FAIL {rel}: anchor noi bo '#{anchor}' khong khop heading nao (khong viet muc luc tay) -> xoa hoac sua anchor"
                )
            continue
        if raw_target.startswith(("http://", "https://", "mailto:", "file://", "/admin/", "/llms.txt")):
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
    return errors, warnings


def is_context_sheet_empty(rel_docs: str, body: str) -> bool:
    if not rel_docs.startswith("context/") or rel_docs == "context/CONTEXT_INDEX.md":
        return False
    return "*Chưa có dữ liệu trong sheet này.*" in body


def collect_docs() -> list[dict]:
    records: list[dict] = []
    for path in sorted(DOCS_DIR.rglob("*.md")):
        rel_parts = path.relative_to(DOCS_DIR).parts
        if any(part in EXCLUDED_DIRS for part in rel_parts):
            continue
        raw_bytes = path.read_bytes()
        text = raw_bytes.decode("utf-8")
        meta, body = parse_frontmatter(text)
        title, fallback_summary = extract_title_and_summary(body, path.stem)
        summary = meta.get("summary") or meta.get("description") or fallback_summary
        size_kb = max(1, round(len(raw_bytes) / 1024))
        rel_docs = path.relative_to(DOCS_DIR).as_posix()
        records.append(
            {
                "path": path,
                "rel_docs": rel_docs,
                "rel_root": path.relative_to(ROOT_DIR).as_posix(),
                "title": meta.get("title") or title,
                "owner": meta.get("owner", ""),
                "status": meta.get("status", ""),
                "summary": summary,
                "size_kb": size_kb,
                "is_empty_context": is_context_sheet_empty(rel_docs, body),
                "body": body,
            }
        )
    return records


def vitepress_link(rel_docs: str) -> str:
    if rel_docs == "index.md":
        return "/"
    return "/" + rel_docs[:-3]


def sort_core(records: list[dict]) -> list[dict]:
    order_map = {name: i for i, name in enumerate(CORE_ORDER)}
    return sorted(records, key=lambda r: (order_map.get(r["rel_docs"], 999), r["rel_docs"]))


def sort_research(records: list[dict]) -> list[dict]:
    return sorted(
        records,
        key=lambda r: (0 if r["rel_docs"] == "research/OVERVIEW.md" else 1, r["rel_docs"]),
    )


def sort_context(records: list[dict]) -> list[dict]:
    return sorted(
        records,
        key=lambda r: (0 if r["rel_docs"] == "context/CONTEXT_INDEX.md" else 1, r["rel_docs"]),
    )


def render_llms_txt(groups: dict[str, list[dict]]) -> str:
    lines = [
        "# Omnify — Knowledge Base Index (Agent Ready)",
        "",
        "> Single source of truth for the Omnify Omnichannel project (HCMUT K261).",
        ">",
        "> **Agent Reading Protocol:**",
        "> 1. Read `AGENTS.md` (rules) and Tier 1 Core Docs below before starting.",
        "> 2. Load Research, Decisions (ADR), or Use Cases only for your active module (`SYNC`, `DATA`, `MKT`, `CORE`).",
        "> 3. For `docs/context/`, prefer structured JSON in `docs/context/json/` or grep by `FT-xxx`/`TK-xxx` instead of loading full backlog tables.",
        "> 4. Follow `.agents/rules/human-docs.md` when writing or editing docs (write for humans; keep AI routing in frontmatter).",
        "> 5. Refresh Sheets context with `python scripts/sync_sheets.py` and run `powershell -ExecutionPolicy Bypass -File scripts/check.ps1` before finishing.",
        "",
    ]
    agent_core = [r for r in groups["core"] if r["rel_docs"] != "index.md"]
    sections = [
        ("Tier 1 · Core Docs (Read First)", agent_core),
        ("Tier 2 · Architecture Decisions (ADR)", groups["decisions"]),
        ("Tier 2 · Use Cases by Module", groups["use_cases"]),
        ("Tier 2 · Research (On-Demand)", groups["research"]),
        ("Tier 2 · Synced Project Context (Google Sheets)", groups["context"]),
    ]
    for heading, items in sections:
        if not items:
            continue
        lines.append(f"## {heading}")
        lines.append("")
        for item in items:
            tags = [f"~{item['size_kb']} KB"]
            if item["owner"]:
                tags.append(f"owner: {item['owner']}")
            if item["status"]:
                tags.append(f"status: {item['status']}")
            suffix = f" ({', '.join(tags)})"
            lines.append(f"- [{item['title']}]({item['rel_root']}){suffix}: {item['summary']}")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def render_sidebar(groups: dict[str, list[dict]]) -> list[dict]:
    by_rel = {r["rel_docs"]: r for r in groups["core"]}
    sidebar = []

    overview_items = [{"text": "Trang chủ dự án", "link": "/"}]
    for rel in ("KNOWLEDGE.md", "ARCHITECTURE.md", "PROGRESS.md"):
        if rel in by_rel:
            overview_items.append({"text": by_rel[rel]["title"], "link": vitepress_link(rel)})
    sidebar.append({"text": "Tổng quan dự án", "items": overview_items})

    spec_items = []
    for rel in ("USE_CASES.md", "REQUIREMENTS.md"):
        if rel in by_rel:
            spec_items.append({"text": by_rel[rel]["title"], "link": vitepress_link(rel)})
    if groups["use_cases"]:
        spec_items.extend(
            {"text": r["title"], "link": vitepress_link(r["rel_docs"])}
            for r in groups["use_cases"]
        )
    if spec_items:
        sidebar.append({"text": "Đặc tả hệ thống", "items": spec_items})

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

    populated_context = [r for r in groups["context"] if not r["is_empty_context"]]
    if populated_context:
        sidebar.append(
            {
                "text": "Ngữ cảnh Google Sheets",
                "collapsed": True,
                "items": [
                    {"text": r["title"], "link": vitepress_link(r["rel_docs"])}
                    for r in populated_context
                ],
            }
        )

    agent_items = []
    for rel in ("WORKFLOW_GUIDE.md", "README.md"):
        if rel in by_rel:
            agent_items.append({"text": by_rel[rel]["title"], "link": vitepress_link(rel)})
    if agent_items:
        sidebar.append(
            {
                "text": "⚙️ Quy trình & Cấu trúc Agent",
                "collapsed": True,
                "items": agent_items,
            }
        )

    return sidebar


def collect_recent_changes(records_by_root: dict[str, dict]) -> list[dict]:
    try:
        proc = subprocess.run(
            [
                "git",
                "log",
                "-n",
                "15",
                "--name-status",
                "--date=short",
                "--pretty=format:__COMMIT__|%h|%ad|%an|%s",
                "--",
                "docs",
                "contracts",
            ],
            cwd=str(ROOT_DIR),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            check=False,
        )
        if proc.returncode != 0:
            return []
    except Exception:
        return []

    status_map = {"A": "THÊM", "M": "SỬA", "D": "XÓA", "R": "ĐỔI TÊN"}
    changes: list[dict] = []
    cur: dict[str, str] | None = None

    for raw_line in proc.stdout.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if line.startswith("__COMMIT__|"):
            parts = line.split("|", 4)
            if len(parts) == 5:
                cur = {
                    "sha": parts[1],
                    "date": parts[2],
                    "author": parts[3],
                    "message": parts[4],
                }
            continue
        if cur is None:
            continue
        cols = line.split("\t")
        if len(cols) < 2:
            continue
        raw_status = cols[0][0]
        file_path = cols[-1].replace("\\", "/")
        if (
            file_path == "docs/llms.txt"
            or file_path.startswith("docs/context/raw_csv/")
            or file_path.startswith("docs/context/json/")
        ):
            continue
        rec = records_by_root.get(file_path)
        changes.append(
            {
                "sha": cur["sha"],
                "date": cur["date"],
                "author": cur["author"],
                "message": cur["message"],
                "action": status_map.get(raw_status, "SỬA"),
                "path": file_path,
                "title": rec["title"] if rec else Path(file_path).name,
                "link": vitepress_link(rec["rel_docs"]) if rec else "",
                "commitUrl": f"{REPO_URL}/commit/{cur['sha']}",
            }
        )
        if len(changes) >= 20:
            break
    return changes


def collect_open_notes(records: list[dict]) -> list[dict]:
    notes: list[dict] = []
    for rec in records:
        if rec["rel_docs"].startswith("context/"):
            continue
        lines = rec["body"].splitlines()
        in_fence = False
        current_slug = ""
        i = 0
        while i < len(lines):
            stripped = lines[i].strip()
            if stripped.startswith("```") or stripped.startswith("~~~"):
                in_fence = not in_fence
                i += 1
                continue
            if in_fence:
                i += 1
                continue

            m_head = HEADING_RE.match(stripped)
            if m_head:
                current_slug = m_head.group(3) or slugify_heading(m_head.group(2))
                i += 1
                continue

            m_callout = CALLOUT_START_RE.match(stripped)
            if m_callout:
                label = m_callout.group(1)
                meta_tail = m_callout.group(2).strip()
                m_assignee = re.search(r"@([^)\n—-]+)", meta_tail)
                assignee = m_assignee.group(1).strip() if m_assignee else (rec["owner"] or "Nhóm")
                block_lines: list[str] = []
                i += 1
                while i < len(lines) and lines[i].strip() != ":::":
                    if lines[i].strip():
                        block_lines.append(lines[i].strip())
                    i += 1
                excerpt = re.sub(r"\s+", " ", " ".join(block_lines))
                if len(excerpt) > 180:
                    excerpt = excerpt[:177].rstrip() + "..."
                base_link = vitepress_link(rec["rel_docs"])
                notes.append(
                    {
                        "label": label,
                        "assignee": assignee,
                        "pageTitle": rec["title"],
                        "file": rec["rel_root"],
                        "link": f"{base_link}#{current_slug}" if current_slug else base_link,
                        "excerpt": excerpt or meta_tail,
                    }
                )
                i += 1
                continue

            m_inline = INLINE_NOTE_RE.match(stripped)
            if m_inline:
                excerpt = m_inline.group(1).strip()
                base_link = vitepress_link(rec["rel_docs"])
                notes.append(
                    {
                        "label": "CẦN CHỐT",
                        "assignee": rec["owner"] or "Nhóm",
                        "pageTitle": rec["title"],
                        "file": rec["rel_root"],
                        "link": f"{base_link}#{current_slug}" if current_slug else base_link,
                        "excerpt": excerpt,
                    }
                )
            i += 1
    return notes


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate docs/ and build llms.txt + VitePress metadata.")
    parser.add_argument("--check", action="store_true", help="Validate links, readability, and llms.txt.")
    args = parser.parse_args()

    records = collect_docs()
    errors: list[str] = []
    warnings: list[str] = []
    for rec in records:
        if rec["rel_docs"].startswith("context/"):
            continue
        errs, warns = validate_authored_doc(Path(rec["path"]), rec["body"])
        errors.extend(errs)
        warnings.extend(warns)

    for warn in warnings:
        print(warn)

    if errors:
        for err in errors:
            print(err)
        return 1

    groups = {
        "core": sort_core([r for r in records if "/" not in r["rel_docs"]]),
        "use_cases": [r for r in records if r["rel_docs"].startswith("use-cases/")],
        "decisions": [r for r in records if r["rel_docs"].startswith("decisions/")],
        "research": sort_research([r for r in records if r["rel_docs"].startswith("research/")]),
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

    records_by_root = {r["rel_root"]: r for r in records}
    hub_meta = {
        "repoUrl": REPO_URL,
        "recentChanges": collect_recent_changes(records_by_root),
        "openNotes": collect_open_notes(records),
    }
    HUB_META_PATH.write_text(
        json.dumps(hub_meta, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    print(
        f"OK generated {LLMS_TXT_PATH.relative_to(ROOT_DIR)}, "
        f"{SIDEBAR_PATH.relative_to(ROOT_DIR)}, and {HUB_META_PATH.relative_to(ROOT_DIR)} ({len(records)} docs)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())

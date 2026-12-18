"""
Script: scripts/import_gdoc_usecases.py
Purpose: Fetch a teammate's Use Case Google Doc (exported as Markdown), parse UC tables
and 'Điểm cần chốt' callouts, preview with --dry-run (default), or apply two-tier structure
(docs/USE_CASES.md master table + docs/use-cases/<module>.md detail pages) with --apply.
"""

import argparse
import re
import sys
import urllib.request
from pathlib import Path

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

DEFAULT_DOC_ID = "1fL86aXZsThYeztzrneoj1Af0DyUnToRrPhPI6-OSDx4"
ROOT_DIR = Path(__file__).resolve().parent.parent
DOCS_DIR = ROOT_DIR / "docs"
USE_CASES_MASTER = DOCS_DIR / "USE_CASES.md"
USE_CASES_DIR = DOCS_DIR / "use-cases"

UC_ID_RE = re.compile(r"^\|\s*Use Case ID\s*\|\s*(UC-\d+)(?:\s*\(([^)]+)\))?\s*\|", re.IGNORECASE)
ROW_RE = re.compile(r"^\|\s*([^|]+?)\s*\|\s*(.*?)\s*\|$")
NOTE_RE = re.compile(r"^\*\*Điểm cần chốt:\*\*\s*(.+)$")

MODULE_META = {
    "CORE": {
        "file": "core.md",
        "title": "Use Case Module CORE (Auth, Workspace, Catalog & Kho)",
        "owner": "Trần Phạm Minh Hiếu",
    },
    "DATA": {
        "file": "data.md",
        "title": "Use Case Module DATA (Master Data, SPU/SKU & Analytics)",
        "owner": "Nguyễn Miên Phú",
    },
    "SYNC": {
        "file": "sync.md",
        "title": "Use Case Module SYNC (Sync Engine, Tồn kho & Đối soát)",
        "owner": "Nguyễn Miên Phú",
    },
    "MKT": {
        "file": "mkt.md",
        "title": "Use Case Module MKT (Shopee, TikTok Shop, OAuth & Đơn sàn)",
        "owner": "Trần Anh Hào",
    },
}


def fetch_gdoc_markdown(doc_id: str) -> str:
    url = f"https://docs.google.com/document/d/{doc_id}/export?format=md"
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"},
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.read().decode("utf-8", errors="replace")


def clean_md_text(text: str) -> str:
    return text.replace(r"\.", ".").replace(r"\-", "-").strip()


def infer_module(uc: dict[str, str]) -> str:
    blob = f"{uc.get('name', '')} {uc.get('triggers', '')} {uc.get('main_flow', '')}".lower()
    if any(k in blob for k in ("đồng bộ", "sync", "tồn kho", "đối soát", "hàng đợi", "retry", "webhook", "oversell")):
        if any(k in blob for k in ("oauth", "shopee", "tiktok", "gian hàng", "kết nối sàn", "ủy quyền", "mapping danh mục")):
            return "MKT"
        return "SYNC"
    if any(k in blob for k in ("shopee", "tiktok", "sàn", "gian hàng", "oauth", "mapping", "listing", "đăng bài")):
        return "MKT"
    if any(k in blob for k in ("category", "danh mục", "brand", "thương hiệu", "attribute", "thuộc tính", "master data", "spu", "sku", "biến thể", "báo cáo", "thống kê")):
        return "DATA"
    return "CORE"


def parse_use_cases(md_text: str) -> list[dict[str, str]]:
    lines = md_text.splitlines()
    items: list[dict[str, str]] = []
    current: dict[str, str] | None = None

    for raw in lines:
        line = raw.strip()
        m_id = UC_ID_RE.match(line)
        if m_id:
            if current:
                items.append(current)
            current = {
                "id": m_id.group(1).upper(),
                "us_refs": clean_md_text(m_id.group(2) or ""),
                "name": "",
                "actor": "",
                "triggers": "",
                "precondition": "",
                "postcondition": "",
                "main_flow": "",
                "alt_flow": "",
                "exc_flow": "",
                "note": "",
            }
            continue

        if current is None:
            continue

        m_note = NOTE_RE.match(line)
        if m_note:
            current["note"] = clean_md_text(m_note.group(1))
            continue

        m_row = ROW_RE.match(line)
        if m_row:
            key = m_row.group(1).strip().lower()
            val = clean_md_text(m_row.group(2))
            if key.startswith(":---") or key.startswith("---"):
                continue
            if "use case name" in key:
                current["name"] = val.rstrip(".")
            elif key == "actor":
                current["actor"] = val
            elif key == "triggers":
                current["triggers"] = val
            elif "precondition" in key:
                current["precondition"] = val
            elif "postcondition" in key:
                current["postcondition"] = val
            elif "main flow" in key:
                current["main_flow"] = val
            elif "alternative flow" in key:
                current["alt_flow"] = val
            elif "exception flow" in key:
                current["exc_flow"] = val

    if current:
        items.append(current)

    for item in items:
        item["module"] = infer_module(item)
    return items


def apply_use_cases(items: list[dict[str, str]], doc_id: str) -> None:
    USE_CASES_DIR.mkdir(parents=True, exist_ok=True)
    grouped: dict[str, list[dict[str, str]]] = {k: [] for k in MODULE_META}
    for item in items:
        grouped[item["module"]].append(item)

    master_lines = [
        "---",
        "title: Danh sách Use Case (UC)",
        'summary: "Danh mục tổng định nghĩa mã Use Case (UC-NNN) và liên kết tới luồng chi tiết theo từng module."',
        "owner: Trần Anh Hào",
        "status: draft",
        "updated: 2026-12-16",
        "---",
        "",
        "# Danh sách Use Case",
        "",
        f"> Nhập tự động từ [Google Docs Use Cases](https://docs.google.com/document/d/{doc_id}/edit). Chi tiết luồng nghiệp vụ xem tại thư mục `docs/use-cases/`.",
        "",
        "| ID | Tên Use Case | Module | User Story | Chi tiết |",
        "| :--- | :--- | :---: | :--- | :--- |",
    ]

    for item in items:
        mod = item["module"]
        fname = MODULE_META[mod]["file"]
        anchor = item["id"].lower()
        name_cell = item["name"].replace("|", "\\|")
        us_cell = item["us_refs"] or "—"
        master_lines.append(
            f"| {item['id']} | {name_cell} | `{mod}` | {us_cell} | [Chi tiết](./use-cases/{fname}#{anchor}) |"
        )

    USE_CASES_MASTER.write_text("\n".join(master_lines) + "\n", encoding="utf-8", newline="\n")

    for mod, mod_items in grouped.items():
        meta = MODULE_META[mod]
        out_path = USE_CASES_DIR / meta["file"]
        lines = [
            "---",
            f'title: "{meta["title"]}"',
            f'summary: "Đặc tả luồng chính, luồng phụ và điểm cần chốt cho {len(mod_items)} Use Case thuộc module {mod}."',
            f'owner: {meta["owner"]}',
            "status: draft",
            "updated: 2026-12-16",
            "---",
            "",
            f"# {meta['title']}",
            "",
            "Quay lại [Bảng danh mục Use Case tổng](../USE_CASES.md).",
            "",
        ]
        for item in mod_items:
            anchor = item["id"].lower()
            lines.append(f"## {item['id']} · {item['name']} {{#{anchor}}}")
            lines.append("")
            if item["us_refs"]:
                lines.append(f"- **User Story liên quan:** {item['us_refs']}")
            lines.append(f"- **Actor:** {item['actor'] or '—'}")
            lines.append("")
            lines.append("| Thành phần | Nội dung |")
            lines.append("| :--- | :--- |")
            for label, field in (
                ("Triggers", "triggers"),
                ("Precondition", "precondition"),
                ("Postcondition", "postcondition"),
                ("Main flow", "main_flow"),
                ("Alternative flow", "alt_flow"),
                ("Exception flow", "exc_flow"),
            ):
                val = (item[field] or "—").replace("|", "\\|")
                lines.append(f"| **{label}** | {val} |")
            lines.append("")
            if item["note"]:
                lines.append(f"::: warning CẦN CHỐT (@{meta['owner']})")
                lines.append(item["note"])
                lines.append(":::")
                lines.append("")

        out_path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8", newline="\n")


def main() -> int:
    parser = argparse.ArgumentParser(description="Import Use Cases from Google Docs into two-tier docs structure.")
    parser.add_argument("--doc-id", default=DEFAULT_DOC_ID, help="Google Doc ID.")
    parser.add_argument("--dry-run", action="store_true", help="Preview parsed UCs without writing files (default).")
    parser.add_argument("--apply", action="store_true", help="Write docs/USE_CASES.md and docs/use-cases/*.md.")
    args = parser.parse_args()

    md_text = fetch_gdoc_markdown(args.doc_id)
    items = parse_use_cases(md_text)
    if not items:
        print("FAIL: Khong tim thay Use Case nao trong Google Doc.")
        return 1

    counts: dict[str, int] = {k: 0 for k in MODULE_META}
    notes: list[tuple[str, str]] = []
    for it in items:
        counts[it["module"]] += 1
        if it["note"]:
            notes.append((it["id"], it["note"]))

    print(f"Parsed {len(items)} Use Cases from Google Doc {args.doc_id}:")
    for mod, cnt in counts.items():
        print(f"  - {mod}: {cnt} UCs")
    print(f"Found {len(notes)} 'Điểm cần chốt' notes:")
    for uc_id, note in notes:
        print(f"  * {uc_id}: {note}")

    if not args.apply:
        print("\n[DRY-RUN] Chua ghi file nao. Chay lai voi --apply de ghi vao docs/USE_CASES.md va docs/use-cases/.")
        return 0

    apply_use_cases(items, args.doc_id)
    print("\n[APPLIED] Da ghi docs/USE_CASES.md va docs/use-cases/*.md.")
    print("Tiep theo: chay `python scripts/build_index.py` va `powershell -ExecutionPolicy Bypass -File scripts/check.ps1`.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

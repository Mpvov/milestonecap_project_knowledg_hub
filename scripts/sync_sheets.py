"""
Script: scripts/sync_sheets.py
Mục đích: Đồng bộ dữ liệu từ Google Spreadsheet của dự án Omnichannel về docs/context/
(Markdown sạch cho VitePress & Agent, Raw CSV gốc, và JSON chuẩn hóa).
"""

import argparse
import csv
import io
import json
import os
import urllib.request
import sys

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

SPREADSHEET_ID = "1b_tbi4Tiv2dbkE9zEHgPuYmYZtNTb4bwbLdOXRJCgjQ"
SHEET_URL = f"https://docs.google.com/spreadsheets/d/{SPREADSHEET_ID}/edit"
BASE_EXPORT_URL = f"https://docs.google.com/spreadsheets/d/{SPREADSHEET_ID}/export?format=csv&gid="

SHEETS = [
    {"name": "Project_Overview", "gid": "931271660", "desc": "Tổng quan dự án, thành viên & quy ước DoD"},
    {"name": "Sprint_Planning", "gid": "1925909530", "desc": "Kế hoạch Sprint hiện tại"},
    {"name": "Product_Backlog", "gid": "237611422", "desc": "Toàn bộ danh mục tính năng (Features, MoSCoW, DoD)"},
    {"name": "Task_Pool", "gid": "412861730", "desc": "Kho tác vụ tài liệu, nghiên cứu và chuẩn bị kỹ thuật"},
    {"name": "Changelog", "gid": "1904101761", "desc": "Nhật ký thay đổi phạm vi và yêu cầu"},
    {"name": "Conflict_Agreement", "gid": "912664490", "desc": "Ghi nhận thảo luận và thống nhất bất đồng kỹ thuật"},
    {"name": "Document_Base", "gid": "1672557410", "desc": "Kho liên kết tài liệu tham chiếu kỹ thuật"},
    {"name": "QA", "gid": "2082617074", "desc": "Câu hỏi & giải đáp nghiệp vụ cốt lõi"},
]


def ensure_dir(path: str) -> None:
    os.makedirs(path, exist_ok=True)


def fetch_csv(gid: str, target_path: str) -> str:
    url = BASE_EXPORT_URL + gid
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"},
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        content = resp.read().decode("utf-8", errors="replace")
    with open(target_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(content.replace("\r\n", "\n"))
    return content


def read_local_csv(target_path: str) -> str:
    if not os.path.exists(target_path):
        return ""
    with open(target_path, "r", encoding="utf-8", errors="replace") as f:
        return f.read()


def parse_csv_rows(csv_text: str) -> list[list[str]]:
    if not csv_text.strip():
        return []
    reader = csv.reader(io.StringIO(csv_text))
    rows = [[cell.strip() for cell in row] for row in reader]
    return [row for row in rows if any(row)]


def find_isolated_right_cutoff(header: list[str]) -> int:
    """Cut off right-hand helper/dropdown columns separated by >= 3 blank header cells."""
    empty_run = 0
    seen_non_empty = False
    for idx, cell in enumerate(header):
        if cell:
            if seen_non_empty and empty_run >= 3:
                return idx - empty_run
            seen_non_empty = True
            empty_run = 0
        else:
            if seen_non_empty:
                empty_run += 1
    return len(header)


def drop_empty_columns(rows: list[list[str]]) -> list[list[str]]:
    if not rows:
        return []
    width = max(len(r) for r in rows)
    padded = [r + [""] * (width - len(r)) for r in rows]
    keep_cols = [c for c in range(width) if any(r[c] for r in padded)]
    if not keep_cols:
        return []
    return [[r[c] for c in keep_cols] for r in padded]


def clean_sheet_rows(sheet_name: str, raw_rows: list[list[str]]) -> list[list[str]]:
    if not raw_rows:
        return []

    rows = list(raw_rows)
    if sheet_name == "Project_Overview":
        return drop_empty_columns(rows)

    # Detect 2-row group banner above actual table header (e.g. Product_Backlog)
    if len(rows) >= 2:
        r0_count = sum(1 for c in rows[0] if c)
        r1_count = sum(1 for c in rows[1] if c)
        if r1_count >= max(4, r0_count * 2) and rows[1][0].lower().endswith("id"):
            rows = rows[1:]

    # Trim isolated right-hand validation/dropdown lists (e.g. Sprint_Planning col Z)
    cutoff = find_isolated_right_cutoff(rows[0])
    rows = [r[:cutoff] for r in rows]
    rows = [r for r in rows if any(r)]
    rows = drop_empty_columns(rows)
    if not rows:
        return []

    # Forward-fill merged parent Feature ID / Module / Feature Name in Product_Backlog
    if sheet_name == "Product_Backlog" and len(rows) > 1:
        headers = rows[0]
        fill_cols = [
            idx
            for idx, name in enumerate(headers)
            if name in ("Feature ID", "Module", "Feature Name")
        ]
        if 0 in fill_cols:
            last_vals = {idx: "" for idx in fill_cols}
            for r in rows[1:]:
                if r[0]:
                    for idx in fill_cols:
                        if r[idx]:
                            last_vals[idx] = r[idx]
                elif any(r[1:]):
                    for idx in fill_cols:
                        if not r[idx] and last_vals[idx]:
                            r[idx] = last_vals[idx]

    return rows


def format_cell(cell: str) -> str:
    return " ".join(cell.splitlines()).replace("|", "\\|").strip()


def render_table(header: list[str], data_rows: list[list[str]]) -> list[str]:
    lines = [
        "| " + " | ".join(format_cell(c) for c in header) + " |",
        "| " + " | ".join(["---"] * len(header)) + " |",
    ]
    for r in data_rows:
        padded = (r + [""] * len(header))[: len(header)]
        lines.append("| " + " | ".join(format_cell(c) for c in padded) + " |")
    return lines


def generate_project_overview_md(rows: list[list[str]]) -> list[str]:
    lines: list[str] = []
    idx = 0
    while idx < len(rows):
        non_empty = [c for c in rows[idx] if c]
        if len(non_empty) == 1:
            text = non_empty[0]
            if idx == 0:
                lines.append(f"**{text}**\n")
            elif idx == 1:
                lines.append(f"*{text}*\n")
            else:
                lines.append(f"## {text}\n")
            idx += 1
            continue

        block: list[list[str]] = []
        while idx < len(rows) and sum(1 for c in rows[idx] if c) > 1:
            block.append(rows[idx])
            idx += 1
        cleaned_block = drop_empty_columns(block)
        if len(cleaned_block) >= 1:
            lines.extend(render_table(cleaned_block[0], cleaned_block[1:]))
            lines.append("")
    return lines


def generate_markdown(sheet_name: str, rows: list[list[str]]) -> str:
    md = [
        f"# {sheet_name.upper()}",
        "",
        f"> Nguồn đồng bộ từ Google Sheets dự án Omnichannel ([mở bảng gốc]({SHEET_URL})).",
        "",
    ]

    if not rows or len(rows) <= 1:
        if rows and len(rows) == 1 and sheet_name != "Project_Overview":
            md.extend(render_table(rows[0], []))
            md.append("")
        md.append("*Chưa có dữ liệu trong sheet này.*")
        return "\n".join(md).rstrip() + "\n"

    if sheet_name == "Project_Overview":
        md.extend(generate_project_overview_md(rows))
        return "\n".join(md).rstrip() + "\n"

    md.extend(render_table(rows[0], rows[1:]))
    return "\n".join(md).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Sync Omnichannel Google Sheets into docs/context/.")
    parser.add_argument(
        "--offline",
        action="store_true",
        help="Regenerate clean Markdown and JSON from existing docs/context/raw_csv/*.csv without network access.",
    )
    args = parser.parse_args()

    root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    context_dir = os.path.join(root_dir, "docs", "context")
    raw_csv_dir = os.path.join(context_dir, "raw_csv")
    json_dir = os.path.join(context_dir, "json")

    ensure_dir(context_dir)
    ensure_dir(raw_csv_dir)
    ensure_dir(json_dir)

    print("==================================================")
    print("  OMNICHANNEL GOOGLE SHEETS CONTEXT SYNC FOR AGENTS   ")
    print(f"  Spreadsheet ID: {SPREADSHEET_ID}")
    print(f"  Mode: {'OFFLINE (raw_csv)' if args.offline else 'ONLINE (Google Sheets)'}")
    print("==================================================")

    index_summary = [
        "# OMNICHANNEL PROJECT CONTEXT DASHBOARD (AGENT READY)",
        "",
        f"> Nguồn Google Sheets: {SHEET_URL}",
        "> Lưu ý: Với `Product_Backlog` và `Sprint_Planning`, AI Agent nên đọc file JSON hoặc grep theo mã `FT-xxx` / `TK-xxx` để tiết kiệm context.",
        "",
        "## Danh sách các phần dữ liệu đã đồng bộ",
        "",
        "| Tên Sheet | Mô tả | Dòng dữ liệu | File Markdown | File CSV | File JSON |",
        "| :--- | :--- | :---: | :--- | :--- | :--- |",
    ]

    for item in SHEETS:
        name = item["name"]
        gid = item["gid"]
        desc = item["desc"]

        csv_file = os.path.join(raw_csv_dir, f"{name}.csv")
        json_file = os.path.join(json_dir, f"{name}.json")
        md_file = os.path.join(context_dir, f"{name}.md")

        print(f"[*] Đang xử lý sheet: {name} (gid={gid})...")
        try:
            content = read_local_csv(csv_file) if args.offline else fetch_csv(gid, csv_file)
            raw_rows = parse_csv_rows(content)
            rows = clean_sheet_rows(name, raw_rows)

            headers = rows[0] if rows else []
            data_rows = rows[1:] if len(rows) > 1 else []

            json_data = {
                "sheet_name": name,
                "gid": gid,
                "total_rows": len(data_rows),
                "headers": headers,
                "rows": data_rows,
            }
            with open(json_file, "w", encoding="utf-8", newline="\n") as f:
                json.dump(json_data, f, ensure_ascii=False, indent=2)
                f.write("\n")

            md_content = generate_markdown(name, rows)
            with open(md_file, "w", encoding="utf-8", newline="\n") as f:
                f.write(md_content)

            row_count = len(data_rows)
            print(f"    -> Thành công: {row_count} dòng dữ liệu ({len(headers)} cột sạch)")
            index_summary.append(
                f"| **{name}** | {desc} | {row_count} | [{name}.md](./{name}.md) | [CSV](./raw_csv/{name}.csv) | [JSON](./json/{name}.json) |"
            )
        except Exception as e:
            print(f"    [!] Lỗi xử lý {name}: {e}")
            index_summary.append(f"| **{name}** | {desc} | Lỗi ({e}) | - | - | - |")

    index_summary.extend(
        [
            "",
            "## Hướng dẫn cho AI Agent",
            "1. **Đọc tổng quan dự án & DoD:** Mở file [Project_Overview.md](./Project_Overview.md).",
            "2. **Xem kế hoạch làm việc hiện tại:** Mở file [Sprint_Planning.md](./Sprint_Planning.md).",
            "3. **Tra cứu danh sách tính năng & mã:** Mở file [Product_Backlog.md](./Product_Backlog.md) hoặc [Product_Backlog.json](./json/Product_Backlog.json).",
            "4. **Tra cứu task kỹ thuật/tài liệu:** Mở file [Task_Pool.md](./Task_Pool.md).",
            "5. **Cập nhật lại ngữ cảnh mới nhất:** Chạy lệnh `python scripts/sync_sheets.py`.",
            "",
        ]
    )

    with open(os.path.join(context_dir, "CONTEXT_INDEX.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(index_summary))

    print("\n[V] ĐỒNG BỘ HOÀN TẤT! Toàn bộ ngữ cảnh sạch đã sẵn sàng trong docs/context/")
    return 0


if __name__ == "__main__":
    sys.exit(main())

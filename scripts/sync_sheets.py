"""
Script: scripts/sync_sheets.py
Mục đích: Tự động đồng bộ toàn bộ dữ liệu từ Google Spreadsheet của dự án Omnify về thư mục docs/context/
Hỗ trợ định dạng: Raw CSV, JSON và Markdown để AI Agent và các thành viên nhóm đọc trực tiếp.
"""

import os
import sys
import csv
import json
import urllib.request
from datetime import datetime

# Configure utf-8 console output for Windows terminal compatibility
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

SPREADSHEET_ID = "1b_tbi4Tiv2dbkE9zEHgPuYmYZtNTb4bwbLdOXRJCgjQ"
BASE_EXPORT_URL = f"https://docs.google.com/spreadsheets/d/{SPREADSHEET_ID}/export?format=csv&gid="

SHEETS = [
    {"name": "Project_Overview", "gid": "931271660", "desc": "Tổng quan dự án, thành viên & quy ước DoD"},
    {"name": "Sprint_Planning", "gid": "1925909530", "desc": "Kế hoạch Sprint hiện tại (Sprint 0)"},
    {"name": "Product_Backlog", "gid": "237611422", "desc": "Toàn bộ danh mục tính năng (Features, MoSCoW, DoD)"},
    {"name": "Task_Pool", "gid": "412861730", "desc": "Kho tác vụ tài liệu, nghiên cứu và chuẩn bị kỹ thuật"},
    {"name": "Changelog", "gid": "1904101761", "desc": "Nhật ký thay đổi phạm vi và yêu cầu"},
    {"name": "Conflict_Agreement", "gid": "912664490", "desc": "Ghi nhận thảo luận và thống nhất bất đồng kỹ thuật"},
    {"name": "Document_Base", "gid": "1672557410", "desc": "Kho liên kết tài liệu tham chiếu kỹ thuật"},
    {"name": "QA", "gid": "2082617074", "desc": "Câu hỏi & giải đáp nghiệp vụ cốt lõi"},
]

def ensure_dir(path):
    if not os.path.exists(path):
        os.makedirs(path, exist_ok=True)

def fetch_csv(gid, target_path):
    url = BASE_EXPORT_URL + gid
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
    )
    with urllib.request.urlopen(req) as resp:
        content = resp.read().decode("utf-8", errors="replace")
    with open(target_path, "w", encoding="utf-8") as f:
        f.write(content)
    return content

def csv_to_rows(csv_text):
    lines = csv_text.strip().splitlines()
    reader = csv.reader(lines)
    return [row for row in reader if any(cell.strip() for cell in row)]

def generate_markdown(sheet_name, rows):
    md = [f"# {sheet_name.upper()}\n"]
    md.append(f"> Tự động đồng bộ từ Google Sheets lúc: `{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}`\n")
    
    if not rows:
        md.append("*Chưa có dữ liệu trong sheet này.*\n")
        return "\n".join(md)

    # Check if first row is header
    header = rows[0]
    md.append("| " + " | ".join(cell.replace("\n", " ").replace("|", "\\|") for cell in header) + " |")
    md.append("| " + " | ".join(["---"] * len(header)) + " |")
    for r in rows[1:]:
        # pad row if uneven
        padded = r + [""] * (len(header) - len(r))
        padded = padded[:len(header)]
        md.append("| " + " | ".join(cell.replace("\n", " ").replace("|", "\\|") for cell in padded) + " |")

    return "\n".join(md)

def main():
    root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    context_dir = os.path.join(root_dir, "docs", "context")
    raw_csv_dir = os.path.join(context_dir, "raw_csv")
    json_dir = os.path.join(context_dir, "json")

    ensure_dir(context_dir)
    ensure_dir(raw_csv_dir)
    ensure_dir(json_dir)

    print("==================================================")
    print("  OMNIFY GOOGLE SHEETS CONTEXT SYNC FOR AGENTS   ")
    print(f"  Spreadsheet ID: {SPREADSHEET_ID}")
    print("==================================================")

    index_summary = [
        "# OMNIFY PROJECT CONTEXT DASHBOARD (AGENT READY)",
        f"> Cập nhật lúc: `{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}`",
        f"> Nguồn Google Sheets: https://docs.google.com/spreadsheets/d/{SPREADSHEET_ID}/edit",
        "\n## Danh sách các phần dữ liệu đã đồng bộ:\n",
        "| Tên Sheet | Mô tả | Dòng dữ liệu | File Markdown | File CSV | File JSON |",
        "| :--- | :--- | :---: | :--- | :--- | :--- |"
    ]

    for item in SHEETS:
        name = item["name"]
        gid = item["gid"]
        desc = item["desc"]
        
        csv_file = os.path.join(raw_csv_dir, f"{name}.csv")
        json_file = os.path.join(json_dir, f"{name}.json")
        md_file = os.path.join(context_dir, f"{name}.md")

        print(f"[*] Đang tải sheet: {name} (gid={gid})...")
        try:
            content = fetch_csv(gid, csv_file)
            rows = csv_to_rows(content)
            
            # Save JSON
            if rows:
                json_data = {
                    "sheet_name": name,
                    "gid": gid,
                    "updated_at": datetime.now().isoformat(),
                    "total_rows": len(rows),
                    "headers": rows[0] if len(rows) > 0 else [],
                    "rows": rows[1:] if len(rows) > 1 else []
                }
            else:
                json_data = {"sheet_name": name, "gid": gid, "total_rows": 0, "rows": []}

            with open(json_file, "w", encoding="utf-8") as f:
                json.dump(json_data, f, ensure_ascii=False, indent=2)

            # Save Markdown
            md_content = generate_markdown(name, rows)
            with open(md_file, "w", encoding="utf-8") as f:
                f.write(md_content)

            row_count = len(rows)
            print(f"    -> Thành công: {row_count} dòng (đã xuất Markdown, CSV, JSON)")
            index_summary.append(
                f"| **{name}** | {desc} | {row_count} | [{name}.md](./{name}.md) | [CSV](./raw_csv/{name}.csv) | [JSON](./json/{name}.json) |"
            )
        except Exception as e:
            print(f"    [!] Lỗi tải {name}: {e}")
            index_summary.append(f"| **{name}** | {desc} | Lỗi ({e}) | - | - | - |")

    # Write CONTEXT_INDEX.md
    index_summary.append("\n## Hướng dẫn cho AI Agent:")
    index_summary.append("1. **Đọc tổng quan dự án & DoD:** Mở file `Project_Overview.md`.")
    index_summary.append("2. **Xem kế hoạch làm việc hiện tại:** Mở file `Sprint_Planning.md`.")
    index_summary.append("3. **Tra cứu danh sách tính năng & mã:** Mở file `Product_Backlog.md`.")
    index_summary.append("4. **Tra cứu task kỹ thuật/tài liệu:** Mở file `Task_Pool.md`.")
    index_summary.append("5. **Cập nhật lại ngữ cảnh mới nhất:** Chạy lệnh `python scripts/sync_sheets.py`.")

    with open(os.path.join(context_dir, "CONTEXT_INDEX.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(index_summary))

    print("\n[V] ĐỒNG BỘ HOÀN TẤT! Toàn bộ ngữ cảnh đã sẵn sàng trong docs/context/")

if __name__ == "__main__":
    main()

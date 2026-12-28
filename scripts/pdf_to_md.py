"""Extract ĐACN PDF into chapter-split read-only Markdown under docs/sources/dacn/."""

import re
import sys
from pathlib import Path

import fitz

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

DEFAULT_PDF = Path("docs/sources/HK261-DAGD1-320_2310856_2310979_2312658.pdf")
DEFAULT_OUT = Path("docs/sources/dacn")
PAGE_NUM_RE = re.compile(r"\d+|i{1,3}|iv|v")

SPLITS = [
    ("00_front.md", "Bìa và Mục lục", None, 1),
    ("ch1.md", "Chương 1. Giới thiệu", "CHƯƠNG 1.", 4),
    ("ch2.md", "Chương 2. Tổng quan nghiên cứu", "CHƯƠNG 2.", 10),
    ("ch3_1.md", "Chương 3 & 3.1. Đặc tả yêu cầu", "CHƯƠNG 3.", 41),
    ("ch3_2_1.md", "3.2 & 3.2.1. Kiến trúc tổng thể", "3.2.", 48),
    ("ch3_2_2.md", "3.2.2. Đặc tả Use Case", "3.2.2.", 51),
    ("ch3_2_3.md", "3.2.3. Thiết kế CSDL mức logic và ánh xạ đa kênh", "3.2.3.", 108),
    ("ch3_2_4.md", "3.2.4. Thiết kế cơ chế đồng bộ dữ liệu ba lớp", "3.2.4.", 126),
    ("ch4.md", "Chương 4. Kết luận, Hướng phát triển & Tài liệu tham khảo", "CHƯƠNG 4.", 133),
]


def extract_blocks(doc: fitz.Document) -> list[tuple[int, str]]:
    out: list[tuple[int, str]] = []
    for pno, page in enumerate(doc, start=1):
        blocks = sorted(
            (b for b in page.get_text("blocks") if b[6] == 0),
            key=lambda b: (round(b[1], 1), round(b[0], 1)),
        )
        for b in blocks:
            text = " ".join(b[4].split())
            if not text or (b[1] < 85 and PAGE_NUM_RE.fullmatch(text)):
                continue
            out.append((pno, text))
    return out


def main() -> None:
    pdf_path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_PDF
    out_dir = Path(sys.argv[2]) if len(sys.argv) > 2 else DEFAULT_OUT
    doc = fitz.open(pdf_path)
    blocks = extract_blocks(doc)
    headings = {" ".join(t.split()): min(lvl, 4) for lvl, t, _ in doc.get_toc()}

    starts: list[int] = [0]
    for _, _, anchor, min_page in SPLITS[1:]:
        idx = next(
            (i for i in range(starts[-1] + 1, len(blocks)) if blocks[i][0] >= min_page and blocks[i][1].startswith(anchor)),
            None,
        )
        if idx is None:
            raise RuntimeError(f"Split anchor not found: {anchor!r} (page >= {min_page})")
        starts.append(idx)

    out_dir.mkdir(parents=True, exist_ok=True)
    rows: list[str] = []
    covered = 0
    for s_idx, (fname, title, _, _) in enumerate(SPLITS):
        end = starts[s_idx + 1] if s_idx + 1 < len(starts) else len(blocks)
        part = blocks[starts[s_idx]:end]
        covered += len(part)
        p_start, p_end = part[0][0], part[-1][0]
        chunks = [
            f"> Bản trích xuất chỉ đọc từ [{pdf_path.name}](../{pdf_path.name}) "
            f"(trang PDF {p_start}–{p_end}). Không phải SSOT — tài liệu sống nằm tại "
            "`docs/REQUIREMENTS.md` và `docs/ARCHITECTURE.md`. Sơ đồ/bảng đối chiếu trực tiếp PDF gốc."
        ]
        cur_page = 0
        for pno, text in part:
            if pno != cur_page:
                chunks.append(f"<!-- pdf-page: {pno} -->")
                cur_page = pno
            chunks.append(f"{'#' * headings[text]} {text}" if pno >= 4 and text in headings else text)
        content = "\n\n".join(chunks) + "\n"
        (out_dir / fname).write_text(content, encoding="utf-8", newline="\n")
        size_kb = max(1, round(len(content.encode("utf-8")) / 1024))
        rows.append(f"| [{fname}](./{fname}) | {title} | {p_start}–{p_end} | {size_kb} KB |")
        print(f"{fname:12s} pages {p_start:3d}-{p_end:<3d} blocks {len(part):4d} size {size_kb:3d} KB")

    assert covered == len(blocks), f"Coverage mismatch: {covered} != {len(blocks)}"
    readme = "\n".join([
        "# Báo cáo ĐACN — Bản trích xuất chỉ đọc",
        "",
        f"> Nguồn gốc: [{pdf_path.name}](../{pdf_path.name}) ({doc.page_count} trang, 6 ảnh sơ đồ raster). "
        "Đây **không phải SSOT** — tài liệu sống nằm tại `docs/REQUIREMENTS.md`, `docs/ARCHITECTURE.md`, `docs/USE_CASES.md`. "
        "Sơ đồ và bảng phức tạp giữ tính chuẩn xác tại file PDF gốc.",
        "",
        "| File | Nội dung | Trang PDF | Dung lượng |",
        "| :--- | :--- | :--- | :--- |",
        *rows,
        "",
        "Tái tạo bằng lệnh: `python scripts/pdf_to_md.py`",
        "",
    ])
    (out_dir / "README.md").write_text(readme, encoding="utf-8", newline="\n")
    print(f"OK {len(SPLITS)} files + README.md ({covered}/{len(blocks)} blocks, {doc.page_count} pages)")


if __name__ == "__main__":
    main()

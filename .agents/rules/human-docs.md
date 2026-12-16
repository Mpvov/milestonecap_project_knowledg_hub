---
trigger: glob
globs: docs/**/*.md
paths:
  - "docs/**/*.md"
---
# Khi viết hoặc sửa tài liệu cho người đọc trong `docs/`

Tài liệu trong `docs/` phục vụ **người đọc** (thành viên nhóm, GVHD). Thông tin điều hướng cho AI Agent chỉ đặt trong YAML frontmatter (`summary`, `owner`, `status`) và `docs/README.md`, không nhồi vào phần thân bài viết.

1. **Phân vai Diátaxis — không trộn mục đích trên một trang:**
   - *How-to* (`WORKFLOW_GUIDE.md`): chỉ dẫn từng bước làm xong việc, không giải thích dài dòng.
   - *Explanation* (`ARCHITECTURE.md`, `decisions/`, `research/`): giải thích vì sao chọn phương án, đánh đổi và luồng dữ liệu.
   - *Reference* (`USE_CASES.md`, `REQUIREMENTS.md`, `contracts/`): đặc tả ngắn, chính xác, tra cứu được theo ID.
2. **Kết luận đi trước, cơ chế thay tính từ (BLUF):** Mở đầu mỗi mục bằng 1 câu chốt ý chính kèm điều kiện/con số thật. Cấm các cụm văn mẫu AI sáo rỗng (*"trong kỷ nguyên"*, *"một cách liền mạch"*, *"tối ưu hóa vượt trội"*, *"vấn đề nhức nhối"*, *"bài toán hóc búa"*, *"seamlessly"*, *"delve into"*).
3. **Không viết mục lục tay & không lặp metadata:** VitePress tự dựng cột Mục lục bên phải và `DocMetaBar` tự hiển thị `owner / status / updated` từ frontmatter; không thêm khối `## Mục lục` hay blockquote thông tin hành chính ở đầu bài.
4. **Heading chữ thường tự nhiên:** Đặt tiêu đề ngắn gọn (viết hoa chữ cái đầu), cấm heading toàn chữ IN HOA.
5. **Nhịp đọc thoáng mắt:** Mỗi đoạn văn ≤ 4 dòng (≤ 100 từ); luồng ≥ 3 bước ưu tiên vẽ `mermaid` hoặc bảng trước khi giải thích; danh sách lồng tối đa 2 cấp.
6. **Kiểm tra sau khi sửa:** Chạy `python scripts/build_index.py` và `powershell -ExecutionPolicy Bypass -File scripts/check.ps1` (phải `exit 0`).

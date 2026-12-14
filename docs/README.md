# Bản đồ tài liệu Omnify (Single Source of Truth)

Mỗi loại thông tin chỉ nằm ở **một** chỗ. Trước khi ghi gì vào thư mục docs, tra bảng dưới đây.
Không có dòng phù hợp → hỏi trưởng nhóm (Nguyễn Miên Phú) trước khi tạo file mới.

| Loại thông tin | File / Thư mục duy nhất | Tiền tố ID |
| :--- | :--- | :--- |
| Mục tiêu, phạm vi, thành viên, 6 nguyên tắc, thuật ngữ | `docs/KNOWLEDGE.md` | — |
| Quy chuẩn Agile, RACI, Git & Observability gốc | `docs/PROJECT_DOCUMENT_BASE.md` | — |
| Use case hệ thống | `docs/USE_CASES.md` | `UC` (UC + số) |
| Yêu cầu chức năng | `docs/REQUIREMENTS.md` | `FR` (FR + mã module + số) |
| Kiến trúc tổng thể, ERD, luồng Sync Engine | `docs/ARCHITECTURE.md` | — |
| Quyết định kiến trúc khó đổi (CSDL, framework, pipeline) | `docs/decisions/` (mỗi quyết định một file `NNNN-ten-ngan.md`) | số đầu tên file |
| Tài liệu nghiên cứu chuyên sâu theo chủ đề | `docs/research/` | — |
| Tiến độ tuần, nhật ký catch-up & blocker | `docs/PROGRESS.md` | — |
| Dữ liệu Sprint, Backlog, Task, QA đồng bộ từ Google Sheets | `docs/context/` | — |
| Chỉ mục rút gọn cho AI Agent (tự động sinh) | `docs/llms.txt` | — |
| Mẫu viết research & ADR | `docs/templates/` | — |
| Tài liệu gốc chỉ đọc (đề tài, SOW, Excel template) | `docs/sources/` | — |
| Format dữ liệu giữa các phần (ngoài thư mục docs) | `contracts/` | — |
| Luật cho AI Agent (ngoài thư mục docs) | `AGENTS.md` | — |

## Mã module

| Mã | Module | Phụ trách |
| :--- | :--- | :--- |
| `SYNC` | Sync Engine, Queue, Idempotency & Reconciliation | Nguyễn Miên Phú |
| `DATA` | Master Data (SPU/SKU, JSONB), PostgreSQL & Analytics | Nguyễn Miên Phú |
| `MKT` | Marketplace Open API (Shopee, TikTok Shop), OAuth & Webhook | Trần Anh Hào |
| `CORE` | Auth, Multi-workspace, RBAC, Catalog UI & Notification | Trần Phạm Minh Hiếu |

## Luật tài liệu

1. Một thông tin, một chỗ. File khác chỉ ghi ID hoặc đường dẫn tương đối (`./...`), tuyệt đối không dùng `[[Wikilink]]`.
2. Định nghĩa một mục đúng một lần, trong file gốc của nó, ở đầu dòng:
   - Khối: dòng bắt đầu `**FR-XX-NN · Tên ngắn**`
   - Bảng: hàng bắt đầu `| UC-NN |`
3. ID không bao giờ đổi, không tái dùng.
   - Bỏ một mục: giữ nguyên, thêm "(bỏ, YYYY-MM-DD: lý do)".
   - Thay một mục: thêm mục mới, ghi "(thay bởi [ID mới])" ở mục cũ.
4. ID mới = số lớn nhất của loại đó + 1. Không lấp số trống.
5. Nhắc tới một mục thì ghi ID đầy đủ, không tự bịa tên khác.
6. Mỗi FR có dòng `Phục vụ: UC-NN` để truy vết tới use case gốc.
7. Thông tin đổi: sửa tại chỗ. Không để bản cũ cạnh bản mới, không ghi "(cũ)".
8. Đổi hành vi trong code → sửa file trong bảng trong cùng commit.
9. Loại ID mới: `scripts/check.ps1` báo WARN "ID lạ". Đề xuất thêm 1 hàng vào bảng trên và hỏi nhóm trước khi thêm.

## Pipeline 4 tầng (Context → Web & Report PDF)

1. **Feed Context:** `python scripts/sync_sheets.py` kéo Google Sheets vào `docs/context/`; thành viên mở PR thêm bài vào `docs/research/` hoặc `docs/decisions/`.
2. **Validate & Index:** `python scripts/build_index.py` kiểm tra link Markdown, chặn wikilink, sinh `docs/llms.txt` và sidebar VitePress.
3. **Gate:** `powershell -ExecutionPolicy Bypass -File scripts/check.ps1` chặn toàn bộ sai lệch trước khi commit/merge.
4. **Outputs:** `npm run docs:build` xuất Web Portal (VitePress); `python scripts/convert_to_pdf.py docs/KNOWLEDGE.md` (hoặc `--bundle`) xuất báo cáo PDF.

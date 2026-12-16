---
title: "Bản đồ & Luật tài liệu (Agent Map)"
summary: "Bản đồ Single Source of Truth, mã module, quy tắc ID bất biến và pipeline kiểm chứng tài liệu cho AI Agent."
owner: Nguyễn Miên Phú
status: final
updated: 2026-12-16
---

# Bản đồ tài liệu Omnify (Single Source of Truth)

> Trang dành cho **AI Agent và quản trị cấu trúc repo**. Nếu bạn là thành viên hoặc người review muốn xem giao diện tổng quan, mở [Trang chủ cho Người đọc](./index.md).

Mỗi loại thông tin chỉ nằm ở **một** chỗ. Trước khi ghi gì vào thư mục tài liệu, tra bảng dưới đây.
Không có dòng phù hợp → hỏi trưởng nhóm (Nguyễn Miên Phú) trước khi tạo file mới.

| Loại thông tin | File / Thư mục duy nhất | Tiền tố ID |
| :--- | :--- | :--- |
| Trang chủ Portal cho người đọc | `docs/index.md` | — |
| Bản đồ tài liệu & quy ước ID (Agent Map) | `docs/README.md` | — |
| Mục tiêu, phạm vi, RACI, DoD, 6 nguyên tắc, thuật ngữ | `docs/KNOWLEDGE.md` | — |
| Kiến trúc tổng thể, Observability & `sync_logs` | `docs/ARCHITECTURE.md` | — |
| Quy trình CRUD trên Web CMS / Agent & Note bất ổn | `docs/WORKFLOW_GUIDE.md` | — |
| Use case hệ thống (bảng danh mục tổng) | `docs/USE_CASES.md` | `UC` (UC + số) |
| Chi tiết Use Case tách theo module (khi import từ GDocs) | `docs/use-cases/` | — |
| Yêu cầu chức năng | `docs/REQUIREMENTS.md` | `FR` (FR + mã module + số) |
| Quyết định kiến trúc khó đổi (CSDL, framework, pipeline) | `docs/decisions/` (mỗi quyết định một file `NNNN-ten-ngan.md`) | số đầu tên file |
| Tài liệu nghiên cứu chuyên sâu theo chủ đề | `docs/research/` | — |
| Tiến độ tuần, nhật ký catch-up & blocker | `docs/PROGRESS.md` | — |
| Dữ liệu Sprint, Backlog, Task, QA đồng bộ từ Google Sheets | `docs/context/` | — |
| Chỉ mục rút gọn cho AI Agent (tự động sinh) | `docs/llms.txt` | — |
| Trang quản trị Web CMS (`/admin`) & tài sản tĩnh VitePress | `docs/public/` | — |
| Mẫu viết research & ADR | `docs/templates/` | — |
| Tài liệu gốc chỉ đọc (đề tài, SOW) | `docs/sources/` | — |
| Format dữ liệu giữa các phần (ngoài thư mục tài liệu) | ``contracts/`` | — |
| Luật cho AI Agent (ngoài thư mục tài liệu) | ``AGENTS.md`` | — |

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

1. **Feed Context:** `python scripts/sync_sheets.py` kéo Google Sheets vào [CONTEXT_INDEX.md](./context/CONTEXT_INDEX.md); thành viên sửa nhanh trên [Web CMS](/admin/index.html){target="_self"} hoặc mở PR qua Agent.
2. **Validate & Index:** `python scripts/build_index.py` kiểm tra link Markdown, chặn wikilink, kiểm tra readability, sinh [llms.txt](./llms.txt), sidebar VitePress và dữ liệu Dashboard thay đổi/note.
3. **Gate:** `powershell -ExecutionPolicy Bypass -File scripts/check.ps1` chặn toàn bộ sai lệch trước khi commit/merge.
4. **Outputs:** `npm run docs:build` xuất Web Portal (VitePress + `/admin` CMS); `python scripts/convert_to_pdf.py docs/KNOWLEDGE.md` (hoặc `--bundle`) xuất báo cáo PDF.

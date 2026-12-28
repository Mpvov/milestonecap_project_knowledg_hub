# Omnichannel — Luật cho Agent

Đọc file này trước. Làm trong thư mục nào thì đọc thêm `AGENTS.md` của thư mục đó.

## Layout

| Path | Chứa gì | Phụ trách |
| :--- | :--- | :--- |
| `contracts/` | Schema API/Webhook/Event dùng chung và mẫu trong `contracts/samples/` | Nguyễn Miên Phú, Trần Anh Hào, Trần Phạm Minh Hiếu |
| `docs/` | Tri thức, yêu cầu, kiến trúc, ADR, research, context đồng bộ từ Sheets | Nguyễn Miên Phú, Trần Anh Hào, Trần Phạm Minh Hiếu |
| `report/` | Bản nháp thảo luận và bản chuẩn đã khóa của báo cáo ĐACN | Nguyễn Miên Phú, Trần Anh Hào, Trần Phạm Minh Hiếu |
| `scripts/` | `scripts/setup.ps1`, `scripts/check.ps1`, sync Sheets, build index, xuất PDF | Nguyễn Miên Phú, Trần Anh Hào, Trần Phạm Minh Hiếu |

## Lệnh

- Lần đầu sau khi clone (nếu dùng Claude Code): `powershell -ExecutionPolicy Bypass -File scripts/setup.ps1`
- Kiểm trước khi báo xong (phải exit 0): `powershell -ExecutionPolicy Bypass -File scripts/check.ps1`
- Kiểm tra khóa toàn vẹn file báo cáo chuẩn: `powershell -ExecutionPolicy Bypass -File scripts/check_final_lock.ps1`
- Đồng bộ Google Sheets: `python scripts/sync_sheets.py`
- Nhập Use Case từ Google Docs (xem thử / áp dụng): `python scripts/import_gdoc_usecases.py --dry-run`
- Cập nhật chỉ mục AI & sidebar web: `python scripts/build_index.py`
- Chạy web docs local / build static: `npm run docs:dev` / `npm run docs:build`
- Xuất báo cáo PDF: `python scripts/convert_to_pdf.py docs/KNOWLEDGE.md`
- Lỗi do môi trường (thiếu tool, quyền, port): báo lỗi và dừng, không tự đổi cấu hình máy.

## Luật cứng

1. Doc đi cùng code, trong cùng một commit:
   - Đổi format dữ liệu giữa các phần: sửa `contracts/` + `contracts/samples/` + test.
   - Đổi hành vi (tính năng mới, sửa logic): sửa `docs/REQUIREMENTS.md`; commit message ghi ID, ví dụ `feat(sync): FR-XX-01 ...`.
   Vì: doc sửa "sau" thì không bao giờ được sửa; các phần do người khác nhau viết chỉ khớp nhau qua doc.
2. Không commit `.env` hay key thật. `.env.example` chỉ chứa tên biến.
   Vì: lộ token partner Shopee/TikTok Shop/Lazada và thông tin DB làm mất an toàn dữ liệu gian hàng.
3. Không đổi CSDL, framework hay thêm thư viện lớn khi chưa có file trong `docs/decisions/`.
   Vì: đổi giữa chừng phải viết lại nhiều phần của team 3 người.
4. Mỗi việc một branch từ `origin/main` (`feat/`, `fix/`, `docs/`, `chore/`, nhánh test); rebase, không merge `main` vào branch; không push thẳng lên `main`. Chi tiết: `CONTRIBUTING.md`.
   Vì: nhiều người và nhiều agent cùng sửa một repo; lịch sử thẳng thì dễ đọc và dễ hoàn tác.
5. Thư mục mới ở gốc repo: thêm một dòng vào bảng Layout, tạo `<thư mục>/AGENTS.md` và `<thư mục>/CLAUDE.md` (chỉ chứa `@AGENTS.md`). Ngoại lệ: thư mục trong `$noAgentsDirs` của `scripts/check.ps1`.
   Vì: agent chỉ biết luật của thư mục khi file đó tồn tại; check kiểm luật này.
6. Không làm hỏng phần khác:
   - Sửa bug: viết test tái hiện bug trước (thấy đỏ), rồi mới sửa code.
   - Sửa code chưa có test: viết test giữ hành vi cũ trước khi sửa.
   - Chỉ sửa assert khi FR đổi; commit ghi ID FR và lý do.
   - Không xoá test. Không skip. Bug thật chưa sửa: `xfail(strict=True, reason="BUG FR-XX-NN: ...")` trên một dòng.
   - Test đỏ ngoài phạm vi việc của bạn: dừng, báo người. Báo kết quả test bằng output thô.
   Vì: phần khác do người khác viết; test của họ là cách duy nhất biết mình làm hỏng gì. Check đếm test và chặn skip.
7. Nguyên tắc Omnichannel & Kiến trúc bất biến:
   - Đồng bộ theo hướng Queue-First: Idempotency (`UNIQUE(event_id)`, `inventory_balances`), `correlation_id` (`SYNC-YYYYMMDD-HEX`), Polling Outbox, Rate Limiter per shop, Exponential Backoff + Jitter, Circuit Breaker, DLQ và Append-Only Ledger.
   - Mọi thay đổi schema DB phải có migration script, không sửa DB thủ công.
   - Tách biệt Master Data (SPU/SKU, JSONB attributes) khỏi Channel Data (giá/mapping theo sàn).
   - Nhãn công nghệ trên sơ đồ C4 trong `docs/ARCHITECTURE.md` chỉ là dự kiến và có thể thay đổi cho tới khi có ADR chốt cứng trong `docs/decisions/`.
   Vì: thiếu cơ chế tin cậy sẽ gây nhân đôi giao dịch, bán vượt tồn (overselling), mất webhook hoặc khóa API sàn; còn khóa nhầm stack dự kiến sẽ làm lệch lựa chọn công nghệ của nhóm.
8. Tuyệt đối không sửa, xóa hoặc ghi đè `report/sec2_2_final.md` (hoặc các file báo cáo chuẩn khai báo trong `report/.final.lock.json`) khi chưa có sự đồng ý rõ ràng của người dùng. Mọi cập nhật được duyệt phải thực hiện qua `scripts/check_final_lock.ps1`.
   Vì: file chuẩn là bản chốt đưa trực tiếp vào báo cáo ĐACN; sửa nhầm hoặc ghi đè tự động làm hỏng nội dung đã kiểm duyệt (`scripts/check.ps1` tự động kiểm tra hash SHA-256 và thuộc tính ReadOnly).

## Khi nào hỏi, khi nào tự làm

- Phải hỏi trước: đổi `contracts/`, đổi schema CSDL, thêm tính năng ngoài `docs/REQUIREMENTS.md`, đụng secret, sửa file ngoài phần việc được giao.
- Tự quyết: tên biến, tổ chức code nội bộ trong module, nội dung test case.
- Phải kiểm tài liệu chính thức trước khi dùng: API Shopee/TikTok Shop, thư viện, phiên bản tool. Ghi link nguồn vào doc liên quan.

## Tài liệu

- Bản đồ tài liệu (Single Source of Truth): `docs/README.md`. Mỗi loại thông tin chỉ ở một file trong bảng đó; tra bảng trước khi ghi vào docs.
- Quy trình CRUD trên Web CMS, Note bất ổn & thông báo nhóm: `docs/WORKFLOW_GUIDE.md`.
- Tiến độ ĐACN, lịch sử trao đổi GVHD & bảng kiểm kê tài liệu thiếu: `docs/PROGRESS.md` (nguồn gốc chỉ đọc: `docs/sources/progress.pdf`).
- Chỉ mục rút gọn cho AI Agent: `docs/llms.txt`.
- Ngữ cảnh Sprint/Backlog đồng bộ từ Google Sheets: `docs/context/CONTEXT_INDEX.md`.

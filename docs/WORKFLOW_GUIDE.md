---
title: "Hướng dẫn CRUD, Note & Cộng tác"
summary: "Quy trình đầy đủ Thêm / Sửa / Xóa (CRUD) tài liệu bằng tay qua Web CMS và bằng AI Agent, cách bôi đen Note đoạn bất ổn, phân quyền người sửa và nhận thông báo."
owner: Nguyễn Miên Phú
status: final
updated: 2026-12-16
---

# Hướng dẫn CRUD, Note & Cộng tác trên Docs Hub

Docs Hub dùng chung **1 nguồn sự thật duy nhất** (thư mục `docs/` và `contracts/` trên GitHub) nhưng cho phép nhóm 3 người phối hợp **2 cách làm việc song song**: sửa nhanh **bằng tay trên Web CMS** và xử lý quy mô lớn **bằng AI Agent / Script**.

## Bảng chọn nhanh: Khi nào dùng Tay vs AI Agent?

| Nhu cầu thực tế | Chọn cách nào? | Vì sao? |
| :--- | :--- | :--- |
| Sửa 2–3 chữ, đổi 1 câu, cập nhật `status` hoặc thêm 1 bài research mới | **Bằng tay trên Web CMS** ([Trang quản trị Web CMS](/admin/index.html){target="_self"}) | Mở trình duyệt sửa trực quan ngay, không phải mở IDE hay gọi AI cho việc nhỏ. |
| Sửa nhiều file cùng lúc, đổi doc đi kèm code/contract, gộp/dọn cấu trúc | **Bằng AI Agent** (Antigravity / Claude Code) | Agent tự đối chiếu nhiều file, cập nhật `docs/llms.txt` và chạy `scripts/check.ps1` một lượt. |
| Đồng bộ tiến độ/backlog hoặc nhập Use Case đã chốt từ Google | **Chạy Script có sẵn** (`sync_sheets.py`, `import_gdoc_usecases.py`) | Chuẩn hóa bảng tự động, không copy-paste tay dễ gãy link/ID. |

---

## 1. Quy trình THÊM tài liệu (Create)

### A. Thêm bằng tay qua Web CMS
1. Mở [Trang quản trị Web CMS](/admin/index.html){target="_self"} (hoặc bấm **✏️ Sửa trên Web** trên thanh menu).
2. Chọn nhóm tài liệu phù hợp:
   - **Nghiên cứu (Research):** Chọn `Nghiên cứu (Research)` → bấm **New**.
   - **Quyết định kiến trúc (ADR):** Chọn `Quyết định kiến trúc (ADR)` → bấm **New** → đặt tên/slug đúng chuẩn `NNNN-ten-ngan` (số lớn nhất + 1, chữ thường, gạch ngang, ví dụ `0002-chon-bullmq`).
3. Điền đầy đủ các trường bắt buộc: `Tiêu đề`, `Tóm tắt cho AI Agent (summary)` (1–2 câu để đưa vào `docs/llms.txt`), `Phụ trách (owner)`, `Trạng thái (status)`, và `Nội dung`.
4. Bấm **Save**:
   - Web CMS tự tạo nhánh riêng + **Draft Pull Request** trên GitHub.
   - GitHub Action (`cms-sync-index.yml`) tự chạy `python scripts/build_index.py` để đồng bộ `docs/llms.txt` trên nhánh PR đó.
   - Nếu thêm bài Research mới, nhớ thêm một dòng vào [Tổng quan Nghiên cứu](./research/OVERVIEW.md) để người đọc dễ tìm.

::: warning Lưu ý khi muốn tạo loại tài liệu hoặc thư mục mới ngoài bảng
Các trang cốt lõi (`core`) đã được khóa cố định trên Web CMS. Nếu muốn thêm loại tài liệu mới chưa có trong bảng *Single Source of Truth*, phải hỏi trưởng nhóm và bổ sung vào [docs/README.md](./README.md) trước, nếu không `scripts/check.ps1` sẽ chặn (`FAIL`).
:::

### B. Thêm bằng AI Agent
1. Mở repo trên nhánh mới tách từ `origin/main` (ví dụ `docs/them-adr-bullmq`).
2. Agent tra bảng trong [docs/README.md](./README.md) để chọn đúng vị trí đặt file (hoặc chạy `python scripts/import_gdoc_usecases.py --dry-run` / `--apply` nếu nhập Use Case từ Google Docs, hoặc `python scripts/sync_sheets.py` nếu kéo từ Google Sheets).
3. Agent tạo file kèm đủ frontmatter (`title`, `summary`, `owner`, `status`, `updated`) và cập nhật mục lục liên quan.
4. Agent chạy bắt buộc:
   ```powershell
   python scripts/build_index.py
   powershell -ExecutionPolicy Bypass -File scripts/check.ps1
   ```
5. Kiểm tra output thô của `check.ps1` (phải `exit 0`), commit theo Conventional Commits và mở PR vào `main`.

---

## 2. Quy trình SỬA tài liệu (Update)

### A. Sửa bằng tay qua Web CMS (Sửa nhanh 2–3 chữ, 1 câu, cập nhật ghi chú)

#### Khi chạy trên máy cá nhân (`localhost:5173/admin/index.html`)
1. Chạy `npm run docs:dev` và mở bằng **Chrome** hoặc **Microsoft Edge**.
2. Chọn **Work with Local Repository** (trỏ vào thư mục repo) để ghi thẳng ra file trên ổ cứng không cần mạng; hoặc đăng nhập bằng GitHub Token nếu muốn mở PR trực tiếp.
3. Lưu ý: nếu sửa local trực tiếp bằng CMS, nhớ chạy lại `python scripts/build_index.py` và `scripts/check.ps1` trước khi commit.

#### Khi dùng bản Web đã host (GitHub Pages)
1. **Tạo GitHub Fine-grained Personal Access Token (chỉ làm 1 lần):**
   Vào GitHub → *Settings → Developer settings → Personal access tokens → Fine-grained tokens* → chọn duy nhất repo `milestonecap_project_knowledg_hub` với 2 quyền:
   - `Contents`: **Read and write**
   - `Pull requests`: **Read and write**
2. Vào [Trang quản trị Web CMS](/admin/index.html){target="_self"} → chọn đăng nhập bằng **Token** → dán token (trình duyệt tự lưu cho các lần sau).
3. Sửa nội dung xong bấm **Save** → Web CMS tạo nhánh + **Draft PR** có Diff rõ từng dòng thêm/xóa → khi sẵn sàng bấm **Publish** (hoặc nhờ Owner review rồi **Squash and merge**).
4. **Lối tắt dự phòng:** Cuối mỗi trang đều có nút **Xem / Sửa file gốc trên GitHub** để mở thẳng trình soạn thảo web của GitHub khi cần sửa nhanh file không nằm trong CMS (như `docs/context/` hoặc file code).

### B. Sửa bằng AI Agent (Sửa nhiều file hoặc sửa kèm code/contract)
1. Đứng trên nhánh riêng từ `origin/main` (`docs/...`, `feat/...`, `fix/...`).
2. Thực hiện đúng Luật cứng #1 trong ``AGENTS.md``: **sửa code/contract và sửa doc tương ứng trong cùng một commit** (nếu đổi hành vi thì commit message ghi kèm ID, ví dụ `feat(sync): FR-XX-NN ...`).
3. Chạy `python scripts/build_index.py` và `powershell -ExecutionPolicy Bypass -File scripts/check.ps1`.
4. Kiểm tra `git diff` và dán output thô của `check.ps1` vào PR.

---

## 3. Quy trình XÓA tài liệu (Delete)

::: danger Quy tắc vàng với mục đã cấp ID (`UC-NN`, `FR-XX-NN`)
**Không bao giờ xóa trắng dòng có ID.** Khi một Use Case hoặc Yêu cầu không còn dùng, giữ nguyên dòng ID ở file gốc và ghi chú: `(bỏ, YYYY-MM-DD: lý do)` — hoặc `(thay bởi [ID mới])` để `scripts/check.ps1` không báo gãy tham chiếu ở các tài liệu khác.
:::

### A. Xóa file bằng tay qua Web CMS
- Chỉ cho phép xóa đối với **Nghiên cứu (`docs/research/`)**; các tài liệu cốt lõi (`core`) và `ADR` được khóa quyền xóa (`delete: false`) trên Web CMS để tránh mất nguồn chuẩn.
- Cách làm: Mở bài trong `Nghiên cứu (Research)` → bấm **Delete** → Web CMS tạo PR xóa file (Git vẫn lưu toàn bộ lịch sử, bảng **Hoạt động CRUD gần đây** tự gắn nhãn `[XÓA]`). Nhớ gỡ dòng link tới bài đó trong [Tổng quan Nghiên cứu](./research/OVERVIEW.md).

### B. Xóa file bằng AI Agent
1. Dùng `git rm <đường-dẫn-file>` trên nhánh riêng.
2. Agent quét toàn bộ thư mục `docs/` để gỡ sạch các link Markdown trỏ tới file vừa xóa (nếu sót, `build_index.py` và `vitepress build` sẽ báo lỗi dead link).
3. Chạy `python scripts/build_index.py` và `powershell -ExecutionPolicy Bypass -File scripts/check.ps1` (phải `exit 0`) trước khi commit & mở PR.

---

## 4. Mẫu Prompt chuẩn khi giao việc CRUD cho AI Agent

Khi cần Agent thêm/sửa/xóa tài liệu, có thể copy nhanh mẫu sau để Agent không làm sai quy chuẩn:

```text
Trên nhánh riêng từ origin/main, hãy <thêm / sửa / xóa> tài liệu <tên / đường dẫn> với nội dung: <mô tả>.
Tuân thủ bảng Single Source of Truth trong docs/README.md và giữ đủ frontmatter (title, summary, owner, status, updated).
Làm xong chạy `python scripts/build_index.py` và `powershell -ExecutionPolicy Bypass -File scripts/check.ps1`, dán output THÔ và cho tôi xem `git diff` trước khi commit.
```

---

## 5. Note đoạn bất ổn, Quy tắc "Ai sửa?" & Thông báo nhóm

### Cách Note ngay lúc đang đọc trên Web
1. **Bôi đen (highlight) đoạn văn có vấn đề** trên bất kỳ trang tài liệu nào → bấm nút nổi **📝 Note đoạn này**.
2. Chọn 1 trong 2 hành động:
   - **Mở GitHub Issue (thông báo cho Owner):** Tự động điền nguyên văn câu bôi đen, đường dẫn kèm `#heading` và tag `owner` của trang để trao đổi công khai.
   - **Copy khối `CẦN CHỐT`:** Sao chép sẵn khối chuẩn để dán vào bài qua Web CMS.
3. Mọi hộp có cú pháp sau trong Markdown sẽ được `scripts/build_index.py` **tự động gom lên bảng "Điểm bất ổn / Chờ chốt"** tại [Trang chủ](./README.md) và [Tiến độ](./PROGRESS.md):

```markdown
::: warning CẦN CHỐT (@Tên Thành Viên)
Mô tả ngắn điều cần xác nhận hoặc mâu thuẫn cần giải quyết.
:::
```

### Quy tắc "Ai là người sửa?"

| Tình huống gặp phải | Ai sửa? | Cách thực hiện & thông báo |
| :--- | :--- | :--- |
| Lỗi rõ ràng (chính tả, sai link, sai quy chuẩn `correlation_id` / Git đã chốt) | **Người phát hiện sửa luôn** | Sửa qua Web CMS (Draft PR) hoặc Agent PR, gán `owner` của file làm Reviewer để bạn kia biết đoạn đã đổi. |
| Bất ổn về nghiệp vụ / thiết kế chưa chốt (thiếu rule OTP, mâu thuẫn API sàn) | **Owner của bài quyết và sửa** | Người đọc bôi đen tạo GitHub Issue hoặc dán khối `::: warning CẦN CHỐT (@Owner)` để ghi nhận công khai không bị trôi. |

### Kênh thông báo tức thời cho nhóm 3 người
- Bật **Watch → Participating and @mentions** trên repo GitHub.
- Khuyến nghị gắn **GitHub Webhook** (Settings → Webhooks) hoặc GitHub App vào một kênh **Discord / Telegram** chung của nhóm — mọi PR mở mới, comment review và Issue `Note` sẽ báo thẳng về điện thoại.

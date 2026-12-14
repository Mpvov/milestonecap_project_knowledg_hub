# OMNIFY - DOCUMENT BASE & QUY CHUẨN VẬN HÀNH DỰ ÁN (AGILE TEAM OF 3)

Tài liệu này đóng vai trò là **Nền tảng tri thức & Quy chuẩn làm việc chung (Document Base)** cho dự án **Omnify - Nền tảng quản lý Omnichannel và đồng bộ dữ liệu đa sàn TMĐT (Shopee, TikTok Shop)**.

---

## 1. BỘ CÔNG CỤ QUẢN LÝ DỰ ÁN (PROJECT TEMPLATES)

Nhóm đã được tạo sẵn file mẫu Excel tiêu chuẩn tại:
📁 **`d:\omnichannel\docs\Omnify_Agile_Management_Template.xlsx`**  
*(Bạn có thể mở trực tiếp bằng Microsoft Excel hoặc tải lên Google Sheets để cả 3 người cùng làm việc online theo thời gian thực).*

File bao gồm **6 Sheet chức năng**:

| STT | Tên Sheet | Mục đích & Mô tả | Người chịu trách nhiệm chính |
| :---: | :--- | :--- | :--- |
| **0** | `00_Project_Overview` | Thông tin thành viên, phân chia RACI, kênh liên lạc và tiêu chí Definition of Done (DoD). | Cả nhóm |
| **1** | `01_Product_Backlog` | Toàn bộ danh sách User Stories/Tasks từ SOW, gán Sprint, Assignee, Estimate giờ, trạng thái To Do -> Done. | Cả nhóm (Sprint Planning) |
| **2** | `02_Marketplace_API_Tracker` | Bảng theo dõi các endpoint của Shopee Open API & TikTok Shop API, cơ chế Auth, Rate Limit, kết quả test Sandbox. | **Fullstack A** (phối hợp Data Lead) |
| **3** | `03_Data_Mapping_Dictionary` | Từ điển dữ liệu chuẩn: Map từng trường nội bộ sang Shopee & TikTok (kiểu dữ liệu, validation, công thức tính giá, trừ tồn). | **Data Lead** |
| **4** | `04_Bug_Issue_Tracker` | Nhật ký ghi nhận lỗi, mã lỗi sàn (Shopee/TikTok error code), mã Correlation ID, nguyên nhân gốc rễ và giải pháp xử lý. | Cả nhóm |
| **5** | `05_Sprint_Rituals_Log` | Biên bản tóm tắt các buổi Sprint Planning, Daily Sync (các blocker cần gỡ) và Sprint Review/Retro. | Luân phiên ghi nhận |

---

## 2. QUY CHUẨN PHÂN QUYỀN TRÁCH NHIỆM (RACI MATRIX)

Dự án có 3 thành viên với chuyên môn khác nhau, phân chia trách nhiệm rõ ràng như sau:

### 👤 Thành viên 1: Bạn (Data Lead / Sync Engine Architect)
*   **Database Architect:** Thiết kế Data Model (PostgreSQL), quan hệ phức tạp Master Data (Category tree, Attribute dynamic bằng JSONB, Ma trận biến thể SPU-SKU).
*   **Sync Engine Core:** Xây dựng Message Queue (Redis BullMQ/RabbitMQ), cơ chế Retry (Exponential Backoff), Idempotency Key (chống duplicate), Rate Limiter per shop.
*   **Reconciliation & Conflict Handling:** Xây dựng thuật toán đối soát lệch tồn kho/giá định kỳ giữa Local và Sàn, phát hiện bán vượt tồn.
*   **Batch & BI Data:** Worker xử lý Import/Export sản phẩm lớn (CSV/Excel), các câu query thống kê dashboard tổng quan.

### 👤 Thành viên 2: Fullstack Dev A (Marketplace & Integration Lead)
*   **Marketplace Open API:** Đăng ký Partner App, xây dựng luồng OAuth 2.0 (Shopee & TikTok Shop), lưu trữ và tự động làm mới token (`access_token`, `refresh_token`).
*   **Data Transformer:** Viết Adapter chuyển đổi dữ liệu sản phẩm/biến thể từ format nội bộ sang đúng payload chuẩn của Shopee/TikTok để đăng bài (Listing).
*   **Webhook Listener:** Nhận webhook từ sàn (sự kiện phát sinh đơn hàng, thay đổi trạng thái duyệt bài), kiểm tra chữ ký xác thực (HMAC signature) và đẩy vào queue.
*   **UI Mapping:** Giao diện cho phép người dùng ghép nối Danh mục & Thuộc tính sàn với hệ thống nội bộ.

### 👤 Thành viên 3: Fullstack Dev B (Core Product & Workspace Lead)
*   **Auth & Workspace:** Quản lý tài khoản, đa không gian làm việc (Multi-workspace), phân quyền theo vai trò (Owner, Admin, Operator, Viewer), Audit log người dùng.
*   **Product Catalog Management:** Xây dựng giao diện và CRUD Sản phẩm, sinh ma trận biến thể trực quan, upload nhiều ảnh/video, quản lý kho hàng và cấu hình giá.
*   **Notification Center:** Màn hình thông báo trạng thái đồng bộ, cảnh báo token hết hạn, cảnh báo sắp hết hàng.
*   **Frontend UI Base:** Xây dựng layout chung, design system, component thư viện dùng chung cho toàn bộ app.

---

## 3. QUY TRÌNH PHÁT TRIỂN PHẦN MỀM (AGILE & GIT WORKFLOW)

### 3.1. Quy ước đặt tên nhánh Git (Branching Strategy)
*   Nhánh chính:
    *   `main`: Code ổn định nhất, dùng để chạy demo hoặc bảo vệ đồ án.
    *   `develop`: Nhánh tích hợp chung sau mỗi sprint.
*   Nhánh chức năng (Feature branch):
    *   Cú pháp: `feature/<task-id>-<short-description>`
    *   Ví dụ: `feature/TASK-006-shopee-oauth`, `feature/TASK-009-sku-matrix-generator`, `feature/TASK-013-redis-bullmq-setup`
*   Nhánh sửa lỗi: `fix/<bug-id>-<short-description>` (Ví dụ: `fix/BUG-003-rate-limit-shopee`)

### 3.2. Quy ước Commit (Conventional Commits)
Mỗi commit message cần rõ ràng để khi làm báo cáo dễ thống kê:
*   `feat: <nội dung>`: Thêm tính năng mới (ví dụ: `feat: implement exponential backoff for sync worker`)
*   `fix: <nội dung>`: Sửa lỗi (ví dụ: `fix: handle null brand mapping when pushing to tiktok`)
*   `docs: <nội dung>`: Cập nhật tài liệu / ERD (ví dụ: `docs: update data mapping dictionary for sku price`)
*   `refactor: <nội dung>`: Tối ưu lại code nhưng không đổi logic
*   `test: <nội dung>`: Bổ sung unit test hoặc mock sandbox

### 3.3. Định nghĩa Hoàn thành (Definition of Done - DoD)
Một Task chỉ được chuyển sang cột **`Done`** trên bảng Backlog khi thỏa mãn:
1.  Code đã được push lên branch riêng và tạo Pull Request (PR) vào `develop`.
2.  Đã được ít nhất **1 thành viên khác** review và approve.
3.  Không có lỗi lint hoặc lỗi type.
4.  Nếu là tính năng đồng bộ / API sàn: Đã test chạy thành công trên môi trường **Sandbox** hoặc có mock test case pass.
5.  Nếu có thay đổi cấu trúc bảng: Đã bổ sung file **DB Migration**, không chỉnh sửa schema thủ công.

---

## 4. QUY ƯỚC QUẢN LÝ LỖI & TRUY VẾT HỆ THỐNG (OBSERVABILITY)

Đối với hệ thống Omnichannel, vấn đề nhức nhối nhất là **lỗi không rõ nguyên nhân từ sàn** (Sàn trả về mã lỗi khó hiểu hoặc timeout). Nhóm áp dụng quy chuẩn sau:

1.  **Mỗi lượt đồng bộ bắt buộc sinh `correlation_id`**:
    *   Cấu trúc: `SYNC-<TIMESTAMP>-<RANDOM_HEX>` (Ví dụ: `SYNC-20261015-8F3A`)
    *   Mã này được lưu trong bảng `sync_logs` và hiển thị trên giao diện để người dùng có thể tra cứu.
2.  **Chuẩn hóa bảng log lỗi (`sync_logs`)**:
    *   `correlation_id`: Mã tham chiếu truy vết.
    *   `channel`: `SHOPEE` / `TIKTOK_SHOP` / `INTERNAL`.
    *   `action_type`: `CREATE_LISTING`, `UPDATE_STOCK`, `UPDATE_PRICE`, `TOKEN_REFRESH`.
    *   `status`: `SUCCESS`, `FAILED`, `RETRYING`.
    *   `http_status`: 200, 400, 401, 429, 500,...
    *   `raw_request`: Payload gửi đi (đã ẩn token/mật khẩu).
    *   `raw_response`: Phản hồi thô từ sàn.
    *   `error_human_message`: Dịch mã lỗi kỹ thuật của sàn thành thông báo tiếng Việt dễ hiểu cho người bán.

---

## 5. CHECKLIST BẮT ĐẦU NGAY TRONG TUẦN ĐẦU TIÊN (SPRINT 0)

1.  [ ] Tải file `Omnify_Agile_Management_Template.xlsx` lên Google Sheets nhóm và cấp quyền truy cập cho 3 thành viên.
2.  [ ] Họp buổi Sprint Planning 0 (30 - 45 phút) để rà soát danh sách công việc trong Sheet `01_Product_Backlog`.
3.  [ ] **Data Lead (Bạn):** Phác thảo bản vẽ ERD chi tiết (Database Schema) gồm các thực thể cốt lõi.
4.  [ ] **Fullstack A:** Đăng ký tài khoản Shopee Open Platform & TikTok Shop Partner Center để lấy credentials Sandbox (App Key, Secret).
5.  [ ] **Fullstack B:** Khởi tạo repository Git, dựng khung Frontend và các component cơ bản.

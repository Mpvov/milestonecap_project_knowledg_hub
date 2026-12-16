---
title: Kiến thức nền tảng & Quy chuẩn Omnify
summary: "Bối cảnh đồ án Omnify, phân công RACI chi tiết 3 thành viên, Definition of Done (DoD), 6 nguyên tắc cốt lõi và thuật ngữ chuẩn."
owner: Nguyễn Miên Phú
status: final
updated: 2026-12-16
---

# Kiến thức nền tảng dự án Omnify

## 1. Bối cảnh & Mục tiêu

- **Tên dự án:** Omnify — Nền tảng quản lý Omnichannel & Đồng bộ dữ liệu sàn TMĐT (Shopee, TikTok Shop).
- **Bối cảnh:** Đồ án Cử nhân / Kỹ sư — Đại học Bách Khoa TP.HCM (HCMUT), Học kỳ 261, vận hành theo Agile Scrum (Sprint 2 tuần).
- **Nguồn tài liệu gốc:** Xem các file chỉ đọc trong `docs/sources/` (`DeTai_Omnichannel.pdf`, `Omnify_SOW.pdf`).

## 2. Phân công thành viên & Ma trận RACI

| Thành viên | MSSV | Vai trò | Phạm vi phụ trách chính |
| :--- | :--- | :--- | :--- |
| **Nguyễn Miên Phú** | `2312658` | Data Lead & Sync Engine Architect | PostgreSQL Master Data (SPU/SKU, JSONB, Category Tree), Sync Engine (Queue, Retry, Idempotency Key, Rate Limiter), Reconciliation, Batch Import/Export, BI Analytics |
| **Trần Anh Hào** | `2310856` | Fullstack Dev A (Marketplace & Integration Lead) | Shopee & TikTok Shop Open API (OAuth 2.0 & Token Rotation), Adapter Payload Transformer, HMAC Webhook Listener, UI Category/Attribute Mapping |
| **Trần Phạm Minh Hiếu** | `2310979` | Fullstack Dev B (Core Product & Workspace Lead) | Auth, Multi-workspace, RBAC (Owner/Admin/Operator/Viewer), Audit Log, Product Catalog & Ma trận biến thể, Media Upload, Kho hàng, Notification Center, Frontend UI Base |

### Chi tiết trách nhiệm kỹ thuật theo vai trò

- **Data Lead (`SYNC` / `DATA` — Nguyễn Miên Phú):**
  - Thiết kế Data Model trên PostgreSQL (Master Data, Category Tree, Dynamic Attributes bằng JSONB, Ma trận SPU–SKU, Ledger).
  - Xây dựng Message Queue (BullMQ / RabbitMQ), cơ chế Retry (Exponential Backoff + Jitter), Idempotency Key chống duplicate và Rate Limiter per shop.
  - Thuật toán đối soát lệch tồn kho/giá định kỳ giữa Local và Sàn, phát hiện bán vượt tồn (overselling), Batch CSV/Excel & BI queries.
- **Fullstack Dev A (`MKT` — Trần Anh Hào):**
  - Đăng ký Partner App, luồng OAuth 2.0 (Shopee & TikTok Shop), tự động làm mới `access_token` / `refresh_token`.
  - Viết Adapter chuyển đổi dữ liệu sản phẩm/biến thể nội bộ sang payload chuẩn sàn để đăng bài (Listing).
  - Nhận webhook từ sàn (đơn hàng, trạng thái duyệt bài), xác thực chữ ký HMAC và đẩy vào queue; xây dựng UI Mapping danh mục & thuộc tính.
- **Fullstack Dev B (`CORE` — Trần Phạm Minh Hiếu):**
  - Quản lý tài khoản, đa không gian làm việc (Multi-workspace), RBAC và Audit Log thao tác người dùng.
  - CRUD Sản phẩm, sinh ma trận biến thể trực quan, upload ảnh/video, quản lý kho hàng, cấu hình giá và Notification Center (trạng thái sync, cảnh báo token/tồn kho).
  - Dựng layout chung, design system và thư viện UI component dùng chung.

## 3. Quy chuẩn Agile & Định nghĩa Hoàn thành (DoD)

Quy trình Git chuẩn của dự án tuân theo ``CONTRIBUTING.md`` ở gốc repo (nhánh từ `origin/main` dạng `feat/`, `fix/`, `docs/`, `chore/`; rebase thay vì merge `main`; mở PR và Squash & Merge).

Một Task / Feature chỉ được chuyển sang trạng thái **Done** khi thỏa mãn:

1. Code được phát triển trên branch riêng từ `origin/main`, mở Pull Request và có ít nhất **1 thành viên khác** review/approve (`docs/` và `contracts/` cần Data Lead review).
2. Vượt qua `powershell -ExecutionPolicy Bypass -File scripts/check.ps1` (exit 0), không có lỗi lint hay type.
3. Với tính năng đồng bộ / API sàn: đã có test chạy pass trên môi trường **Sandbox** hoặc mock test case (đặc biệt các ca `HTTP 429`, timeout, token hết hạn).
4. Mọi thay đổi cấu trúc bảng CSDL phải đi kèm file **DB Migration** trong cùng PR, không sửa DB thủ công.
5. Tài liệu (`docs/`, `contracts/`) và log truy vết (`correlation_id`) được cập nhật đồng bộ trong cùng commit.

## 4. 6 Nguyên tắc nghiệp vụ cốt lõi

1. **Idempotency:** Mọi tác vụ đồng bộ (tồn kho, giá, nhận đơn webhook) bắt buộc có Idempotency Key để tránh nhân đôi dữ liệu khi retry.
2. **Rate Limiting & Token Rotation:** Điều tiết gọi API theo giới hạn từng shop qua queue; chủ động làm mới `access_token` trước khi hết hạn.
3. **Traceability & Correlation ID:** Mọi tác vụ sync sinh mã `SYNC-YYYYMMDD-RANDOM_HEX` lưu vào `sync_logs` và hiển thị ra UI khi có lỗi.
4. **Resilience & Exponential Backoff:** Lỗi tạm thời (`HTTP 429`, `HTTP 504`) tự động retry theo Exponential Backoff kèm Jitter ngẫu nhiên.
5. **Master Data vs Channel Data:** Tách biệt hoàn toàn dữ liệu chuẩn nội bộ và dữ liệu riêng theo từng kênh/gian hàng Shopee, TikTok Shop.
6. **Reconciliation:** Đối soát định kỳ phát hiện lệch tồn/giá và cảnh báo bán vượt tồn (overselling).

## 5. Thuật ngữ chuẩn (Glossary)

| Thuật ngữ | Định nghĩa trong Omnify |
| :--- | :--- |
| **SPU / SKU** | SPU là sản phẩm gốc; SKU là từng biến thể cụ thể (màu, size) dùng để quản lý tồn kho và đồng bộ lên sàn. |
| **Master Data** | Dữ liệu sản phẩm chuẩn nội bộ làm nguồn chân lý duy nhất trước khi map sang kênh bán. |
| **Channel Data** | Dữ liệu ánh xạ riêng cho từng shop trên Shopee hoặc TikTok Shop (category sàn, thuộc tính, giá bán riêng). |
| **Correlation ID** | Mã truy vết định dạng `SYNC-YYYYMMDD-HEX` gắn suốt vòng đời một job đồng bộ. |
| **Overselling** | Trạng thái tổng số lượng bán ra vượt quá tồn kho khả dụng thực tế tại kho. |

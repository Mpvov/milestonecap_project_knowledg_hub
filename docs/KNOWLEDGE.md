---
title: Kiến thức nền tảng & Quy chuẩn Omnify
owner: Nguyễn Miên Phú
status: final
updated: 2026-12-14
---

# Kiến thức nền tảng dự án Omnify

## 1. Bối cảnh & Mục tiêu

- **Tên dự án:** Omnify — Nền tảng quản lý Omnichannel & Đồng bộ dữ liệu sàn TMĐT (Shopee, TikTok Shop).
- **Bối cảnh:** Đồ án Cử nhân / Kỹ sư — Đại học Bách Khoa TP.HCM (HCMUT), Học kỳ 261, vận hành theo Agile Scrum (Sprint 2 tuần).
- **Nguồn tài liệu gốc:** Xem các file chỉ đọc trong `docs/sources/` (`DeTai_Omnichannel.pdf`, `Omnify_SOW.pdf`).

## 2. Phân công thành viên (RACI tóm tắt)

| Thành viên | MSSV | Vai trò | Phạm vi phụ trách chính |
| :--- | :--- | :--- | :--- |
| **Nguyễn Miên Phú** | `2312658` | Data Lead & Sync Engine Architect | Database PostgreSQL (Master Data SPU/SKU, JSONB), Sync Engine (Queue, Retry, Idempotency Key, Rate Limiter), Reconciliation, Batch Import/Export, BI Analytics |
| **Trần Anh Hào** | `2310856` | Fullstack Dev A (Marketplace & Integration Lead) | Shopee & TikTok Shop Open API, OAuth 2.0 & Token Rotation, Adapter chuyển đổi dữ liệu Listing, Webhook Listener (HMAC), UI Category/Attribute Mapping |
| **Trần Phạm Minh Hiếu** | `2310979` | Fullstack Dev B (Core Product & Workspace Lead) | Auth, Multi-workspace, RBAC (Owner/Admin/Operator/Viewer), Audit Log, Product Catalog & ma trận biến thể, Media upload, Kho hàng, Notification Center |

Chi tiết ma trận trách nhiệm và quy ước Git/Observability xem tại [PROJECT_DOCUMENT_BASE.md](./PROJECT_DOCUMENT_BASE.md).

## 3. 6 Nguyên tắc nghiệp vụ cốt lõi

1. **Idempotency:** Mọi tác vụ đồng bộ (tồn kho, giá, nhận đơn webhook) bắt buộc có Idempotency Key để tránh nhân đôi dữ liệu khi retry.
2. **Rate Limiting & Token Rotation:** Điều tiết gọi API theo giới hạn từng shop qua queue; chủ động làm mới `access_token` trước khi hết hạn.
3. **Traceability & Correlation ID:** Mọi tác vụ sync sinh mã `SYNC-YYYYMMDD-RANDOM_HEX` lưu vào `sync_logs` và hiển thị ra UI khi có lỗi.
4. **Resilience & Exponential Backoff:** Lỗi tạm thời (`HTTP 429`, `HTTP 504`) tự động retry theo Exponential Backoff kèm Jitter ngẫu nhiên.
5. **Master Data vs Channel Data:** Tách biệt hoàn toàn dữ liệu chuẩn nội bộ và dữ liệu riêng theo từng kênh/gian hàng Shopee, TikTok Shop.
6. **Reconciliation:** Đối soát định kỳ phát hiện lệch tồn/giá và cảnh báo bán vượt tồn (overselling).

## 4. Thuật ngữ chuẩn (Glossary)

| Thuật ngữ | Định nghĩa trong Omnify |
| :--- | :--- |
| **SPU / SKU** | SPU là sản phẩm gốc; SKU là từng biến thể cụ thể (màu, size) dùng để quản lý tồn kho và đồng bộ lên sàn. |
| **Master Data** | Dữ liệu sản phẩm chuẩn nội bộ làm nguồn chân lý duy nhất trước khi map sang kênh bán. |
| **Channel Data** | Dữ liệu ánh xạ riêng cho từng shop trên Shopee hoặc TikTok Shop (category sàn, thuộc tính, giá bán riêng). |
| **Correlation ID** | Mã truy vết định dạng `SYNC-YYYYMMDD-HEX` gắn suốt vòng đời một job đồng bộ. |
| **Overselling** | Trạng thái tổng số lượng bán ra vượt quá tồn kho khả dụng thực tế tại kho. |

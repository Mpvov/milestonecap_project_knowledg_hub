---
title: Kiến trúc hệ thống Omnify
summary: "Kiến trúc thực tế 9 Domain Services (C4 Context & Container), cơ chế Sync Engine production-ready đã chốt ngày 05/12/2026, lưu ý tech stack dự kiến và quy chuẩn Observability."
owner: Nguyễn Miên Phú
status: draft
updated: 2026-12-16
---

# Kiến trúc hệ thống Omnify

Tài liệu tổng hợp kiến trúc kỹ thuật của hệ thống Omnify dựa trên 2 sơ đồ C4 (`System Context` và `Container`) cùng phương án Sync Engine đã trao đổi với GVHD ngày `05/12/2026`. Các quyết định công nghệ chính thức lưu tại `docs/decisions/` (xem [Quyết định kiến trúc 0001](./decisions/0001-docs-as-code-and-vitepress-pipeline.md)).

## 1. Bức tranh tổng thể (System Context)

![System Context Diagram](/images/architecture-system-context.png)

- **3 nhóm người dùng nội bộ:** *Chủ cửa hàng (Shop Owner)*, *Nhân viên cửa hàng (Shop Staff)* và *Quản trị viên hệ thống (System Administrator)*.
- **Các hệ thống bên ngoài kết nối với Omnify:**
  - **Kênh bán hàng:** Sàn TMĐT (**Shopee, TikTok Shop, Lazada**), **Website riêng (Own Website)** và **Hệ thống POS**.
  - **Thanh toán & đối soát:** **VietQR** (tạo QR thanh toán động) và **Casso Open Banking Hub** (cung cấp dữ liệu giao dịch ngân hàng để đối soát).
  - **Thông báo:** Dịch vụ **Email**, **SMS** và **Firebase Cloud Messaging** (Push Notification).

## 2. Kiến trúc Container & 9 Domain Services

![Container Diagram](/images/architecture-container.png)

::: info Lưu ý quan trọng về Tech Stack trên sơ đồ
Các nhãn công nghệ ghi trên sơ đồ Container (`React + Vite`, `Kong Gateway`, `Spring Boot`, `PostgreSQL`, `MinIO`, `RabbitMQ`) **chỉ là ví dụ minh họa dự kiến, có thể thay đổi** theo kết quả so sánh công nghệ và lộ trình Giai đoạn 2 (khi chưa có ADR chốt cứng trong `docs/decisions/`). Phần cốt lõi cố định là **ranh giới 9 Domain Services**, nguyên tắc **Database-per-Service**, **API Gateway**, **Object Storage** và **Message Broker bất đồng bộ**.
:::

| STT | Domain Service | Kho dữ liệu đi kèm | Phạm vi nghiệp vụ | Nhóm & Phụ trách |
| :---: | :--- | :--- | :--- | :--- |
| 1 | **Identity & Access Service** | Identity DB | Đăng nhập, xác thực, phiên, RBAC, phân quyền | `CORE` — Trần Phạm Minh Hiếu |
| 2 | **Shop Service** | Shop DB | Cấu hình gian hàng, chi nhánh, nhân viên shop | `CORE` — Trần Phạm Minh Hiếu |
| 3 | **Product Service** | Product DB + Object Storage | Master Data SPU/SKU, thuộc tính động, danh mục, thương hiệu, media | `DATA` / `CORE` — Phú & Hiếu |
| 4 | **Pricing Service** | Pricing DB | Chính sách giá theo kênh, khuyến mãi | `DATA` / `CORE` — Phú & Hiếu |
| 5 | **Order Service** | Order DB | Vòng đời đơn hàng xuyên kênh (OMS), đổi/trả, tách/gộp | `CORE` / `MKT` — Hiếu & Hào |
| 6 | **Inventory Service** | Inventory DB | Tồn kho khả dụng (ATP), kho hàng, `inventory_balances` | `DATA` / `SYNC` — Nguyễn Miên Phú |
| 7 | **Payment Service** | Payment DB | Giao dịch thanh toán, sổ cái đối soát, VietQR/Casso | `DATA` / `SYNC` — Nguyễn Miên Phú |
| 8 | **Notification Service** | (qua Message Broker) | Gửi thông báo qua Email, SMS, Push Notification | `CORE` — Trần Phạm Minh Hiếu |
| 9 | **Channel Integration Service** | (qua Message Broker) | Adapter Shopee, TikTok Shop, Lazada; OAuth, Webhook, đồng bộ | `MKT` / `SYNC` — Hào & Phú |

## 3. Kiến trúc Sync Engine (đã duyệt & góp ý ngày 05/12/2026)

Theo phản hồi của Thầy Thanh Thái trong email ngày `05/12/2026`, thiết kế Sync Engine của nhóm chốt các cơ chế hướng production sau:

- **Kiến trúc lõi:** **Queue-First**, xác thực chữ ký **HMAC** cho webhook, **Append-Only Ledger**, **Polling Outbox** (kèm tối ưu Polling Publisher) và **Redis Lua**.
- **Độ tin cậy & chịu lỗi:** **Exponential Backoff + Jitter**, **Circuit Breaker**, **Dead Letter Queue (DLQ)**, cơ chế **fallback khi Redis lỗi**, dùng **Publisher Confirms** và **Quorum Queues** trên Message Broker để không mất webhook.
- **Idempotency & chống vòng lặp:** Chặn vòng lặp đồng bộ bằng **Correlation ID**, bổ sung **Reconciliation Worker**, ràng buộc `UNIQUE(event_id)` và bảng `inventory_balances` để đảm bảo idempotency và tăng tốc truy vấn tồn kho.
- **Tối ưu throughput & vận hành:** Tận dụng **Batch API** (hỗ trợ giả lập trong giai đoạn đồ án), **Delayed Queue** tránh nghẽn chéo giữa các shop, **Partition Ledger** và cơ chế dọn dẹp dữ liệu định kỳ.

::: warning CẦN CHỐT (@Nguyễn Miên Phú)
Cập nhật `Container Diagram` bổ sung thành phần **Redis (Lua + Fallback)** (và **Elasticsearch / Logstash** nếu nhóm chốt dùng theo góp ý mail `24/10`) để khớp hoàn toàn với thiết kế Sync Engine ngày `05/12/2026`, đồng thời lưu file nguồn `.drawio` vào repo.
:::

::: warning CẦN CHỐT (@Trần Anh Hào)
Ghi chú rõ các nhãn stack (`Spring Boot`, `Kong Gateway`...) trên hình/slide chỉ là stack dự kiến, và gom các tài liệu so sánh Backend Framework / Message Broker / Search từ Google Drive về `docs/research/` trước buổi báo cáo thử `19/12/2026`.
:::

## 4. Quy chuẩn Observability & Truy vết lỗi đồng bộ

Với hệ thống Omnichannel, lỗi thường đến từ sàn TMĐT trả mã lỗi khó hiểu hoặc timeout. Nhóm áp dụng thống nhất hai quy chuẩn sau:

1. **Mỗi lượt đồng bộ bắt buộc sinh `correlation_id`:**
   - Cấu trúc: `SYNC-YYYYMMDD-RANDOM_HEX` (ví dụ: `SYNC-20261015-8F3A`).
   - Lưu trong bảng `sync_logs` và hiển thị ra UI Notification / Error Center để người bán và Dev tra cứu nhanh.
2. **Chuẩn hóa bảng log đồng bộ (`sync_logs`):**

| Trường | Kiểu / Giá trị chuẩn | Mục đích |
| :--- | :--- | :--- |
| `correlation_id` | `SYNC-YYYYMMDD-HEX` | Mã truy vết xuyên suốt vòng đời một job đồng bộ |
| `channel` | `SHOPEE` \| `TIKTOK_SHOP` \| `LAZADA` \| `INTERNAL` | Kênh bán phát sinh tác vụ |
| `action_type` | `CREATE_LISTING` \| `UPDATE_STOCK` \| `UPDATE_PRICE` \| `TOKEN_REFRESH` | Loại hành động đồng bộ |
| `status` | `SUCCESS` \| `FAILED` \| `RETRYING` | Trạng thái thực thi hiện tại |
| `http_status` | `200`, `400`, `401`, `429`, `500`, ... | Mã phản hồi HTTP từ API sàn |
| `raw_request` | JSON (đã ẩn token/secret) | Payload thực tế gửi sang sàn |
| `raw_response` | JSON / Text | Phản hồi thô từ sàn phục vụ debug |
| `error_human_message` | String (tiếng Việt) | Thông báo lỗi dễ hiểu dịch từ mã lỗi kỹ thuật của sàn |

## 5. Tài liệu nghiên cứu & thiết kế chi tiết hiện có

- [Định hướng Thanh toán POS & Web](./research/OMNICHANNEL_PAYMENT_REPORT.md)
- [Thanh toán & Đối soát Sổ kép](./research/OMNICHANNEL_PAYMENT_AND_RECONCILIATION_RESEARCH.md)

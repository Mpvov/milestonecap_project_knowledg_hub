---
title: Kiến trúc hệ thống Omnify
summary: "Kiến trúc tổng thể 4 module (CORE, DATA, SYNC, MKT), luồng đồng bộ đa sàn và quy chuẩn Observability (correlation_id, bảng sync_logs)."
owner: Nguyễn Miên Phú
status: draft
updated: 2026-12-16
---

# Kiến trúc hệ thống Omnify

Tài liệu tổng hợp kiến trúc kỹ thuật của hệ thống Omnify. Các quyết định lựa chọn công nghệ khó đảo ngược được ghi tại [Quyết định kiến trúc 0001](./decisions/0001-docs-as-code-and-vitepress-pipeline.md) (`docs/decisions/`); nghiên cứu chuyên đề chi tiết đặt tại [Tổng quan Nghiên cứu](./research/OVERVIEW.md).

## 1. Bức tranh tổng thể (System Context)

```mermaid
flowchart LR
    Seller["Người bán / Thu ngân"] --> Core["CORE: Web App & Auth/Workspace"]
    Core --> Data["DATA: Master Data & PostgreSQL"]
    Core --> Sync["SYNC: Queue & Reconciliation Engine"]
    Sync --> Mkt["MKT: Shopee & TikTok Shop Adapters"]
    Mkt <-->|Open API / OAuth 2.0 / Webhook| Platforms["Shopee / TikTok Shop"]
```

## 2. Phân tách Module & Ranh giới

| Mã | Module | Thành phần chính | Phụ trách |
| :--- | :--- | :--- | :--- |
| `DATA` | Data Layer | PostgreSQL (SPU/SKU, Dynamic Attributes JSONB, Ledger) | Nguyễn Miên Phú |
| `SYNC` | Sync Engine | Queue, Idempotency Guard, Rate Limiter, Backoff Retry, Reconciliation | Nguyễn Miên Phú |
| `MKT` | Marketplace | OAuth 2.0 Token Rotation, Payload Transformer, HMAC Webhook Listener | Trần Anh Hào |
| `CORE` | Core App | Multi-workspace, RBAC, Catalog Matrix UI, Notification Center | Trần Phạm Minh Hiếu |

::: warning CẦN CHỐT (@Nguyễn Miên Phú)
Cần chốt công nghệ Message Queue chính thức cho `SYNC` (Redis BullMQ hay RabbitMQ) và viết thành ADR `0002` trong `docs/decisions/` trước khi khởi tạo code Sprint 1.
:::

## 3. Quy chuẩn Observability & Truy vết lỗi đồng bộ

Với hệ thống Omnichannel, lỗi thường đến từ sàn TMĐT trả mã lỗi khó hiểu hoặc timeout. Nhóm áp dụng thống nhất hai quy chuẩn sau:

1. **Mỗi lượt đồng bộ bắt buộc sinh `correlation_id`:**
   - Cấu trúc: `SYNC-YYYYMMDD-RANDOM_HEX` (ví dụ: `SYNC-20261015-8F3A`).
   - Lưu trong bảng `sync_logs` và hiển thị ra UI Notification / Error Center để người bán và Dev tra cứu nhanh.
2. **Chuẩn hóa bảng log đồng bộ (`sync_logs`):**

| Trường | Kiểu / Giá trị chuẩn | Mục đích |
| :--- | :--- | :--- |
| `correlation_id` | `SYNC-YYYYMMDD-HEX` | Mã truy vết xuyên suốt vòng đời một job đồng bộ |
| `channel` | `SHOPEE` \| `TIKTOK_SHOP` \| `INTERNAL` | Kênh bán phát sinh tác vụ |
| `action_type` | `CREATE_LISTING` \| `UPDATE_STOCK` \| `UPDATE_PRICE` \| `TOKEN_REFRESH` | Loại hành động đồng bộ |
| `status` | `SUCCESS` \| `FAILED` \| `RETRYING` | Trạng thái thực thi hiện tại |
| `http_status` | `200`, `400`, `401`, `429`, `500`, ... | Mã phản hồi HTTP từ API sàn |
| `raw_request` | JSON (đã ẩn token/secret) | Payload thực tế gửi sang sàn |
| `raw_response` | JSON / Text | Phản hồi thô từ sàn phục vụ debug |
| `error_human_message` | String (tiếng Việt) | Thông báo lỗi dễ hiểu dịch từ mã lỗi kỹ thuật của sàn |

## 4. Tài liệu nghiên cứu & thiết kế chi tiết hiện có

- [Định hướng Thanh toán POS & Web](./research/OMNICHANNEL_PAYMENT_REPORT.md)
- [Thanh toán & Đối soát Sổ kép](./research/OMNICHANNEL_PAYMENT_AND_RECONCILIATION_RESEARCH.md)

---
title: Kiến trúc hệ thống Omnify
owner: Nguyễn Miên Phú
status: draft
updated: 2026-12-14
---

# Kiến trúc hệ thống Omnify

Tài liệu tổng hợp kiến trúc kỹ thuật của hệ thống Omnify. Các quyết định lựa chọn công nghệ khó đảo ngược được ghi tại [docs/decisions/](./decisions/0001-docs-as-code-and-vitepress-pipeline.md); nghiên cứu chuyên đề chi tiết đặt tại `docs/research/`.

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

## 3. Tài liệu nghiên cứu & thiết kế chi tiết hiện có

- Nghiên cứu thanh toán & đối soát tài chính sổ kép: [OMNICHANNEL_PAYMENT_AND_RECONCILIATION_RESEARCH.md](./research/OMNICHANNEL_PAYMENT_AND_RECONCILIATION_RESEARCH.md)
- Báo cáo tổng hợp thanh toán Omnichannel: [OMNICHANNEL_PAYMENT_REPORT.md](./research/OMNICHANNEL_PAYMENT_REPORT.md)

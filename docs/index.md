---
title: "Omnify Knowledge Hub"
summary: "Trang chủ dự án Omnify dành cho thành viên nhóm và giảng viên hướng dẫn."
owner: Nguyễn Miên Phú
status: final
updated: 2026-12-16
---

# Omnify Knowledge Hub

**Omnify** là nền tảng quản lý bán hàng đa kênh (Omnichannel) giúp đồng bộ sản phẩm, tồn kho, giá và đơn hàng giữa kho nội bộ, **Website riêng**, **POS tại quầy** với **Shopee, TikTok Shop, Lazada** (ĐACN ĐHBK TP.HCM — HK261; GVHD1: PGS. TS. Trần Minh Quang, GVHD2: Thầy Thanh Thái).

::: tip Mốc nghiệm thu sắp tới
- **09h00 ngày 19/12/2026:** Báo cáo thử Slide Hội đồng với Thầy Thanh Thái.
- **Trước 21/12/2026:** Nộp Báo cáo ĐACN hoàn chỉnh. Xem danh sách tài liệu cần gom tại [Tiến độ & Kiểm kê ĐACN](./PROGRESS.md).
:::

## Bắt đầu nhanh theo vai trò

| Bạn là... | Đọc theo thứ tự này | Thao tác thường dùng |
| :--- | :--- | :--- |
| **Thành viên nhóm (Dev)** | [Kiến thức & RACI](./KNOWLEDGE.md) → [Kiến trúc](./ARCHITECTURE.md) → [Tiến độ & Kiểm kê](./PROGRESS.md) → [Yêu cầu FR](./REQUIREMENTS.md) | Sửa nhanh tại [Web CMS](/admin/index.html){target="_self"} · Xem [Hướng dẫn CRUD & Note](./WORKFLOW_GUIDE.md) |
| **GVHD / Reviewer** | [Kiến thức nền tảng](./KNOWLEDGE.md) → [Kiến trúc](./ARCHITECTURE.md) → [Nghiên cứu chuyên đề](./research/OVERVIEW.md) → [Tiến độ](./PROGRESS.md) | Bôi đen đoạn văn bất kỳ trên trang để bấm **📝 Note đoạn này** |
| **AI Coding Agent** | Đọc ``AGENTS.md`` + [Bản đồ & Luật tài liệu (`docs/README.md`)](./README.md) → tra `docs/llms.txt` | Chạy `powershell -ExecutionPolicy Bypass -File scripts/check.ps1` trước khi báo xong |

## 4 Module điều phối & Phụ trách

| Mã | Module | Phạm vi chính | Phụ trách | Tài liệu liên quan |
| :--- | :--- | :--- | :--- | :--- |
| `DATA` | Data Layer | PostgreSQL (SPU/SKU, JSONB, Ledger, `inventory_balances`) & BI | Nguyễn Miên Phú | [Kiến trúc](./ARCHITECTURE.md) · [Nghiên cứu](./research/OVERVIEW.md) |
| `SYNC` | Sync Engine | Queue-First, Polling Outbox, Redis Lua, Backoff, Reconciliation Worker | Nguyễn Miên Phú | [Kiến trúc](./ARCHITECTURE.md) · [Yêu cầu FR](./REQUIREMENTS.md) |
| `MKT` | Marketplace | Shopee, TikTok Shop & Lazada Open API, OAuth 2.0, Adapter, HMAC Webhook | Trần Anh Hào | [Use Case](./USE_CASES.md) · [Kiến trúc](./ARCHITECTURE.md) |
| `CORE` | Core App | Auth, Multi-workspace, RBAC, Catalog Matrix UI, Order/Notification | Trần Phạm Minh Hiếu | [Kiến trúc](./ARCHITECTURE.md) · [Sprint & Backlog](./context/CONTEXT_INDEX.md) |

<HubDashboard />

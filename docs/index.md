---
title: "Omnify Knowledge Hub"
summary: "Trang chủ dự án Omnify dành cho thành viên nhóm và giảng viên hướng dẫn."
owner: Nguyễn Miên Phú
status: final
updated: 2026-12-16
---

# Omnify Knowledge Hub

**Omnify** là nền tảng quản lý bán hàng đa kênh (Omnichannel) giúp đồng bộ sản phẩm, tồn kho và đơn hàng giữa kho nội bộ với **Shopee** và **TikTok Shop** (Đồ án ĐHBK TP.HCM — HK 261).

Trang chủ này dành cho **thành viên nhóm và người review** theo dõi kiến trúc, tiến độ và ghi chú các điểm cần chốt. *(Nếu bạn là **AI Agent** hoặc quản trị repo, mở [Bản đồ & Luật tài liệu (`docs/README.md`)](./README.md)).*

## Bắt đầu nhanh theo vai trò

| Bạn là... | Đọc theo thứ tự này | Thao tác thường dùng |
| :--- | :--- | :--- |
| **Thành viên nhóm (Dev)** | [Kiến thức & RACI](./KNOWLEDGE.md) → [Kiến trúc](./ARCHITECTURE.md) → [Use Case](./USE_CASES.md) → [Yêu cầu FR](./REQUIREMENTS.md) | Sửa nhanh tại [Web CMS](/admin/index.html){target="_self"} · Xem [Hướng dẫn CRUD & Note](./WORKFLOW_GUIDE.md) |
| **GVHD / Reviewer** | [Kiến thức nền tảng](./KNOWLEDGE.md) → [Nghiên cứu chuyên đề](./research/OVERVIEW.md) → [Tiến độ](./PROGRESS.md) | Bôi đen đoạn văn bất kỳ trên trang để bấm **📝 Note đoạn này** |

## 4 Module hệ thống & Phụ trách

| Mã | Module | Phạm vi chính | Phụ trách | Tài liệu liên quan |
| :--- | :--- | :--- | :--- | :--- |
| `DATA` | Data Layer | PostgreSQL (SPU/SKU, thuộc tính JSONB, Ledger) | Nguyễn Miên Phú | [Kiến trúc](./ARCHITECTURE.md) · [Yêu cầu FR](./REQUIREMENTS.md) |
| `SYNC` | Sync Engine | Hàng đợi, Idempotency, Rate Limiter, Backoff Retry, Đối soát | Nguyễn Miên Phú | [Kiến trúc](./ARCHITECTURE.md) · [Nghiên cứu](./research/OVERVIEW.md) |
| `MKT` | Marketplace | Shopee & TikTok Shop Open API, OAuth 2.0, Adapter, Webhook | Trần Anh Hào | [Use Case](./USE_CASES.md) · [Yêu cầu FR](./REQUIREMENTS.md) |
| `CORE` | Core App | Auth, Multi-workspace, RBAC, Catalog Matrix UI, Thông báo | Trần Phạm Minh Hiếu | [Kiến trúc](./ARCHITECTURE.md) · [Sprint & Backlog](./context/CONTEXT_INDEX.md) |

<HubDashboard />

---
title: "Tổng quan Nghiên cứu"
summary: "Danh mục các báo cáo nghiên cứu nghiệp vụ và thiết kế chuyên sâu của nhóm Omnichannel."
owner: Nguyễn Miên Phú
status: final
updated: 2026-12-20
---

# Nghiên cứu chuyên đề (Research)

Nơi lưu trữ các báo cáo nghiên cứu kỹ thuật, phân tích API sàn TMĐT và phương án thiết kế chuyên sâu trước khi chốt thành `REQUIREMENTS.md` hoặc ADR.

## Danh mục tài liệu hiện có

| Tài liệu | Chủ đề trọng tâm | Phụ trách | Trạng thái |
| :--- | :--- | :--- | :--- |
| [Khung mục 2.2 Báo cáo ĐACN & Nhật ký quyết định (Dữ liệu gốc & Sản phẩm)](./REPORT_V1_SEC2_2_OUTLINE_AND_DECISIONS.md) | Chốt quyết định, 3 nguyên tắc biên tập, khung 6 tiểu mục 2.2 (tách Mục đích & Đầu ra), 11 nguồn trích dẫn chuẩn và ràng buộc mã 3 sàn cho `2.2.3` | Nguyễn Miên Phú | `draft` |
| [Khung mục 3.2.4 Báo cáo ĐACN & Nhật ký quyết định (Thiết kế CSDL mức logic)](./REPORT_V1_SEC3_2_4_OUTLINE_AND_DECISIONS.md) | Chốt phạm vi `3.2.4` trên 4 kho lõi (`Product`, `Pricing`, `Channel Integration`, `Inventory`) theo lược đồ dữ liệu mức logic, khung `3.2.4.1`–`3.2.4.4` và 11 nguồn trích dẫn IEEE | Nguyễn Miên Phú | `final` |
| [Dàn ý Nghiên cứu Giai đoạn 1 (MECE): Master Data, SPU/SKU & Tồn kho](./PHASE1_MASTER_DATA_SKU_INVENTORY_RESEARCH_PLAN.md) | Lộ trình 5 chặng – 9 task nghiên cứu & tìm giải pháp Giai đoạn 1 (Vấn đề Omnichannel → Khái niệm → Khảo sát Shopee/TikTok → So sánh giải pháp → Mô hình đề xuất) | Nguyễn Miên Phú | `draft` |
| [Chặng 1: Nhận diện vấn đề vận hành Omnichannel & Bộ tiêu chí giải pháp](./PHASE1_STAGE1_OMNICHANNEL_PROBLEMS.md) | Phân tích 6 vấn đề cốt lõi theo khung MECE khi bán đa kênh (Shopee, TikTok Shop, Web/POS) chưa có hệ thống trung tâm, kèm hệ quả thực tế và 6 tiêu chí giải pháp | Nguyễn Miên Phú | `draft` |
| [Định hướng Thanh toán POS & Web](./OMNICHANNEL_PAYMENT_REPORT.md) | So sánh 3 hướng tích hợp thanh toán tại quầy (Core Banking, Payment Gateway, VietQR Open Banking) & Idempotency | Nguyễn Miên Phú | `draft` |
| [Thanh toán & Đối soát Sổ kép](./OMNICHANNEL_PAYMENT_AND_RECONCILIATION_RESEARCH.md) | Cơ chế Escrow Shopee/TikTok, Double-Entry Ledger, Dynamic VietQR, HMAC Webhook, Partial Refund & COD | Nguyễn Miên Phú | `draft` |
| [Quản lý Master Data, Mô hình hóa SPU/SKU & Đồng bộ Tồn kho](./MASTER_DATA_SKU_AND_INVENTORY_SYNC_RESEARCH.md) | Chuẩn quản trị SKU (OmniOrders), framework MDM/PIM–OMS–ATP, schema PostgreSQL Hybrid JSONB, ánh xạ Shopee/TikTok/Lazada & đồng bộ tồn kho chống overselling | Nguyễn Miên Phú | `draft` |
| [Cẩm nang Tư duy What–Why–How & Đối chiếu Tài liệu Chính thống](./MASTER_DATA_SKU_STUDY_GUIDE_AND_SOURCES.md) | Khung tư duy 4 tầng (What–Why–How–Govern) và đối chiếu 9 nhóm tài liệu chính thống quốc tế (DAMA, GS1, Akeneo, Shopify, Medusa, Microsoft, IBM, AWS, API sàn) | Nguyễn Miên Phú | `draft` |
| [Bản dịch tiếng Việt: Hướng dẫn Quản lý SKU (OmniOrders)](./OMNIORDERS_SKU_GUIDE_VI.md) | Bản dịch tiếng Việt đầy đủ bài 'Complete Guide to SKU Management for E-commerce [2026]' của OmniOrders kèm chú thích thuật ngữ | Nguyễn Miên Phú | `draft` |

## Cách thêm / cập nhật bài nghiên cứu mới

- **Sửa nhanh / thêm bài trên Web:** Mở [Web CMS](/admin/index.html){target="_self"} → chọn mục **Nghiên cứu (Research)** → điền đủ `title`, `summary`, `owner`, `status`.
- **Làm việc qua Agent / PR:** Tạo file mới trong `docs/research/` theo mẫu `docs/templates/research.md`, bổ sung một dòng vào bảng trên và [docs/README.md](../README.md) nếu cần, rồi chạy `powershell -ExecutionPolicy Bypass -File scripts/check.ps1`.

---
title: "Tổng quan Nghiên cứu"
summary: "Danh mục các báo cáo nghiên cứu nghiệp vụ và thiết kế chuyên sâu của nhóm Omnify."
owner: Nguyễn Miên Phú
status: final
updated: 2026-12-16
---

# Nghiên cứu chuyên đề (Research)

Nơi lưu trữ các báo cáo nghiên cứu kỹ thuật, phân tích API sàn TMĐT và phương án thiết kế chuyên sâu trước khi chốt thành `REQUIREMENTS.md` hoặc ADR.

## Danh mục tài liệu hiện có

| Tài liệu | Chủ đề trọng tâm | Phụ trách | Trạng thái |
| :--- | :--- | :--- | :--- |
| [Định hướng Thanh toán POS & Web](./OMNICHANNEL_PAYMENT_REPORT.md) | So sánh 3 hướng tích hợp thanh toán tại quầy (Core Banking, Payment Gateway, VietQR Open Banking) & Idempotency | Nguyễn Miên Phú | `draft` |
| [Thanh toán & Đối soát Sổ kép](./OMNICHANNEL_PAYMENT_AND_RECONCILIATION_RESEARCH.md) | Cơ chế Escrow Shopee/TikTok, Double-Entry Ledger, Dynamic VietQR, HMAC Webhook, Partial Refund & COD | Nguyễn Miên Phú | `draft` |

## Cách thêm / cập nhật bài nghiên cứu mới

- **Sửa nhanh / thêm bài trên Web:** Mở [Web CMS](/admin/index.html){target="_self"} → chọn mục **Nghiên cứu (Research)** → điền đủ `title`, `summary`, `owner`, `status`.
- **Làm việc qua Agent / PR:** Tạo file mới trong `docs/research/` theo mẫu `docs/templates/research.md`, bổ sung một dòng vào bảng trên và [docs/README.md](../README.md) nếu cần, rồi chạy `powershell -ExecutionPolicy Bypass -File scripts/check.ps1`.

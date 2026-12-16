---
title: Danh sách Use Case (UC)
summary: "Danh mục gốc định nghĩa mã Use Case (UC-NN) của hệ thống Omnify; hỗ trợ đồng bộ chuẩn hóa từ Google Docs qua script import."
owner: Trần Anh Hào
status: draft
updated: 2026-12-16
---

# Danh sách Use Case

Tài liệu gốc định nghĩa các mã `UC-NN`. Chỉ định nghĩa mỗi Use Case đúng 1 lần tại bảng dưới đây; chi tiết luồng nghiệp vụ tham chiếu từ Google Sheets tại [Product_Backlog.md](./context/Product_Backlog.md).

::: tip Nhập nhanh từ Google Docs khi nhóm đã chốt
Nhóm có thể thảo luận nháp trên Google Docs rồi chạy lệnh sau để xem trước hoặc nhập chuẩn hóa thành **Bảng tổng (`docs/USE_CASES.md`) + Chi tiết theo module (`docs/use-cases/*.md`)**:

```bash
python scripts/import_gdoc_usecases.py --dry-run
python scripts/import_gdoc_usecases.py --apply
```
:::

| ID | Tên Use Case | Actor | Mô tả ngắn |
| :--- | :--- | :--- | :--- |
<!-- Ví dụ định dạng (xóa comment khi thêm UC thật từ nhóm đã chốt):
| UC-01 | Kết nối gian hàng Shopee/TikTok | Admin / Owner | Ủy quyền OAuth 2.0 và lưu cặp token của shop vào workspace |
-->

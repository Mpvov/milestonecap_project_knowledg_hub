---
title: Danh sách Use Case (UC)
summary: "Danh mục gốc định nghĩa mã Use Case (UC-NN) của hệ thống Omnichannel; lưu tham chiếu Google Sheet 188 User Stories và Google Doc 66 Use Cases."
owner: Trần Anh Hào
status: draft
updated: 2026-12-16
---

# Danh sách Use Case

Tài liệu gốc định nghĩa các mã `UC-NN`. Chỉ định nghĩa mỗi Use Case đúng 1 lần tại bảng dưới đây sau khi nhóm rà soát và chốt xong.

::: tip Hai nguồn User Story & Use Case nhóm đã soạn trên Google Drive
- **188 User Stories + Acceptance Criteria (`US-001`..`US-188`):** [Google Sheet User Stories](https://docs.google.com/spreadsheets/d/1nKoBemTmpl0z1pZKT1keKEcK1Z5lJy3I2nOmVfYebII/edit?gid=0#gid=0) *(cột Priority/Estimate/Status đang trống)*.
- **66 Use Cases đặc tả (`UC-NN`, khuyết UC đầu cho Home Page, có 8 điểm cần chốt):** [Google Doc Use Cases](https://docs.google.com/document/d/1fL86aXZsThYeztzrneoj1Af0DyUnToRrPhPI6-OSDx4/edit?tab=t.0).

Khi nhóm chốt xong 8 điểm cần chốt và sẵn sàng đưa vào Docs Hub, chạy 2 lệnh sau để xem trước hoặc nhập cấu trúc 2 tầng (`docs/USE_CASES.md` + `docs/use-cases/*.md`):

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

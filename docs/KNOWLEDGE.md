---
title: Kiến thức nền tảng & Quy chuẩn Omnichannel
summary: "Bối cảnh ĐACN HK261, GVHD, phạm vi đa sàn, 5 nguồn tham chiếu chuẩn, thành viên nhóm, DoD, 6 nguyên tắc và thuật ngữ."
owner: Nguyễn Miên Phú
status: final
updated: 2026-12-16
---

# Kiến thức nền tảng dự án Omnichannel

## 1. Bối cảnh, GVHD & Nguồn tham chiếu chuẩn

- **Tên dự án:** Omnichannel — Nền tảng quản lý Omnichannel & Đồng bộ dữ liệu đa sàn TMĐT (**Shopee, TikTok Shop, Lazada**), **Website riêng** và **POS tại quầy**.
- **Môn học:** Đồ án Chuyên ngành (ĐACN) — Học kỳ 261, ĐH Bách Khoa TP.HCM (HCMUT), vận hành theo Agile Scrum.
- **GVHD1 (Bảo trợ khoa học):** PGS. TS. Trần Minh Quang (`quangtran@hcmut.edu.vn`).
- **GVHD2:** Thầy Thanh Thái (`dothanhthai161@gmail.com`).
- **Mốc nghiệm thu ĐACN:**
  - `09h00 ngày 19/12/2026`: Báo cáo thử bằng Slide Hội đồng với Thầy Thanh Thái.
  - `Trước 21/12/2026`: Nộp Báo cáo ĐACN hoàn chỉnh lên hệ thống Khoa.

### Kho nguồn tham chiếu chuẩn (đọc trước khi tìm thêm ngoài repo)

| Nguồn | Vị trí | Nội dung chính |
| :--- | :--- | :--- |
| Chuỗi 10 email tiến độ GVHD | `docs/sources/progress.pdf` | Toàn bộ góp ý chuyên môn từ 26/08 đến 05/12/2026 và yêu cầu nghiệm thu |
| Đề tài & SOW gốc | `docs/sources/DeTai_Omnichannel.pdf`, `docs/sources/Omnichannel_SOW.pdf` | Phạm vi bài toán và mô tả yêu cầu ban đầu |
| Google Sheet User Stories | [188 User Stories & AC](https://docs.google.com/spreadsheets/d/1nKoBemTmpl0z1pZKT1keKEcK1Z5lJy3I2nOmVfYebII/edit?gid=0#gid=0) | Danh sách `US-001`..`US-188` kèm Acceptance Criteria chi tiết |
| Google Doc Use Cases | [66 Use Cases đặc tả](https://docs.google.com/document/d/1fL86aXZsThYeztzrneoj1Af0DyUnToRrPhPI6-OSDx4/edit?tab=t.0) | Đặc tả `UC-NN` (khuyết UC đầu tiên cho Home Page, có 8 điểm cần chốt) |
| Google Sheet Backlog & Sprint | [Bảng quản lý nhóm](https://docs.google.com/spreadsheets/d/1b_tbi4Tiv2dbkE9zEHgPuYmYZtNTb4bwbLdOXRJCgjQ/edit) | Dữ liệu `FT-xxx`, `TK-xxx` đồng bộ vào [CONTEXT_INDEX.md](./context/CONTEXT_INDEX.md) |

## 2. Thành viên thực hiện

Nhóm 3 thành viên cùng phối hợp nghiên cứu, phân tích và thiết kế xuyên suốt các mảng nghiệp vụ của hệ thống (làm việc linh hoạt, chưa tách cứng ranh giới vai trò cá nhân):

| Họ & Tên | MSSV |
| :--- | :--- |
| **Trần Anh Hào** | `2310856` |
| **Trần Phạm Minh Hiếu** | `2310979` |
| **Nguyễn Miên Phú** | `2312658` |

## 3. Quy chuẩn Agile & Định nghĩa Hoàn thành (DoD)

Quy trình Git chuẩn của dự án tuân theo ``CONTRIBUTING.md`` ở gốc repo (nhánh từ `origin/main` dạng `feat/`, `fix/`, `docs/`, `chore/`; rebase thay vì merge `main`; mở PR và Squash & Merge).

Một Task / Feature chỉ được chuyển sang trạng thái **Done** khi thỏa mãn:

1. Code được phát triển trên branch riêng từ `origin/main`, mở Pull Request và có ít nhất **1 thành viên khác** review/approve.
2. Vượt qua `powershell -ExecutionPolicy Bypass -File scripts/check.ps1` (exit 0), không có lỗi lint hay type.
3. Với tính năng đồng bộ / API sàn: đã có test chạy pass trên môi trường **Sandbox** hoặc mock test case (đặc biệt các ca `HTTP 429`, timeout, token hết hạn).
4. Mọi thay đổi cấu trúc bảng CSDL phải đi kèm file **DB Migration** trong cùng PR, không sửa DB thủ công.
5. Tài liệu (`docs/`, `contracts/`) và log truy vết (`correlation_id`) được cập nhật đồng bộ trong cùng commit.

## 4. 6 Nguyên tắc nghiệp vụ cốt lõi

1. **Idempotency:** Mọi tác vụ đồng bộ (tồn kho, giá, nhận đơn webhook) bắt buộc có Idempotency Key / `UNIQUE(event_id)` để tránh nhân đôi dữ liệu khi retry.
2. **Rate Limiting & Token Rotation:** Điều tiết gọi API theo giới hạn từng shop qua queue (kèm Delayed Queue); chủ động làm mới `access_token` trước khi hết hạn.
3. **Traceability & Correlation ID:** Mọi tác vụ sync sinh mã `SYNC-YYYYMMDD-RANDOM_HEX` lưu vào `sync_logs` và hiển thị ra UI khi có lỗi, đồng thời chặn vòng lặp đồng bộ vô hạn.
4. **Resilience & Exponential Backoff:** Lỗi tạm thời (`HTTP 429`, `HTTP 504`) tự động retry theo Exponential Backoff + Jitter, kết hợp Circuit Breaker và Dead Letter Queue (DLQ).
5. **Master Data vs Channel Data:** Tách biệt hoàn toàn dữ liệu chuẩn nội bộ và dữ liệu riêng theo từng kênh/gian hàng Shopee, TikTok Shop, Lazada.
6. **Reconciliation:** Đối soát định kỳ bằng Reconciliation Worker để phát hiện lệch tồn/giá và cảnh báo bán vượt tồn (overselling).

## 5. Thuật ngữ chuẩn (Glossary)

| Thuật ngữ | Định nghĩa trong Omnichannel |
| :--- | :--- |
| **SPU / SKU** | SPU là sản phẩm gốc; SKU là từng biến thể cụ thể (màu, size) dùng để quản lý tồn kho và đồng bộ lên sàn. |
| **Master Data** | Dữ liệu sản phẩm chuẩn nội bộ làm nguồn chân lý duy nhất trước khi map sang kênh bán. |
| **Channel Data** | Dữ liệu ánh xạ riêng cho từng shop trên Shopee, TikTok Shop hoặc Lazada (category sàn, thuộc tính, giá bán riêng). |
| **Customer 360** | Hồ sơ đồng nhất thông tin khách hàng xuyên suốt giữa Website, App, Cửa hàng/POS, Call Center và Social. |
| **OMS** | Order Management System — quản lý vòng đời đơn hàng xuyên kênh, đổi/trả và tách/gộp đơn (split/merge). |
| **ATP (Available-To-Promise)** | Lượng tồn kho khả dụng thực tế có thể cam kết bán ngay sau khi trừ lượng đang giữ chỗ (reserved). |
| **Polling Outbox** | Mẫu thiết kế ghi sự kiện vào bảng Outbox trong cùng transaction DB rồi có worker định kỳ đọc đẩy sang Message Broker để đảm bảo không mất sự kiện. |
| **Quorum Queue** | Kiểu hàng đợi phân tán trên RabbitMQ sao chép dữ liệu qua nhiều node theo cơ chế đồng thuận để chống mất message/webhook khi gặp sự cố. |
| **Correlation ID** | Mã truy vết định dạng `SYNC-YYYYMMDD-HEX` gắn suốt vòng đời một job đồng bộ. |
| **Overselling** | Trạng thái tổng số lượng bán ra vượt quá tồn kho khả dụng thực tế tại kho. |

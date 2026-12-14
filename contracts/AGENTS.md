# contracts — Luật riêng

Luật chung ở `AGENTS.md` gốc vẫn áp dụng. File này chỉ ghi phần riêng của thư mục.

## Phạm vi

- Chứa: Schema API, Webhook payload và Event format dùng chung giữa các module; mẫu JSON thật đặt trong `contracts/samples/`.
- Input: Yêu cầu dữ liệu từ `docs/REQUIREMENTS.md` và tài liệu API sàn trong `docs/research/`.
- Output: Hợp đồng dữ liệu dùng chung cho module Sync, Marketplace và Core.

## Được sửa / không được sửa

- Được sửa: file mẫu và schema trong thư mục này sau khi nhóm thống nhất.
- Không tự sửa: đổi field contract khi chưa hỏi trước cả nhóm và cập nhật `contracts/samples/` + test kèm theo.

## Lệnh riêng

- Test: Chạy thông qua `powershell -ExecutionPolicy Bypass -File scripts/check.ps1`.

## Bài học

<!-- /learn ghi bài học riêng của module vào đây. Mỗi dòng một mệnh lệnh + lý do ngắn. -->

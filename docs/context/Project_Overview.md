# PROJECT_OVERVIEW

> Tự động đồng bộ từ Google Sheets lúc: `2026-12-17 03:48:01`

| DỰ ÁN: OMNIFY - NỀN TẢNG QUẢN LÝ OMNICHANNEL & ĐỒNG BỘ DỮ LIỆU SÀN TMĐT |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| Đồ án Cử nhân / Kỹ sư - Mô hình Agile Scrum (Nhóm 3 thành viên) |  |  |  |  |  |
| DANH SÁCH THÀNH VIÊN & PHÂN CÔNG VAI TRÒ CHÍNH |  |  |  |  |  |
| STT | Họ & Tên | MSSV | Vai trò Agile | Trách nhiệm chính (Phạm vi công việc) | Kênh liên lạc |
| 1 | Nguyễn Miên Phú | 2312658 | Data |  | phu.nguyenmien2304@hcmut.edu.vn |
| 2 | Trần Anh Hào | 2310856 | Fullstack |  |  |
| 3 | Trần Phạm Minh Hiếu | 2310979 | Fullstack |  |  |
| USEFUL LINK |  |  |  |  |  |
| Name | LINK |  |  |  |  |
| User Story | LINK |  |  |  |  |
| Use Cases | LINK |  |  |  |  |
| Architecture | LINK |  |  |  |  |
| QUY ƯỚC QUẢN LÝ DỰ ÁN & ĐỊNH NGHĨA HOÀN THÀNH (DEFINITION OF DONE - DoD) |  |  |  |  |  |
| Hạng mục | Tiêu chuẩn bắt buộc trước khi chuyển sang 'Done' | Ghi chú |  |  |  |
| Coding Standard & PR | Mỗi feature làm trên 1 branch riêng (feature/ten-task), tạo Pull Request và phải có ít nhất 1 thành viên khác approve mới được merge. | Không commit trực tiếp vào branch main/develop |  |  |  |
| Unit/Integration Test | Tính năng Sync và API sàn bắt buộc có test case chạy pass trên môi trường Sandbox/Mock trước khi tích hợp thực tế. | Đặc biệt là xử lý lỗi 429, timeout, token expire |  |  |  |
| Database Migration | Bất kỳ thay đổi schema nào đều phải tạo migration script và đồng bộ lên repository, không chỉnh sửa chay trực tiếp trên database chung. |  |  |  |  |
| Tài liệu & Log | Mỗi API mới tạo cần cập nhật tài liệu Swagger/Postman; các hàm xử lý đồng bộ phải ghi kèm log correlation_id để debug. | Hỗ trợ tra cứu lỗi theo mã tham chiếu |  |  |  |
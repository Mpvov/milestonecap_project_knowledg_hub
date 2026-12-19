# OMNICHANNEL PROJECT CONTEXT DASHBOARD (AGENT READY)

> Nguồn Google Sheets: https://docs.google.com/spreadsheets/d/1b_tbi4Tiv2dbkE9zEHgPuYmYZtNTb4bwbLdOXRJCgjQ/edit
> Lưu ý: Với `Product_Backlog` và `Sprint_Planning`, AI Agent nên đọc file JSON hoặc grep theo mã `FT-xxx` / `TK-xxx` để tiết kiệm context.

## Danh sách các phần dữ liệu đã đồng bộ

| Tên Sheet | Mô tả | Dòng dữ liệu | File Markdown | File CSV | File JSON |
| :--- | :--- | :---: | :--- | :--- | :--- |
| **Project_Overview** | Tổng quan dự án, thành viên & quy ước DoD | 17 | [Project_Overview.md](./Project_Overview.md) | [CSV](./raw_csv/Project_Overview.csv) | [JSON](./json/Project_Overview.json) |
| **Sprint_Planning** | Kế hoạch Sprint hiện tại | 8 | [Sprint_Planning.md](./Sprint_Planning.md) | [CSV](./raw_csv/Sprint_Planning.csv) | [JSON](./json/Sprint_Planning.json) |
| **Product_Backlog** | Toàn bộ danh mục tính năng (Features, MoSCoW, DoD) | 188 | [Product_Backlog.md](./Product_Backlog.md) | [CSV](./raw_csv/Product_Backlog.csv) | [JSON](./json/Product_Backlog.json) |
| **Task_Pool** | Kho tác vụ tài liệu, nghiên cứu và chuẩn bị kỹ thuật | 8 | [Task_Pool.md](./Task_Pool.md) | [CSV](./raw_csv/Task_Pool.csv) | [JSON](./json/Task_Pool.json) |
| **Changelog** | Nhật ký thay đổi phạm vi và yêu cầu | 0 | [Changelog.md](./Changelog.md) | [CSV](./raw_csv/Changelog.csv) | [JSON](./json/Changelog.json) |
| **Conflict_Agreement** | Ghi nhận thảo luận và thống nhất bất đồng kỹ thuật | 1 | [Conflict_Agreement.md](./Conflict_Agreement.md) | [CSV](./raw_csv/Conflict_Agreement.csv) | [JSON](./json/Conflict_Agreement.json) |
| **Document_Base** | Kho liên kết tài liệu tham chiếu kỹ thuật | 0 | [Document_Base.md](./Document_Base.md) | [CSV](./raw_csv/Document_Base.csv) | [JSON](./json/Document_Base.json) |
| **QA** | Câu hỏi & giải đáp nghiệp vụ cốt lõi | 3 | [QA.md](./QA.md) | [CSV](./raw_csv/QA.csv) | [JSON](./json/QA.json) |

## Hướng dẫn cho AI Agent
1. **Đọc tổng quan dự án & DoD:** Mở file [Project_Overview.md](./Project_Overview.md).
2. **Xem kế hoạch làm việc hiện tại:** Mở file [Sprint_Planning.md](./Sprint_Planning.md).
3. **Tra cứu danh sách tính năng & mã:** Mở file [Product_Backlog.md](./Product_Backlog.md) hoặc [Product_Backlog.json](./json/Product_Backlog.json).
4. **Tra cứu task kỹ thuật/tài liệu:** Mở file [Task_Pool.md](./Task_Pool.md).
5. **Cập nhật lại ngữ cảnh mới nhất:** Chạy lệnh `python scripts/sync_sheets.py`.

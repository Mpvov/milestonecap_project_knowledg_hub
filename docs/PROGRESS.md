---
title: Tiến độ & Kiểm kê ĐACN
summary: "Tiến độ ĐACN HK261 theo 10 email trao đổi với GVHD, bảng kiểm kê 13 hạng mục tài liệu (có / ngoài Hub / thiếu) và mốc nộp báo cáo 19–21/12/2026."
owner: Nguyễn Miên Phú
status: draft
updated: 2026-12-16
---

# Tiến độ & Bảng kiểm kê ĐACN HK261

::: danger Mốc nghiệm thu ĐACN HK261 (email 05/12/2026)
- **09h00 ngày 19/12/2026:** Báo cáo thử bằng **Slide Hội đồng** với Thầy Thanh Thái để nhận góp ý chỉnh sửa.
- **Trước ngày 21/12/2026:** Submit **Báo cáo ĐACN hoàn chỉnh** lên hệ thống theo lịch của Khoa.
:::

## 1. Tóm tắt lịch sử trao đổi với GVHD (`docs/sources/progress.pdf`)

| Ngày | Nội dung chính & Yêu cầu từ Thầy Thanh Thái (CC PGS. TS. Trần Minh Quang) |
| :--- | :--- |
| **26/08/2026** | Chốt đề tài, Thầy Trần Minh Quang làm GVHD1 (bảo trợ khoa học) & Thầy Thanh Thái làm GVHD2; họp 2 tuần/lần. |
| **12/09/2026** | Giao tìm hiểu sâu 7 mảng: *Customer 360*, *OMS*, *Inventory/ATP*, *Pricing & Promotion*, *Payment (refund/reconciliation)*, *Channel Integration (retry, idempotency)*, *Data & Architecture*, *Monitoring & Security (audit log, tracing, PII, SLA)*; tạo shop/dev account thử nghiệm API thực. |
| **27/09/2026** | Nhóm đã có Product Backlog; hướng dẫn thanh toán có thể chọn qua hệ thống ngân hàng hoặc ví thanh toán riêng; tài liệu đưa lên Google Drive chung. |
| **10/10/2026** | Đánh giá nhóm phân tích tương đối tốt phần thanh toán (so sánh 3 phương án); yêu cầu bổ sung phần **so sánh mạnh/yếu & mức phù hợp của Elasticsearch, RabbitMQ và Kafka**. |
| **24/10/2026** | Ghi nhận nhóm phân tích khá tốt phần **bảo mật & xác thực**; yêu cầu phân tích rộng hơn về **Backend Framework** (hiệu năng, mở rộng, bảo mật, hệ sinh thái, tích hợp) và **so sánh Elasticsearch vs DBMS truyền thống + Logstash**. |
| **07/11/2026** | Nhóm đã trình bày rõ các phương án kiến trúc, thống nhất công nghệ dự kiến và bắt đầu triển khai viết báo cáo. |
| **21/11/2026** | Yêu cầu chuẩn bị **kế hoạch triển khai Giai đoạn 2 (ĐATN)** đầy đủ mục tiêu, nội dung, định hướng và lộ trình trên **cả Báo cáo lẫn Slide Hội đồng**. |
| **05/12/2026** | Duyệt kiến trúc Sync Engine nhóm đề xuất (*Queue-First, HMAC, Append-Only Ledger, Polling Outbox, Redis Lua + Fallback, Exponential Backoff + Jitter, Circuit Breaker, DLQ, Publisher Confirms & Quorum Queues, Correlation ID, Reconciliation Worker, `UNIQUE(event_id)`, `inventory_balances`, Batch API, Delayed Queue, Partition Ledger*); chốt lịch **19/12** báo cáo thử và **trước 21/12** nộp báo cáo. |

## 2. Bảng kiểm kê tài liệu ĐACN (13 hạng mục theo chuẩn Mail GVHD)

| STT | Hạng mục tài liệu | Trạng thái | Ghi chú & Việc cần làm để catch-up |
| :-: | :--- | :---: | :--- |
| 1 | Đề tài, SOW & Product Backlog | 🟢 Có trong Hub | Có `DeTai_Omnichannel.pdf`, `Omnichannel_SOW.pdf`, [Product_Backlog.md](./context/Product_Backlog.md) *(chạy `sync_sheets.py` để kéo bản mới nhất nếu Sheet đã sửa sau 09/10)*. |
| 2 | User Stories & Acceptance Criteria | 🟡 Ngoài Hub | Đã có **188 User Stories** (`US-001`..`US-188`) trên [Google Sheet US](https://docs.google.com/spreadsheets/d/1nKoBemTmpl0z1pZKT1keKEcK1Z5lJy3I2nOmVfYebII/edit?gid=0#gid=0), chưa đồng bộ vào Hub (cột `Priority / Estimate / Status` đang trống). |
| 3 | Đặc tả Use Case & Use Case Diagram | 🟡/🔴 Thiếu 1 nửa | Đã có **66 Use Cases** trên [Google Doc UC](https://docs.google.com/document/d/1fL86aXZsThYeztzrneoj1Af0DyUnToRrPhPI6-OSDx4/edit?tab=t.0) *(còn 8 điểm cần chốt, khuyết UC đầu tiên cho Home Page; chưa chạy `--apply` vào [USE_CASES.md](./USE_CASES.md))*. **Thiếu sơ đồ Use Case Diagram (`TK-003`).** |
| 4 | Nghiệp vụ Thanh toán & Đối soát (3 phương án, Sổ kép, VietQR/Casso) | 🟢 Có trong Hub | Có đầy đủ tại [Định hướng Thanh toán](./research/OMNICHANNEL_PAYMENT_REPORT.md) và [Thanh toán & Đối soát Sổ kép](./research/OMNICHANNEL_PAYMENT_AND_RECONCILIATION_RESEARCH.md). |
| 5 | Phân tích nghiệp vụ các mảng khác & API sàn thực (`TK-006`: Customer 360, OMS, Inventory/ATP, Pricing, Shopee/TikTok/Lazada) | 🔴 Thiếu trong Hub | Đề xuất Hào/Hiếu đẩy bài nghiên cứu từ Google Drive vào `docs/research/` qua PR. |
| 6 | So sánh công nghệ: Elasticsearch vs DBMS + Logstash; RabbitMQ vs Kafka | 🔴 Thiếu trong Hub | Cần đưa phần so sánh này vào `docs/research/` để ghép vào Báo cáo ĐACN (theo góp ý 10/10 & 24/10). |
| 7 | Phân tích & So sánh Backend Framework | 🔴 Thiếu trong Hub | Cần bổ sung lập luận theo tiêu chí hiệu năng, mở rộng, bảo mật, hệ sinh thái, tích hợp (theo góp ý 24/10). |
| 8 | Tài liệu Bảo mật, Xác thực, RBAC, PII & Monitoring/Audit Log/SLA | 🔴 Thiếu trong Hub | Nhóm đã báo cáo thầy ngày 24/10 — cần gom từ Drive của Hào/Hiếu lên Hub. |
| 9 | Kiến trúc tổng thể (C4 Context/Container, Thuyết minh & Deployment Diagram `TK-001/002`) | 🟡 Thiếu 1 phần | Đã cập nhật 2 ảnh C4 vào [ARCHITECTURE.md](./ARCHITECTURE.md); **còn thiếu file gốc `.drawio`, thuyết minh chi tiết và Deployment Diagram**. |
| 10 | Tài liệu thiết kế chi tiết Sync Engine (bản chốt 05/12/2026) | 🔴 Thiếu trong Hub | Đã tóm tắt khung vào [ARCHITECTURE.md](./ARCHITECTURE.md); cần viết bài đặc tả kỹ thuật chi tiết trong `docs/research/` hoặc `docs/decisions/`. |
| 11 | Thiết kế CSDL / ERD tổng thể (`TK-005`) | 🔴 Thiếu trong Hub | Mới có schema Payment/Ledger; thiếu ERD cho 7 DB còn lại + `inventory_balances` + Outbox. |
| 12 | Kế hoạch triển khai Giai đoạn 2 (ĐATN) | 🔴 Thiếu trong Hub | Bắt buộc có trong **cả Báo cáo lẫn Slide** (theo mail 21/11). |
| 13 | Báo cáo ĐACN hoàn chỉnh (`< 21/12`) & Slide Hội đồng (`19/12`) | 🔴 Thiếu trong Hub | Cần chốt nơi lưu/ghép bản cuối và phân công review trước `19/12`. |

## 3. Nhật ký đồng bộ tri thức (Weekly Catch-up Log)

| Ngày | Tuần / Sprint | Nội dung mới được merge vào tài liệu | Điểm cần khớp giữa 3 thành viên |
| :--- | :--- | :--- | :--- |
| 2026-12-16 | Kết thúc ĐACN | Cập nhật toàn bộ ngữ cảnh từ `progress.pdf`, 2 sơ đồ C4 (`System Context`, `Container`), thiết kế Sync Engine `05/12`, nguồn 188 US / 66 UC và bảng kiểm kê 13 hạng mục thiếu | Gom tài liệu còn thiếu từ Drive của Hào & Hiếu về Hub để chuẩn bị Slide báo cáo thử `19/12` và Báo cáo nộp trước `21/12` |
| 2026-12-16 | Sprint 0 | Nâng cấp Docs Hub: tách Trang chủ Người vs Bản đồ Agent, Web CMS (`/admin`), bôi đen Note bất ổn, rule chống văn AI, làm sạch sync Sheets | Đồng bộ lại Google Sheets mới nhất và review 8 điểm cần chốt của 66 Use Cases |
| 2026-12-14 | Sprint 0 | Thiết lập pipeline Docs-as-Code + VitePress + `llms.txt` + PDF export | Hào & Hiếu đẩy kết quả research qua PR |

## 4. Tiến độ chi tiết từ Google Sheets & Điểm chờ chốt

- Kế hoạch Sprint hiện tại: [Sprint_Planning.md](./context/Sprint_Planning.md)
- Danh mục tính năng: [Product_Backlog.md](./context/Product_Backlog.md)
- Kho tác vụ kỹ thuật: [Task_Pool.md](./context/Task_Pool.md)

<HubDashboard />

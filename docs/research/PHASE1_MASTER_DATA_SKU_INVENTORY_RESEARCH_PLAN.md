---
title: "Dàn ý Nghiên cứu Giai đoạn 1 (MECE): Master Data, SPU/SKU & Đồng bộ Tồn kho"
summary: "Kế hoạch chia nhỏ 5 chặng – 9 task nghiên cứu Giai đoạn 1 theo chuẩn MECE cho mảng Quản lý Master Data, Mô hình hóa Sản phẩm/SKU và Đồng bộ Tồn kho (Shopee & TikTok Shop)."
owner: Nguyễn Miên Phú
status: draft
updated: 2026-12-18
---

# Dàn ý nghiên cứu Giai đoạn 1: Master Data, SPU/SKU & Đồng bộ tồn kho

## 1. Phạm vi & Ranh giới Giai đoạn 1 so với Giai đoạn 2

Ở **Giai đoạn 1 (ĐACN)**, trọng tâm là nghiên cứu bài toán, hiểu bản chất nghiệp vụ, khảo sát API thực tế của Shopee và TikTok Shop, rồi đặt các phương án giải pháp lên bàn cân so sánh để chốt mô hình khái niệm. Mọi phần thiết kế bảng vật lý chi tiết, viết migration SQL hay cài đặt code đều thuộc **Giai đoạn 2 (ĐATN)**.

| Giai đoạn 1 — Nghiên cứu & Tìm giải pháp (Hiện tại) | Giai đoạn 2 — Xây dựng & Đánh giá (Sau này) |
| :--- | :--- |
| Nhận diện vấn đề thực tế khi bán đa kênh. | Chốt DB Migration vật lý (`Product DB`, `Inventory DB`). |
| Làm rõ bản chất Master Data, SPU/SKU, Đồng bộ tồn kho (ATP). | Code module CRUD Master Data, SPU/SKU và Mapping. |
| Khảo sát cấu trúc Danh mục, Sản phẩm, Tồn kho trên Shopee & TikTok Shop. | Xây dựng Adapter đồng bộ thực tế & Sync Engine (`queue/retry/webhook`). |
| So sánh ưu/nhược điểm các hướng giải pháp và chốt mô hình khái niệm. | Phát triển log, import/export, báo cáo, RBAC và đo độ tin cậy đồng bộ. |

---

## 2. Sơ đồ mạch nghiên cứu 5 chặng theo chuẩn MECE

Dàn ý dưới đây chia đề tài theo nguyên tắc **MECE** (*Không chồng lấn – Không bỏ sót*): mỗi chặng trả lời dứt điểm một lớp câu hỏi trước khi chuyển sang chặng kế tiếp, bám sát đúng 3 đầu mục của Giai đoạn 1.

```mermaid
flowchart LR
    C1["Chặng 1\nVấn đề Omnichannel"] --> C2["Chặng 2\nBản chất Master Data,\nSPU/SKU & Đồng bộ tồn"]
    C2 --> C3["Chặng 3\nKhảo sát thực tế\nShopee & TikTok Shop"]
    C3 --> C4["Chặng 4\nTìm & So sánh 3 nhánh giải pháp\n(Master Data / SPU-SKU / Tồn kho)"]
    C4 --> C5["Chặng 5\nĐề xuất mô hình khái niệm\nchuyển sang Giai đoạn 2"]
```

---

## 3. Chi tiết 9 Task nghiên cứu từng bước

### Chặng 1 — Nhận diện Vấn đề của Omnichannel

- **Task 1.1 — Phân tích các vấn đề khi bán hàng đa kênh (Shopee, TikTok Shop, kênh bán riêng):**
  - *Câu hỏi nghiên cứu:* Khi một shop bán cùng mặt hàng trên nhiều sàn nhưng chưa có hệ thống trung tâm thì gặp những lỗi vận hành nào (nhập liệu lặp lại, lệch mô tả, loạn mã hàng khi đóng gói, lệch số tồn gây bán vượt tồn/khóa shop, mù báo cáo tổng hợp)?
  - *Đầu ra Giai đoạn 1:* Danh sách **5–6 vấn đề cốt lõi** kèm hệ quả thực tế và bộ tiêu chí mà giải pháp phải đáp ứng.
  - *Kết quả đã hoàn thành:* [Chặng 1: Nhận diện vấn đề vận hành Omnichannel & Bộ tiêu chí giải pháp](./PHASE1_STAGE1_OMNICHANNEL_PROBLEMS.md).

### Chặng 2 — Nghiên cứu Khái niệm nền tảng & Phạm vi giải quyết

- **Task 2.1 — Master Data là gì và giải quyết được vấn đề nào?**
  - *Câu hỏi nghiên cứu:* Master Data (*Category, Attribute, Brand*, thông tin gốc sản phẩm) khác gì dữ liệu riêng từng sàn (*Channel Data*) và dữ liệu giao dịch (*Transactional Data*)? Master Data giải quyết triệt để vấn đề nào ở Task 1.1?
  - *Đầu ra Giai đoạn 1:* Định nghĩa chuẩn + bảng phân tách 3 lớp dữ liệu và mức độ giải quyết vấn đề.

- **Task 2.2 — SPU/SKU và Đồng bộ tồn kho là gì, giải quyết được gì (và chưa giải quyết được gì)?**
  - *Câu hỏi nghiên cứu:* SPU khác gì SKU, GTIN (EAN13/UPC) và Barcode? Tồn kho vật lý khác gì tồn kho khả dụng (ATP)? Hai khái niệm này giải quyết được vấn đề nào ở Task 1.1, và phần nào **không** tự giải quyết được (như rớt mạng, giới hạn tốc độ API $\rightarrow$ bàn giao sang mảng Sync Engine)?
  - *Đầu ra Giai đoạn 1:* Định nghĩa rõ ràng + đường ranh giới giữa *Bài toán Dữ liệu/Nghiệp vụ* và *Bài toán Hạ tầng Truyền tin* (`queue / retry / webhook`).

### Chặng 3 — Khảo sát Hiện trạng trên Shopee & TikTok Shop

- **Task 3.1 — Khảo sát cách Shopee và TikTok Shop tổ chức Danh mục, Sản phẩm/SKU và Tồn kho:**
  - *Câu hỏi nghiên cứu:* Tài liệu API chính thức của Shopee Open Platform và TikTok Shop Partner Center quy định cây Category, Attribute bắt buộc, Brand, cấu trúc Cha–Con (`item_id`/`model_id` vs `product_id`/`sku_id`), giới hạn tầng biến thể (2 tầng vs 3 tầng), và cơ chế cập nhật tồn kho khác nhau ở điểm nào?
  - *Đầu ra Giai đoạn 1:* **1 bảng đối chiếu thực tế Shopee vs TikTok Shop** chỉ ra đúng những điểm vênh bắt buộc hệ thống trung tâm phải xử lý.

### Chặng 4 — Tìm kiếm & So sánh các Hướng giải pháp

- **Task 4.1 — Tìm giải pháp Quản lý Master Data & Ánh xạ kênh:**
  - *Câu hỏi nghiên cứu:* So sánh mô hình *Đồng bộ ngang hàng (lấy 1 sàn làm gốc)* với *Mô hình trung tâm Hub-and-Spoke (Master Data + Ánh xạ sàn + Ghi đè theo kênh)*. Với thuộc tính động nhiều ngành hàng, nên tổ chức theo *cột cố định*, *EAV*, hay *bán cấu trúc (JSON)*?
  - *Đầu ra Giai đoạn 1:* Bảng so sánh ưu/nhược điểm từng phương án.

- **Task 4.2 — Tìm giải pháp Mô hình hóa Sản phẩm & SKU:**
  - *Câu hỏi nghiên cứu:* Nên mô hình hóa phẳng (1 cấp) hay phân cấp **SPU – SKU**? Nên ép dùng **1 mã SKU giống hệt nhau mọi sàn** hay giữ **Master SKU nội bộ ánh xạ sang Channel SKU từng sàn**? Khi số tầng biến thể lệch giữa Shopee (2 tầng) và TikTok Shop (3 tầng) thì xử lý theo hướng nào?
  - *Đầu ra Giai đoạn 1:* Bảng so sánh các lựa chọn thiết kế cho SPU/SKU và quy tắc đặt mã SKU.

- **Task 4.3 — Tìm giải pháp Quản lý & Đồng bộ Tồn kho:**
  - *Câu hỏi nghiên cứu:* Nên *chia cứng tồn kho riêng cho từng sàn* hay *dùng chung kho (Shared Pool) kèm tồn đệm an toàn (Safety Buffer)*? Khi đẩy tồn kho lên sàn, nên gửi *số cộng/trừ tương đối (Delta)* hay *số tồn tuyệt đối (State)*? Khi nào dùng *Webhook/Event-driven* và khi nào vẫn cần *Đối soát định kỳ (Polling/Reconciliation)*?
  - *Đầu ra Giai đoạn 1:* Bảng so sánh các chiến lược quản lý & đồng bộ tồn kho kèm điều kiện áp dụng.

### Chặng 5 — Đề xuất Mô hình Giải pháp mức Khái niệm

- **Task 5.1 — Tổng hợp lựa chọn giải pháp & Lý giải đánh đổi:**
  - *Câu hỏi nghiên cứu:* Từ 3 bảng so sánh ở Chặng 4, nhóm chọn tổ hợp phương án nào cho đề tài Omnichannel và lý do vì sao phương án đó hợp lý nhất với phạm vi Shopee + TikTok Shop?
  - *Đầu ra Giai đoạn 1:* Phần kết luận lựa chọn giải pháp đưa vào Báo cáo & Slide Hội đồng.

- **Task 5.2 — Vẽ sơ đồ mô hình khái niệm & ranh giới chuyển giao sang Giai đoạn 2:**
  - *Câu hỏi nghiên cứu:* Luồng dữ liệu từ lúc tạo Master Data $\rightarrow$ ánh xạ lên Shopee/TikTok Shop $\rightarrow$ có đơn hàng $\rightarrow$ đồng bộ lại tồn kho ở mức khái niệm đi qua những thành phần nào, và Giai đoạn 2 cần xây dựng những module gì?
  - *Đầu ra Giai đoạn 1:* 1–2 sơ đồ khái niệm tổng quan + danh sách đầu việc triển khai cho Giai đoạn 2.

---

## 4. Bản đồ sử dụng kho tư liệu tham khảo sẵn có trong Hub

Các tài liệu đã thu thập sẵn trong `docs/research/` được phân loại theo đúng mục đích sử dụng giữa 2 giai đoạn:

| Tài liệu trong Hub | Mục đích & Thời điểm sử dụng |
| :--- | :--- |
| [Bản dịch tiếng Việt OmniOrders](./OMNIORDERS_SKU_GUIDE_VI.md) | **Dùng ngay cho Giai đoạn 1 (Task 1.1, 2.2, 4.2):** Tài liệu nhập môn giải thích SKU, quy ước đặt tên, bảng ánh xạ kênh và chống bán vượt tồn bằng ngôn ngữ vận hành. |
| [Cẩm nang What–Why–How & Nguồn chính thống](./MASTER_DATA_SKU_STUDY_GUIDE_AND_SOURCES.md) | **Dùng ngay cho Giai đoạn 1 (Task 2.1, 3.1, 4.1–4.3):** Khung tư duy nhân–quả và bảng trích dẫn 9 nguồn quốc tế uy tín (DAMA, GS1, Akeneo, Shopify, Medusa, Microsoft, IBM, AWS, API sàn). |
| [Thiết kế Master Data, SPU/SKU & Đồng bộ Tồn kho](./MASTER_DATA_SKU_AND_INVENTORY_SYNC_RESEARCH.md) | **Tham khảo trước cho Chặng 5 & dùng chính ở Giai đoạn 2:** Tổng hợp sẵn sơ đồ ERD PostgreSQL `ltree` + `JSONB`, công thức toán học ATP/BOM, luồng Redis Lua + Outbox và payload API mẫu. |

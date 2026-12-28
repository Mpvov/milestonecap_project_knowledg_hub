---
title: "Khung mục 3.2.4 Báo cáo ĐACN & Nhật ký quyết định (Thiết kế CSDL mức logic)"
summary: "Chốt phạm vi chỉ làm mục 3.2.4 theo chuẩn Logical ERD (không disclaimer tượng trưng, không DDL vật lý), khung 4 tiểu mục 3.2.4.1–3.2.4.4 và 11 nguồn trích dẫn chuẩn IEEE."
owner: Nguyễn Miên Phú
status: final
updated: 2026-12-20
---

# Khung mục 3.2.4 báo cáo ĐACN và nhật ký quyết định

Tài liệu này theo dõi phạm vi, quyết định thiết kế, khung 4 tiểu mục và danh sách trích dẫn sơ cấp cho riêng mục `3.2.4` trong Chương 3 của báo cáo HK261-DAGD1 (tab `v1`). Toàn bộ lỗi và phần cần vá ở các mục khác của `v1` được tách riêng sang [v1_patch_notes_for_team.md](../../report/v1_patch_notes_for_team.md) để nhóm tự rà soát.

## 1. Các quyết định đã chốt

| Hạng mục | Quyết định đã chốt | Lý do |
| :--- | :--- | :--- |
| **Phạm vi thực hiện** | Chỉ thiết kế và viết mục `3.2.4` (gồm `3.2.4.1` đến `3.2.4.4`) trên **4 kho dữ liệu cốt lõi** (`Product DB`, `Pricing DB`, `Channel Integration DB`, `Inventory DB`); không viết lặp phần `Sync Engine` (`3.2.5` cũ) hay `Bất biến kho` (`3.2.6` cũ). | Khớp ranh giới tách `Product`, `Pricing` và `Inventory` ở `2.2.6` cùng bài toán ghi đè giá kênh ở `3.2.4.3`; 5 dịch vụ còn lại (`Order DB`, `Identity DB`, `Shop DB`, `Payment DB`, `Notification`) không vẽ bảng chi tiết vì nằm ở luồng đồng bộ đơn, bài toán CRUD chuẩn hoặc nhánh thanh toán và thông báo. |
| **Mức chi tiết lược đồ dữ liệu** | Sử dụng **Lược đồ dữ liệu mức logic (Logical Relational Schema)** tách riêng theo từng dịch vụ (*Per-Service*, ký hiệu Crow's Foot): nêu rõ thực thể, khóa chính (PK), khóa ngoại (FK), khóa duy nhất (UK), tham chiếu logic xuyên dịch vụ và bất biến nghiệp vụ; không dùng thuật ngữ `ERD` để tránh nhầm với mô hình Chen mức khái niệm và không gắn kiểu dữ liệu SQL vật lý lên hình. | Đúng chuẩn giáo trình CSDL tại đại học và thực tiễn microservices: đủ chiều sâu để hội đồng kiểm chứng thiết kế mà không khóa cứng chi tiết triển khai vật lý trước giai đoạn ĐATN. |
| **Chuẩn đánh số trích dẫn và bảng** | Dùng trực tiếp `[1]` đến `[11]` theo đúng thứ tự xuất hiện đầu tiên và `Bảng 1`, `Bảng 2`, ... độc lập trong file (theo quy tắc #11 tại `.agents/rules/academic-report.md`); không dùng mã tạm hay dòng chú thích đánh số lại. | Đồng bộ quy chuẩn IEEE và giảm thao tác sửa văn bản khi người phụ trách ghép báo cáo tổng hợp. |
| **Tách phiếu vá `v1`** | Toàn bộ 9 điểm cần vá trên `v1` (kể cả đề xuất mở rộng `3.2.6` cũ thành `3.2.7`) đặt ở `report/v1_patch_notes_for_team.md`. | Giữ `3.2.4` đúng một trách nhiệm duy nhất, tránh sửa lan sang phần việc của thành viên khác. |

## 2. Khung mục lục mục 3.2.4 (tách Mục đích và Đầu ra)

Tên mục lớn: **`3.2.4. Thiết kế cơ sở dữ liệu mức logic và ánh xạ đa kênh`**

| Số mục | Tên tiểu mục | Mục đích | Đầu ra |
| :--- | :--- | :--- | :--- |
| **`3.2.4.1`** | **Phân quyền sở hữu dữ liệu theo dịch vụ** | Xác định rõ dịch vụ nào làm nguồn chân lý ghi duy nhất theo mẫu *Database-per-Service*, giải thích tiêu chí chọn 4 kho dữ liệu cốt lõi và tránh truy vấn nối chéo giữa dữ liệu mô tả ít đổi với số dư tồn kho biến động mạnh. | Bảng ranh giới 4 kho dữ liệu cốt lõi (`Product DB`, `Pricing DB`, `Channel Integration DB`, `Inventory DB`), lý do MECE giữ 5 dịch vụ còn lại ở mức tham chiếu mã, quy tắc liên kết bằng mã định danh logic (nhất quán tên trường với phần đồng bộ `v1`) và ví dụ đồng thời trên `TSHIRT-BLU-M`. |
| **`3.2.4.2`** | **Thiết kế lược đồ dữ liệu mức logic** | Hiện thực hóa mô hình *SPU, SKU, Channel Listing*, giá ghi đè theo gian hàng, cây danh mục lai (`parent_id` kết hợp `ltree`), sổ đăng ký thuộc tính động `JSONB`, gói bán *Kit/Bundle* và tách biệt sổ cái kho bất biến khỏi số dư khả dụng. | 3 lược đồ quan hệ mức logic tách theo dịch vụ (`Product DB`, `Channel Integration DB`, `Inventory DB`) kèm 4 bảng tóm tắt lược đồ (`Product DB`, `Pricing DB`, `Channel Integration DB`, `Inventory DB`: PK, FK, UK, tham chiếu logic, cột chính, ràng buộc và định hướng phân vùng bảng sổ cái). |
| **`3.2.4.3`** | **Cơ chế ghi đè theo kênh và cổng kiểm tra trước khi đăng bán** | Cụ thể hóa mô hình *Hub-and-Spoke Coexistence* đã chốt ở `2.2.2` và chỉ số độ đầy đủ *Completeness* ở `2.2.6` thành quy tắc cấp trường dữ liệu khi xuất bản hoặc khi hai phía cùng sửa. | Ma trận quy tắc ưu tiên nguồn (*Field-level Survivorship / Channel Override*) cho từng nhóm trường (tên, mô tả, giá gốc, giá kênh, trạng thái duyệt, tồn kho) kèm luồng 5 bước kiểm tra hợp lệ trước khi đăng bán (*Pre-publish Validation Gate*) minh họa trên `TSHIRT-BLU-M`. |
| **`3.2.4.4`** | **Thuật toán biến đổi cấu trúc biến thể và phát hiện trôi danh mục** | Chuyển chiến lược *Tier Flattening* và kiểm soát *Taxonomy Drift* ở `2.2.5` thành quy trình xử lý từng bước có thể kiểm thử được khi triển khai ở giai đoạn ĐATN. | 2 lưu đồ hoặc đặc tả giả mã từng bước: (1) thuật toán `Tier Flattening` (gom SPU 3 tầng thuộc tính thành tối đa 2 tầng `tier_variation` cho Shopee hoặc giữ tối đa 3 tầng `sales_attributes` dưới ngưỡng 100 SKU cho TikTok Shop) kèm ví dụ số liệu cụ thể; (2) thuật toán băm `SHA-256` (`payload_hash`) phát hiện thay đổi cây danh mục/thuộc tính bắt buộc từ API sàn và gắn cờ cảnh báo. |

## 3. Danh sách trích dẫn dự kiến cho mục 3.2.4 (chuẩn IEEE)

| Số | Nguồn trích dẫn sơ cấp | Mục đích sử dụng trong `3.2.4` |
| :--- | :--- | :--- |
| **`[1]`** | C. Richardson, [*Microservices Pattern: Database per Service*](https://microservices.io/patterns/data/database-per-service.html) (microservices.io). | Cơ sở kiến trúc cô lập quyền ghi và không dùng khóa ngoại SQL cứng xuyên dịch vụ ở `3.2.4.1`. |
| **`[2]`** | Shopify, [*Inventory Management Apps*](https://shopify.dev/docs/apps/build/inventory-management-apps) (Shopify Developer Documentation). | Tham chiếu tách `ProductVariant`, `InventoryItem` và `InventoryLevel` theo địa điểm trong `3.2.4.1` và `3.2.4.2`. |
| **`[3]`** | MedusaJS, [*Product Module*](https://docs.medusajs.com/resources/commerce-modules/product) và [*Inventory Module*](https://docs.medusajs.com/resources/commerce-modules/inventory) (Medusa v2 Documentation). | Tham chiếu liên kết bằng mã định danh logic giữa các mô-đun sản phẩm và tồn kho ở `3.2.4.1`. |
| **`[4]`** | PostgreSQL Global Development Group, [*Constraints*](https://www.postgresql.org/docs/current/ddl-constraints.html) (PostgreSQL Documentation). | Cơ sở xác lập khóa duy nhất (`UNIQUE`), ràng buộc toàn vẹn cục bộ và kiểm tra `CHECK` cho bất biến kho trong `3.2.4.2`. |
| **`[5]`** | PostgreSQL Global Development Group, [*Table Partitioning*](https://www.postgresql.org/docs/current/ddl-partitioning.html) (PostgreSQL Documentation). | Cơ sở định hướng phân vùng bảng sổ cái biến động tồn kho chỉ ghi thêm (*Append-Only Ledger*) theo mốc thời gian ở `3.2.4.2`. |
| **`[6]`** | PostgreSQL Global Development Group, [*ltree*](https://www.postgresql.org/docs/current/ltree.html) (PostgreSQL Documentation). | Cơ sở thiết kế cột đường dẫn phân cấp và chỉ mục GiST cho cây danh mục nội bộ trong `3.2.4.2`. |
| **`[7]`** | PostgreSQL Global Development Group, [*JSON Types*](https://www.postgresql.org/docs/current/datatype-json.html) (PostgreSQL Documentation). | Cơ sở thiết kế cột `jsonb` và chỉ mục GIN (`jsonb_path_ops`) cho thuộc tính động trong `3.2.4.2`. |
| **`[8]`** | Akeneo, [*What is a Family*](https://help.akeneo.com/en_US/serenity-your-first-steps-with-akeneo/serenity-what-is-a-family) (Akeneo PIM Documentation). | Tham chiếu thiết kế cổng kiểm tra độ đầy đủ trường bắt buộc theo kênh (*Pre-publish Validation Gate*) ở `3.2.4.3`. |
| **`[9]`** | Shopee Open Platform, [*Product API v2: v2.product.init_tier_variation*](https://open.shopee.com/). | Ràng buộc tối đa 2 tầng `tier_variation`, `model_id` và `model_sku` cho thuật toán `Tier Flattening` ở `3.2.4.4`. |
| **`[10]`** | TikTok Shop Partner Center, [*Product API: Create Product*](https://partner.tiktokshop.com/docv2/page/home). | Ràng buộc tối đa 3 loại `sales_attributes`, trần 100 SKU tại Đông Nam Á và `seller_sku` ở `3.2.4.4`. |
| **`[11]`** | Lazada Open Platform, [*GetCategoryAttributes và CreateProduct*](https://open.lazada.com/). | Ràng buộc thuộc tính `Attributes`, `saleProp` và lược đồ danh mục khi băm `payload_hash` phát hiện *Taxonomy Drift* ở `3.2.4.4`. |

## 4. Điểm kiểm tra trước khi viết bản nháp `report/sec3_2_4_draft.md`

- [x] Người dùng duyệt khung 4 tiểu mục và 11 nguồn trích dẫn ở trên.
- [x] Kiểm tra lại tên bảng và trường trong `3.2.4.2` đảm bảo nhất quán thuật ngữ với [sec2_2_final.md](../../report/sec2_2_final.md) và thiết kế đồng bộ `v1` (`workspace_id`, `shop_id`, `spu_id`, `master_sku_id`, `warehouse_id`, `order_id`, `correlation_id`, `event_id`, `outbox_events`, `webhook_events`, `sync_logs`, `is_broken`, `inventory_balances`, `inventory_ledger`, `model_id`, `sku_id`, `SkuId`, `payload_hash`).
- [x] Soạn `report/sec3_2_4_draft.md` tuân thủ toàn bộ 11 quy tắc trong `.agents/rules/academic-report.md` (không em-dash, đánh số `[1]`–`[11]` và `Bảng 1`–`Bảng 6` ngay từ đầu), vượt kiểm chứng 4 tầng (`53/53 passed`), xuất 3 hình `mono-print` Crow's Foot `@2x` và khóa chuẩn tại [sec3_2_4_final.md](../../report/sec3_2_4_final.md).

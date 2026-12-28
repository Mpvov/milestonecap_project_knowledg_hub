---
title: "Khung mục 2.2 Báo cáo ĐACN & Nhật ký quyết định (Dữ liệu gốc & Sản phẩm)"
summary: "Lưu toàn bộ quyết định đã chốt, 3 nguyên tắc biên tập, khung 6 tiểu mục 2.2 (tách Mục đích & Đầu ra), 11 nguồn trích dẫn chuẩn và ràng buộc mã 3 sàn cho mục 2.2.3."
owner: Nguyễn Miên Phú
status: draft
updated: 2026-12-20
---

# Khung mục 2.2 báo cáo ĐACN và nhật ký quyết định

Tài liệu này là bảng theo dõi duy nhất của Bước 1 cho mục `2.2` trong [Báo cáo HK261-DAGD1 (tab v1)](https://docs.google.com/document/d/1K2xoFueZUnIVeFEe2CDUZrP9cCZ8EOhwO2pOjpmhxAY/edit?tab=t.0), khóa chặt mọi quyết định, nguyên tắc biên tập, khung 6 tiểu mục, 11 nguồn trích dẫn sơ cấp và tư liệu kỹ thuật cho `2.2.3` trước khi viết bản nháp hoàn chỉnh ở Bước 2.

## 1. Các quyết định đã chốt

| Hạng mục | Quyết định đã chốt | Lý do |
| :--- | :--- | :--- |
| **Lộ trình làm bài** | Chọn Phương án 2: viết thẳng mục `2.2` trước để kiểm soát và cải thiện, không viết thêm 4 file trung gian Chặng 2–5 trong [PHASE1_MASTER_DATA_SKU_INVENTORY_RESEARCH_PLAN.md](./PHASE1_MASTER_DATA_SKU_INVENTORY_RESEARCH_PLAN.md); các phần Chương 3 và vá `2.3` làm sau khi duyệt `2.2`. | Sát hạn nộp báo cáo ĐACN (trước 21/12/2026), tránh lặp công đôi việc trong khi nguyên liệu lõi đã có sẵn trong repo. |
| **Tách hay gộp với mục Đồng bộ (`2.2` cũ)** | **Tách riêng** thành 2 mục ở Chương 2: chèn mục mới làm `2.2`, đẩy Đồng bộ dữ liệu cũ thành `2.3` và Xác thực thành `2.4`. | Tránh tạo siêu mục dài gấp 3 lần các mục khác và tránh trộn lẫn hai bản chất *Data Modeling/MDM* với *Distributed Sync*. |
| **Tên mục `2.2`** | `Nghiên cứu quản lý dữ liệu gốc và mô hình hóa sản phẩm` | Thuần Việt, khớp nhịp đặt tên `2.1`–`2.3` của `v1`; bao trọn MDM và SPU/SKU (mở ngoặc *Master Data*, *SPU/SKU* trong đoạn dẫn). |
| **Phân bổ nội dung chồng lấn từ Chặng 1** | Với [PHASE1_STAGE1_OMNICHANNEL_PROBLEMS.md](./PHASE1_STAGE1_OMNICHANNEL_PROBLEMS.md): đẩy số liệu chế tài NFR Shopee, SFCR TikTok Shop và thiệt hại nhặt hàng lên Chương 1; giữ nhóm vấn đề dữ liệu (`Vấn đề 1, 2, 3, 5, 6`) ở đầu `2.2`; bàn giao phần truyền tin của `Vấn đề 4` sang `2.3`; không viết lại Webhook/Polling đã có. | Đúng ranh giới MECE và dùng dẫn chứng chế tài làm nền chung cho cả dữ liệu lẫn đồng bộ. |
| **Bằng chứng bổ sung cho mục `2.2.3`** | Đưa bảng ràng buộc mã API chính thức của 3 sàn (Platform ID, Seller SKU, độ dài, duy nhất, ký tự cấm, mã lỗi) cùng ví dụ ánh xạ 1–N rút gọn cho `TSHIRT-BLU-M`; không đưa ID chụp từ shop thật. | Khớp phạm vi khảo sát tài liệu API công khai ở `2.1.1` và chứng minh trực quan vì sao không thể ép 1 mã SKU chung mọi sàn. |
| **Chuẩn trình bày lập luận** | Mọi khái niệm, thiết kế hoặc lập luận kỹ thuật phải kèm ít nhất một ví dụ cụ thể có số liệu hoặc tình huống thực tế. | Giúp người đọc và hội đồng hình dung ngay cơ chế mà không phải suy diễn trừu tượng. |

## 2. Các nguyên tắc khóa chặt khi biên tập

1. **Nguồn sơ cấp chuẩn học thuật:** Không dùng mã nội bộ `FT-xxx`, văn phong SOP hay trích trực tiếp blog OmniOrders; chỉ dùng chuẩn quốc tế, tài liệu kỹ thuật chính thức và API docs gốc của sàn.
2. **Đúng chuỗi nhân–quả độc lập và nhịp học thuật:** Giữ văn phong học thuật và 3 nhịp cho mỗi tiểu mục (*tình huống thực tế → so sánh phương án → chốt lựa chọn và đánh đổi*), tự chủ cấu trúc logic độc lập; gom toàn bộ giới hạn cần kiểm chứng ở Giai đoạn 2 về một chỗ duy nhất ở cuối `2.2.6`; mọi điểm hở hoặc lệch tông của `v1` gắn nhãn `[Đề xuất sửa v1]`.
3. **Ranh giới sạch với mục Đồng bộ (`2.3`):** `2.2` chỉ xử lý dữ liệu gốc, thực thể sản phẩm, lưu trữ động và lớp ánh xạ sàn; không viết lặp Webhook/Polling, Outbox, Event Coalescing, Rate Limiting hay Retry/DLX.
4. **Cấm dùng dấu gạch ngang dài (`—`, em-dash):** Thay hoàn toàn bằng dấu phẩy `,`, dấu hai chấm `:`, ngoặc đơn `(...)` hoặc tách câu `.` trong toàn bộ văn bản báo cáo.

*(Toàn bộ quy tắc biên tập chi tiết đúc kết từ `2.2.1`–`2.2.2` được tự động nạp qua `.agents/rules/academic-report.md` khi làm việc trong `report/`.)*

## 3. Khung mục lục mục 2.2 (tách Mục đích và Đầu ra)

Tên mục lớn: **`2.2. Nghiên cứu quản lý dữ liệu gốc và mô hình hóa sản phẩm`**

| Số mục | Tên tiểu mục | Mục đích | Đầu ra |
| :--- | :--- | :--- | :--- |
| **`2.2.1`** | **Bài toán và ranh giới ba lớp dữ liệu** | Làm rõ bản chất nhập liệu lặp, lệch nội dung và phân mảnh dữ liệu khi bán đa kênh; tách biệt miền dữ liệu ít đổi với miền dữ liệu biến động theo kênh và giao dịch *(chưa chọn công nghệ)*. | Bảng phân tách 3 lớp dữ liệu (*Dữ liệu chủ, Dữ liệu kênh, Dữ liệu giao dịch*) kèm tần suất biến động và ranh giới sở hữu; bộ yêu cầu thiết kế đầu vào cho `2.2.2`–`2.2.5`. |
| **`2.2.2`** | **Kiến trúc quản trị dữ liệu gốc** | Xác định nơi lưu nguồn chân lý duy nhất (*Golden Record*) và cách cho phép tùy biến theo gian hàng (tiêu đề, mô tả, giá) mà không làm hỏng dữ liệu dùng chung. | Bảng so sánh 4 phong cách MDM theo DAMA-DMBOK (*Registry, Consolidation, Coexistence, Centralized Hub*); chốt **Hub-and-Spoke Coexistence** (Golden Record + Channel Override theo trường, khớp `F32`) kèm phân tích đánh đổi. |
| **`2.2.3`** | **Mô hình hóa thực thể sản phẩm, định danh và gói bán** | Chặn loạn mã hàng, nhặt nhầm kho và lỗi trộn tồn kho gói combo vào hàng lẻ; phân tách thực thể khái niệm, đơn vị lưu kho, mã toàn cầu và bản đăng bán. | Mô hình 3 thực thể (*SPU – SKU – Channel Listing*) và 3 lớp định danh (*SKU nội bộ, GTIN, Barcode*); bảng so sánh *ép 1 SKU chung mọi sàn* vs *ánh xạ 1–N Master SKU ↔ Channel SKU*, bảng đối chiếu ràng buộc mã API 3 sàn (Platform ID vs Seller SKU) và ví dụ ánh xạ 1–N cho `TSHIRT-BLU-M`; chốt ánh xạ 1–N, mã bất biến, xóa mềm và tách *Physical Kit* với *Virtual Bundle (BOM)*. |
| **`2.2.4`** | **Mô hình lưu trữ cây danh mục và thuộc tính động** | Giải bài toán lưu cây danh mục đa cấp và thuộc tính thay đổi mạnh theo từng ngành hàng mà không phải sửa lược đồ bảng hay suy giảm tốc độ truy vấn. | So sánh 3 mô hình cây (*Adjacency List, Closure Table, Materialized Path / `ltree`*) → chốt **Hybrid `parent_id` + `ltree`** (`is_leaf`); bảng so sánh 4 mô hình thuộc tính (*Fixed Columns, EAV, NoSQL thuần, Hybrid Relational + `JSONB`*) → chốt **Hybrid Relational + `JSONB`** kèm sổ đăng ký tách *thuộc tính mô tả* với *thuộc tính sinh biến thể* (khớp `F10`, `F11`). |
| **`2.2.5`** | **Lớp ánh xạ bất đồng cấu trúc sàn và kiểm soát biến động danh mục** | Xử lý trực tiếp sự không tương thích cấu trúc biến thể giữa 3 sàn đã khảo sát ở `2.1` và rủi ro sàn tự thay đổi cây danh mục/thuộc tính bắt buộc theo thời gian (*Taxonomy Drift*). | Bảng đối chiếu ràng buộc cấu trúc 3 sàn (Shopee ≤ 2 tầng `tier_variation`; TikTok Shop ≤ 3 tầng `sales_attributes`, trần 100 SKU ở SEA; Lazada `Attributes` vs `saleProp`); chốt chiến lược **Tier Flattening** tại bộ kết nối (giữ nguyên SPU/SKU nội bộ), cơ chế phát hiện *Taxonomy Drift* qua `payload_hash` (khớp `F09`) và 5 nhóm lỗi kiểm toán catalog. |
| **`2.2.6`** | **Đối chiếu mô hình dữ liệu thương mại và ranh giới với cơ chế đồng bộ** | Kiểm chứng chéo các quyết định từ `2.2.1`–`2.2.5` qua các hệ thống chuẩn ngành và vạch đường bàn giao rõ ràng sang cơ chế đồng bộ phân tán ở `2.3`. | Bảng đối chiếu 4 mô hình thương mại (*Shopify, Medusa v2, Saleor, Akeneo PIM*) → chốt tổ hợp kế thừa (tách `Product – Pricing – Inventory`, phân loại thuộc tính theo ProductType, *Channel Completeness Gate*); phát biểu ranh giới bàn giao sang `2.3` và danh sách điểm cần xác minh ở Giai đoạn 2. |

## 4. Danh sách tài liệu trích dẫn chuẩn cho mục 2.2

Các mã `[M1]`–`[M12]` là mã tạm (một nguồn ứng đúng một mã theo chuẩn `v1`); khi ghép vào báo cáo chính sẽ đánh số lại liên tục sau `[31]`.

| Mã | Tên tài liệu, tác giả/tổ chức & liên kết gốc | Phần trích dẫn cụ thể | Mục đích trích dẫn & tiểu mục dùng |
| :---: | :--- | :--- | :--- |
| **`[M1]`** | **DAMA International (2017)**, *DAMA-DMBOK: Data Management Body of Knowledge (2nd Ed.)* — [dama.org](https://dama.org/learning-resources/dama-data-management-body-of-knowledge-dmbok/) | Chương *Reference and Master Data Management*: phân loại dữ liệu chủ/tham chiếu/giao dịch, khái niệm *Golden Record* và 4 phong cách kiến trúc MDM (*Registry, Consolidation, Coexistence, Centralized Hub*). | Làm cơ sở lý thuyết cho phân tách 3 lớp dữ liệu ở **`2.2.1`** và bảng chọn **Coexistence** ở **`2.2.2`**. |
| **`[M2]`** | **GS1**, *GS1 General Specifications* & *GTIN Management Standard* — [gs1.org/genspecs](https://www.gs1.org/genspecs), [gs1.org/standards/gtin-management-standard](https://www.gs1.org/standards/gtin-management-standard) | Cấu trúc GTIN (8, 12, 13, 14 chữ số), phân tách mã định danh với ký hiệu mã vạch (1D/2D) và quy tắc cấp mới / không tái sử dụng mã thương phẩm. | Chứng minh tách biệt **SKU nội bộ vs GTIN vs Barcode** và quy tắc bất biến/cấm tái dùng mã ở **`2.2.3`**. |
| **`[M3]`** | **PostgreSQL Global Development Group**, *PostgreSQL Documentation: `ltree`* — [postgresql.org/docs/current/ltree.html](https://www.postgresql.org/docs/current/ltree.html) | Kiểu dữ liệu chuỗi nhãn phân cấp `ltree`, toán tử chứa `<@` và chỉ mục GiST/B-tree cho truy vấn cây phân cấp. | Làm căn cứ kỹ thuật chốt mô hình cây **Hybrid `parent_id` + `ltree`** ở **`2.2.4`**. |
| **`[M4]`** | **PostgreSQL Global Development Group**, *PostgreSQL Documentation: JSON Types* — [postgresql.org/docs/current/datatype-json.html](https://www.postgresql.org/docs/current/datatype-json.html) | Kiểu lưu trữ nhị phân `jsonb` và chỉ mục GIN (`jsonb_ops`, `jsonb_path_ops`) cho dữ liệu bán cấu trúc. | Làm căn cứ kỹ thuật so sánh và chốt **Hybrid Relational + `JSONB`** thay cho Fixed Columns/EAV ở **`2.2.4`**. |
| **`[M5]`** | **Shopee Open Platform**, *Product API v2: `v2.product.init_tier_variation`* — [open.shopee.com](https://open.shopee.com/) | Quy định cấu trúc `tier_variation` hỗ trợ tối đa **2 tầng phân loại**, ràng buộc `model_sku` (≤ 100 ký tự) và ánh xạ tổ hợp biến thể về `model_id`. | Làm căn cứ ràng buộc mã SKU ở **`2.2.3`** và bài toán **Tier Flattening** ở **`2.2.5`**. |
| **`[M6]`** | **TikTok Shop Partner Center**, *Product API: Create Product (`sales_attributes`)* — [partner.tiktokshop.com](https://partner.tiktokshop.com/docv2/page/home) | Quy định tối đa **3 loại `sales_attributes`**, bắt buộc đồng nhất tập thuộc tính giữa mọi SKU cùng sản phẩm, ràng buộc `seller_sku` (≤ 50 ký tự) và giới hạn **100 SKU/sản phẩm** tại SEA. | Làm căn cứ ràng buộc mã SKU ở **`2.2.3`** và đối chiếu biến thể ở **`2.2.5`**. |
| **`[M7]`** | **Lazada Open Platform**, *`GetCategoryAttributes` (`/category/attributes/get`) & `CreateProduct` (`/product/create`)* — [open.lazada.com](https://open.lazada.com/) | Cơ chế tách `Attributes` khỏi `saleProp`, ràng buộc duy nhất/ký tự cấm của `SellerSku` (`4126`) và mã lỗi kiểm định lệch lược đồ (`4143`, `4144`). | Làm căn cứ ràng buộc mã SKU ở **`2.2.3`**, đối chiếu 3 sàn và **Taxonomy Drift** ở **`2.2.5`**. |
| **`[M8]`** | **Shopify Developer Docs**, *Inventory Management Apps* — [shopify.dev/docs/apps/build/inventory-management-apps](https://shopify.dev/docs/apps/build/inventory-management-apps) | Mô hình tách `ProductVariant → InventoryItem → InventoryLevel` theo địa điểm kho và tách các trạng thái tồn kho. | Kiểm chứng chéo quyết định tách siêu dữ liệu sản phẩm khỏi bảng biến động tồn kho ở **`2.2.6`**. |
| **`[M9]`** | **MedusaJS Docs**, *Product Module & Inventory Module* — [docs.medusajs.com/resources/commerce-modules/product](https://docs.medusajs.com/resources/commerce-modules/product) | Kiến trúc *Module-isolated*: tách độc lập `Product`, `Pricing`, `Inventory`, liên kết qua định danh thay vì khóa ngoại cứng xuyên module. | Kiểm chứng chéo ranh giới dịch vụ `Product – Pricing – Inventory` ở **`2.2.6`**. |
| **`[M10]`** | **Saleor Docs**, *Product Types & Attributes* — [docs.saleor.io](https://docs.saleor.io/) | Phân biệt `Product Attributes` (thuộc tính mô tả dùng chung mọi biến thể) và `Variant Attributes` (`Variant Selection` sinh biến thể). | Làm căn cứ tách vai trò thuộc tính ở **`2.2.4`** và đối chiếu mô hình thương mại ở **`2.2.6`**. |
| **`[M11]`** | **Akeneo PIM Docs**, *What is a Family* — [help.akeneo.com](https://help.akeneo.com/en_US/serenity-your-first-steps-with-akeneo/serenity-what-is-a-family) | Khái niệm `Family` (bộ thuộc tính bắt buộc theo danh mục) và chỉ số độ đầy đủ dữ liệu `Completeness` theo từng kênh bán. | Làm căn cứ cho cổng kiểm tra đủ trường trước khi đăng bán (*Channel Completeness Gate*) ở **`2.2.5`–`2.2.6`**. |
| **`[M12]`** | **Bill Karwin (2010)**, *SQL Antipatterns: Avoiding the Pitfalls of Database Programming*, The Pragmatic Bookshelf — [pragprog.com](https://pragprog.com/titles/bksqla/sql-antipatterns/) | Chương *Naive Trees* (so sánh Adjacency List, Closure Table, Path Enumeration) và chương *Entity-Attribute-Value* (nhược điểm phép nối và toàn vẹn kiểu của EAV). | Làm cơ sở học thuật cho bảng so sánh 3 mô hình lưu cây và đánh giá nhược điểm EAV ở **`2.2.4`**. |

## 5. Tư liệu đã chốt cho mục 2.2.3: ràng buộc mã 3 sàn và ví dụ ánh xạ 1–N

### 5.1. Hai lớp mã định danh trên mỗi sàn

| Sàn | Platform ID (mã do sàn tự sinh, khóa cứng) | Seller-defined SKU (mã chữ người bán tự đặt) | Ràng buộc và mã lỗi tiêu biểu |
| :--- | :--- | :--- | :--- |
| **Shopee** | `item_id` (cha) + `model_id` (con; `0` nếu không phân loại) | `model_sku` | Tối đa **100 ký tự**; vượt giới hạn trả lỗi `product.error_input_sku_length`. |
| **TikTok Shop** | `product_id` (cha) + `sku_id` (con) | `seller_sku` | Tối đa **50 ký tự** (vượt báo lỗi `12052054`), được phép để trống. |
| **Lazada** | `ItemId` (cha) + `SkuId` (con) | `SellerSku` | Bắt buộc duy nhất toàn gian hàng (trùng báo lỗi `4126 SellerSku repeat`); cấm các ký tự `" * ^ ~ < > / \` và dấu gạch đứng. |

### 5.2. Ba tình huống gãy nếu ép một chuỗi SKU chung cho mọi sàn

1. **Bán một mặt hàng ở nhiều bài đăng (Multi-listing):** Kho có **10 chiếc** `TSHIRT-BLU-M`. Trên Lazada, shop tạo Bài 1 (bán thường) với `SellerSku = TSHIRT-BLU-M` và Bài 2 (livestream) cũng gõ `TSHIRT-BLU-M` → Lazada chặn với lỗi **`4126 SellerSku repeat`**, buộc phải đổi sang `TSHIRT-BLU-M-LIVE`.
2. **Lệch giới hạn độ dài và ký tự cấm:** Mã `AO-THUN-COTTON-250G/XANH-DUONG/SIZE-M-BAN-CHUAN2026A` dài **52 ký tự** và chứa dấu `/`. Shopee chấp nhận (≤ 100 ký tự), TikTok Shop từ chối với lỗi **`12052054`** (> 50 ký tự), Lazada từ chối vì chứa dấu `/`.
3. **Gian hàng cũ nhập lệch hoặc bỏ trống:** Bài đăng TikTok Shop tạo trước khi tích hợp để trống `seller_sku` hoặc gõ `TSHIRT_BLUE_M` (dấu `_` thay vì `-`). Khi phát sinh đơn, webhook không khớp chuỗi `TSHIRT-BLU-M` nên hệ thống không trừ được tồn kho.

### 5.3. Ví dụ ánh xạ 1–N cho `TSHIRT-BLU-M` (tồn kho 10 → 9)

Hệ thống giữ một **Master SKU** nội bộ là `TSHIRT-BLU-M` (tồn kho **10**) và liên kết với **5 bản ghi** trong bảng ánh xạ `channel_sku_mappings`:

| Master SKU (nội bộ) | Sàn | Platform ID (khóa cứng) | Seller SKU trên sàn (có thể lệch/trống) | Mục đích bài đăng |
| :--- | :--- | :--- | :--- | :--- |
| `TSHIRT-BLU-M` | Shopee | `model_id = 2001` | `TSHIRT-BLU-M` | Bài bán thường |
| `TSHIRT-BLU-M` | Shopee | `model_id = 2099` | `TSHIRT-BLU-M-SALE` | Bài chạy Flash Sale |
| `TSHIRT-BLU-M` | TikTok Shop | `sku_id = 9901` | *(trống hoặc `TSHIRT_BLUE_M`)* | Shop cũ đã đăng sẵn |
| `TSHIRT-BLU-M` | Lazada | `SkuId = 880101` | `TSHIRT-BLU-M` | Bài bán thường |
| `TSHIRT-BLU-M` | Lazada | `SkuId = 885501` | `TSHIRT-BLU-M-LIVE` | Bài chạy Livestream |

Khi khách đặt **1 chiếc** ở Bài 2 Lazada (`SkuId = 885501`, `SellerSku = TSHIRT-BLU-M-LIVE`), hệ thống không dò bằng chuỗi chữ mà tra khóa cứng `SkuId = 885501` → suy ra `Master SKU = TSHIRT-BLU-M` → trừ tồn từ **10 → 9** → quét ngược 5 dòng ánh xạ để đẩy tồn mới **= 9** lên cả 2 bài Shopee, 1 bài TikTok Shop và 2 bài Lazada.

## 6. Năm điểm yếu của bản v1 cần theo dõi (`[Đề xuất sửa v1]`)

- **Đứt gãy dữ liệu:** `2.2` cũ và `3.2.5` dùng `master_sku_id`, `outbox_events`, `version`, nhưng cả bài chưa có phần thiết kế mô hình dữ liệu/ERD định nghĩa chúng.
- **Lệch giọng văn trong Chương 2:** `2.2.4` và `2.2.6` dùng văn nói kỹ thuật (*"đơn nổ cùng lúc"*, *"gói cloud miễn phí"*), khác giọng học thuật chặt của `2.1` và `2.3`.
- **Chưa khớp hoàn toàn thiết kế Sync Engine đã duyệt ngày 05/12/2026 tại [ARCHITECTURE.md](../ARCHITECTURE.md):** `v1` chỉ nhắc Redis cho Token Bucket (`3.2.5.6`), chưa nêu rõ Redis Lua + Fallback PostgreSQL hay Anti-Echo Loop; mục `3.2.2` ghi cứng tên stack (`React`, `Kong`) so với lưu ý stack dự kiến.
- **Còn ghi chú nháp chưa xử lý:** Ba dòng ghi chú tự hỏi của tác giả vẫn còn nguyên trong `1.2.2`, `1.2.3` và `1.2.5`.
- **Lỗi bố cục kỹ thuật:** Mục `3.2.13` trùng nguyên văn `3.2.6`; nhảy số mất `3.1.2`; mục `4.2` đang để `"Coming soon…"`.

## 7. Checklist theo dõi tiến độ mục 2.2

- [x] Bước 1: Chốt quyết định, các nguyên tắc biên tập, khung 6 tiểu mục (`Mục đích` | `Đầu ra`), 11 nguồn trích dẫn và tư liệu mã 3 sàn cho `2.2.3`.
- [x] Bước 2a: Hoàn tất và đồng bộ `2.2.1` và `2.2.2` vào `report/sec2_2_final.md` (đã khóa SHA-256 + `ReadOnly` và lưu quy tắc vào `.agents/rules/academic-report.md`).
- [x] Bước 2b: Viết và duyệt xong `2.2.3`–`2.2.6` trên `report/sec2_2_draft.md`.
- [x] Bước 3a: Chốt toàn bộ mục `2.2` (`2.2.1`–`2.2.6`) vào `report/sec2_2_final.md` và khóa lại SHA-256 + `ReadOnly`.
- [ ] Bước 3b: Chuyển sang Chương 3 (`3.2.4`, `3.2.6`), đánh số lại `[M1]`–`[M12]` và xử lý các điểm `[Đề xuất sửa v1]`.

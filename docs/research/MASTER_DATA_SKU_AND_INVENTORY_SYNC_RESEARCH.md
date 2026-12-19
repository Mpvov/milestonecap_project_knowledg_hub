---
title: "Quản lý Master Data, Mô hình hóa SPU/SKU & Đồng bộ Tồn kho"
summary: "Đúc kết chuẩn quản trị SKU (OmniOrders), đánh giá các framework MDM/PIM–OMS–ATP, thiết kế schema PostgreSQL Hybrid Relational–JSONB, ánh xạ đa sàn (Shopee/TikTok Shop/Lazada) và cơ chế đồng bộ tồn kho chống overselling cho Omnichannel."
owner: Nguyễn Miên Phú
status: draft
updated: 2026-12-16
---

# Quản lý Master Data, mô hình hóa SPU/SKU và đồng bộ tồn kho Omnichannel

## 1. Đúc kết từ chuẩn vận hành OmniOrders & Khoảng trống kỹ thuật cần bù đắp

Theo tổng hợp số liệu ngành trong tài liệu tham khảo của OmniOrders, sai sót nhặt hàng khiến mỗi kho hàng mất trung bình \$390,000/năm, với tỷ lệ lỗi 1%–3% (tốn \$22–\$75 cho mỗi đơn xử lý sai), trong khi hàng tồn chết kéo chi phí lưu kho lên 20%–30% giá trị hàng hóa mỗi năm theo chuẩn APICS. Quản trị SKU chặt chẽ giúp Omnichannel chặn đứng thất thoát từ gốc trước khi đẩy dữ liệu sang Shopee, TikTok Shop và Lazada.

### 1.1. 5 trụ cột thực hành từ OmniOrders và ánh xạ vào Backlog Omnichannel

Dưới đây là 5 chuẩn vận hành cốt lõi rút ra từ hướng dẫn của OmniOrders và cách chuyển hóa thành tính năng phần mềm trong [Product_Backlog.md](../context/Product_Backlog.md).

| Trụ cột thực hành (OmniOrders) | Quy chuẩn vận hành chi tiết | Áp dụng vào Omnichannel (`FT-xxx`) |
| :--- | :--- | :--- |
| **1. Phân tách 3 lớp định danh** | **SKU** là mã nội bộ tự quy ước; **UPC / EAN13** là mã toàn cầu do GS1 cấp để niêm yết sàn và quét bán lẻ; **Barcode** là hình ảnh 1D/2D mã hóa SKU hoặc GTIN. | Tách trường `sku_code` nội bộ và `gtin_barcode` trên từng biến thể (`FT-018`, `FT-020`). |
| **2. Quy ước đặt tên phân cấp** | Cấu trúc `[Category]-[Attr1]-[Attr2]-[Variant]` (ví dụ `TSHIRT-BLU-M`), dài 8–16 ký tự, chỉ dùng chữ hoa `A-Z`, số `0-9` và dấu `-`, không bắt đầu bằng `0`, cấm nhúng giá/mã NCC, cấm tái dùng mã cũ. | Tự động hóa bằng bộ sinh mã theo tiền tố (`FT-078`) và bộ kiểm định regex trước khi lưu (`FT-022`). |
| **3. Quản trị danh mục & Audit** | Giới hạn người được tạo SKU, duyệt trước khi mở bán, ngừng bán chỉ đánh dấu `INACTIVE`/`ARCHIVED` (không xóa vật lý), kiểm toán hàng quý để bắt 5 bệnh danh mục (*Duplicate, Orphan, Naming Violation, Attribute Mismatch, Channel Sync Gap*). | Phân quyền RBAC (`FT-083`), xóa mềm giữ lịch sử (`FT-019`) và đối soát tự động (`FT-036`, `FT-043`, `FT-075`). |
| **4. Master SKU ↔ Channel SKU** | Duy trì 1 Master SKU làm nguồn chuẩn, ánh xạ sang định danh riêng của từng sàn thay vì ép mọi sàn dùng chung một mã; kết hợp đồng bộ thời gian thực và tồn đệm để tránh bán âm chiếc cuối. | Tách bảng ánh xạ `channel_sku_mappings` (`FT-038`), cấu hình tồn đệm kênh (`FT-034`) và đẩy tồn real-time (`FT-035`). |
| **5. Kiểm soát phình đại & ABC** | Áp dụng quy luật Pareto (20% SKU tạo 70%–80% doanh thu) chia nhóm vận tốc **A** (top 15%–20%), **B** (60%–65%), **C** (bottom 15%–20%); rà soát định kỳ nhóm C (< 10 sản phẩm/90 ngày, hoàn > 10%) để giữ, gộp biến thể, xả kho hoặc ngừng bán. | Báo cáo vận tốc bán và trạng thái sản phẩm đa kênh (`FT-072`, module BI Analytics). |

### 1.2. 5 khoảng trống kỹ thuật bài viết chưa giải quyết

Bài viết của OmniOrders dừng ở mức quy trình vận hành cho đội ngũ bán hàng (SOP), chưa cung cấp thiết kế hệ thống cho một nền tảng đa sàn như Omnichannel ở 5 điểm sau:

1. **Chưa có mô hình dữ liệu Master Data chuẩn hóa:** Thiếu thiết kế lưu trữ cây danh mục đa cấp (`Category Tree`), thương hiệu (`Brand`) và thuộc tính động theo ngành hàng (`FT-008`..`FT-013`, `FT-021`).
2. **Chưa xử lý xung đột biến thể giữa các sàn Đông Nam Á:** Shopee chỉ hỗ trợ tối đa 2 tầng phân loại, TikTok Shop hỗ trợ 3 tầng và giới hạn 100 SKU/sản phẩm tại Việt Nam, trong khi Lazada tách riêng `Attributes` mô tả và `saleProp` biến thể.
3. **Chưa có công thức ATP đa kho và Virtual Bundle (BOM):** Không tính được tồn kho khả dụng khi sản phẩm bán theo combo/set quà từ nhiều SKU thành phần hoặc xuất từ nhiều chi nhánh kho (`FT-032`, `FT-033`).
4. **Chưa giải quyết Race Condition và khóa tồn khuyến mãi:** Khi 2 sàn cùng chốt chiếc cuối cùng trong vài mili-giây, hoặc khi Shopee khóa `total_reserved_stock` cho Flash Sale khiến API cập nhật tồn bị từ chối.
5. **Chưa có cơ chế chống vòng lặp đồng bộ và chịu lỗi mạng:** Thiếu cơ chế chặn **Sync Echo Loop** khi đồng bộ hai chiều, thiếu Retry Backoff khi gặp `HTTP 429` và đối soát bù sai lệch (`FT-048`..`FT-053`).

---

## 2. Hệ khung lý thuyết & Framework kiến trúc khuyến nghị cho Omnichannel

Để đáp ứng đầy đủ nhiệm vụ `TK-005` và `TK-006`, Omnichannel không nên tự phát minh quy trình từ đầu mà kết hợp **Bộ 3 Framework chuẩn công nghiệp** gắn thẳng vào ranh giới 9 Domain Services trong [ARCHITECTURE.md](../ARCHITECTURE.md).

```mermaid
flowchart TB
    subgraph L1["Tầng 1: Quản trị Master Data (DAMA-DMBOK v2 + GS1)"]
        MDM["Hub-and-Spoke Coexistence MDM\nGolden Record + Channel Override"]
        GS1["GS1 Identification\nGTIN / EAN13 + Hierarchical SKU"]
    end

    subgraph L2["Tầng 2: Mô hình Thương mại (MACH Composable PIM–OMS)"]
        PROD["Product Service (Product DB)\nSPU, SKU, Category ltree, JSONB Attrs"]
        PRICE["Pricing Service (Pricing DB)\nBase Price, Channel Rules, Price Schedule"]
        MKT["Channel Integration Service\nTaxonomy Adapter & Tier Flattening"]
    end

    subgraph L3["Tầng 3: Tồn kho & Đồng bộ (APICS ATP + Queue-First Sync)"]
        INV["Inventory Service (Inventory DB)\nAppend-Only Ledger + inventory_balances"]
        SYNC["Sync Engine (Redis Lua + RabbitMQ)\nOutbox, Debounce, Rate Limiter, Reconciliation"]
    end

    MDM --> PROD
    GS1 --> PROD
    PROD --> PRICE
    PROD --> MKT
    PROD --> INV
    INV --> SYNC
    SYNC --> MKT
```

### 2.1. Tầng 1 — DAMA-DMBOK v2 MDM & Chuẩn định danh GS1

Trong 4 phong cách kiến trúc MDM của DAMA-DMBOK (*Registry*, *Consolidation*, *Coexistence*, *Centralized Transaction Hub*), Omnichannel chọn mô hình **Hub-and-Spoke Coexistence (Coexistence với Centralized Authoring)**. `Product Service` nắm giữ *Golden Record* trung tâm, nhưng bảng ánh xạ kênh cho phép lưu lớp **Channel Override** (`FT-042`) và cấu hình nguồn ưu tiên theo từng nhóm trường (`FT-043`, `FT-079`). Cách này giúp chủ shop tùy biến tiêu đề SEO hoặc giá riêng cho TikTok Shop mà không làm bẩn dữ liệu gốc dùng chung cho Website và POS.

### 2.2. Tầng 2 — Tham chiếu các Framework Thương mại (MACH / Composable Commerce)

Bảng dưới đây đối chiếu 4 framework/hệ thống mã nguồn mở và chuẩn công nghiệp tiêu biểu để rút ra mô hình dữ liệu tối ưu cho Omnichannel.

| Framework / Nền tảng | Mô hình hóa Sản phẩm & Tồn kho | Điểm mạnh kế thừa cho Omnichannel | Điểm không phù hợp trực tiếp |
| :--- | :--- | :--- | :--- |
| **Shopify Data Model** | Tách 4 lớp: `Product` → `ProductVariant` → `InventoryItem` → `InventoryLevel` (theo Location). | Cô lập hoàn toàn metadata sản phẩm khỏi bảng biến động tồn kho, tránh khóa hàng (row lock) khi bán hàng tốc độ cao. | Không có lớp cây danh mục & thuộc tính bắt buộc đa sàn phức tạp như Shopee/TikTok. |
| **Medusa v2 (Modular Commerce)** | Kiến trúc *Module-isolated*: tách riêng `Product Module`, `Pricing Module`, `Inventory Module`, liên kết qua `Remote Link` thay vì khóa ngoại cứng. | Khớp 1-1 với kiến trúc **Database-per-Service** của Omnichannel (`Product DB`, `Pricing DB`, `Inventory DB`). | Thiết kế cho headless storefront đơn lẻ, thiếu cơ chế ánh xạ taxonomy và rate limit sàn TMĐT. |
| **Saleor (GraphQL Headless)** | `ProductType` định nghĩa tập thuộc tính bắt buộc (Product Attributes vs Variant Attributes), phân biệt rõ thuộc tính mô tả và thuộc tính sinh biến thể. | Trực tiếp giải quyết bài toán `FT-011` (phân loại attribute mô tả vs sinh biến thể theo ngành hàng). | Mô hình EAV quan hệ nhiều bảng join nặng khi filter trên catalog lớn. |
| **Akeneo PIM (Enterprise)** | Quản trị `Family` (bộ thuộc tính theo danh mục), `Completeness` (tỷ lệ điền đủ trường trước khi đăng) và `Channel Scoping`. | Rất mạnh cho `FT-022` (validate đủ trường bắt buộc của từng sàn trước khi đẩy lên). | Quá nặng về hạ tầng (Elasticsearch/MySQL riêng), không xử lý real-time ATP hay OMS. |

**Kết luận thiết kế tầng 2:** Omnichannel áp dụng ranh giới module của **Medusa v2 / Shopify** (tách `Product DB` – `Pricing DB` – `Inventory DB`), kết hợp cơ chế phân loại thuộc tính theo danh mục của **Saleor** và cổng kiểm tra độ đầy đủ dữ liệu (*Channel Completeness Gate*) của **Akeneo PIM**.

### 2.3. Tầng 3 — APICS ATP & Event-Driven Queue-First Sync

Tầng đồng bộ kết hợp công thức **Available-To-Promise (ATP)** của APICS với kiến trúc Sync Engine đã chốt ngày `05/12/2026` trong [ARCHITECTURE.md](../ARCHITECTURE.md): **Append-Only Ledger + `inventory_balances` + Polling Outbox + Redis Lua (Fallback PostgreSQL) + RabbitMQ Quorum Queues + Delayed Queue Rate Limiter + Reconciliation Worker**.

---

## 3. Thiết kế Master Data: Cây danh mục, Thuộc tính động & Cross-Channel Mapping

Thiết kế Master Data sử dụng mô hình **PostgreSQL Hybrid Relational + `JSONB`**, giữ cấu trúc quan hệ chặt cho cây danh mục/thương hiệu và dùng `JSONB` có kiểm soát schema cho thuộc tính đặc thù từng ngành hàng.

### 3.1. Mô hình hóa Cây danh mục nội bộ (`FT-008`, `FT-012`)

Trong 3 cách lưu cây phân cấp trên PostgreSQL (*Adjacency List*, *Closure Table*, *Materialized Path*), Omnichannel dùng **Hybrid Adjacency List (`parent_id`) + PostgreSQL `ltree` (`path`)**:

- `parent_id`: Khóa ngoại tự tham chiếu giúp thao tác CRUD, kiểm tra danh mục con khi xóa mềm (`FT-012`) trực quan trên API và UI.
- `path ltree`: Lưu đường dẫn phân cấp (ví dụ `fashion.menswear.tshirts`), đánh chỉ mục `GIST (path)` để truy vấn toàn bộ sản phẩm thuộc một nhánh danh mục cha chỉ bằng toán tử `<@` trong vài mili-giây mà không cần `WITH RECURSIVE`.
- `is_leaf BOOLEAN`: Đánh dấu nút lá; chỉ các danh mục lá mới cho phép gán sản phẩm và ánh xạ sang *leaf category* của Shopee/TikTok/Lazada (`FT-009`).

### 3.2. Mô hình hóa Thuộc tính động (`FT-009`, `FT-011`, `FT-021`)

Thay vì dùng bảng EAV truyền thống (phải `JOIN` nhiều lần gây chậm) hay NoSQL thuần (khó ràng buộc toàn vẹn), Omnichannel tách **Định nghĩa Schema (`attributes`)** khỏi **Giá trị thực (`JSONB`)**:

| Tiêu chí | Fixed Columns | EAV truyền thống | NoSQL thuần | **Hybrid Relational + `JSONB` (Chọn)** |
| :--- | :---: | :---: | :---: | :---: |
| Thêm thuộc tính ngành hàng mới | Phải `ALTER TABLE` | Không cần migrate | Không cần migrate | **Không cần migrate** |
| Tốc độ đọc chi tiết 1 SPU/SKU | Rất nhanh | Chậm (nhiều `JOIN`) | Nhanh | **Nhanh (1 dòng, không `JOIN`)** |
| Toàn vẹn dữ liệu & Kiểu chuẩn | Mạnh | Trung bình | Yếu | **Mạnh (validate qua `attributes` registry)** |
| Index lọc đa thuộc tính | B-Tree | Khó tối ưu | Tốt | **Tốt với `GIN (jsonb_path_ops)`** |

Cơ chế kiểm soát kiểu dữ liệu (`FT-011`):
- Bảng `attributes` khai báo `code`, `data_type` (`TEXT`, `NUMBER`, `DATE`, `ENUM_SINGLE`, `ENUM_MULTI`), `unit` (`g`, `ml`, `cm`), và `attribute_role` (`DESCRIPTIVE` hoặc `VARIANT_GENERATING`).
- Bảng `category_attributes` quy định danh mục nào dùng thuộc tính nào, có bắt buộc (`is_required`) hay không. Khi cập nhật thuộc tính đã gán cho sản phẩm, hệ thống chặn đổi `data_type` để tránh hỏng dữ liệu cũ (`FT-011`).

### 3.3. Kiến trúc Ánh xạ Đa sàn & Phát hiện Taxonomy Drift (`FT-008`..`FT-010`)

Mỗi sàn TMĐT dùng một cây danh mục, danh sách thương hiệu và bộ thuộc tính riêng biệt. Lớp ánh xạ đa sàn nằm ở ranh giới giữa `Product Service` và `Channel Integration Service` theo luồng biến đổi sau:

```mermaid
flowchart LR
    IC["Internal Leaf Category\n(fashion.menswear.tshirts)"] --> CCM["channel_category_mappings\n(channel, ext_cat_id, payload_hash)"]
    CCM --> EC["External Leaf Category\nShopee / TikTok / Lazada"]
    IA["Internal Attribute\n(material: Cotton, weight: 250g)"] --> CAM["channel_attribute_mappings\n(ext_attr_id, unit_conversion)"]
    CAM --> EA["External Attribute\n(Shopee Attr / TikTok Attr)"]
    IB["Internal Brand"] --> CBM["channel_brand_mappings\n(ext_brand_id, approval_status)"]
    CBM --> EB["External Brand"]
```

Để giải quyết yêu cầu theo dõi thay đổi từ sàn (`FT-010`), worker đồng bộ taxonomy định kỳ tải lại cây danh mục và thuộc tính của các leaf category đã map, tính `SHA256` trên cấu trúc thuộc tính bắt buộc (`payload_hash`). Khi hash thay đổi hoặc danh mục sàn bị ngừng hỗ trợ, trạng thái mapping tự chuyển sang `NEEDS_REMAPPING` và gửi cảnh báo tới Notification Center (`FT-061`).

---

## 4. Mô hình hóa SPU, SKU, Ma trận biến thể & Combo/Bundle

### 4.1. Phân tách ranh giới dữ liệu SPU – SKU – Channel Listing

Omnichannel tách làm 3 thực thể rõ rệt để một sản phẩm nội bộ có thể đăng lên nhiều gian hàng với nội dung và mức giá khác nhau (`FT-019`, `FT-020`, `FT-038`..`FT-042`):

1. **SPU (`products`):** Lưu thông tin chung gồm `spu_code`, `name`, `category_id`, `brand_id`, `descriptive_attrs (JSONB)`, `media_urls`, và trạng thái vòng đời (`DRAFT`, `ACTIVE`, `INACTIVE`, `ARCHIVED`). Không chứa giá bán lẻ cuối hay tồn kho.
2. **SKU (`skus`):** Đơn vị lưu kho và bán hàng thực tế, chứa `sku_code` bất biến (khớp regex `^[A-Z1-9][A-Z0-9]{1,5}(-[A-Z0-9]{1,6}){1,3}$`), `gtin_barcode` (EAN13/UPC), `variant_attrs (JSONB)` (ví dụ `{"color": "BLU", "size": "M"}`), thông số vận chuyển (`weight_grams`, `length_cm`, `width_cm`, `height_cm` — `FT-021`), `cost_price`, `base_price`.
3. **Channel Listing & Mapping (`channel_listings`, `channel_sku_mappings`):** Lưu `ext_item_id`, `ext_model_id` / `ext_sku_id`, `ext_seller_sku`, nội dung ghi đè (`override_title`, `override_description`), trạng thái kiểm duyệt sàn (`PENDING_QC`, `LIVE`, `BANNED`, `REJECTED` — `FT-041`), và bộ đếm chống vòng lặp đồng bộ.

### 4.2. Giải quyết bất đồng số tầng biến thể giữa Shopee, TikTok Shop và Lazada

Các sàn mục tiêu áp đặt giới hạn cấu trúc biến thể khác nhau hoàn toàn, buộc tầng `Channel Integration Service` phải có bộ chuyển đổi cấu trúc (*Adapter Transformer*).

| Tiêu chí kỹ thuật | Shopee Open Platform v2 | TikTok Shop Partner API (`v202309+`) | Lazada Open Platform |
| :--- | :--- | :--- | :--- |
| **Định danh SPU (Cha)** | `item_id` (Number) | `product_id` (String) | `ItemId` (Number) |
| **Định danh SKU (Con)** | `model_id` + `model_sku` (nếu không phân loại thì `model_id = 0`) | `sku_id` + `seller_sku` | `SkuId` + `SellerSku` |
| **Giới hạn tầng biến thể** | Tối đa **2 tầng** (`tier_variation`) | Tối đa **3 tầng** (`sales_attributes`); mọi SKU cùng SPU phải đủ tập thuộc tính như nhau | Tách thuộc tính mô tả (`Attributes`) và thuộc tính phân loại (`saleProp` trong mảng `Skus`) |
| **Giới hạn số SKU / SPU** | Giới hạn theo tổ hợp 2 tầng (thường <= 50–100 models tùy ngành hàng) | **100 SKUs/sản phẩm** tại SEA/VN (300 SKUs tại US/UK/EU) | Giới hạn theo tổ hợp `saleProp` ngành hàng |
| **Cơ chế đổi tồn kho** | `POST /api/v2/product/update_stock` theo `item_id` + mảng `model_id` & `location_id` | `POST /product/202309/products/{product_id}/inventory/update` theo `sku_id` & `warehouse_id` | `POST /product/stock/sellable/update` (`UpdateSellableQuantity`) theo `SellerSku`/`SkuId` |

**Chiến lược Tier Flattening khi đăng từ Omnichannel sang Shopee:** Nếu SPU nội bộ sinh ma trận 3 chiều (`Màu × Size × Chất liệu`, ví dụ 24 SKU), khi đăng lên TikTok Shop Adapter giữ nguyên 3 tầng `sales_attributes`. Khi đăng sang Shopee (chỉ cho phép 2 tầng), Adapter gộp chiều 2 và chiều 3 thành một nhãn tổ hợp ở Tier 2 (ví dụ Tier 1 = `Màu`, Tier 2 = `M - Cotton`), đồng thời vẫn map `1-1` từng `model_id` của Shopee về đúng `sku_id` UUID nội bộ trong bảng `channel_sku_mappings`.

### 4.3. Mô hình hóa Combo / Virtual Bundle (Bill of Materials — BOM)

Để xử lý đúng điểm mà OmniOrders cảnh báo (*không trộn tồn kho combo vào tồn kho lẻ*), Omnichannel phân biệt rõ 2 loại gói sản phẩm:

- **Physical Pre-packed Kit:** Hàng đã đóng gói thành hộp sẵn trong kho vật lý. Quản lý tồn kho độc lập như một SKU bình thường (`sku_type = 'SIMPLE'`).
- **Virtual Bundle:** Gói bán gộp trên sàn (ví dụ Combo 1 Áo thun `TSHIRT-BLU-M` + 2 Nến thơm `CNDL-VAN-8OZ`), không có tồn kho vật lý riêng (`sku_type = 'BUNDLE'`), định nghĩa qua bảng `bundle_components (bundle_sku_id, component_sku_id, quantity)`.

Tồn kho khả dụng (ATP) của một Virtual Bundle $b$ luôn bị giới hạn bởi thành phần có tỷ lệ đáp ứng thấp nhất (**Bottleneck ATP**):

$$\text{ATP}_{\text{bundle}}(b) = \min_{(i, q_i) \in \text{BOM}(b)} \left\lfloor \frac{\text{ATP}(i)}{q_i} \right\rfloor$$

Khi có bất kỳ biến động tồn kho nào trên thành phần $i$, worker truy vấn chỉ mục ngược `bundle_components(component_sku_id)` để tự động tính lại $\text{ATP}_{\text{bundle}}(b)$ và đẩy tồn mới lên mọi kênh đang bán combo đó.

### 4.4. Sơ đồ ERD cốt lõi (`Product DB` & `Inventory DB`)

Tuân thủ nguyên tắc **Database-per-Service** trong [ARCHITECTURE.md](../ARCHITECTURE.md), `Product DB` và `Inventory DB` giao tiếp qua khóa định danh `sku_id` (UUID), tuyệt đối không đặt khóa ngoại liên cơ sở dữ liệu.

```mermaid
erDiagram
    CATEGORIES ||--o{ CATEGORIES : "parent_id + ltree"
    CATEGORIES ||--o{ CATEGORY_ATTRIBUTES : "gán schema"
    ATTRIBUTES ||--o{ CATEGORY_ATTRIBUTES : "định nghĩa"
    BRANDS ||--o{ PRODUCTS : "sở hữu"
    CATEGORIES ||--o{ PRODUCTS : "phân loại"
    PRODUCTS ||--o{ SKUS : "SPU sinh biến thể"
    SKUS ||--o{ BUNDLE_COMPONENTS : "bundle_sku_id / component"
    PRODUCTS ||--o{ CHANNEL_LISTINGS : "1 SPU - N gian hàng"
    SKUS ||--o{ CHANNEL_SKU_MAPPINGS : "1 Master SKU - N Channel SKU"
    CHANNEL_LISTINGS ||--o{ CHANNEL_SKU_MAPPINGS : "chứa"

    WAREHOUSES ||--o{ INVENTORY_BALANCES : "lưu trữ"
    INVENTORY_BALANCES ||--o{ INVENTORY_LEDGER : "biến động theo event_id"

    PRODUCTS {
        uuid id PK
        string spu_code UK
        uuid category_id FK
        uuid brand_id FK
        jsonb descriptive_attrs
        string status
    }
    SKUS {
        uuid id PK
        uuid product_id FK
        string sku_code UK
        string gtin_barcode
        string sku_type
        jsonb variant_attrs
        int weight_grams
        decimal base_price
    }
    INVENTORY_BALANCES {
        uuid sku_id PK
        uuid warehouse_id PK
        int on_hand
        int reserved
        int locked
        bigint version
    }
    INVENTORY_LEDGER {
        uuid id PK
        string event_id UK
        uuid sku_id
        uuid warehouse_id
        string tx_type
        int delta_on_hand
        int delta_reserved
        string correlation_id
    }
```

---

## 5. Mô hình Toán học ATP & Kiến trúc Đồng bộ Tồn kho Chống Overselling

### 5.1. Công thức ATP Đa kho & Chiến lược Phân bổ lên Kênh (`FT-032`..`FT-035`)

Tồn kho không được lấy trực tiếp số lượng vật lý (`on_hand`) để đẩy lên sàn. Tại mỗi kho $w$, hệ thống phân tách rõ 3 trạng thái: tồn vật lý ($Q_{\text{on\_hand}}$), tồn đang giữ chỗ ($Q_{\text{reserved}}$ gồm *Soft Reservation* trong giỏ hàng/POS có TTL và *Hard Reservation* từ đơn hàng đã chốt chờ đóng gói), và tồn khóa kiểm kê/hàng lỗi ($Q_{\text{locked}}$).

Lượng tồn kho khả dụng toàn hệ thống $\text{ATP}_{\text{global}}$ của SKU $s$ (trừ phần đệm an toàn toàn cục $B_{\text{safety}}(s)$) và lượng tồn thực đẩy lên kênh bán $c$ ($Q_{\text{push}}(s, c)$) được tính như sau:

$$\text{ATP}_{\text{global}}(s) = \max\left(0,\; \sum_{w \in W_c} \Big(Q_{\text{on\_hand}}(s, w) - Q_{\text{reserved}}(s, w) - Q_{\text{locked}}(s, w)\Big) - B_{\text{safety}}(s)\right)$$

$$Q_{\text{push}}(s, c) = \max\left(0,\; \left\lfloor \alpha_c \cdot \text{ATP}_{\text{global}}(s) \right\rfloor - B_{\text{channel}}(s, c)\right)$$

Trong đó $\alpha_c \in (0, 1]$ là hệ số phân bổ theo gian hàng (`FT-034`) và $B_{\text{channel}}(s, c)$ là tồn kho đệm riêng cho kênh $c$. Tùy hạng vận tốc ABC và chiến dịch bán hàng, shop chọn 1 trong 3 chế độ:

| Chế độ phân bổ | Cấu hình tham số | Khi nào áp dụng | Đánh đổi (Trade-off) |
| :--- | :--- | :--- | :--- |
| **Shared Pool + Buffer** | $\alpha_c = 1.0$, $B_{\text{channel}} \ge 1$ | Mặc định cho SKU hạng B, C có lượng tồn vừa/nhỏ. | Tối đa cơ hội bán trên mọi sàn; giữ lại $B$ chiếc cuối chống bán âm do trễ webhook. |
| **Ratio / Quota Allocation** | $\sum \alpha_c \le 1.0$ | Khi muốn ưu tiên tỷ lệ tồn cho kênh lãi cao (Website/Shopee Mall). | Không bao giờ bán vượt tồn giữa các sàn, nhưng có thể kẹt tồn ở sàn bán chậm. |
| **Isolated Campaign Pool** | Khóa cứng $Q_{\text{campaign}}$ riêng tại bảng phân bổ | Sự kiện Mega Sale (11.11, 12.12), Shopee Flash Sale, TikTok Live. | Bảo toàn cam kết với sàn để không bị phạt hủy đơn, cô lập khỏi lưu lượng tự nhiên. |

### 5.2. Kiến trúc Lưu trữ Kép: Append-Only Ledger & Materialized Balances

Để đảm bảo truy vấn tồn kho tức thì và không mất dấu vết kiểm toán (nhất quán với thiết kế Sync Engine ngày `05/12/2026`), mọi thay đổi tồn kho đi qua **2 bảng song song trong cùng một DB Transaction**:

1. **`inventory_ledger` (Append-Only, Partition theo tháng):** Ghi nhận mọi biến động bất biến (`INBOUND`, `ORDER_RESERVE`, `ORDER_DEDUCT`, `ORDER_CANCEL_RELEASE`, `MANUAL_ADJUST`, `RECONCILE_FIX`). Ràng buộc `UNIQUE(event_id)` đảm bảo xử lý lại webhook hoặc job retry không bao giờ trừ tồn 2 lần (`FT-049`).
2. **`inventory_balances` (Materialized Balance):** Lưu trạng thái hiện hành (`on_hand`, `reserved`, `locked`, `version BIGINT`) với ràng buộc `CHECK (on_hand >= 0 AND reserved >= 0)` và cập nhật nguyên tử bằng Optimistic Locking (`WHERE version = ?`) hoặc điều kiện kiểm tra đủ tồn (`WHERE on_hand - reserved - locked >= ?`).

### 5.3. Luồng Đồng bộ Queue-First, Redis Lua (+ Fallback) & Chống Bán âm chiếc cuối

Khi một đơn hàng mới phát sinh từ Sàn A (hoặc POS/Website), hệ thống xử lý theo kiến trúc **Queue-First** bất đồng bộ để chịu tải cao và cách ly lỗi giữa các shop:

```mermaid
sequenceDiagram
    autonumber
    participant SànA as Sàn A (Webhook)
    participant API as Channel Listener
    participant Redis as Redis (Lua + Fallback)
    participant DB as Inventory DB + Outbox
    participant MQ as RabbitMQ Quorum Queue
    participant Worker as Sync Worker (Debounce + RL)
    participant SànB as Sàn B / Sàn C / Web

    SànA->>API: POST Webhook Order Created (HMAC-SHA256)
    API->>API: Verify HMAC & sinh correlation_id (SYNC-...)
    API->>MQ: Publish (Publisher Confirms) & trả HTTP 200 ngay
    MQ->>Worker: Consume Order Event (check UNIQUE event_id)
    Worker->>Redis: EVAL Lua atomic check & reserve stock
    alt Redis khả dụng & đủ tồn
        Redis-->>Worker: OK (new_atp)
    else Redis lỗi / Timeout (Fallback)
        Worker->>DB: UPDATE inventory_balances WHERE (on_hand - reserved) >= qty
    end
    Worker->>DB: Tx: Insert inventory_ledger + Update balances + Insert outbox_events
    Note over DB,MQ: Polling Outbox đẩy sự kiện STOCK_CHANGED vào Quorum Queue
    Worker->>Worker: Coalesce/Debounce 1–3s (Bypass ngay nếu ATP == 0)
    Worker->>Worker: Rate Limiter per shop (Delayed Queue nếu vượt quota)
    Worker->>SànB: Push Q_push (State-based Overwrite) kèm Retry + Circuit Breaker
```

**Cơ chế Debounce có ngoại lệ Zero-Stock:** Nếu một SKU bán liên tục 20 đơn trong 2 giây trong phiên Livestream, tầng Debounce gom lại và chỉ đẩy giá trị tồn cuối cùng sang các sàn khác nhằm tiết kiệm quota API (`FT-046`, `FT-050`). Tuy nhiên, nếu giá trị sau khi trừ tụt về `Q_push == 0`, worker **bỏ qua cửa sổ Debounce** và đẩy tín hiệu `stock = 0` với độ ưu tiên cao nhất (`FT-047`) để khóa ngay chiếc cuối cùng trên mọi sàn.

### 5.4. Đặc thù API Cập nhật Tồn kho của Shopee, TikTok Shop & Lazada

Một nguyên tắc sống còn trong đồng bộ phân tán là **ưu tiên cập nhật tuyệt đối (State-based Overwrite)** thay vì cộng/trừ tương đối (`+delta` / `-delta`), giúp hệ thống giữ nguyên **tính Idempotent** khi job bị retry nhiều lần.

| Sàn TMĐT | Endpoint & Chiến lược gọi | Ràng buộc bắt buộc & Lỗi thường gặp |
| :--- | :--- | :--- |
| **Shopee v2** | `POST /api/v2/product/update_stock`<br>Gửi theo từng `item_id`, chứa mảng `stock_list` (gồm `model_id` và `seller_stock` theo `location_id`). | **Floating Reserved Stock:** Tổng `seller_stock + shopee_stock` bắt buộc $\ge$ `total_reserved_stock` đang khóa cho Flash Sale/Promotion (tra trước bằng `v2.product.get_item_promotion`). Nếu truyền thấp hơn, API sẽ từ chối toàn bộ request. |
| **TikTok Shop (`v202309+`)** | `POST /product/202309/products/{product_id}/inventory/update`<br>Dùng `sku_warehouse_stock_update_mode: "INCREMENTAL"` để cập nhật đúng `warehouse_id` cần sửa mà không làm rụng liên kết kho khác. | Không được phép cập nhật hoặc truyền `warehouse_id` của kho **FBT (Fulfilled by TikTok)**; không được hạ `quantity` thấp hơn lượng đơn đang chờ xử lý trên sàn; giá trị hợp lệ từ `0` đến `999,999`. |
| **Lazada** | `POST /product/stock/sellable/update` (`UpdateSellableQuantity`)<br>Ghi đè trực tiếp `SellableQuantity` theo `SellerSku` hoặc `SkuId`. Gom batch **15–20 SKUs/request** (trần API 50) để tránh timeout. | Tuyệt đối không dùng `UpdateProduct` (chậm, dễ kích hoạt QC lại) và tránh `AdjustSellableQuantity` (cộng/trừ tương đối dễ sai lệch khi retry). Lượng ghi đè phải $\ge$ số lượng đang bị khóa bởi đơn hàng chưa thanh toán. |

#### Payload mẫu chuẩn hóa từ Adapter

```json
// 1. Shopee v2: POST /api/v2/product/update_stock
{
  "item_id": 1000000,
  "stock_list": [
    {
      "model_id": 2000000,
      "seller_stock": [
        { "location_id": "WH_HCM_01", "stock": 42 }
      ]
    }
  ]
}
```

```json
// 2. TikTok Shop: POST /product/202309/products/{product_id}/inventory/update
{
  "sku_warehouse_stock_update_mode": "INCREMENTAL",
  "skus": [
    {
      "sku_id": "1729592969712207000",
      "inventory": [
        { "warehouse_id": "7092819203948576", "quantity": 42 }
      ]
    }
  ]
}
```

### 5.5. Chống vòng lặp đồng bộ (`Anti-Echo Loop`) & Đối soát 3 tầng (`Reconciliation Worker`)

Khi bật chế độ đồng bộ hai chiều hoặc theo dõi biến động từ sàn (`FT-035`, `FT-051`), hệ thống dễ bị **Echo Loop**: Omnichannel đẩy `stock = 42` lên Sàn A → Sàn A bắn lại webhook thông báo tồn kho thay đổi thành `42` → Omnichannel tưởng có thay đổi mới và đẩy tiếp sang Sàn B/A.

Để triệt tiêu vòng lặp và bảo toàn dữ liệu khi mất webhook, Omnichannel áp dụng 2 lớp bảo vệ:

1. **Triệt tiêu Echo bằng `correlation_id` + Trạng thái đẩy cuối (`last_pushed_qty`):** Mọi job đẩy tồn kho lưu `correlation_id` (`SYNC-YYYYMMDD-HEX`), `last_pushed_qty` và `last_pushed_at` trên `channel_sku_mappings`. Khi nhận webhook báo tồn mới từ sàn, nếu `incoming_stock == last_pushed_qty` trong cửa sổ thời gian ngắn (ví dụ 60 giây) và không kèm mã đơn hàng mới, worker bỏ qua sự kiện echo này.
2. **Reconciliation Worker 3 tầng (`FT-036`, `FT-052`, `FT-075`):**
   - **Tầng 1 (Event-triggered):** Tự động chạy đối soát lại các SKU thuộc shop vừa hồi phục từ trạng thái *Circuit Breaker Open* hoặc vừa xử lý lại từ *Dead Letter Queue (DLQ)*.
   - **Tầng 2 (Hot SKU Polling):** Quét đối soát mỗi 15–30 phút đối với các SKU hạng **A** (bán chạy) hoặc có tồn kho khả dụng $\le 5$ (`FT-018`, `FT-037`).
   - **Tầng 3 (Nightly Full Sweep):** Quét toàn bộ catalog vào khung giờ thấp điểm ban đêm (`FT-079`) bằng Batch Get API để đối chiếu số tồn thực tế trên sàn với công thức `Q_push` nội bộ; nếu lệch, tự động đẩy sửa hoặc ghi cảnh báo xung đột (`FT-053`).

---

## 6. Tự động hóa Quản trị Danh mục & Phân tích Vận tốc SKU

Các bước kiểm toán thủ công (2–4 giờ mỗi quý) và phân tích Pareto mà OmniOrders khuyến nghị được chuyển hóa thành các tác vụ tự động trong Omnichannel:

1. **Bộ sinh và khóa mã SKU (`FT-078`, `FT-022`):** Tự động sinh tổ hợp từ ma trận biến thể (`FT-020`) theo mẫu `[PREFIX]-[ATTR1]-[ATTR2]`, ép chuẩn chữ hoa không dấu, chặn ký tự đặc biệt và số `0` đứng đầu; khóa cứng `sku_code` sau khi đã phát sinh giao dịch hoặc đã map lên sàn.
2. **5 truy vấn kiểm toán tự động hàng tuần (`FT-036`, `FT-043`, `FT-075`):**
   - Phát hiện 2 SKU khác nhau nhưng dùng chung một `gtin_barcode` (*Duplicate SKU*).
   - Liệt kê SKU `ACTIVE` chưa liên kết bất kỳ kênh bán nào hoặc listing trên sàn chưa gắn về Master SKU (*Orphan / Mapping Gap*).
   - Đối chiếu `variant_attrs` nội bộ với tên biến thể đang hiển thị trên sàn (*Attribute Mismatch*).
   - Thống kê listing bị sàn từ chối hoặc khóa do sửa giá quá ngưỡng/sai từ khóa (*Listing QC Blocked* — `FT-026`, `FT-041`).
   - Liệt kê các SKU có sai lệch tồn kho hoặc giá giữa Local và Sàn (`FT-075`, `FT-076`).
3. **Thuật toán ABC Velocity 90 ngày:** Tính tổng đơn vị bán ra theo từng `sku_id` trên mọi kênh trong 90 ngày gần nhất, phân nhóm **A** (tích lũy 70%–80% doanh số), **B** (15%–25% tiếp theo), **C** (nhóm đáy). Hệ thống gắn cờ đề xuất *Giữ lại / Gộp biến thể / Xả kho / Ngừng bán (Archive)* cho các SKU hạng C có dưới 10 đơn vị bán trong 90 ngày hoặc tỷ lệ hoàn/hủy vượt 10%.

---

## 7. Ảnh hưởng liên module, Lộ trình áp dụng Giai đoạn 2 & Điểm cần chốt

### 7.1. Điểm ảnh hưởng tới các module trong Omnichannel

- **Ảnh hưởng tới `DATA` (Database, Master Data & Analytics):** Triển khai migration cho `categories` (`ltree`), `attributes`, `category_attributes`, `products`, `skus`, `bundle_components`, `inventory_balances`, `inventory_ledger` (partition theo tháng), `outbox_events` và các truy vấn báo cáo ABC Velocity / lệch tồn kho (`FT-075`).
- **Ảnh hưởng tới `SYNC` (Sync Engine):** Mở rộng Polling Outbox + RabbitMQ Quorum Queues hỗ trợ định tuyến tác vụ ưu tiên (`STOCK_ZERO` > `STOCK_UPDATE` > `LISTING_CONTENT`), tích hợp lớp Debounce 1–3 giây, Redis Lua Atomic Reserve + PostgreSQL Fallback, Anti-Echo Loop và Reconciliation Worker 3 tầng.
- **Ảnh hưởng tới `MKT` (Marketplace Integration):** Xây dựng `Taxonomy Adapter` đồng bộ cây danh mục/thuộc tính và phát hiện *Taxonomy Drift* (`FT-008`..`FT-010`), thuật toán *Tier Flattening* cho Shopee (2 tầng) vs TikTok Shop (3 tầng), và chuẩn hóa `UpdateStock` state-based cho 3 sàn (xử lý lỗi `total_reserved_stock` của Shopee và loại trừ kho FBT của TikTok Shop).
- **Ảnh hưởng tới `CORE` (Workspace, RBAC & Catalog UI):** Giới hạn quyền tạo/xóa SKU theo vai trò (`FT-083`), giao diện sinh ma trận biến thể kèm bộ sinh mã `FT-078`, màn hình thiết lập tồn kho đệm theo sàn (`FT-034`), và hiển thị `correlation_id` + thông báo tiếng Việt khi sàn từ chối cập nhật tồn (`sync_logs`, `FT-055`).

### 7.2. Lộ trình triển khai đề xuất cho Giai đoạn 2 (ĐATN)

1. **Chặng 1 — Nền tảng Master Data & Ma trận SPU/SKU:** Chốt DB Migration cho `Product DB` (`ltree`, `JSONB`, `attributes`), CRUD sản phẩm/biến thể, bộ sinh mã `FT-078` và Import/Export hàng loạt (`FT-058`, `FT-059`).
2. **Chặng 2 — Ánh xạ Đa sàn & Listing Adapter:** Hoàn thiện đồng bộ cây danh mục/thuộc tính Shopee & TikTok Shop (mở rộng Lazada), *Tier Flattening* và đăng/cập nhật listing hai chiều (`FT-038`..`FT-043`).
3. **Chặng 3 — Inventory ATP & Sync Engine Production:** Triển khai `inventory_ledger` + `inventory_balances`, Redis Lua + Fallback, Debounce + Zero-Stock Bypass, Rate Limiter theo shop và Reconciliation Worker 3 tầng.

::: warning CẦN CHỐT
Nhóm cần thống nhất 4 quyết định thiết kế trước khi viết DB Migration cho Giai đoạn 2:
1. **Số tầng biến thể nội bộ:** Khóa cứng tối đa 3 tầng thuộc tính sinh biến thể (khớp TikTok Shop) hay cho phép $N$ tầng rồi tự động gộp ở Adapter Shopee/TikTok?
2. **Phạm vi Virtual Bundle (`BOM`):** Đưa tính năng tính ATP cho Combo/Bundle vào ngay Sprint đầu Giai đoạn 2 hay tách sang pha mở rộng sau khi ổn định Simple/Variant SKU?
3. **Chính sách xử lý `total_reserved_stock` trên Shopee:** Khi tồn kho thực tế giảm xuống thấp hơn mức Shopee đang khóa cho Flash Sale và API báo lỗi, hệ thống sẽ tự đẩy về mức sàn tối thiểu cho phép kèm cảnh báo đỏ (`FT-061`), hay giữ ở hàng đợi lỗi thủ công?
4. **TTL của Soft Reservation:** Thời gian giữ chỗ tạm cho giỏ hàng Website/POS là 10 hay 15 phút trước khi tự động nhả lại vào `ATP_global`?
:::

---

## Nguồn tham chiếu

1. OmniOrders Team (2026), *SKU Management for E-commerce: The Complete Guide [2026]* — [https://omniorders.com/blog/sku-management-ecommerce-guide](https://omniorders.com/blog/sku-management-ecommerce-guide)
2. Shopee Open Platform Documentation v2 — `v2.product.init_tier_variation`, `v2.product.update_stock`, `v2.product.get_item_promotion`, `v2.shop.get_warehouse_detail` (Floating Reserved Stock & Multi-warehouse `location_id`).
3. TikTok Shop Partner API Documentation (`v202309`) — Product `sales_attributes` (3-tier limit, 100 SKUs SEA cap) & `Update Inventory` (`INCREMENTAL` vs `FULL`, FBT warehouse exclusions).
4. Lazada Open Platform Documentation — `UpdateSellableQuantity` (`/product/stock/sellable/update`), `UpdatePriceQuantity`, phân biệt `ItemId`, `SkuId` và `SellerSku`.
5. DAMA International (2017), *DAMA-DMBOK: Data Management Body of Knowledge (2nd Edition)* — Master Data Management Architecture Styles.
6. GS1 General Specifications & APICS/ASCM — Định danh GTIN/EAN13, công thức Available-To-Promise (ATP) và chi phí lưu kho (Inventory Carrying Cost).
7. Tài liệu nội bộ dự án Omnichannel: [Kiến trúc hệ thống Omnichannel](../ARCHITECTURE.md), [Kiến thức nền tảng & Quy chuẩn](../KNOWLEDGE.md), [Product_Backlog.md](../context/Product_Backlog.md).

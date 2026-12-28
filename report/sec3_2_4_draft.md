### 3.2.4. Thiết kế cơ sở dữ liệu mức logic và ánh xạ đa kênh

#### 3.2.4.1. Phân quyền sở hữu dữ liệu theo dịch vụ

Trên cơ sở kiến trúc container chín dịch vụ nghiệp vụ ở mục 3.2.2 (Hình 4), nguyên tắc tách ba lớp dữ liệu ở mục 2.2.1 và tổ hợp mô hình thương mại chốt ở mục 2.2.6, bước đầu tiên của thiết kế cơ sở dữ liệu mức logic là ấn định quyền sở hữu dữ liệu cho từng dịch vụ. Nếu dồn toàn bộ hồ sơ sản phẩm, bảng ánh xạ sàn và số dư tồn kho vào cùng một cơ sở dữ liệu dùng chung, các thao tác ghi tốc độ cao từ đơn hàng phát trực tiếp sẽ tranh chấp khóa và kéo giảm hiệu năng của thao tác cập nhật thông tin sản phẩm và danh mục; đồng thời mọi thay đổi lược đồ cho một sàn cụ thể đều làm ảnh hưởng trực tiếp đến toàn hệ thống.

Trong chín dịch vụ của hệ thống, thiết kế dữ liệu mức logic giải quyết trực tiếp bốn bài toán trọng tâm từ mục 2.2 (bất đồng cấu trúc sàn, ghi đè dữ liệu theo kênh, kiểm soát giá theo chiến dịch và tranh chấp ghi tồn kho) thông qua bốn kho dữ liệu cốt lõi: **Product DB** (thuộc *Product Service*), **Pricing DB** (thuộc *Pricing Service*), **Channel Integration DB** (thuộc *Channel Integration Service*) và **Inventory DB** (thuộc *Inventory Service*). Năm dịch vụ còn lại không mở rộng lược đồ bảng ở phần này vì các lý do kỹ thuật và ranh giới nghiệp vụ sau: **Order DB** (*Order Service*) quản lý vòng đời đơn hàng và được trình bày cùng luồng giữ chỗ trong mục thiết kế quy trình đồng bộ dữ liệu kế tiếp; **Identity DB** (*Identity & Access Service*) và **Shop DB** (*Shop Service*) lưu tài khoản, phân quyền (thuộc hướng nghiên cứu xác thực và phân quyền) cùng hồ sơ cửa hàng theo mô hình quan hệ thêm, đọc, sửa, xóa tiêu chuẩn (CRUD), không phát sinh bất đồng cấu trúc sàn; còn **Payment DB** (*Payment Service*) và *Notification Service* (hoạt động theo sự kiện qua Message Broker, không có cơ sở dữ liệu nghiệp vụ riêng) phục vụ đối soát thanh toán và cảnh báo, tách biệt với miền sản phẩm và tồn kho. Do đó, các thực thể từ năm dịch vụ này chỉ xuất hiện dưới dạng cột mã định danh tham chiếu (`workspace_id`, `shop_id`, `order_id`) và sự kiện bất đồng bộ khi giao tiếp với bốn kho lõi.

Để cô lập tải ghi và duy trì ranh giới miền rõ ràng giữa bốn kho dữ liệu cốt lõi, đề tài áp dụng mẫu kiến trúc **Database-per-Service (mỗi dịch vụ một cơ sở dữ liệu)** [1], kết hợp cách tách thực thể biến thể khỏi tồn kho theo địa điểm của **Shopify** [2] và nguyên tắc liên kết bằng mã định danh logic của **Medusa v2** [3]. Nguyên tắc phân quyền được cụ thể hóa thành ba ràng buộc thiết kế sau.

**Quyền ghi đơn nguồn (Single Writer).** Mỗi thực thể nghiệp vụ chỉ thuộc quyền ghi duy nhất của một dịch vụ sở hữu; các dịch vụ khác không được phát sinh câu lệnh cập nhật hoặc xóa trực tiếp trên bảng của dịch vụ lân cận. Quy tắc này ngăn chặn xung đột khi hai luồng cùng sửa một thuộc tính mà không đi qua cổng kiểm định nghiệp vụ của chủ sở hữu dữ liệu.

**Tham chiếu bằng mã định danh logic (Logical Reference).** Các kho dữ liệu không thiết lập khóa ngoại SQL cứng (`FOREIGN KEY`) và không thực hiện phép nối (`JOIN`) xuyên cơ sở dữ liệu; mọi liên kết chéo chỉ lưu cột mã định danh logic gồm `workspace_id`, `shop_id`, `spu_id`, `master_sku_id` và `order_id`. Trong đó, định danh biến thể nội bộ dùng thống nhất tên `master_sku_id` nhằm khớp với cơ chế gom sự kiện ở thiết kế đồng bộ và tránh nhầm lẫn với trường `sku_id` do TikTok Shop cấp. Đi kèm đó, các thực thể được tham chiếu chéo bắt buộc áp dụng xóa mềm (`deleted_at`) nhằm bảo toàn tính hợp lệ của lịch sử ánh xạ và sổ cái tồn kho.

**Giao tiếp xuyên dịch vụ bằng Event Notification và Latest-State Read.** Mọi thay đổi dữ liệu cục bộ được ghi nguyên tử cùng một bản ghi tín hiệu trong bảng `outbox_events` (mang khóa nghiệp vụ, mã truy vết `correlation_id` và loại sự kiện như `STOCK_CHANGED` hoặc `PRICE_CHANGED`) để chuyển tiếp bất đồng bộ. Khi tiêu thụ tín hiệu, dịch vụ đích không tin tưởng con số tĩnh cũ trong thông điệp mà truy vấn ngược API của dịch vụ sở hữu để lấy trạng thái hiệu lực và giá trị `version` mới nhất (*Latest-State Read*).

Bảng 1 tổng hợp ranh giới quyền ghi, khóa tham chiếu logic và cơ chế giao tiếp của bốn kho dữ liệu cốt lõi.

Bảng 1. Phân quyền sở hữu dữ liệu và cơ chế liên kết trên bốn kho dữ liệu cốt lõi [1], [2], [3]

| Kho dữ liệu và dịch vụ sở hữu | Thực thể chính thuộc quyền ghi duy nhất | Khóa tham chiếu logic sang dịch vụ khác | Cơ chế đọc và đồng bộ xuyên dịch vụ |
| :--- | :--- | :--- | :--- |
| **Product DB** (*Product Service*) | `PRODUCT_SPU`, `MASTER_SKU` (hàng lẻ và gói bán), định mức gói, danh mục, thương hiệu, thuộc tính và `outbox_events`. | `workspace_id` sang *Shop DB*. | Cấp API đọc dữ liệu chuẩn và phát tín hiệu cập nhật kèm `correlation_id`. |
| **Pricing DB** (*Pricing Service*) | Giá gốc biến thể, quy tắc giá theo gian hàng và chiến dịch cùng bảng `outbox_events`. | `workspace_id`, `shop_id` sang *Shop DB*; `master_sku_id` sang *Product DB*. | Cấp API đọc giá hiệu lực mới nhất và phát sự kiện `PRICE_CHANGED`. |
| **Channel Integration DB** (*Channel Integration Service*) | Lược đồ danh mục sàn, ánh xạ kênh, `CHANNEL_LISTING`, `CHANNEL_SKU_MAPPING`, `webhook_events`, `outbox_events` và `sync_logs`. | `workspace_id`, `shop_id` sang *Shop DB*; `spu_id`, `master_sku_id` sang *Product DB*. | Đọc lại trạng thái mới nhất (*Latest-State Read*), chuyển đổi cấu trúc rồi đẩy API sàn. |
| **Inventory DB** (*Inventory Service*) | Kho vật lý (`warehouse_id`), `inventory_balances`, `inventory_ledger`, `processed_events`, phân bổ kênh và `outbox_events`. | `workspace_id`, `shop_id` sang *Shop DB*; `master_sku_id` sang *Product DB*; `order_id` sang *Order DB*. | Nhận lệnh giữ chỗ, cấp API đọc tồn khả dụng và phát sự kiện `STOCK_CHANGED`. |

Xét tình huống đồng thời trong cùng khoảng thời gian 5 giây đối với mẫu áo thun xanh cỡ M (`TSHIRT-BLU-M`): nhân viên vận hành sửa mô tả chất liệu từ *"Cotton"* thành *"100% Cotton, định lượng 260g"* tại `Product DB` và thiết lập giá ghi đè 209.000 đồng cho gian hàng Shopee (`shop_id`) tại `Pricing DB`; cùng lúc đó, phiên phát trực tiếp trên TikTok Shop ghi nhận liên tiếp 2 đơn hàng làm giữ chỗ thêm 2 chiếc tại `Inventory DB` (`reserved` tăng từ 0 lên 2, tồn khả dụng giảm từ 9 xuống 7 với `safety_stock = 1`; ghi thêm 2 dòng biến động tham chiếu `order_id` vào `inventory_ledger`, tăng `version` trên `inventory_balances` và chèn tín hiệu `STOCK_CHANGED` chứa `master_sku_id` cùng `correlation_id` vào `outbox_events`). Nhờ ranh giới tách bốn kho ở Bảng 1, ba giao dịch đều hoàn tất cục bộ mà không tranh chấp khóa bảng với nhau. Ngay sau đó, *Channel Integration Service* tiêu thụ các tín hiệu, tra cứu `master_sku_id` trong `Channel Integration DB` để ánh xạ sang `model_id = 2001` trên Shopee và `sku_id = 9901` trên TikTok Shop, đọc lại trạng thái mới nhất từ dịch vụ sở hữu (*Latest-State Read*) trước khi gọi API cập nhật, lưu vết toàn bộ phản hồi vào `sync_logs` theo cùng `correlation_id` và bật cờ `is_broken = true` nếu gặp lỗi ánh xạ vĩnh viễn.

Kiến trúc **Database-per-Service** buộc hệ thống từ bỏ kiểm tra toàn vẹn khóa ngoại tự động và giao dịch nguyên tử (ACID) xuyên dịch vụ của một hệ quản trị cơ sở dữ liệu duy nhất. Đề tài bù đắp đánh đổi này bằng ba biện pháp: duy trì **Eventual Consistency (nhất quán sau cùng)** qua bảng `outbox_events` giữa các dịch vụ, cấm xóa vật lý đối với mã định danh đã phát sinh liên kết (`deleted_at`), và ghép dữ liệu hiển thị đa miền (như màn hình danh sách sản phẩm gồm tiêu đề chuẩn, giá Shopee và tồn khả dụng) tại tầng tổng hợp API hoặc bản chiếu đọc nhẹ thay vì truy vấn nối chéo trực tiếp.

#### 3.2.4.2. Thiết kế lược đồ dữ liệu mức logic

Tuân thủ nguyên tắc cô lập cơ sở dữ liệu theo dịch vụ **Database-per-Service** [1], lược đồ quan hệ mức logic được tách độc lập theo từng dịch vụ sở hữu thay vì gộp chung thành một hình đơn khối. Trong các hình dưới đây, đường nét liền biểu diễn khóa ngoại nội bộ trong cùng một cơ sở dữ liệu (ưu tiên khóa ghép kèm `workspace_id` khi triển khai vật lý để chặn nối nhầm khác cửa hàng), còn đường nét đứt nối tới hộp tham chiếu mờ (`SHOP_REF`, `MASTER_SKU_REF`, `ORDER_REF`) biểu diễn khóa định danh logic xuyên dịch vụ. Cả bốn kho dữ liệu đều có một bảng `outbox_events` cùng cấu trúc gồm `(event_id, workspace_id, shop_id, aggregate_type, aggregate_id, event_type, correlation_id, status, retry_count, created_at)` phục vụ cơ chế phát sự kiện đáng tin cậy; bảng này được lược khỏi hình vẽ riêng nhằm giữ trọng tâm vào các thực thể nghiệp vụ.

**Kho dữ liệu sản phẩm (Product DB).** Lược đồ `Product DB` hiện thực hóa mô hình thực thể ở mục 2.2.3 và giải pháp lưu trữ lai ở mục 2.2.4. Cây danh mục `CATEGORY` kết hợp đồng thời `parent_id` và đường dẫn phân cấp `ltree_path` đánh chỉ mục GiST [4], kèm cờ `is_leaf` để bảo đảm sản phẩm chỉ gắn vào danh mục lá. Sổ đăng ký `ATTRIBUTE_DEFINITION` tách vai trò thuộc tính mô tả cấp sản phẩm (`PRODUCT`) với thuộc tính sinh biến thể (`VARIANT`), kèm đơn vị đo (`unit`) và tập giá trị hợp lệ (`allowed_values`), làm chuẩn kiểm định cho hai cột `jsonb` (`descriptive_attrs` và `variant_attrs`) có chỉ mục GIN (`jsonb_path_ops`) [5]. Mỗi hồ sơ `PRODUCT_SPU` (chứa thêm danh sách đường dẫn ảnh từ kho đối tượng bên ngoài) liên kết một nhiều với `MASTER_SKU` mang mã `sku_code` bất biến và `gtin_barcode` kiểm soát tính duy nhất [6], còn `BUNDLE_COMPONENT` biểu diễn định mức gói bán phẳng một cấp cho `PHYSICAL_KIT` và `VIRTUAL_BUNDLE`. Hai bảng `ATTRIBUTE_DEFINITION` và `BUNDLE_COMPONENT` kế thừa phạm vi cô lập `workspace_id` trực tiếp từ khóa ngoại bảng cha. Hình 1 mô tả các quan hệ của `Product DB` và Bảng 2 tóm tắt khóa cùng ràng buộc logic chính.

```mermaid
erDiagram
    CATEGORY |o--o{ CATEGORY : "parent_id"
    CATEGORY ||--o{ ATTRIBUTE_DEFINITION : "defines"
    CATEGORY ||--o{ PRODUCT_SPU : "classifies"
    BRAND |o--o{ PRODUCT_SPU : "owns"
    PRODUCT_SPU ||--|{ MASTER_SKU : "has_variants"
    MASTER_SKU ||--o{ BUNDLE_COMPONENT : "FK: bundle_sku_id"
    MASTER_SKU ||--o{ BUNDLE_COMPONENT : "FK: component_sku_id"

    CATEGORY {
        key id PK
        key workspace_id
        key parent_id FK
        ltree ltree_path
        flag is_leaf
        text name
        datetime deleted_at
    }
    BRAND {
        key id PK
        key workspace_id
        text name UK "active per workspace"
        datetime deleted_at
    }
    ATTRIBUTE_DEFINITION {
        key id PK
        key category_id FK
        text attr_key
        text attr_role
        text data_type
        text unit
        jsonb allowed_values
        flag is_required
    }
    PRODUCT_SPU {
        key id PK
        key workspace_id
        key category_id FK
        key brand_id FK
        text spu_code UK "per workspace"
        text title
        text status
        jsonb descriptive_attrs
        datetime deleted_at
    }
    MASTER_SKU {
        key master_sku_id PK
        key workspace_id
        key spu_id FK
        text sku_code UK "per workspace"
        text gtin_barcode UK "per workspace"
        text sku_type
        jsonb variant_attrs
        number weight_grams
        jsonb dimensions_cm
        datetime deleted_at
    }
    BUNDLE_COMPONENT {
        key bundle_sku_id PK,FK
        key component_sku_id PK,FK
        number quantity
    }
```

Hình 1. Lược đồ dữ liệu mức logic của Product DB

Bảng 2. Tóm tắt lược đồ mức logic của Product DB [4], [5], [6]

| Thực thể | Khóa chính và khóa ngoại | Thuộc tính trọng yếu | Ràng buộc và quy tắc logic |
| :--- | :--- | :--- | :--- |
| `CATEGORY` | PK `id`; FK tự tham chiếu `parent_id`. | `workspace_id`, `ltree_path`, `is_leaf`, `name`, `deleted_at`. | Chỉ mục GiST trên `ltree_path`; chỉ danh mục lá mới gán sản phẩm. |
| `BRAND` | PK `id`. | `workspace_id`, `name`, `deleted_at`. | Chỉ mục duy nhất từng phần `workspace_id`, `name` khi chưa xóa mềm. |
| `ATTRIBUTE_DEFINITION` | PK `id`; FK `category_id`. | `attr_key`, `attr_role` (`PRODUCT`, `VARIANT`), `data_type`, `unit`, `allowed_values`, `is_required`. | Duy nhất theo `category_id` và `attr_key`; kiểm định kiểu và đơn vị. |
| `PRODUCT_SPU` | PK `id`; FK `category_id`, `brand_id`. | `workspace_id`, `spu_code`, `title`, `status` (`DRAFT`, `ACTIVE`, `ARCHIVED`), `descriptive_attrs`, `deleted_at`. | Duy nhất theo `workspace_id`, `spu_code`; chỉ mục GIN `jsonb_path_ops`. |
| `MASTER_SKU` | PK `master_sku_id`; FK `spu_id`. | `workspace_id`, `sku_code`, `gtin_barcode`, `sku_type` (`SINGLE`, `PHYSICAL_KIT`, `VIRTUAL_BUNDLE`), `variant_attrs`, `weight_grams`, `dimensions_cm`, `deleted_at`. | `sku_code` và `gtin_barcode` duy nhất vĩnh viễn trong `workspace_id` (GTIN cho phép rỗng). |
| `BUNDLE_COMPONENT` | PK kép `bundle_sku_id`, `component_sku_id`; FK tới `MASTER_SKU`. | `quantity`. | `quantity > 0`; `bundle_sku_id` là gói, `component_sku_id` là `SINGLE`, phẳng một cấp qua tầng ứng dụng. |

**Kho dữ liệu giá bán (Pricing DB).** Miền giá bán chỉ gồm hai thực thể có quan hệ một nhiều trực tiếp là `SKU_BASE_PRICE` (giá gốc nội bộ theo cặp `workspace_id`, `master_sku_id` và đơn vị tiền tệ) cùng `CHANNEL_PRICE_RULE` (quy tắc giá ghi đè theo từng `shop_id` và khung thời gian nửa mở `[valid_from, valid_to)` lưu chuẩn UTC), nên trình bày gọn bằng Bảng 3 thay vì vẽ sơ đồ hai hộp. Thứ tự ưu tiên xác định khi nhiều quy tắc cùng hiệu lực là: `rule_type` (`CAMPAIGN` ưu tiên hơn `CHANNEL_OVERRIDE`), sau đó `priority` giảm dần, `valid_from` mới nhất và cuối cùng `id` lớn nhất. Cột `last_emitted_boundary` lưu mốc chuyển giá (`valid_from` hoặc `valid_to`) đã phát sự kiện gần nhất để tiến trình lập lịch không phát lặp khi quét lại [6].

Bảng 3. Tóm tắt lược đồ mức logic của Pricing DB [6]

| Thực thể | Khóa chính và khóa ngoại | Thuộc tính trọng yếu | Ràng buộc và quy tắc logic |
| :--- | :--- | :--- | :--- |
| `SKU_BASE_PRICE` | PK `id`; tham chiếu logic `workspace_id`, `master_sku_id`. | `currency`, `base_amount`, `version`, `updated_at`. | Duy nhất theo `workspace_id`, `master_sku_id`, `currency`; kiểm `base_amount >= 0`. |
| `CHANNEL_PRICE_RULE` | PK `id`; FK `base_price_id`; tham chiếu logic `shop_id`. | `override_amount`, `rule_type` (`CHANNEL_OVERRIDE`, `CAMPAIGN`), `priority`, `status` (`ACTIVE`, `INACTIVE`), `valid_from`, `valid_to`, `last_emitted_boundary`, `version`, `created_at`. | `override_amount >= 0`; `valid_to` rỗng hoặc `valid_from < valid_to`; xếp hạng xác định khi chồng lịch. |

**Kho dữ liệu tích hợp kênh (Channel Integration DB).** Để tránh nhân bản lược đồ sàn theo từng cửa hàng và ngăn lỗi mất đồng bộ cờ cảnh báo giữa các không gian làm việc, dữ liệu ánh xạ tách thành hai bảng: **`PLATFORM_CATEGORY_SCHEMA`** dùng chung toàn nền tảng theo cặp duy nhất `(channel_code, platform_category_id)` lưu bản chụp lược đồ chuẩn hóa (`schema_snapshot`), dấu băm `SHA-256` (`payload_hash`) và `last_checked_at`; còn **`CHANNEL_TAXONOMY_MAP`** gắn riêng từng `workspace_id` lưu quy tắc ánh xạ thuộc tính (`attr_mapping_rules`, đồng thời tạm đảm nhận ánh xạ thương hiệu và quy đổi đơn vị trong phạm vi giai đoạn chuyên ngành) cùng trạng thái `drift_status` bám dính theo từng cửa hàng. `CHANNEL_LISTING` hỗ trợ đầy đủ mô hình đồng tồn tại ba trạng thái từ mục 2.2.2 gồm dữ liệu ghi đè (`override_payload`), dữ liệu ghi nhận từ sàn (`observed_payload`), trạng thái xung đột (`conflict_status`) và `version`. `CHANNEL_SKU_MAPPING` liên kết một `master_sku_id` sang nhiều mã sàn (`model_id` trên Shopee, `sku_id` trên TikTok Shop, `SkuId` trên Lazada), kèm cờ `is_broken` và cặp chống vòng lặp phản hồi (`last_pushed_qty`, `last_pushed_at`) dùng để bỏ qua webhook dội ngược do chính hệ thống vừa đẩy lên. Hai bảng nhật ký đồng bộ là `WEBHOOK_EVENT` (`webhook_events`, khử trùng tiếp nhận theo `shop_id` và `event_id` [6]) và `SYNC_LOG` (`sync_logs`), đều mang trực tiếp `workspace_id` để bảo đảm cô lập dữ liệu khách hàng ngay cả khi lỗi xảy ra trước bước ánh xạ mã. Hình 2 và Bảng 4 mô tả lược đồ của `Channel Integration DB`.

```mermaid
erDiagram
    PLATFORM_CATEGORY_SCHEMA ||--o{ CHANNEL_TAXONOMY_MAP : "grounds"
    CHANNEL_TAXONOMY_MAP ||--o{ CHANNEL_LISTING : "maps_category"
    CHANNEL_LISTING ||--|{ CHANNEL_SKU_MAPPING : "contains"
    CHANNEL_SKU_MAPPING |o--o{ SYNC_LOG : "traces"
    SHOP_REF ||..o{ CHANNEL_LISTING : "shop_id"
    SHOP_REF ||..o{ CHANNEL_SKU_MAPPING : "shop_id"
    SHOP_REF ||..o{ WEBHOOK_EVENT : "shop_id"
    SHOP_REF ||..o{ SYNC_LOG : "shop_id"
    MASTER_SKU_REF ||..o{ CHANNEL_SKU_MAPPING : "master_sku_id"

    SHOP_REF {
        key shop_id PK
    }
    MASTER_SKU_REF {
        key master_sku_id PK
    }
    PLATFORM_CATEGORY_SCHEMA {
        key id PK
        text channel_code
        text platform_category_id
        jsonb schema_snapshot
        text payload_hash
        datetime last_checked_at
    }
    CHANNEL_TAXONOMY_MAP {
        key id PK
        key workspace_id
        key schema_id FK
        key internal_category_id
        jsonb attr_mapping_rules
        text drift_status
    }
    CHANNEL_LISTING {
        key id PK
        key workspace_id
        key shop_id
        key spu_id
        key taxonomy_map_id FK
        text platform_item_id
        jsonb override_payload
        jsonb observed_payload
        text conflict_status
        text moderation_status
        number version
    }
    CHANNEL_SKU_MAPPING {
        key id PK
        key workspace_id
        key shop_id
        key listing_id FK
        key master_sku_id
        text platform_variant_id
        text seller_sku_sent
        flag is_broken
        number last_pushed_qty
        datetime last_pushed_at
    }
    WEBHOOK_EVENT {
        key id PK
        key workspace_id
        key shop_id
        text event_id UK "per shop"
        text correlation_id
        jsonb raw_payload
        text process_status
    }
    SYNC_LOG {
        key id PK
        key workspace_id
        key shop_id
        key sku_mapping_id FK
        text correlation_id
        text action_type
        number http_status
        text sync_status
        datetime created_at
    }
```

Hình 2. Lược đồ dữ liệu mức logic của Channel Integration DB

Bảng 4. Tóm tắt lược đồ mức logic của Channel Integration DB [6]

| Thực thể | Khóa chính và khóa ngoại | Thuộc tính trọng yếu | Ràng buộc và quy tắc logic |
| :--- | :--- | :--- | :--- |
| `PLATFORM_CATEGORY_SCHEMA` | PK `id`. | `channel_code` (`SHOPEE`, `TIKTOK_SHOP`, `LAZADA`), `platform_category_id`, `schema_snapshot`, `payload_hash`, `last_checked_at`. | Duy nhất theo `channel_code`, `platform_category_id`; gọi API sàn dùng chung toàn nền tảng. |
| `CHANNEL_TAXONOMY_MAP` | PK `id`; FK `schema_id`; tham chiếu logic `workspace_id`, `internal_category_id`. | `attr_mapping_rules`, `drift_status` (`CLEAN`, `BREAKING_DRIFT`). | Duy nhất theo `workspace_id`, `schema_id`, `internal_category_id`; cờ trôi danh mục bám dính riêng từng cửa hàng. |
| `CHANNEL_LISTING` | PK `id`; FK `taxonomy_map_id`; tham chiếu logic `workspace_id`, `shop_id`, `spu_id`. | `platform_item_id`, `override_payload`, `observed_payload`, `conflict_status` (`NONE`, `PENDING_REVIEW`), `moderation_status` (`DRAFT`, `LIVE`, `REJECTED`, `SUSPENDED`), `version`. | Duy nhất theo `shop_id`, `platform_item_id`; lưu tách bản ghi đè với bản sàn trả về. |
| `CHANNEL_SKU_MAPPING` | PK `id`; FK `listing_id`; tham chiếu logic `workspace_id`, `shop_id`, `master_sku_id`. | `platform_variant_id`, `seller_sku_sent`, `is_broken`, `last_pushed_qty`, `last_pushed_at`. | Duy nhất theo `shop_id`, `platform_variant_id` và `seller_sku_sent` khác rỗng; chống lặp phản hồi qua cặp `last_pushed`. |
| `WEBHOOK_EVENT` | PK `id`; tham chiếu logic `workspace_id`, `shop_id`. | `event_id`, `correlation_id`, `raw_payload`, `process_status` (`PENDING`, `PROCESSED`, `FAILED`). | Duy nhất theo `shop_id`, `event_id` để đảm bảo lũy đẳng khi sàn gửi lặp. |
| `SYNC_LOG` | PK `id`; FK tùy chọn `sku_mapping_id`; tham chiếu logic `workspace_id`, `shop_id`. | `correlation_id`, `action_type` (`CREATE_LISTING`, `UPDATE_STOCK`, `UPDATE_PRICE`, `TAXONOMY_CHECK`), `http_status`, `sync_status` (`SUCCESS`, `RETRYING`, `FAILED`), `created_at`. | Cô lập theo `workspace_id`; chỉ mục `correlation_id`; lưu từ 7 đến 14 ngày. |

**Kho dữ liệu tồn kho (Inventory DB).** `Inventory DB` kế thừa mô hình tách biến thể khỏi tồn kho theo địa điểm của **Shopify** [2] và áp dụng cơ chế lưu trữ kép giữa số dư hiện hành với sổ cái chỉ ghi thêm. Thực thể `WAREHOUSE` phân biệt kho tự vận hành (`OWNED`) với kho do sàn quản lý (`PLATFORM_FBT`, viết tắt của *Fulfillment by TikTok*) qua cờ `is_sellable` (cho phép đánh dấu cả kho tự vận hành không bán trực tuyến như kho hàng lỗi). `INVENTORY_BALANCE` (`inventory_balances`) tách rõ bốn đại lượng gồm `on_hand` (tồn vật lý trên sổ), `reserved` (lượng đang giữ cho đơn chờ xuất), `locked` (lượng tạm khóa cho chiến dịch hoặc hàng lỗi) và `safety_stock` (tồn đệm an toàn toàn kho), kèm `version` và bất biến `CHECK (reserved + locked <= on_hand)` cùng công thức tồn khả dụng `available = GREATEST(0, on_hand - reserved - locked - safety_stock)` [6].

`INVENTORY_LEDGER` (`inventory_ledger`) ghi bất biến mọi bút toán gắn với `event_id`, `order_id` và `correlation_id`, sử dụng ba cột biến thiên có dấu (`delta_on_hand`, `delta_reserved`, `delta_locked`) để cộng dồn lịch sử luôn khớp ngược về `INVENTORY_BALANCE`: chẳng hạn, giữ chỗ 1 chiếc áo ghi `delta_reserved = +1`, còn xuất kho giao hàng ghi `delta_on_hand = -1` và `delta_reserved = -1`. Bảng này định hướng phân vùng khai báo theo tháng trên cột `created_at` (**Table Partitioning**) [7]. Vì ràng buộc duy nhất trên bảng phân vùng PostgreSQL chỉ kiểm tra trong phạm vi từng phân vùng (có thể lọt trùng khi thử lại vắt qua giao thừa cuối tháng), tính lũy đẳng toàn cục bắt buộc thông qua bảng không phân vùng **`PROCESSED_EVENT`** (`processed_events`) mang khóa chính `event_id`, được chèn nguyên tử trong cùng giao dịch với `INVENTORY_LEDGER` và `INVENTORY_BALANCE` [6], [7]. Cuối cùng, `CHANNEL_ALLOCATION` cấu hình ba chế độ chia tồn (`SHARED_BUFFER`, `RATIO_QUOTA`, `CAMPAIGN_POOL`) qua `quota_ratio` (tỷ lệ chia tồn, bảo đảm tổng không vượt 1 giữa các gian hàng), `campaign_locked_qty` (số lượng khóa riêng chiến dịch) và `channel_buffer` (tồn đệm trừ riêng cho kênh). Hình 3 và Bảng 5 tổng hợp thiết kế của `Inventory DB`.

```mermaid
erDiagram
    WAREHOUSE ||--o{ INVENTORY_BALANCE : "stores"
    WAREHOUSE ||--o{ INVENTORY_LEDGER : "records"
    WAREHOUSE |o--o{ CHANNEL_ALLOCATION : "allocates"
    PROCESSED_EVENT ||--o{ INVENTORY_LEDGER : "deduplicates"
    MASTER_SKU_REF ||..o{ INVENTORY_BALANCE : "master_sku_id"
    MASTER_SKU_REF ||..o{ INVENTORY_LEDGER : "master_sku_id"
    MASTER_SKU_REF ||..o{ CHANNEL_ALLOCATION : "master_sku_id"
    SHOP_REF ||..o{ CHANNEL_ALLOCATION : "shop_id"
    ORDER_REF |o..o{ INVENTORY_LEDGER : "order_id"

    SHOP_REF {
        key shop_id PK
    }
    MASTER_SKU_REF {
        key master_sku_id PK
    }
    ORDER_REF {
        key order_id PK
    }
    WAREHOUSE {
        key warehouse_id PK
        key workspace_id
        text warehouse_type
        flag is_sellable
        text status
    }
    INVENTORY_BALANCE {
        key workspace_id PK
        key warehouse_id PK,FK
        key master_sku_id PK
        number on_hand
        number reserved
        number locked
        number safety_stock
        number version
    }
    PROCESSED_EVENT {
        text event_id PK
        key workspace_id
        datetime processed_at
    }
    INVENTORY_LEDGER {
        key id PK
        key workspace_id
        text event_id FK
        key warehouse_id FK
        key master_sku_id
        key order_id
        text tx_type
        number delta_on_hand
        number delta_reserved
        number delta_locked
        text correlation_id
        datetime created_at PK
    }
    CHANNEL_ALLOCATION {
        key id PK
        key workspace_id
        key shop_id
        key warehouse_id FK
        key master_sku_id
        text alloc_mode
        number quota_ratio
        number campaign_locked_qty
        number channel_buffer
    }
```

Hình 3. Lược đồ dữ liệu mức logic của Inventory DB

Bảng 5. Tóm tắt lược đồ mức logic của Inventory DB [2], [6], [7]

| Thực thể | Khóa chính và khóa ngoại | Thuộc tính trọng yếu | Ràng buộc và quy tắc logic |
| :--- | :--- | :--- | :--- |
| `WAREHOUSE` | PK `warehouse_id`; tham chiếu logic `workspace_id`. | `warehouse_type` (`OWNED`, `PLATFORM_FBT`), `is_sellable`, `status` (`ACTIVE`, `INACTIVE`). | Loại trừ kho sàn (`PLATFORM_FBT`) và kho `is_sellable = false` khỏi luồng đẩy tồn. |
| `INVENTORY_BALANCE` | PK ghép `workspace_id`, `warehouse_id`, `master_sku_id`; FK `warehouse_id`. | `on_hand`, `reserved`, `locked`, `safety_stock`, `version`. | Bốn cột không âm và `reserved + locked <= on_hand`; cập nhật kèm kiểm `version`. |
| `PROCESSED_EVENT` | PK `event_id`. | `workspace_id`, `processed_at`. | Bảng không phân vùng, ghi nguyên tử cùng giao dịch sổ cái để chặn trùng toàn cục. |
| `INVENTORY_LEDGER` | PK kép `id`, `created_at`; FK `event_id`, `warehouse_id`; tham chiếu logic `workspace_id`, `master_sku_id`, `order_id`. | `tx_type` (`INBOUND`, `RESERVE`, `DEDUCT`, `RELEASE`, `ADJUST`), `delta_on_hand`, `delta_reserved`, `delta_locked`, `correlation_id`. | Chỉ ghi thêm, phân vùng theo tháng trên `created_at`; đối soát khớp ngược `INVENTORY_BALANCE`. |
| `CHANNEL_ALLOCATION` | PK `id`; FK tùy chọn `warehouse_id`; tham chiếu logic `workspace_id`, `shop_id`, `master_sku_id`. | `alloc_mode` (`SHARED_BUFFER`, `RATIO_QUOTA`, `CAMPAIGN_POOL`), `quota_ratio`, `campaign_locked_qty`, `channel_buffer`. | Duy nhất (coi `warehouse_id` rỗng tương đương nhau); `RATIO_QUOTA` thuộc `(0, 1]` và tổng `<= 1`. |

Để kiểm chứng xuyên suốt cả bốn kho dữ liệu ở Hình 1 đến Hình 3 và Bảng 2 đến Bảng 5, xét cùng ví dụ áo thun `TSHIRT-BLU-M`, đôi tất `SOCK-WHT-L` và gói bán ảo `COMBO-TSHIRT-SOCK` (gồm 1 áo và 2 đôi tất):

1. Tại `Product DB`, `PRODUCT_SPU` *"Áo thun Cotton cổ tròn"* sinh `MASTER_SKU` `TSHIRT-BLU-M` (`sku_type = SINGLE`, `variant_attrs` ghi màu xanh dương và cỡ M), đồng thời `COMBO-TSHIRT-SOCK` (`sku_type = VIRTUAL_BUNDLE`) liên kết qua hai dòng `BUNDLE_COMPONENT` tới `TSHIRT-BLU-M` (`quantity = 1`) và `SOCK-WHT-L` (`quantity = 2`).
2. Tại `Pricing DB`, `SKU_BASE_PRICE` đặt giá gốc `199.000` đồng cho `TSHIRT-BLU-M`, còn `CHANNEL_PRICE_RULE` ghi đè `209.000` đồng riêng cho `shop_id` của gian hàng Shopee.
3. Tại `Channel Integration DB`, `CHANNEL_SKU_MAPPING` ánh xạ cùng một `master_sku_id` của `TSHIRT-BLU-M` sang `platform_variant_id = 2001` (`model_id`) trên Shopee và `9901` (`sku_id`) trên TikTok Shop với `is_broken = false`.
4. Tại `Inventory DB`, kho Hà Nội khởi tạo `INVENTORY_BALANCE` cho `TSHIRT-BLU-M` (`on_hand = 10`, `reserved = 0`, `locked = 0`, `safety_stock = 1`, khả dụng `9`, `version = 12`) và `SOCK-WHT-L` (`on_hand = 7`, `reserved = 0`, `locked = 0`, `safety_stock = 0`, khả dụng `7`), cho phép bán tối đa `min(floor(9 / 1), floor(7 / 2)) = 3` gói combo. Khi một đơn TikTok Shop đặt 1 gói `COMBO-TSHIRT-SOCK`, giao dịch cục bộ khóa các dòng số dư theo thứ tự `master_sku_id` tăng dần nhằm triệt tiêu khóa chết (deadlock), chèn `event_id` vào `PROCESSED_EVENT`, ghi thêm 2 dòng `INVENTORY_LEDGER` mang chung `order_id` và `correlation_id`, tăng `reserved` của áo thêm 1 (khả dụng còn `8`) và của tất thêm 2 (khả dụng còn `5`), tăng `version` và chèn tín hiệu `STOCK_CHANGED` vào `outbox_events`. Dịch vụ đồng bộ thực hiện tra cứu ngược `BUNDLE_COMPONENT` từ các thành phần vừa biến động để tính lại lượng combo khả dụng về `min(floor(8 / 1), floor(5 / 2)) = 2` gói.

Cơ chế lưu trữ kép (`INVENTORY_BALANCE`, `INVENTORY_LEDGER`, `PROCESSED_EVENT`) và mô hình lai (`parent_id` kèm `ltree`, quan hệ kèm `jsonb`) chấp nhận chi phí ghi cục bộ cao hơn: mỗi biến động tồn phải ghi đồng thời khóa chống trùng, sổ cái, số dư và bảng chờ phát trong cùng một giao dịch; mỗi lần di chuyển nhánh danh mục phải cập nhật lại tiền tố `ltree_path` của các nút con. Bù lại, hệ thống đọc số dư tức thì theo khóa ghép (`workspace_id`, `warehouse_id`, `master_sku_id`), bảo đảm lũy đẳng toàn cục xuyên phân vùng tháng và mở rộng thuộc tính đa ngành hàng không cần sửa lược đồ cứng.

#### 3.2.4.3. Cơ chế ghi đè theo kênh và cổng kiểm tra trước khi đăng bán

Để hiện thực hóa mô hình **Hub-and-Spoke Coexistence** đã chốt ở mục 2.2.2 trên các lược đồ dữ liệu vừa thiết kế, hệ thống không sao chép toàn bộ bản ghi sản phẩm sang từng gian hàng mà lưu riêng phần tùy biến thông qua cờ ghi đè theo từng trường trong `CHANNEL_LISTING.override_payload` và bảng quy tắc giá `CHANNEL_PRICE_RULE`. Khi cờ ghi đè của một trường đang tắt (`false`), gian hàng kế thừa trực tiếp từ `Product DB` hoặc `SKU_BASE_PRICE` và tự động nhận mọi thay đổi từ bản gốc. Khi cờ được bật (`true`), gian hàng sử dụng giá trị riêng mà không làm thay đổi dữ liệu dùng chung; khi sàn thay đổi tay một trường, dữ liệu mới được ghi vào `observed_payload` kèm `conflict_status = PENDING_REVIEW` để đối chiếu. Khi hai phía phát sinh cập nhật đồng thời, xung đột được giải quyết theo thứ tự ưu tiên nguồn của từng nhóm trường thay vì ghi đè mù theo mốc thời gian (*Last-Write-Wins*). Bảng 6 tổng hợp ma trận ưu tiên nguồn và hành vi xử lý cho năm nhóm trường nghiệp vụ.

Bảng 6. Ma trận quy tắc ghi đè và ưu tiên nguồn theo nhóm trường dữ liệu

| Nhóm trường dữ liệu | Nguồn ưu tiên khi xung đột | Cơ chế ghi đè theo gian hàng | Hành vi khi sửa tại sàn hoặc hết chiến dịch |
| :--- | :--- | :--- | :--- |
| **Định danh lõi và quy cách kho** (`sku_code`, `gtin_barcode`, `weight_grams`, định mức gói bán) | **Trung tâm (`Product DB`)** tuyệt đối. | Cấm ghi đè theo gian hàng. | Giữ nguyên bản gốc và cảnh báo lệch nếu sàn bị sửa tay. |
| **Nội dung hiển thị** (tiêu đề, mô tả, hình ảnh đại diện) | **Theo cờ ghi đè** (mặc định trung tâm; ưu tiên kênh khi bật cờ). | Lưu riêng trong `override_payload` của `CHANNEL_LISTING`. | Ghi vào `observed_payload` chờ duyệt, không sửa bản gốc. |
| **Giá bán** (`base_amount`, `override_amount`, giá chiến dịch) | **Quy tắc giá (`Pricing DB`)**: `CAMPAIGN`, `CHANNEL_OVERRIDE`, `priority`, `valid_from`, `id`. | Lưu tại `CHANNEL_PRICE_RULE` theo khoảng nửa mở `[valid_from, valid_to)` UTC. | Tiến trình lập lịch chuyển mốc giá phát `PRICE_CHANGED` khi chạm biên hiệu lực. |
| **Tồn kho khả dụng** (`available`, `alloc_mode`, `quota_ratio`) | **Trung tâm (`Inventory DB`)** với kho tự vận hành; **Sàn** với kho FBT. | Áp dụng qua `CHANNEL_ALLOCATION` theo từng `shop_id`. | Kho tự vận hành đẩy từ trung tâm; kho FBT chỉ đọc đối soát, cấm ghi ngược. |
| **Trạng thái duyệt và mã sàn** (`moderation_status`, `platform_item_id`, `platform_variant_id`) | **Sàn thương mại điện tử** tuyệt đối. | Lưu chỉ đọc tại `CHANNEL_LISTING` và `CHANNEL_SKU_MAPPING`. | Nhận cập nhật một chiều; gắn `is_broken = true` khi sàn khóa hoặc xóa mã. |

Trước khi phát lệnh đăng bán hoặc cập nhật nội dung sang API sàn, dữ liệu hợp nhất từ các kho lõi phải đi qua cổng kiểm tra năm bước nhằm tiết kiệm hạn mức API theo gian hàng và chặn lỗi dở dang. Thiết kế cổng kiểm tra kế thừa khái niệm độ đầy đủ theo từng kênh (*Completeness*) của **Akeneo PIM** [8]:

1. **Kiểm tra trạng thái thực thể và kết nối gian hàng:** Xác nhận `PRODUCT_SPU` và `MASTER_SKU` chưa xóa mềm (`deleted_at IS NULL`), `shop_id` còn quyền ghi hợp lệ và không còn bản ghi `CHANNEL_SKU_MAPPING` nào **thuộc đúng cặp `(shop_id, listing_id)` đích** mang `is_broken = true` chưa xử lý.
2. **Hợp nhất dữ liệu hiệu lực theo gian hàng:** Ghép dữ liệu gốc từ `Product DB` và giá hiệu lực mới nhất từ `Pricing DB` với các trường đang bật cờ trong `CHANNEL_LISTING.override_payload` để dựng bản ảnh xuất bản riêng cho từng `shop_id`.
3. **Kiểm định ánh xạ danh mục và độ đầy đủ thuộc tính:** Tra `CHANNEL_TAXONOMY_MAP` để xác nhận danh mục lá nội bộ đã ánh xạ sang danh mục lá sàn, `drift_status = CLEAN` (không có cảnh báo *Taxonomy Drift* đang bám dính), và mọi thuộc tính bắt buộc cùng thông số đóng gói (`weight_grams`, `dimensions_cm`) đạt độ đầy đủ 100% theo kênh [8].
4. **Kiểm tra ràng buộc biến thể và mã người bán theo sàn:** Xác minh giới hạn số tầng phân loại, trần số SKU (như ngưỡng 100 SKU tại Đông Nam Á trên TikTok Shop) và quy chuẩn `seller_sku_sent` (độ dài tối đa và ký tự cấm theo khảo sát mục 2.2.3 và 2.2.5); trường hợp vượt số tầng phân loại được chuyển sang bước gộp tầng ở mục 3.2.4.4.
5. **Chốt quyết định cổng kiểm tra và phát sự kiện đồng bộ:** Khi đạt đủ bốn bước trên, chèn lệnh xuất bản kèm `correlation_id` vào `outbox_events` để *Channel Integration Service* đẩy sang sàn; nếu thiếu trường hoặc vi phạm ràng buộc, chặn gọi API ở riêng gian hàng lỗi và trả về danh sách trường cần bổ sung mà không làm gián đoạn các gian hàng khác đạt chuẩn.

Xét lại mẫu áo thun `TSHIRT-BLU-M` (`base_amount = 199.000` đồng, `weight_grams = 250`) khi đăng đồng thời lên Shopee (`SHP_1`, bật ghi đè tiêu đề và giá chiến dịch `209.000` đồng hiệu lực từ `2026-12-01T00:00:00Z` đến `2026-12-16T00:00:00Z`) và TikTok Shop (`TTS_1`, kế thừa tên và giá gốc `199.000` đồng). Giả sử hồ sơ trên `SHP_1` đã đủ 100% trường bắt buộc nhưng `TTS_1` còn thiếu thuộc tính ngành hàng *Xuất xứ* (độ đầy đủ đạt 90% so với ngưỡng 100%). Cổng kiểm tra lập tức cho phép chèn lệnh xuất bản `SHP_1` vào `outbox_events`, đồng thời chặn cục bộ `TTS_1` trước khi tốn lượt gọi API và hiển thị chính xác trường *Xuất xứ* cần bổ sung. Nếu hai chiến dịch trùng lịch trong cùng ngày, hệ thống chọn quy tắc theo đúng thứ tự xác định (`rule_type`, `priority`, `valid_from`, `id`). Khi đồng hồ hệ thống chạm hoặc vượt mốc `valid_to` (kể cả khi dịch vụ vừa phục hồi sau gián đoạn ngắn), tiến trình lập lịch chuyển mốc giá (**Price Transition Scheduler**) quét các bản ghi có mốc `<= NOW()` chưa khớp `last_emitted_boundary`, cập nhật mốc chống trùng trong cùng giao dịch với lệnh chèn `PRICE_CHANGED` vào `outbox_events` (ràng buộc duy nhất trên cặp mã quy tắc và mốc biên) để `SHP_1` tự động đồng bộ về `199.000` đồng qua cơ chế *Latest-State Read*.

Chi phí vận hành của cổng kiểm tra nằm ở việc duy trì bảng lược đồ cục bộ `PLATFORM_CATEGORY_SCHEMA`, thêm độ trễ tiền kiểm trước mỗi lượt xuất bản và cần tiến trình lập lịch theo dõi mốc giá; ngoài ra, nếu sàn bổ sung trường bắt buộc mới giữa hai chu kỳ quét *Taxonomy Drift*, lượt gọi đầu vẫn có thể bị sàn từ chối. Bù lại, cơ chế này triệt tiêu phần lớn lỗi nghiệp vụ 4xx lặp lại, bảo toàn hạn mức API cho luồng đồng bộ tồn kho và giữ sạch dữ liệu gốc khỏi mọi thao tác sửa lệch theo kênh.

#### 3.2.4.4. Thuật toán biến đổi cấu trúc biến thể và phát hiện trôi danh mục

Hai thuật toán dưới đây cụ thể hóa chiến lược xử lý bất đồng cấu trúc sàn và kiểm soát biến động danh mục từ mục 2.2.5 thành quy trình xử lý xác định bên trong *Channel Integration Service*, không làm biến dạng dữ liệu gốc trong `Product DB`.

**Biến đổi cấu trúc biến thể theo sàn (Tier Flattening).** Khi xuất bản một `PRODUCT_SPU` vượt quá số tầng phân loại cho phép của sàn đích, bộ kết nối áp dụng quy trình sáu bước tuần tự sau để bảo toàn ánh xạ một một với từng `master_sku_id`:

1. **Nạp ma trận biến thể và giới hạn sàn đích:** Đọc toàn bộ `MASTER_SKU` đang hoạt động của sản phẩm (gồm `k` thuộc tính vai trò `VARIANT` và `m` biến thể), đối chiếu ngưỡng tầng tối đa `T_max`, trần số lượng biến thể `M_max` và giới hạn độ dài nhãn tùy chọn lấy từ `PLATFORM_CATEGORY_SCHEMA.schema_snapshot` (Shopee giới hạn `T_max = 2` cho `tier_variation` [9]; TikTok Shop giới hạn `T_max = 3` cho `sales_attributes` và `M_max = 100` SKU tại Đông Nam Á [10]; Lazada kiểm tra cấu trúc `saleProp` theo danh mục lá [11]).
2. **Chặn vượt trần số lượng biến thể:** Nếu `m > M_max` (ví dụ sản phẩm có 120 SKU khi đăng lên TikTok Shop vốn giới hạn 100 SKU [10]), dừng tự động gộp và trả về gợi ý tách thành nhiều bài đăng theo thuộc tính chính thay vì lặng lẽ loại bỏ 20 biến thể dư.
3. **Ánh xạ trực tiếp khi đủ số tầng:** Nếu `k <= T_max`, giữ nguyên cấu trúc tầng và chuyển đổi tên thuộc tính qua `attr_mapping_rules` trong `CHANNEL_TAXONOMY_MAP`.
4. **Gộp các tầng dư và kiểm định ma trận Descartes khi `k > T_max`:** Giữ thuộc tính nhận diện thị giác chính (thường là *Màu sắc* gắn ảnh phân loại) ở tầng 1; kiểm tra và thay thế (hoặc từ chối) nếu giá trị thuộc tính chứa sẵn dấu phân cách `" - "` nhằm chống va chạm khóa sau ghép. Tiếp theo, nối giá trị của `k - T_max + 1` thuộc tính còn lại bằng `" - "` theo đúng thứ tự đã đăng ký trong `ATTRIBUTE_DEFINITION` để tạo tầng cuối hợp lệ [9], kiểm tra tính duy nhất của tập nhãn sinh ra rồi thực hiện hai bước chặn bắt buộc: thứ nhất, xác nhận kích thước tích Descartes `|Tầng 1| x |Tầng 2| <= M_max` (với ma trận thưa thiếu tổ hợp, đẩy ô trống kèm cờ ngừng bán của sàn và tồn `0`, đồng thời **không** chèn ô trống vào `CHANNEL_SKU_MAPPING`; nếu tích vượt `M_max`, chuyển sang tách bài đăng như bước 2); thứ hai, kiểm tra độ dài từng nhãn sau ghép so với ngưỡng của sàn (ví dụ 20 ký tự trên mỗi nhãn biến thể của Shopee [9]), áp dụng bảng viết tắt xác định hoặc yêu cầu người vận hành rút gọn trước khi gọi API.
5. **Sinh và kiểm định mã `seller_sku_sent`:** Khởi tạo mã người bán từ `sku_code` và kiểm tra quy tắc từng sàn (`model_sku` tối đa 100 ký tự trên Shopee [9]; `seller_sku` tối đa 50 ký tự trên TikTok Shop [10]; `SellerSku` duy nhất trong gian hàng và không chứa ký tự cấm trên Lazada [11]). Nếu vượt độ dài hoặc vi phạm ký tự, lọc ký tự cấm và rút gọn kèm hậu tố băm `SHA-256` cố định (kèm bước đổi salt xác định nếu đụng mã sẵn có trong `CHANNEL_SKU_MAPPING`), vẫn giữ nguyên liên kết nội bộ về `master_sku_id`.
6. **Lưu khóa cứng do sàn trả về:** Khi API xác nhận tạo hoặc cập nhật thành công, ghi `platform_item_id` vào `CHANNEL_LISTING`, ghi các biến thể thật `(master_sku_id, platform_variant_id)` (tương ứng `model_id`, `sku_id` hoặc `SkuId`) vào `CHANNEL_SKU_MAPPING` và lưu nhật ký thực thi kèm `correlation_id` vào `SYNC_LOG`.

Xét ví dụ rút gọn một `PRODUCT_SPU` áo thun có ba thuộc tính biến thể (*Màu sắc* 2 giá trị, *Kích cỡ* 3 giá trị và *Chất liệu* 2 giá trị gồm *Cotton* và *Organic*, tương ứng tổng cộng `12` SKU như `TSHIRT-BLU-M-ORG`). Khi đẩy lên TikTok Shop (`k = 3 <= 3` và `12 <= 100`), thuật toán giữ nguyên ba tầng phân loại. Khi đẩy lên Shopee (`T_max = 2`), tầng 1 giữ nguyên *Màu sắc* (`Xanh dương`, `Trắng`), còn *Kích cỡ* và *Chất liệu* được nối thành 6 nhãn ở tầng 2 (`"M - Cotton"`, `"M - Organic"`, ..., đều ngắn hơn 20 ký tự), sinh đúng `2 x 6 = 12` `model_id` ánh xạ một một với `12` `master_sku_id`. Độ phức tạp thời gian của thuật toán là `O(|Tầng 1| x |Tầng 2| + m x k)` và bộ nhớ phụ là `O(|Tầng 1| x |Tầng 2|)` do phải duyệt và kiểm định toàn bộ ma trận Descartes gửi sang sàn.

**Phát hiện trôi danh mục và thuộc tính sàn bằng mã băm SHA-256 (Taxonomy Drift Detection).** Nhằm phát hiện sớm thay đổi ngầm từ sàn (như lỗi lược đồ `4143` hoặc `4144` trên Lazada [11] hay từ chối đăng bán do thiếu trường mới trên Shopee [9] và TikTok Shop [10]), tiến trình kiểm toán chạy định kỳ vào khung giờ thấp điểm theo năm bước sau:

1. **Chọn và khử trùng tập danh mục toàn nền tảng:** Truy vấn các bản ghi `PLATFORM_CATEGORY_SCHEMA` đang được ít nhất một `CHANNEL_TAXONOMY_MAP` gắn `CHANNEL_LISTING` hoạt động tham chiếu; nhờ tách bảng dùng chung, 50 cửa hàng cùng bán một danh mục lá chỉ tiêu tốn đúng một lượt gọi API thay vì 50 lượt.
2. **Chuẩn hóa phản hồi lược đồ về dạng JSON chính tắc:** Gọi API đọc thuộc tính danh mục (như `/category/attributes/get` trên Lazada [11] hoặc điểm cuối tương ứng của Shopee [9] và TikTok Shop [10]), loại bỏ trường biến động (`request_id`, dấu thời gian), chỉ giữ cấu trúc ảnh hưởng kiểm định (`category_status`, `attribute_id`, `is_mandatory`, `input_type`, `unit`, `allowed_options`) rồi **sắp xếp đệ quy cả khóa từ điển lẫn phần tử mảng** theo định danh ổn định (`attribute_id`, `option_id`) để tạo chuỗi **Canonical JSON**, triệt tiêu báo động giả khi sàn đảo thứ tự mảng.
3. **So sánh dấu băm `SHA-256`:** Tính `new_hash = SHA256(canonical_json)` và so với `payload_hash` đang lưu trong `PLATFORM_CATEGORY_SCHEMA`. Nếu trùng khớp, chỉ cập nhật `last_checked_at` rồi kết thúc trong thời gian `O(1)`.
4. **Phân loại mức độ thay đổi và giữ cờ bám dính theo từng cửa hàng:** Khi `new_hash != payload_hash`, đối chiếu lược đồ mới trực tiếp với **`schema_snapshot`** cũ để cập nhật `schema_snapshot` và `payload_hash` toàn cục một lần duy nhất (ngăn bão cảnh báo lặp lại vào đêm hôm sau). Với từng cửa hàng (`workspace_id`) đang dùng danh mục đó, hệ thống đối chiếu phần sai khác với **`attr_mapping_rules`** riêng: nếu chỉ thêm thuộc tính tùy chọn hoặc bổ sung lựa chọn không ảnh hưởng ánh xạ hiện hữu (*Non-breaking*), giữ nguyên `drift_status` hiện có (không tự xóa cờ `BREAKING_DRIFT` nếu cửa hàng vẫn chưa sửa xong lỗi cũ); nếu ngừng danh mục lá, thêm thuộc tính bắt buộc chưa ánh xạ, hoặc xóa hay đổi kiểu dữ liệu của bất kỳ trường nào đang được dùng trong `attr_mapping_rules` (*Breaking*), đặt `drift_status = BREAKING_DRIFT` và phát thông báo kèm `correlation_id`. Cờ `BREAKING_DRIFT` chỉ được đưa về `CLEAN` khi cửa hàng cập nhật lại ánh xạ và qua bước kiểm tra hợp lệ.
5. **Phong tỏa chọn lọc luồng xuất bản:** Bước 3 của cổng kiểm tra tại mục 3.2.4.3 kiểm tra `drift_status = BREAKING_DRIFT` để chặn tạo mới hoặc đăng lại bài kèm danh sách trường cần bổ sung; trong khi các luồng cập nhật tồn kho (`UPDATE_STOCK`) và cập nhật giá (`UPDATE_PRICE`) trên `CHANNEL_SKU_MAPPING` đang hoạt động vẫn tiếp tục chạy bình thường.

Xét ví dụ danh mục lá *Áo thun nam* trên Lazada (`platform_category_id = 100023`) đang lưu `payload_hash = a3f1...9c04` với bốn thuộc tính bắt buộc. Vào 02 giờ sáng, tiến trình kiểm toán gọi `/category/attributes/get` [11] và phát hiện thuộc tính *Xuất xứ (`origin`)* chuyển từ tùy chọn sang `is_mandatory = true`, làm `new_hash` đổi sang `7b2e...41d8`. Hệ thống cập nhật `PLATFORM_CATEGORY_SCHEMA` toàn cục, đồng thời chỉ gắn `drift_status = BREAKING_DRIFT` cho các cửa hàng chưa ánh xạ `origin`, giữ nguyên trạng thái `CLEAN` cho cửa hàng đã khai báo sẵn `origin` và vẫn duy trì đồng bộ tồn kho thời gian thực cho `TSHIRT-BLU-M` qua `SkuId` hiện hữu.

Về mặt kỹ thuật, **Tier Flattening** khiến nhãn tầng 2 trên Shopee dài hơn và phải tuân thủ thứ tự ghép nối cố định nhằm tránh sinh trùng biến thể khi cập nhật bài đăng; còn kiểm toán bằng `SHA-256` đòi hỏi chuẩn hóa *Canonical JSON* nghiêm ngặt và tách bảng lược đồ dùng chung khỏi cờ lỗi từng cửa hàng để vừa tránh báo động giả vừa không vô tình xóa cờ cảnh báo chưa khắc phục.

### Tài liệu tham khảo (mục 3.2.4)

[1]  C. Richardson. [*Microservices Pattern: Database per Service*](https://microservices.io/patterns/data/database-per-service.html). Microservices.io, truy cập ngày 20/12/2026.

[2]  Shopify. [*Inventory Management Apps*](https://shopify.dev/docs/apps/build/inventory-management-apps). Shopify Developer Documentation, mô hình tách `ProductVariant`, `InventoryItem`, `InventoryLevel` và các trạng thái tồn kho theo địa điểm, truy cập ngày 20/12/2026.

[3]  MedusaJS. [*Product Module*](https://docs.medusajs.com/resources/commerce-modules/product) và [*Inventory Module*](https://docs.medusajs.com/resources/commerce-modules/inventory). Medusa v2 Documentation, kiến trúc cô lập theo mô-đun (*Module-isolated*), truy cập ngày 20/12/2026.

[4]  PostgreSQL Global Development Group. [*ltree*](https://www.postgresql.org/docs/current/ltree.html). PostgreSQL Documentation, kiểu dữ liệu chuỗi nhãn phân cấp, toán tử chứa `<@` và chỉ mục GiST, truy cập ngày 20/12/2026.

[5]  PostgreSQL Global Development Group. [*JSON Types*](https://www.postgresql.org/docs/current/datatype-json.html). PostgreSQL Documentation, kiểu lưu trữ `jsonb` và chỉ mục GIN (`jsonb_ops`, `jsonb_path_ops`), truy cập ngày 20/12/2026.

[6]  PostgreSQL Global Development Group. [*Constraints*](https://www.postgresql.org/docs/current/ddl-constraints.html). PostgreSQL Documentation, ràng buộc duy nhất (`UNIQUE`), khóa chính, khóa ngoại và ràng buộc kiểm tra (`CHECK`), truy cập ngày 20/12/2026.

[7]  PostgreSQL Global Development Group. [*Table Partitioning*](https://www.postgresql.org/docs/current/ddl-partitioning.html). PostgreSQL Documentation, phân vùng bảng khai báo theo miền thời gian và quy tắc khóa duy nhất trên bảng phân vùng, truy cập ngày 20/12/2026.

[8]  Akeneo. [*What is a Family*](https://help.akeneo.com/en_US/serenity-your-first-steps-with-akeneo/serenity-what-is-a-family). Akeneo PIM Documentation, khái niệm `Family`, `Product Model`, `Variant` và chỉ số độ đầy đủ `Completeness` theo kênh, truy cập ngày 20/12/2026.

[9]  Shopee Open Platform. [*Product API v2: v2.product.init_tier_variation*](https://open.shopee.com/). Tài liệu cấu trúc `tier_variation` (tối đa 2 tầng phân loại), `model_id` và ràng buộc `model_sku`, truy cập ngày 20/12/2026.

[10]  TikTok Shop Partner Center. [*Product API: Create Product*](https://partner.tiktokshop.com/docv2/page/home). Tài liệu về `sales_attributes` (tối đa 3 loại), giới hạn 100 SKU trên một sản phẩm tại khu vực Đông Nam Á và ràng buộc `seller_sku`, truy cập ngày 20/12/2026.

[11]  Lazada Open Platform. [*GetCategoryAttributes và CreateProduct*](https://open.lazada.com/). Tài liệu đường dẫn `/category/attributes/get` và `/product/create` về `Attributes`, `saleProp`, `SellerSku` và mã lỗi kiểm định lược đồ (`4126`, `4143`, `4144`), truy cập ngày 20/12/2026.

> **[Ghi chú nháp, xóa trước khi chốt sang file final]:** Ba lược đồ dữ liệu mức logic dạng Mermaid (`Hình 1` đến `Hình 3`) dùng để rà soát nhanh thực thể và thuộc tính; sau khi chốt nội dung, vẽ lại bằng `/diagram-design` (preset `mono-print`, ký hiệu Crow's Foot, không gắn kiểu dữ liệu SQL vật lý lên hình) và xuất PNG @2x để chèn báo cáo.

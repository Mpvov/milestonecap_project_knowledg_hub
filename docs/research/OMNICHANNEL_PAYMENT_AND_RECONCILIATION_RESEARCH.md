---
title: "Thanh toán & Đối soát Sổ kép"
summary: "Thiết kế chi tiết cơ chế Escrow sàn TMĐT, sổ cái kép (Double-Entry Ledger), Dynamic VietQR, HMAC Webhook và xử lý Partial Refund/COD."
owner: Nguyễn Miên Phú
status: draft
updated: 2026-10-10
---

# BÁO CÁO NGHIÊN CỨU & THIẾT KẾ KIẾN TRÚC: HỆ THỐNG THANH TOÁN VÀ ĐỐI SOÁT TÀI CHÍNH OMNICHANNEL (OMNIFY)

> **Mã tài liệu:** `RES-OMNI-PAY-01`  
> **Dự án:** Omnify — Nền tảng quản lý Omnichannel & Đồng bộ dữ liệu sàn TMĐT  
> **Cấp độ tài liệu:** Báo cáo kỹ thuật chuyên đề / Chuyên chương Khóa luận tốt nghiệp ĐHBK TP.HCM  
> **Phiên bản:** v1.0.0-DRAFT  
> **Ngày khởi tạo:** 2026-10-10  
> **Tác giả / Nhóm nghiên cứu:** Nhóm Đồ án Omnify (HCMUT - K261)  
> **Người phụ trách kiến trúc (PIC):** Data Lead & Sync Engine Architect (Nguyễn Miên Phú) phối hợp Marketplace Lead & Core Lead  

---

## MỤC LỤC TỔNG QUAN

1. [TỔNG QUAN BÀI TOÁN & TÍNH CẤP THIẾT](#1-tổng-quan-bài-toán--tính-cấp-thiết)
   * 1.1. Bối cảnh thanh toán trong mô hình bán lẻ đa kênh (Unified Commerce)
   * 1.2. Thách thức phân mảnh dòng tiền giữa Sàn TMĐT và Kênh bán trực tiếp
   * 1.3. Mục tiêu và phạm vi nghiên cứu
2. [TRỌNG TÂM 1: ĐỐI SOÁT TÀI CHÍNH SÀN TMĐT & KẾ TOÁN SỔ KÉP (DOUBLE-ENTRY LEDGER)](#2-trọng-tâm-1-đối-soát-tài-chính-sàn-tmđt--kế-toán-sổ-kép-double-entry-ledger)
   * 2.1. Cơ chế Escrow (Ký quỹ giữ tiền) của Shopee và TikTok Shop
   * 2.2. Phân rã cấu trúc biểu phí sàn (Marketplace Fee Breakdown)
   * 2.3. Quy trình gom đợt thanh toán (Payout/Settlement Reconciliation)
   * 2.4. Thiết kế mô hình Kế toán Sổ kép (Double-Entry Bookkeeping Engine)
3. [TRỌNG TÂM 2: KIẾN TRÚC CỔNG THANH TOÁN TRỰC TIẾP & GIAO DỊCH THỜI GIAN THỰC](#3-trọng-tâm-2-kiến-trúc-cổng-thanh-toán-trực-tiếp--giao-dịch-thời-gian-thực)
   * 3.1. Cơ chế VietQR động (Dynamic VietQR) với nội dung giao dịch độc nhất
   * 3.2. Luồng xử lý Webhook thời gian thực từ Cổng/Ngân hàng
   * 3.3. Xác thực an toàn với Chữ ký số HMAC-SHA256
   * 3.4. Đảm bảo tính bất biến (Idempotency) và Khóa phân tán (Distributed Lock)
4. [TRỌNG TÂM 3: XỬ LÝ CÁC CA DỊ BIỆT PHỨC TẠP (EDGE CASES & DISPUTES)](#4-trọng-tâm-3-xử-lý-các-ca-dị-biệt-phức-tạp-edge-cases--disputes)
   * 4.1. Hoàn tiền từng phần (Partial Refund) và phân bổ lại giá trị chiết khấu
   * 4.2. Luồng giao hàng thu hộ COD: Đối soát cước 3PL, bom hàng và phí chuyển hoàn
   * 4.3. Khiếu nại, Chargeback và hiện tượng Sàn trừ âm ví (Negative Balance)
   * 4.4. Máy trạng thái thanh toán (Payment Finite State Machine - FSM)
5. [ĐỀ XUẤT KIẾN TRÚC HỆ THỐNG ỨNG DỤNG CHO OMNIFY](#5-đề-xuất-kiến-trúc-hệ-thống-ứng-dụng-cho-omnify)
   * 5.1. Sơ đồ kiến trúc Module Payment & Reconciliation (Container Level)
   * 5.2. Thiết kế Cơ sở dữ liệu chuẩn (PostgreSQL Schema)
   * 5.3. Sequence Diagram các luồng then chốt
6. [ĐỊNH NGHĨA HOÀN THÀNH CỦA TÀI LIỆU (DEFINITION OF DONE - DoD)](#6-định-nghĩa-hoàn-thành-của-tài-liệu-definition-of-done---dod)
7. [TÀI LIỆU THAM KHẢO & QUY CHUẨN KỸ THUẬT](#7-tài-liệu-tham-khảo--quy-chuẩn-kỹ-thuật)

---

## 1. TỔNG QUAN BÀI TOÁN & TÍNH CẤP THIẾT

### 1.1. Bối cảnh thanh toán trong mô hình bán lẻ đa kênh (Unified Commerce)
Trong kỷ nguyên bán lẻ đa kênh, người bán vận hành đồng thời trên nhiều điểm tiếp xúc khách hàng:
* **Kênh trực tiếp (Direct Channels):** Cửa hàng vật lý (POS tại quầy), Website riêng, ứng dụng di động.
* **Kênh gián tiếp qua sàn TMĐT (Marketplace Channels):** Gian hàng Shopee Mall/Official, TikTok Shop Mall/Shop.

### 1.2. Thách thức phân mảnh dòng tiền giữa Sàn TMĐT và Kênh trực tiếp
```mermaid
flowchart TD
    Customer["Khách hàng mua sắm"] --> Direct["Kênh Trực Tiếp (POS, Web)"]
    Customer --> Marketplace["Kênh Sàn TMĐT (Shopee, TikTok Shop)"]

    Direct --> DirectPay["Thanh toán tức thời (Instant Payment)\nVietQR, MoMo, VNPay, Thẻ POS"]
    DirectPay --> BankImmediate["Tiền về tài khoản Bank của Doanh nghiệp ngay lập tức"]

    Marketplace --> EscrowPay["Sàn thu tiền & Ký quỹ (Escrow)\nKhách trả thẻ hoặc COD"]
    EscrowPay --> Deduct["Sàn trừ: Phí sàn, Phí DV, Voucher, Phí Affiliate"]
    Deduct --> Payout["Giải ngân định kỳ (Payout/Settlement)\nSau 3 - 7 ngày kể từ khi đơn hoàn tất"]
    Payout --> BankLater["Tiền về ví sàn -> Rút về tài khoản Bank"]
```

Sự đối lập giữa hai luồng dòng tiền dẫn đến các bài toán hóc búa:
1. **Lệch pha thời gian (Timing Gap):** Doanh thu ghi nhận tại thời điểm phát sinh đơn, nhưng dòng tiền thực nhận (Cash flow) lại về sau đó nhiều ngày hoặc bị giam giữ nếu có khiếu nại.
2. **Khấu trừ ngầm (Hidden Fee Leakage):** Sàn áp dụng biểu phí biến động theo chương trình khuyến mãi, voucher trợ giá, phí freeship. Nếu không có công cụ bóc tách, nhà bán lẻ rất dễ rơi vào tình trạng "doanh thu cao nhưng lỗ thực tế do phí sàn ăn mòn".
3. **Mất dấu vết kiểm toán (Audit Trail Gap):** Nếu hệ thống chỉ ghi nhận trạng thái chung "Đã thanh toán" mà không ghi nhận cấu trúc tài khoản sổ cái kép, doanh nghiệp sẽ không thể đối soát với cơ quan thuế hoặc kiểm toán độc lập.

### 1.3. Mục tiêu và phạm vi nghiên cứu
* Xây dựng cơ sở lý thuyết và công thức toán học đối soát doanh thu - chi phí cho các sàn Shopee và TikTok Shop.
* Thiết kế mô hình Sổ cái kép (Double-Entry Ledger) chuẩn kế toán để phản ánh chính xác dòng tiền và công nợ sàn.
* Thiết kế kiến trúc tích hợp thanh toán trực tiếp thời gian thực bảo mật cao (VietQR động + HMAC Webhook + Idempotency).
* Định nghĩa giải thuật và máy trạng thái xử lý các ca biên (Hoàn tiền từng phần, hoàn hàng, bom hàng COD, trừ âm ví).

---

## 2. TRỌNG TÂM 1: ĐỐI SOÁT TÀI CHÍNH SÀN TMĐT & KẾ TOÁN SỔ KÉP (DOUBLE-ENTRY LEDGER)

### 2.1. Cơ chế Escrow (Ký quỹ giữ tiền) của Shopee và TikTok Shop
Khi người mua thanh toán tiền cho đơn hàng TMĐT, số tiền đó được đưa vào tài khoản tạm giữ (**Escrow Account**) của sàn.
* **Thời gian giải ngân:** Chỉ khi đơn hàng chuyển sang trạng thái `COMPLETED` và hết hạn khiếu nại (thường là 3 ngày đối với Shop thường, 7 ngày đối với Mall) thì sàn mới kích hoạt lệnh chuyển tiền từ Escrow sang Số dư tài khoản người bán (**Seller Balance / Escrow Wallet**).
* **Rủi ro kỹ thuật:** Việc nhận đơn từ webhook không đồng nghĩa với việc tiền đã an toàn về tay người bán. Hệ thống Omnify phải theo dõi chặt chẽ vòng đời của đợt thanh toán từ `ESCROW_HOLDING` $\rightarrow$ `SETTLED` $\rightarrow$ `WITHDRAWN`.

### 2.2. Phân rã cấu trúc biểu phí sàn (Marketplace Fee Breakdown)

Công thức xác định số tiền thực nhận của người bán trên mỗi đơn hàng:

$$\text{P}_\text{net} = \text{GMV}_\text{buyer} - \sum \text{Fees} + \text{Subsidies}$$

Trong đó, cấu trúc phí chi tiết bao gồm:

| Tên loại phí | Ký hiệu | Bản chất nghiệp vụ | Phạm vi tính toán thông thường |
| :--- | :---: | :--- | :--- |
| **Phí cố định (Commission Fee)** | $F_{com}$ | Phí hoa hồng sàn thu trên mỗi đơn thành công. | 4.0% - 5.5% (tính trên giá bán sau voucher shop) |
| **Phí thanh toán (Payment Fee)** | $F_{pay}$ | Phí xử lý giao dịch thanh toán trực tuyến hoặc COD. | 3.5% - 4.4% (tính trên tổng thanh toán của người mua) |
| **Phí dịch vụ (Service Fee)** | $F_{srv}$ | Phí tham gia gói hỗ trợ (Freeship Xtra, Hoàn xu Xtra, Live Voucher). | 3.0% - 7.0% (có trần tối đa per SKU tùy sàn) |
| **Phí hoa hồng Affiliate (Affiliate Commission)** | $F_{aff}$ | Trả cho KOC/KOL tiếp thị liên kết qua video/live. | Tùy cài đặt (thường 5% - 15%) |
| **Trợ giá sàn (Platform Subsidy)** | $S_{plat}$ | Khoản sàn bù lại cho shop khi khách dùng mã giảm giá của sàn. | Khoản cộng dương (+) vào ví shop |

```mermaid
classDiagram
    class OrderSettlement {
        +UUID settlement_id
        +String order_sn
        +Decimal buyer_paid_amount
        +Decimal platform_discount_subsidy
        +Decimal commission_fee
        +Decimal payment_fee
        +Decimal service_fee
        +Decimal affiliate_commission
        +Decimal shipping_fee_discount
        +Decimal actual_settlement_amount
        +compute_net_amount() Decimal
    }
```

### 2.3. Quy trình gom đợt thanh toán (Payout/Settlement Reconciliation)
Sàn không chuyển tiền lẻ tẻ từng đơn về ngân hàng, mà gom nhiều đơn đã hoàn tất trong một chu kỳ (ví dụ hàng ngày hoặc hàng tuần) thành một **Mã quyết toán (Settlement Batch / Payout ID)**.
* **Đối soát 3 chiều (3-Way Matching):**
  1. **Nguồn 1 (Internal Order Data):** Giá trị đơn hàng ghi nhận trên hệ thống Omnify lúc chốt đơn.
  2. **Nguồn 2 (Marketplace Order Settlement API/Report):** Chi tiết khấu trừ phí từng đơn do Shopee/TikTok xuất qua API/Báo cáo Excel tài chính.
  3. **Nguồn 3 (Bank Statement):** Dòng tiền thực nhận biến động số dư ngân hàng qua API VietQR/Open Banking.

```mermaid
sequenceDiagram
    autonumber
    participant Marketplace as Sàn (Shopee / TikTok)
    participant OmnifyRecon as Omnify Reconciliation Engine
    participant InternalDB as Omnify Database
    participant Bank as Ngân hàng Doanh nghiệp

    Marketplace->>OmnifyRecon: Trả dữ liệu Payout Batch (API / Settlement File)
    OmnifyRecon->>InternalDB: Truy vấn danh sách Order liên quan trong kỳ
    OmnifyRecon->>OmnifyRecon: So sánh từng dòng chi phí (Lệch phí, Lệch voucher)
    alt Không có chênh lệch
        OmnifyRecon->>InternalDB: Đánh dấu đơn hàng 'RECONCILED'
    else Phát hiện chênh lệch (Discrepancy > 0)
        OmnifyRecon->>InternalDB: Tạo bản ghi cảnh báo 'SETTLEMENT_DISCREPANCY'
    end
    Marketplace->>Bank: Chuyển tiền gộp cả đợt (Payout Transfer)
    Bank-->>OmnifyRecon: Webhook biến động số dư ngân hàng khớp Payout ID
    OmnifyRecon->>InternalDB: Đóng kỳ quyết toán, ghi sổ cái kế toán kép
```

### 2.4. Thiết kế mô hình Kế toán Sổ kép (Double-Entry Bookkeeping Engine)

Để đạt tính toàn vẹn tài chính, mọi giao dịch đều phải tuân thủ nguyên lý:
$$\sum \text{Debit (Nợ)} = \sum \text{Credit (Có)}$$

Hệ thống tài khoản chuẩn (Chart of Accounts) được thiết lập:
* **111 / 112:** Tiền mặt / Tiền gửi ngân hàng.
* **113.SP / 113.TT:** Tiền đang giữ trên sàn (Escrow Shopee / Escrow TikTok).
* **131:** Phải thu của khách hàng.
* **511:** Doanh thu bán hàng.
* **521:** Các khoản giảm trừ doanh thu (Voucher của shop).
* **641:** Chi phí bán hàng (Phí cố định sàn, phí dịch vụ sàn, phí thanh toán sàn).

#### Bảng ma trận định khoản sổ kép (Ledger Posting Matrix):

| Giai đoạn nghiệp vụ | Nợ (Debit) | Có (Credit) | Ý nghĩa nghiệp vụ |
| :--- | :--- | :--- | :--- |
| **1. Khách đặt đơn thành công trên Shopee** | `TK 113.SP` (Tiền Escrow sàn giữ) | `TK 511` (Doanh thu bán hàng) | Ghi nhận doanh thu treo và khoản tiền sàn đang giữ hộ. |
| **2. Shop áp dụng voucher giảm 50k** | `TK 521` (Giảm trừ doanh thu) | `TK 113.SP` (Giảm số tiền phải thu) | Ghi nhận chi phí voucher của nhà bán. |
| **3. Đơn hoàn tất, sàn trừ phí 30k** | `TK 641.FEE` (Chi phí bán hàng) | `TK 113.SP` (Giảm tiền Escrow) | Khấu trừ phí hoa hồng và phí dịch vụ của sàn. |
| **4. Sàn giải ngân tiền về tài khoản VCB** | `TK 112.VCB` (Tiền gửi ngân hàng) | `TK 113.SP` (Tất toán tiền Escrow) | Tiền thực tế vào tài khoản ngân hàng, đóng sổ đơn hàng. |

---

## 3. TRỌNG TÂM 2: KIẾN TRÚC CỔNG THANH TOÁN TRỰC TIẾP & GIAO DỊCH THỜI GIAN THỰC

### 3.1. Cơ chế VietQR động (Dynamic VietQR) với nội dung giao dịch độc nhất
Đối với kênh POS tại cửa hàng hoặc website riêng:
1. Mỗi đơn hàng phát sinh một chuỗi định danh nội dung chuyển khoản (**Payment Memo / Code**), ví dụ: `OMNI 89234`.
2. Hệ thống sinh mã QR theo chuẩn EMVCo/VietQR chứa sẵn: Số tài khoản ngân hàng, Mã ngân hàng (BIN), Số tiền chính xác, và Nội dung chuyển khoản duy nhất.
3. Người mua chỉ cần dùng app ngân hàng quét mã, không cần nhập tay số tiền hay nội dung.

### 3.2. Luồng xử lý Webhook thời gian thực từ Cổng/Ngân hàng
```mermaid
sequenceDiagram
    autonumber
    participant Buyer as Khách hàng (App Ngân hàng)
    participant NAPAS as Cổng Thanh toán / Ngân hàng / Casso
    participant GatewayAPI as Omnify Webhook Endpoint
    participant LockService as Redis Distributed Lock
    participant DB as Omnify Master Database

    Buyer->>NAPAS: Quét mã VietQR và xác nhận chuyển tiền
    NAPAS->>GatewayAPI: HTTP POST /api/v1/webhooks/payment (Payload kèm Signature)
    GatewayAPI->>GatewayAPI: Xác thực chữ ký HMAC-SHA256
    alt Chữ ký không hợp lệ
        GatewayAPI-->>NAPAS: 401 Unauthorized (Chặn giả mạo)
    else Chữ ký hợp lệ
        GatewayAPI->>LockService: Acquire Lock theo mã đơn (Key: lock:pay:ORDER_ID, TTL: 10s)
        alt Lock thất bại (Đang có luồng khác xử lý cùng đơn)
            GatewayAPI-->>NAPAS: 429 / 200 OK nhưng bỏ qua (Chống Race Condition)
        else Lock thành công
            GatewayAPI->>DB: Kiểm tra trạng thái đơn hàng (Idempotency Check)
            alt Đơn đã ở trạng thái 'PAID'
                GatewayAPI-->>NAPAS: 200 OK (Bỏ qua xử lý trùng)
            else Đơn ở trạng thái 'PENDING'
                GatewayAPI->>DB: Cập nhật đơn hàng -> 'PAID', sinh bản ghi Ledger
                GatewayAPI->>DB: Trừ tồn kho thực xuất (Commit Reserved Stock)
                GatewayAPI-->>NAPAS: 200 OK
            end
            GatewayAPI->>LockService: Release Lock
        end
    end
```

### 3.3. Xác thực an toàn với Chữ ký số HMAC-SHA256
* Mọi webhook gửi tới Omnify đều phải mang header `X-Signature`.
* Công thức tính chữ ký kiểm tra phía Omnify:

$$\text{Calculated\_Signature} = \text{HMAC-SHA256}(\text{Raw\_Payload\_Body}, \text{Shared\_Secret\_Key})$$

* Áp dụng so sánh an toàn thời gian bất biến (**Constant-Time Comparison**) để triệt tiêu lỗ hổng tấn công phân tích thời gian (**Timing Attack**).

### 3.4. Đảm bảo tính bất biến (Idempotency) và Khóa phân tán (Distributed Lock)
* **Idempotency Key:** Khởi tạo từ `channel + transaction_id + order_id`. Nếu một request bị gửi lặp lại do nhà mạng retry, hệ thống tra cứu bảng `idempotency_keys` và trả ngay kết quả trước đó mà không thực hiện lại các tác vụ trừ tiền hay cộng kho.
* **Distributed Lock:** Sử dụng Redis `SET resource_name my_random_value NX PX 10000` để đảm bảo trong một thời điểm chỉ duy nhất 1 worker xử lý giao dịch cho 1 đơn hàng cụ thể.

---

## 4. TRỌNG TÂM 3: XỬ LÝ CÁC CA DỊ BIỆT PHỨC TẠP (EDGE CASES & DISPUTES)

### 4.1. Hoàn tiền từng phần (Partial Refund) và phân bổ lại giá trị chiết khấu
* **Bài toán:** Đơn hàng gồm 2 áo (200k/cái) và 1 quần (400k), tổng tiền hàng 800k. Đơn được áp voucher của Shop giảm 80k (tương ứng giảm 10% đều cho tất cả các món). Khách yêu cầu trả lại 1 áo.
* **Quy tắc phân bổ kế toán:**
  * Giá trị danh nghĩa của món hàng trả: 200,000 VND.
  * Tỷ lệ voucher đã hưởng: $200,000 \times 10\% = 20,000\text{ VND}$.
  * Số tiền thực tế hoàn lại cho khách: $200,000 - 20,000 = 180,000\text{ VND}$.
  * Sổ cái kế toán ghi bút toán đảo giảm doanh thu tương ứng 180,000 VND và hoàn lại tồn kho cho 1 áo.

### 4.2. Luồng giao hàng thu hộ COD: Đối soát cước 3PL, bom hàng và phí chuyển hoàn
* **Thực trạng:** Tỷ lệ bom hàng đơn COD ở Việt Nam có thể lên đến 10% - 15%.
* **Xử lý tài chính khi bom hàng:**
  * Doanh thu hàng bán = 0 VND.
  * Hàng hóa quay về kho: Tồn kho được chuyển từ `RESERVED` $\rightarrow$ `ON_HAND` (sau khi kiểm định chất lượng nhập kho lại).
  * Chi phí cước phát sinh: Shop vẫn phải chịu phí vận chuyển 2 chiều (chiều đi + chiều hoàn) trả cho đơn vị vận chuyển (3PL như GHN, Viettel Post).
  * Ghi sổ: `Nợ TK 641 (Chi phí cước vận chuyển)` / `Có TK 112 (Tiền gửi ngân hàng)`.

### 4.3. Khiếu nại, Chargeback và hiện tượng Sàn trừ âm ví (Negative Balance)
* Nếu người mua khiếu nại thành công sau khi sàn đã tất toán tiền cho shop vào kỳ trước, sàn sẽ tạo một bản ghi **Điều chỉnh hồi tố (Retroactive Adjustment)**.
* Số dư ví của người bán trên sàn có thể bị **âm**. Khoản âm này sẽ được cấn trừ tự động vào đợt payout kế tiếp của các đơn hàng mới.
* Omnify giải quyết bằng cách ghi nhận một khoản **Nợ phải trả sàn (Accounts Payable)** thay vì ghi giảm tiền mặt ngay lập tức.

### 4.4. Máy trạng thái thanh toán (Payment Finite State Machine - FSM)

```mermaid
stateDiagram-v2
    [*] --> UNPAID: Khởi tạo đơn hàng

    UNPAID --> PENDING_VERIFICATION: Quét mã QR / Chờ xác nhận
    UNPAID --> CANCELLED: Khách hủy đơn / Quá hạn thanh toán

    PENDING_VERIFICATION --> PAID: Webhook xác thực thành công
    PENDING_VERIFICATION --> FAILED: Giao dịch ngân hàng thất bại
    FAILED --> PENDING_VERIFICATION: Khách thực hiện quét lại

    PAID --> SETTLED: Sàn giải ngân thành công (Escrow Payout)
    PAID --> PARTIALLY_REFUNDED: Hoàn tiền 1 phần đơn hàng
    PAID --> REFUNDED: Trả hàng & Hoàn toàn bộ tiền
    PAID --> DISPUTED: Phát sinh khiếu nại / Chargeback

    DISPUTED --> SETTLED: Shop thắng khiếu nại
    DISPUTED --> REFUNDED: Người mua thắng khiếu nại
    DISPUTED --> NEGATIVE_ADJUSTED: Cấn trừ âm ví sàn vào kỳ sau

    PARTIALLY_REFUNDED --> SETTLED: Phần còn lại được giải ngân
    SETTLED --> [*]
    REFUNDED --> [*]
    CANCELLED --> [*]
    NEGATIVE_ADJUSTED --> [*]
```

---

## 5. ĐỀ XUẤT KIẾN TRÚC HỆ THỐNG ỨNG DỤNG CHO OMNIFY

### 5.1. Sơ đồ kiến trúc Module Payment & Reconciliation (Container Level)
```mermaid
flowchart TB
    subgraph Clients["Tác nhân & Kênh tương tác"]
        POS["POS App (Quầy)"]
        WebStore["Website Bán hàng"]
        ShopeeOpenAPI["Shopee Open API"]
        TikTokShopAPI["TikTok Shop Partner API"]
        BankWebhook["Ngân hàng / OpenBanking Webhook"]
    end

    subgraph OmnifyBackend["Hệ thống Backend Omnify"]
        APIGateway["API Gateway & Auth Verification"]
        
        subgraph PaymentModule["Module Thanh Toán & Đối Soát"]
            PayIngestion["Payment Webhook Ingestion\n(HMAC & Idempotency Key)"]
            ReconWorker["Reconciliation Engine Worker\n(Scheduled BullMQ Job)"]
            FSM["Payment State Machine Controller"]
            LedgerService["Double-Entry Ledger Service"]
        end

        MessageQueue[("Redis BullMQ\nQueues: payment-sync, recon-jobs")]
    end

    subgraph DataStorage["Cơ sở dữ liệu lưu trữ"]
        PostgresDB[("PostgreSQL\n(Ledger, Orders, Settlements)")]
        RedisCache[("Redis Distributed Lock\n& Idempotency Store")]
    end

    POS --> APIGateway
    WebStore --> APIGateway
    BankWebhook --> APIGateway
    ShopeeOpenAPI --> APIGateway
    TikTokShopAPI --> APIGateway

    APIGateway --> PayIngestion
    PayIngestion --> RedisCache
    PayIngestion --> MessageQueue
    MessageQueue --> ReconWorker
    MessageQueue --> FSM
    FSM --> LedgerService
    ReconWorker --> LedgerService
    LedgerService --> PostgresDB
```

### 5.2. Thiết kế Cơ sở dữ liệu chuẩn (PostgreSQL Schema)

```sql
-- 1. Bảng lưu trữ phương thức và cấu hình thanh toán
CREATE TABLE payment_methods (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    workspace_id UUID NOT NULL,
    channel VARCHAR(50) NOT NULL, -- 'SHOPEE', 'TIKTOK_SHOP', 'POS', 'WEBSTORE'
    method_type VARCHAR(50) NOT NULL, -- 'VIETQR', 'MOMO', 'ESCROW_MARKETPLACE', 'COD', 'CASH'
    provider_name VARCHAR(100),
    is_active BOOLEAN DEFAULT TRUE,
    config JSONB DEFAULT '{}', -- Chứa credentials đã mã hóa, QR template
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- 2. Bảng giao dịch thanh toán (Payment Transactions)
CREATE TABLE payment_transactions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    workspace_id UUID NOT NULL,
    order_id UUID NOT NULL,
    payment_method_id UUID REFERENCES payment_methods(id),
    transaction_code VARCHAR(100) UNIQUE NOT NULL, -- Mã giao dịch ngân hàng hoặc mã sàn
    idempotency_key VARCHAR(150) UNIQUE NOT NULL,
    amount DECIMAL(15, 2) NOT NULL,
    currency VARCHAR(10) DEFAULT 'VND',
    status VARCHAR(50) NOT NULL, -- 'UNPAID', 'PENDING', 'PAID', 'PARTIALLY_REFUNDED', 'REFUNDED', 'FAILED'
    metadata JSONB DEFAULT '{}', -- Payload chi tiết từ webhook
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- 3. Bảng quyết toán định kỳ sàn TMĐT (Marketplace Settlements)
CREATE TABLE marketplace_settlements (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    workspace_id UUID NOT NULL,
    shop_id UUID NOT NULL,
    channel VARCHAR(50) NOT NULL, -- 'SHOPEE', 'TIKTOK_SHOP'
    payout_batch_id VARCHAR(100) NOT NULL, -- Mã đợt thanh toán từ sàn
    payout_date TIMESTAMPTZ NOT NULL,
    gross_sales DECIMAL(15, 2) NOT NULL,
    total_fee_deducted DECIMAL(15, 2) NOT NULL,
    net_payout_amount DECIMAL(15, 2) NOT NULL,
    bank_reconciled BOOLEAN DEFAULT FALSE,
    reconciliation_status VARCHAR(50) DEFAULT 'MATCHED', -- 'MATCHED', 'DISCREPANCY', 'PENDING'
    raw_report_url TEXT,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- 4. Bảng danh mục tài khoản kế toán (Chart of Accounts)
CREATE TABLE ledger_accounts (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    workspace_id UUID NOT NULL,
    account_code VARCHAR(20) NOT NULL, -- '111', '112', '113.SP', '131', '511', '641'
    account_name VARCHAR(150) NOT NULL,
    account_type VARCHAR(50) NOT NULL, -- 'ASSET', 'LIABILITY', 'EQUITY', 'REVENUE', 'EXPENSE'
    UNIQUE(workspace_id, account_code)
);

-- 5. Bảng bút toán sổ cái kép (Double-Entry Journal Entries)
CREATE TABLE ledger_entries (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    workspace_id UUID NOT NULL,
    transaction_id UUID REFERENCES payment_transactions(id),
    settlement_id UUID REFERENCES marketplace_settlements(id),
    entry_number VARCHAR(100) UNIQUE NOT NULL,
    entry_date TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    description TEXT NOT NULL,
    debit_account_id UUID REFERENCES ledger_accounts(id),
    credit_account_id UUID REFERENCES ledger_accounts(id),
    amount DECIMAL(15, 2) NOT NULL CHECK (amount > 0),
    correlation_id VARCHAR(100) NOT NULL,
    created_at TIMESTAMPTZ DEFAULT NOW()
);
```

---

## 6. ĐỊNH NGHĨA HOÀN THÀNH CỦA TÀI LIỆU (DEFINITION OF DONE - DoD)

Một tài liệu nghiên cứu và thiết kế hệ thống thanh toán Omnichannel được coi là **Hoàn tất (DONE)** khi và chỉ khi đạt đầy đủ tất cả các tiêu chí sau:

### Tiêu chí 1: Tính Đầy Đủ & Chi Tiết Nghiệp Vụ (Business Completeness)
* [ ] Có đầy đủ giải thích và công thức toán học phân rã ít nhất 5 loại chi phí sàn thực tế (Shopee, TikTok Shop).
* [ ] Phân tích rõ ràng sự khác biệt về chu kỳ dòng tiền giữa Kênh trực tiếp (POS/Web) và Kênh sàn (Escrow & Payout).
* [ ] Nêu rõ quy trình giải quyết ít nhất 3 ca dị biệt thực tế: Hoàn tiền 1 phần, đơn COD bom hàng, và sàn trừ âm ví khi có khiếu nại.

### Tiêu chí 2: Tính Chính Xác Về Mặt Kế Toán & Khoa Học Dữ Liệu (Financial Integrity)
* [ ] Định nghĩa đầy đủ bảng danh mục tài khoản (Chart of Accounts) phù hợp với chuẩn mực kế toán Việt Nam (VAS / Thông tư 133 & 200).
* [ ] Cung cấp bảng ma trận định khoản sổ kép (Ledger Posting Matrix) chứng minh nguyên lý $\sum \text{Debit} = \sum \text{Credit}$ trong mọi trạng thái.

### Tiêu chí 3: Tính Khả Thi Kiến Trúc Kỹ Thuật (Engineering Feasibility)
* [ ] Có sơ đồ luồng dữ liệu (Sequence Diagram) chi tiết cho cả 2 nhánh: Webhook thanh toán VietQR và Đối soát gom đợt sàn.
* [ ] Thể hiện rõ kiến trúc bảo mật: Xác thực HMAC-SHA256, Khóa phân tán Redis Lock, và Cơ chế Idempotency chống lặp giao dịch.
* [ ] Cung cấp schema PostgreSQL hoàn chỉnh, có ràng buộc khóa ngoại, chỉ mục (Index) và kiểu dữ liệu tài chính chính xác (`DECIMAL(15,2)`, không dùng `FLOAT`).

### Tiêu chí 4: Chuẩn Mực Báo Cáo Đồ Án HCMUT (Academic Standards)
* [ ] Văn phong học thuật, sử dụng thuật ngữ chuyên ngành tiếng Việt chuẩn mực kèm thuật ngữ tiếng Anh đối chiếu trong ngoặc đơn.
* [ ] Toàn bộ biểu đồ kiến trúc, luồng nghiệp vụ và trạng thái phải được vẽ bằng định dạng **Mermaid chuẩn**, hiển thị rõ ràng trực quan.
* [ ] Có đầy đủ danh mục tài liệu tham khảo chính thống (Shopee Open API docs, TikTok Shop Partner docs, VietQR EMVCo spec).

---

## 7. TÀI LIỆU THAM KHẢO & QUY CHUẨN KỸ THUẬT

1. **Shopee Open Platform Documentation:**
   * Payment & Escrow API: `https://open.shopee.com/documents/v2/v2.payment.get_escrow_detail`
   * Settlement Accounting Guide for Cross-border and Local Sellers (2024-2025).
2. **TikTok Shop Partner Center Open API:**
   * Finance & Settlement API Reference: `https://partner.tiktokshop.com/doc/page/settlement_api`
   * Order Statement & Adjustment Breakdown Guidelines.
3. **VietQR / NAPAS Specification:**
   * Hướng dẫn tiêu chuẩn thanh toán qua mã QR trên hạ tầng chuyển mạch tài chính quốc gia (EMVCo QR Code Merchant-Presented Mode).
4. **Martin Fowler:**
   * *Accounting Patterns & Event Sourcing in Distributed Systems* (Patterns of Enterprise Application Architecture).
5. **Bộ Tài chính Việt Nam:**
   * Thông tư 200/2014/TT-BTC & Thông tư 133/2016/TT-BTC về chế độ kế toán doanh nghiệp (Hệ thống tài khoản và phương pháp hạch toán).

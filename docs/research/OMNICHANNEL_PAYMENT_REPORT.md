---
title: "Định hướng Thanh toán POS & Web"
summary: "Khảo sát 3 hướng tích hợp thanh toán tại quầy (Core Banking, Payment Gateway, Open Banking VietQR) và cơ chế chống nhân đôi giao dịch."
owner: Nguyễn Miên Phú
status: draft
updated: 2026-10-10
---

# BÁO CÁO NGHIÊN CỨU NGHIỆP VỤ & ĐỊNH HƯỚNG KIẾN TRÚC: HỆ THỐNG THANH TOÁN OMNICHANNEL

---

## 1. BỐI CẢNH & BÀI TOÁN THANH TOÁN TẠI QUẦY (POS & WEB)

Trong mô hình bán lẻ đa kênh (Omnichannel), các kênh sàn TMĐT (Shopee, TikTok Shop) đã có hạ tầng thanh toán khép kín do sàn tự vận hành. Vấn đề nhức nhối nhất mà hệ thống Omnify cần trực tiếp giải quyết nằm ở **Kênh bán hàng trực tiếp (POS tại quầy thu ngân và Website bán lẻ riêng)**:

### 3 thách thức cốt lõi tại quầy thu ngân:
1. **Độ trễ xác nhận thanh toán (Checkout Latency):** Khách quét mã QR chuyển khoản nhưng nhân viên thu ngân phải chờ 1–2 phút, liên tục hỏi chủ shop xem "tiền đã về tài khoản chưa" rồi mới dám in hóa đơn, gây tắc nghẽn hàng chờ tại quầy.
2. **Sai sót nội dung và số tiền:** Khách chuyển khoản thủ công rất dễ nhập sai số tiền hoặc quên ghi mã đơn hàng, dẫn đến việc thu ngân không thể khớp đơn tự động.
3. **An toàn giao dịch & Chống trùng lặp:** Đảm bảo webhook thông báo từ hệ thống thanh toán không bị giả mạo và không bị nhân đôi giao dịch (trừ kho 2 lần hoặc in 2 hóa đơn) khi mạng internet chập chờn.

---

## 2. PHÂN TÍCH VÀ SO SÁNH BA HƯỚNG TIẾP CẬN LỚN (MACRO LEVEL)

Đối với bài toán: *"Hệ thống Omnify nên tích hợp thanh toán như thế nào?"*, nhóm nghiên cứu khảo sát 3 hướng giải pháp kiến trúc ở mức vĩ mô:

```mermaid
flowchart TD
    subgraph H1["HƯỚNG 1: TRỰC TIẾP NGÂN HÀNG (CORE BANKING API)"]
        direction TB
        Evt1["Khách chuyển khoản"] --> BankDirectConnect["Core Banking của từng Ngân hàng\n(Vietcombank, MB, Techcombank API)"]
        BankDirectConnect --> Webhook1["Webhook trực tiếp từ Ngân hàng"]
        Webhook1 --> POS1["Xác nhận đơn tại POS"]
    end

    subgraph H2["HƯỚNG 2: CỔNG THANH TOÁN & OPEN BANKING HUB"]
        direction TB
        Evt2["Khách quét QR / Cà thẻ"] --> Aggregator["Cổng trung gian\n(VNPay, MoMo, Casso)"]
        Aggregator --> Webhook2["Webhook chuẩn hóa (1 - 3 giây)"]
        Webhook2 --> POS2["POS tự động nhảy Đã thanh toán"]
    end

    subgraph H3["HƯỚNG 3: VÍ ĐIỆN TỬ / TÀI KHOẢN NỘI BỘ"]
        direction TB
        Evt3["Khách chọn ví Omnify"] --> VirtualPay["Trừ số dư ví khách / Cộng ví shop\n(Database Transaction)"]
        VirtualPay --> POS3["Xác nhận thanh toán tức thời (0s)"]
    end
```

### 2.1. Chi tiết 3 hướng tiếp cận lớn

* **Hướng 1: Kết nối trực tiếp Ngân hàng (Direct Bank Integration):**
  * *Cơ chế:* Ký hợp đồng dịch vụ trực tiếp với từng ngân hàng (Vietcombank, MB, Techcombank) và kết nối cổng Open Banking B2B / Corporate API của họ.
  * *Ưu điểm:* Bảo mật cấp ngân hàng, không qua đơn vị trung gian nào.
  * *Hạn chế:* Thủ tục pháp lý phức tạp (cần tư cách pháp nhân ký với từng bank); mỗi ngân hàng một chuẩn API và webhook riêng; dễ gián đoạn khi từng ngân hàng bảo trì.
* **Hướng 2: Sử dụng Cổng thanh toán trung gian & Open Banking Hub (Intermediary Gateway/Hub):**
  * *Cơ chế:* Tích hợp thông qua một bên thứ ba đã chuẩn hóa sẵn giao thức kết nối tài chính liên ngân hàng.
  * *Ưu điểm:* Triển khai nhanh chóng, chỉ cần xây dựng 1 Webhook receiver duy nhất; giải quyết triệt để bài toán tự động in hóa đơn tại quầy.
  * *Hạn chế:* Phụ thuộc vào hạ tầng trung gian; có phát sinh chi phí giao dịch hoặc phí duy trì dịch vụ.
* **Hướng 3: Ví điện tử / Tài khoản thanh toán nội bộ (In-house Virtual Wallet):**
  * *Cơ chế:* Omnify tự phát triển ví số dư nội bộ khép kín. Người mua nạp tiền vào ví trước, khi mua hàng hệ thống trừ số dư ví người mua và cộng vào ví shop ngay trên Database của Omnify.
  * *Ưu điểm:* Tốc độ tức thời (0 giây), hoàn toàn độc lập với hệ thống ngân hàng bên ngoài.
  * *Hạn chế:* Đòi hỏi khách hàng phải nạp tiền trước (rào cản tâm lý người mua); phức tạp về quản lý an toàn số dư tài chính và quy trình nạp/rút tiền.

### 2.2. Bảng so sánh tổng hợp 3 hướng tiếp cận lớn

| Tiêu chí so sánh | Hướng 1: Trực tiếp Ngân hàng | Hướng 2: Cổng trung gian / Hub | Hướng 3: Ví điện tử nội bộ |
| :--- | :--- | :--- | :--- |
| **Bên xử lý kỹ thuật** | Từng ngân hàng riêng lẻ. | Các đơn vị trung gian chuyên trách. | Hệ thống Omnify tự xử lý. |
| **Dòng tiền thực tế** | Đi thẳng về tài khoản của shop. | Đi thẳng về shop hoặc qua cổng thu hộ. | Lưu chuyển trong ví nội bộ. |
| **Tốc độ xác nhận tại POS** | Phụ thuộc ngân hàng (vài giây - vài phút). | **Rất nhanh (1 – 3 giây qua Webhook).** | Tức thời (0 giây) trên DB. |
| **Độ phức tạp tích hợp** | Cao (Phân mảnh theo từng ngân hàng). | **Thấp nhất (Chỉ cần 1 Webhook chuẩn).** | Rất cao (Cần quản lý số dư, nạp/rút). |
| **Tính khả thi cho Đồ án** | Khó xin API doanh nghiệp từ ngân hàng. | **Khả thi nhất cho mô hình bán lẻ mở.** | Phức tạp, dễ làm loãng phạm vi đề tài. |

> **QUYẾT ĐỊNH CỦA NHÓM:**  
> Lựa chọn **Hướng 2 (Cổng thanh toán trung gian & Open Banking Hub)** làm giải pháp kiến trúc chính vì đây là mô hình tối ưu nhất cho bán lẻ đa kênh, cân bằng giữa tốc độ tích hợp, tính tự động hóa tại quầy và khả năng hiện thực hóa trong đồ án.

---

## 3. KHẢO SÁT & SO SÁNH CÁC CỔNG THANH TOÁN TRUNG GIAN (MICRO LEVEL)

Trong Hướng 2, nhóm tiếp tục khảo sát 3 đơn vị đại diện cho 3 mô hình cổng thanh toán phổ biến nhất tại thị trường Việt Nam: **VNPay, MoMo, và Casso (Open Banking Hub)**.

### 3.1. Bảng so sánh chi tiết 3 mô hình giải pháp

| Tiêu chí | Cổng VNPay | Ví/Cổng MoMo | Open Banking Hub (Casso / PayOS) |
| :--- | :--- | :--- | :--- |
| **Bản chất mô hình** | **Payment Gateway truyền thống** | **Ví điện tử & Cổng trung gian** | **Open Banking / Webhook Sync** |
| **Dòng tiền thực tế** | Tiền vào tài khoản VNPay $\rightarrow$ Đối soát trả shop sau (T+1). | Tiền vào tài khoản MoMo $\rightarrow$ Đối soát rút về sau. | **Tiền vào thẳng 100% tài khoản ngân hàng của chủ shop tức thì.** |
| **Phương thức hỗ trợ** | Thẻ quốc tế (Visa/Mastercard), ATM nội địa, VNPay-QR. | Ví điện tử MoMo, Thẻ tín dụng, Quét mã QR MoMo. | **Chuyển khoản liên ngân hàng 24/7 (VietQR chuẩn Napas).** |
| **Yêu cầu pháp lý tích hợp** | **Bắt buộc Giấy phép ĐKKD Doanh nghiệp**, ký hợp đồng dịch vụ. | Bắt buộc Giấy phép ĐKKD Doanh nghiệp (với tài khoản Merchant). | **Cá nhân hay Doanh nghiệp đều tích hợp được dễ dàng.** |
| **Biểu phí dịch vụ** | Thu phí % theo từng giao dịch (1.1% – 2.5% / đơn). | Thu phí % theo từng giao dịch (1.5% – 2.2% / đơn). | Miễn phí hoặc phí thuê bao tháng cố định (~100.000đ - 200.000đ/tháng). |
| **Trải nghiệm tại quầy POS** | Mở App ngân hàng quét VNPay-QR hoặc quẹt thẻ POS. | Mở App MoMo quét mã hoặc nhập OTP. | **Mở bất kỳ App ngân hàng nào để quét mã VietQR.** |
| **Tính khả thi cho Đồ án** | **Khó:** Không cấp API Production cho sinh viên/cá nhân, sandbox hạn chế. | **Trung bình:** Cần duyệt tài khoản đối tác doanh nghiệp. | **Rất cao:** Test được bằng tài khoản ngân hàng thật ngay lập tức. |

### 3.2. Quyết định lựa chọn giải pháp: Chọn Casso & VietQR

Nhóm quyết định chọn **Casso (Open Banking Hub)** kết hợp **VietQR** làm giải pháp hạt nhân cho Omnify dựa trên 3 lý do chiến lược:
1. **Phù hợp thói quen người dùng Việt Nam:** Hơn 80% giao dịch thanh toán không tiền mặt tại quầy bán lẻ hiện nay là **quét mã VietQR** thông qua ứng dụng Mobile Banking của các ngân hàng.
2. **Tối ưu dòng tiền và chi phí cho chủ shop:** Tiền chuyển thẳng 100% vào tài khoản ngân hàng của chủ shop ngay lập tức (không bị giam vốn T+1), đồng thời không mất phí chiết khấu 1.1% - 2.5% trên từng đơn hàng như cổng VNPay/MoMo.
3. **Tính khả thi triển khai và kiểm thử thực tế:** Casso hỗ trợ tài khoản ngân hàng cá nhân, cho phép nhóm kiểm thử và demo luồng thanh toán thực tế trực quan ngay trong buổi báo cáo đồ án mà không bị vướng mắc thủ tục pháp lý doanh nghiệp.

*(Lưu ý về mở rộng: Hệ thống vẫn được thiết kế theo mô hình **Adapter Pattern**, sẵn sàng tích hợp thêm VNPay khi chủ shop có nhu cầu quẹt thẻ tín dụng quốc tế trong tương lai).*

---

## 4. THIẾT KẾ KỸ THUẬT CHI TIẾT CHO GIẢI PHÁP ĐƯỢC CHỌN (CASSO & VIETQR)

### 4.1. Cơ chế sinh mã VietQR động (Dynamic VietQR)
Để tự động hóa hoàn toàn việc nhận biết đơn hàng tại quầy:
1. Khi nhân viên bấm "Thanh toán", POS gửi yêu cầu tạo mã QR kèm:
   * Số tài khoản ngân hàng của chủ shop.
   * Số tiền chính xác của đơn hàng.
   * **Nội dung chuyển khoản độc nhất (Payment Memo):** Định dạng chuẩn `OMNI <ORDER_ID>` (Ví dụ: `OMNI 89234`).
2. Màn hình hiển thị mã QR động. Khách quét mã thì ứng dụng ngân hàng sẽ tự điền chính xác số tiền và nội dung `OMNI 89234`, loại bỏ hoàn toàn sai sót do con người.

### 4.2. Xác thực an toàn Webhook bằng chữ ký số HMAC-SHA256
Để ngăn chặn kẻ gian giả mạo Webhook gửi báo "Đã thanh toán":
* Mọi request webhook từ Casso gửi sang Omnify đều kèm header chữ ký số bí mật `X-Signature`.
* Hệ thống Omnify tính toán chữ ký kiểm tra độc lập:

$$\text{Calculated\_Signature} = \text{HMAC-SHA256}(\text{Raw\_Payload\_Body}, \text{Casso\_Secret\_Key})$$

* Sử dụng thuật toán so sánh chuỗi thời gian bất biến (**Constant-time comparison**) để chặn đứng tấn công dò khóa (Timing Attack). Nếu chữ ký không khớp, hệ thống từ chối request (`401 Unauthorized`) ngay lập tức.

### 4.3. Đảm bảo tính bất biến (Idempotency) và Khóa phân tán (Distributed Lock)
* **Chống thanh toán trùng (Idempotency Key):** Khi đường truyền mạng chập chờn, Casso có thể gửi lại Webhook 2–3 lần. Hệ thống sinh khóa `idempotency_key = transaction_id + order_id`. Nếu giao dịch đã được xử lý trước đó, hệ thống trả về `200 OK` ngay lập tức mà không thực hiện lại logic đơn hàng.
* **Khóa phân tán (Redis Lock):** Khóa xử lý đơn hàng trong 5 giây (`lock:order:<order_id>`) để loại bỏ nguy cơ 2 webhook đến cùng lúc gây xung đột luồng dữ liệu (Race Condition).

---

## 5. XỬ LÝ CÁC CA DỊ BIỆT TRONG THANH TOÁN (EDGE CASES)

```mermaid
stateDiagram-v2
    [*] --> UNPAID: Tạo đơn hàng tại quầy

    UNPAID --> PENDING: Hiển thị mã VietQR động
    UNPAID --> CANCELLED: Khách hủy hoặc Quá hạn thanh toán

    PENDING --> PAID: Webhook Casso xác thực thành công
    PENDING --> UNDERPAID: Khách chuyển thiếu tiền
    PENDING --> OVERPAID: Khách chuyển thừa tiền
    
    UNDERPAID --> PAID: Khách quét chuyển bổ sung phần thiếu
    OVERPAID --> PAID: Thu ngân thối lại tiền mặt thừa cho khách

    PAID --> REFUNDED: Trả hàng và Hoàn tiền
    PAID --> [*]
    CANCELLED --> [*]
```

1. **Khách hàng chuyển sai số tiền:**
   * *Chuyển thiếu tiền:* Chuyển trạng thái đơn sang `UNDERPAID`, hiển thị số tiền còn thiếu trên POS để thu ngân nhắc khách chuyển bổ sung.
   * *Chuyển thừa tiền:* Ghi nhận trạng thái `OVERPAID`, đơn hàng vẫn được xác nhận thành công nhưng màn hình POS nhắc thu ngân thối lại tiền mặt thừa cho khách.
2. **Xử lý Timeout đơn hàng:**
   * Mỗi mã VietQR động có thời hạn hiệu lực là 10 phút. Nếu quá hạn không có webhook thanh toán, đơn tự động hủy (`CANCELLED`) để nhả số lượng tồn kho đã giữ chỗ.
3. **Quy trình Hoàn tiền (Refund Processing):**
   * Quản lý trạng thái hoàn tiền toàn bộ (`REFUNDED`) khi khách đổi/trả sản phẩm tại quầy, cập nhật hoàn trả tồn kho và lưu vết kiểm toán giao dịch.

---

## 6. SƠ ĐỒ KHỐI KIẾN TRÚC MODULE THANH TOÁN (PAYMENT MODULE ARCHITECTURE)

Kiến trúc Module Thanh toán được thiết kế phân tầng rõ ràng, chuẩn hóa luồng tích hợp VietQR qua Casso:

```mermaid
flowchart TB
    subgraph ClientLayer["GIAO DIỆN BÁN HÀNG"]
        POS_UI["Giao diện Thu ngân tại quầy (POS)"]
        Web_UI["Website Bán hàng riêng"]
    end

    subgraph OmnifyPaymentModule["MODULE THANH TOÁN OMNIFY"]
        QRService["Dịch vụ Sinh mã VietQR động\n(Tạo mã QR kèm Order ID & Số tiền)"]
        WebhookHandler["Bộ Tiếp nhận & Xác thực Webhook\n(Kiểm tra HMAC & Idempotency Key)"]
        PaymentFSM["Bộ Điều khiển Trạng thái\n(PENDING / PAID / TIMEOUT)"]
        PaymentRepo[("Cơ sở dữ liệu Giao dịch\n(Transactions & Payment Logs)")]
    end

    subgraph ExternalProvider["DỊCH VỤ TRUNG GIAN"]
        Casso["Casso Open Banking Hub\n(Lắng nghe biến động số dư ngân hàng)"]
        VNPay["Cổng VNPay / MoMo\n(Dự phòng mở rộng qua Adapter)"]
    end

    subgraph Bank["NGÂN HÀNG CỦA SHOP"]
        ShopBank["Tài khoản Ngân hàng của Chủ Shop"]
    end

    POS_UI -->|1. Yêu cầu thanh toán| QRService
    Web_UI -->|1. Yêu cầu thanh toán| QRService
    QRService -->|2. Trả mã VietQR động| POS_UI
    QRService -->|2. Trả mã VietQR động| Web_UI

    POS_UI -.->|Khách quét mã VietQR| ShopBank
    ShopBank -.->|Biến động số dư| Casso
    Casso -->|3. Bắn Webhook 1-3 giây| WebhookHandler
    VNPay -.->|Webhook mở rộng| WebhookHandler

    WebhookHandler -->|4. Xác thực hợp lệ| PaymentFSM
    PaymentFSM -->|5. Lưu vết giao dịch| PaymentRepo
    PaymentFSM -.->|6. Tự động in bill| POS_UI
```

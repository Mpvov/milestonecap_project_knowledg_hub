# Danh sách điểm cần vá trên báo cáo `v1` (gửi nhóm rà soát)

Tài liệu tổng hợp 9 điểm cần chỉnh sửa hoặc bổ sung trên bản thảo Google Doc `HK261-DAGD1_2310856_2310979_2312658` (tab `v1`) sau khi tách mục `2.2` (*Nghiên cứu quản lý dữ liệu gốc và mô hình hóa sản phẩm*) và lên khung thiết kế `3.2.4` (*Thiết kế cơ sở dữ liệu mức logic và ánh xạ đa kênh*). Các mục trong tài liệu này chỉ ghi nhận lỗi và hướng vá để cả nhóm kiểm tra trước khi ghép vào báo cáo tổng hợp; file này không sửa trực tiếp vào Google Doc.

## Nhóm 1. Lỗi cấu trúc và biên tập

### 1. Lặp nguyên văn tiểu mục `3.2.13` và `3.2.6`

- **Vấn đề:** Nội dung mục `3.2.13` (*Bất biến kho và chính sách phân bổ*) trùng nguyên văn với mục `3.2.6` cùng tên.
- **Sửa chỗ nào:** Mục `3.2.13` (ngay sau nhóm use-case, trước `3.2.5. Quy trình xử lý dữ liệu đồng bộ`) và mục `3.2.6` (cuối Chương 3).
- **Vì sao:** Lặp toàn bộ một mục khiến đánh số Chương 3 bị gãy (`3.2.13` xuất hiện trước `3.2.5` và `3.2.6`) và tạo ấn tượng biên tập thiếu rà soát khi hội đồng đọc.
- **Sửa như thế nào:** Xóa hoàn toàn mục `3.2.13`, chỉ giữ lại một bản duy nhất tại `3.2.6` (đánh số lại thành `3.2.7` sau khi chèn `3.2.4` mới) và rà lại các liên kết tham chiếu trỏ tới mục bất biến kho.

### 2. Nhảy số mục từ `3.1.1` sang `3.1.3`

- **Vấn đề:** Thiếu tiêu đề `3.1.2` giữa `3.1.1. Đối tượng sử dụng và phạm vi dữ liệu` và `3.1.3. Yêu cầu chức năng`.
- **Sửa chỗ nào:** Phần `3.1` trong Chương 3 (các mục từ `3.1.3` trở đi).
- **Vì sao:** Nhảy số tiêu đề làm lệch mục lục tự động và gây khó tra cứu khi người phản biện đối chiếu mã mục.
- **Sửa như thế nào:** Kiểm tra xem có nội dung `3.1.2` nào bị mất khi dán từ bản thảo cũ hay không; nếu không có thì đánh số lại `3.1.3` thành `3.1.2` (cùng toàn bộ tiểu mục con `3.1.2.1` đến `3.1.2.9`) và cập nhật các dẫn chiếu liên quan.

### 3. Sót ghi chú nháp và chỗ giữ nội dung chưa hoàn thiện

- **Vấn đề:** Còn ba câu ghi chú tự hỏi trong nội dung chính và một mục để nguyên dòng tiếng Anh giữ chỗ.
- **Sửa chỗ nào:** Mục `1.2.2` (*"Có phân tích hạn chế hiện tại cần cải thiện không"*), `1.2.3` (*"=> Có kết quả nghiên cứu không"*), `1.2.5` (*"=> Tóm tắt kết quả ghi nhận của nghiên cứu"*) và `4.2. Hướng phát triển` (*"Coming soon…"*).
- **Vì sao:** Ghi chú nháp và dòng `"Coming soon…"` làm giảm độ tin cậy của báo cáo chính thức khi nộp hội đồng.
- **Sửa như thế nào:** Xóa ba câu hỏi nháp và bổ sung 1 đến 2 câu kết luận ngắn cho từng mục (`1.2.2`: nêu hạn chế thiếu minh bạch cơ chế nội bộ của Haravan/Sapo; `1.2.3`: chốt số liệu xu hướng chuyển kênh trong nghiên cứu Gallino & Moreno 2014; `1.2.5`: nêu tóm tắt kết quả mô hình bất biến cục bộ của Bailis và cộng sự 2014). Viết tối thiểu 3 gạch đầu dòng ngắn gọn cho `4.2. Hướng phát triển` bám theo danh sách giả định kiểm chứng ở cuối `2.2.6`.

### 4. Văn phong khẩu ngữ trong bảng so sánh mục Đồng bộ cũ

- **Vấn đề:** Hai bảng so sánh trong mục `2.2` cũ (sẽ chuyển thành `2.3`) dùng từ ngữ đời thường thiếu tính học thuật.
- **Sửa chỗ nào:** `Bảng 3` ở mục `2.2.4` cũ (*"gói cloud miễn phí hoặc giá rẻ"*) và `Bảng 4` ở mục `2.2.6` cũ (*"Đơn nổ cùng lúc"*, *"bắn 2 đợt"*, *"dung tích xô"*).
- **Vì sao:** Báo cáo ĐACN yêu cầu văn phong kỹ thuật chuẩn xác, tránh từ lóng gây hiểu mơ hồ khi đối chiếu thuật toán.
- **Sửa như thế nào:** Thay cụm khẩu ngữ bằng thuật ngữ chuẩn: *"gói cơ sở dữ liệu đám mây cấu hình thấp"*, *"lưu lượng đột biến đồng thời (burst)"*, *"gửi hai loạt yêu cầu sát ranh giới cửa sổ thời gian"*, *"sức chứa bộ chứa token (bucket capacity)"*.

## Nhóm 2. Đồng bộ bố cục và dẫn chứng sau khi chèn `2.2` và `3.2.4`

### 5. Cập nhật số hướng nghiên cứu, số thứ tự mục, bảng và trích dẫn

- **Vấn đề:** `v1` đang mô tả 3 hướng nghiên cứu, chưa có vị trí cho mục `2.2` mới (*Quản lý dữ liệu gốc và mô hình hóa sản phẩm*) và mục `3.2.4` mới (*Thiết kế cơ sở dữ liệu mức logic*).
- **Sửa chỗ nào:** Các mục `1.1.3`, `1.3.1`, đoạn dẫn đầu Chương 2, mục `2.3.7` cũ (*"Kết quả tổng hợp của ba hướng nghiên cứu"*), `Bảng 86`, toàn bộ số hiệu bảng và danh mục tài liệu tham khảo cuối bài.
- **Vì sao:** Sau khi chèn `2.2` (đẩy Đồng bộ cũ thành `2.3`, Xác thực cũ thành `2.4`) và chèn `3.2.4` (đẩy `3.2.5` cũ thành `3.2.6`, `3.2.6` cũ thành `3.2.7`), các tham chiếu cũ sẽ trỏ sai mục và trùng số bảng/số trích dẫn `[1]`–`[12]`.
- **Sửa như thế nào:** Sửa `"ba hướng nghiên cứu"` thành `"bốn hướng nghiên cứu"` tại các vị trí nêu trên (tổng hợp thêm hướng *Quản lý dữ liệu gốc và mô hình hóa sản phẩm*); đánh lại số mục con Chương 2 và Chương 3 nối tiếp; khi ghép `report/sec2_2_final.md` và bản chốt `3.2.4` vào báo cáo tổng hợp, đánh lại `Bảng 1`–`Bảng 8` và trích dẫn `[1]`–`[12]` nối tiếp toàn báo cáo theo thứ tự xuất hiện đầu tiên. Đồng thời kiểm tra dòng bị dính bảng ở cuối `Bảng 10` (`UC-068` dính chuỗi `78 ### 3.2.5. Thiết kế Sync Engine 3 lớp...`) để tách dòng sạch.

### 6. Bổ sung số liệu chế tài thực tế tại Việt Nam ở Chương 1

- **Vấn đề:** Mục `1.1.2. Phát biểu bài toán` chưa có số liệu định lượng về mức phạt của sàn tại Việt Nam khi bán vượt tồn hoặc giao trễ.
- **Sửa chỗ nào:** Mục `1.1.2. Phát biểu bài toán`.
- **Vì sao:** Có số liệu chế tài chung ngay từ Chương 1 giúp dẫn chứng nhất quán cho cả mục `2.2` (dữ liệu gốc, ánh xạ mã) lẫn mục `2.3` (đồng bộ tồn kho), tránh lặp lại số liệu ở nhiều mục.
- **Sửa như thế nào:** Bổ sung ngắn gọn hai mốc chế tài (kèm nguồn tài liệu người bán chính thức của sàn tại Việt Nam): Shopee áp dụng điểm phạt Sao Quả Tạ khi tỷ lệ đơn hàng không thành công (NFR) đạt ngưỡng từ 10% trở lên; TikTok Shop trừ điểm tình trạng tài khoản (AHR) và có thể giới hạn trần đơn hàng khi tỷ lệ hủy đơn do người bán (SFCR) từ 10% trở lên.

## Nhóm 3. Vá kỹ thuật khớp thiết kế đồng bộ đã chốt với GVHD (05/12)

### 7. Làm rõ nhãn công nghệ trong kiến trúc container là phương án dự kiến

- **Vấn đề:** Mục `3.2.2. Kiến trúc tổng thể ở mức container` nêu cứng *"ứng dụng web viết bằng React với công cụ xây dựng Vite. Kong Gateway tiếp nhận yêu cầu..."*, dễ hiểu nhầm là stack đã khóa bằng ADR.
- **Sửa chỗ nào:** Đoạn đầu mục `3.2.2` và chú thích `Hình 4`.
- **Vì sao:** Theo quy ước của `docs/ARCHITECTURE.md` (và luật dự án), nhãn công nghệ trên sơ đồ C4 ở giai đoạn chuyên ngành chỉ là dự kiến cho tới khi có ADR chốt cứng trong `docs/decisions/`.
- **Sửa như thế nào:** Thêm câu ghi chú ngay dưới `Hình 4` hoặc trong đoạn đầu `3.2.2`: nêu rõ tên công nghệ cụ thể (`React`, `Vite`, `Kong Gateway`) là lựa chọn dự kiến để minh họa luồng triển khai container và có thể điều chỉnh khi nhóm lập ADR trước giai đoạn ĐATN.

### 8. Vá cơ chế đồng bộ nâng cao còn thiếu trong `3.2.5` cũ và `2.1.3`–`2.1.5`

- **Vấn đề:** Đặc tả `Sync Engine` (`3.2.5` cũ, sẽ thành `3.2.6`) và khảo sát API sàn (`2.1.3`–`2.1.5`) chưa thể hiện đầy đủ các cơ chế chống dội ngược, giữ chỗ nguyên tử và ngoại lệ kho sàn đã chốt với GVHD ngày 05/12.
- **Sửa chỗ nào:** Mục `3.2.5.1` (lớp tiếp nhận), `3.2.5.2` (lớp lõi và ranh giới giao dịch), `3.2.5.4` (lớp gửi ra và gom thay đổi) và các mục khảo sát `2.1.3`–`2.1.5`.
- **Vì sao:** Thiếu các cơ chế này khiến thiết kế dễ gặp vòng lặp cập nhật vô hạn (*Echo Loop*), bán vượt tồn khi tranh chấp ghi cao, đẩy nhầm tồn kho 0 bị trễ và ghi đè nhầm tồn kho do sàn tự vận hành.
- **Sửa như thế nào:** Bổ sung bốn điểm ngắn gọn vào đúng từng mục:
  1. Tại `3.2.5.1`: cơ chế **Anti-Echo Loop** dựa trên cặp `last_pushed_qty` và `last_pushed_at` để bỏ qua webhook phản hồi do chính hệ thống vừa đẩy lên.
  2. Tại `3.2.5.2`: cơ chế giữ chỗ nguyên tử bằng **Redis Lua Script** cho luồng tải cao, kèm đường dự phòng giao dịch trực tiếp trên **PostgreSQL** (`FOR UPDATE` / cập nhật có điều kiện) khi Redis không sẵn sàng.
  3. Tại `3.2.5.4`: ưu tiên **Zero-Stock Bypass** (đẩy ngay khi tồn về 0, bỏ qua thời gian chờ gom thay đổi) và cập nhật theo kiểu **State-based Overwrite** (đẩy số lượng đích thay vì cộng/trừ tương đối).
  4. Tại `2.1.3`–`2.1.5`: ghi chú rõ trường `total_reserved_stock` cho hàng khóa Flash Sale trên Shopee và nguyên tắc loại trừ kho do TikTok vận hành (FBT) khỏi luồng ghi đè tồn kho tự động.

### 9. Mở rộng mục bất biến kho và chính sách phân bổ (`3.2.6` cũ / `3.2.7` mới)

- **Vấn đề:** Công thức `A = max(0, H - R - S)` hiện tại mới xét một kho đơn lẻ cho SKU thường, chưa có lượng khóa chiến dịch, đa kho và gói bán ảo (*Virtual Bundle*).
- **Sửa chỗ nào:** Mục `3.2.6. Bất biến kho và chính sách phân bổ` (sẽ đánh số thành `3.2.7`).
- **Vì sao:** Khi cửa hàng chạy Flash Sale, bán từ nhiều kho hoặc bán combo ảo (như combo 1 áo + 2 đôi tất), công thức một kho đơn lẻ sẽ tính sai lượng có thể bán và gây bán vượt tồn thực tế.
- **Sửa như thế nào:** Giữ nguyên công thức nền và mở rộng ba nội dung:
  1. Bổ sung đại lượng tồn khóa cứng `L` (ví dụ tồn khóa cho Flash Sale hoặc hàng lỗi chờ xử lý) và công thức tổng hợp đa kho `ATP_global` bằng tổng tồn khả dụng của các kho được phép bán online.
  2. Bổ sung công thức nút thắt cổ chai cho gói bán ảo: `ATP_bundle(b) = min_i floor(ATP(i) / q_i)`. Ví dụ thực tế: kho có 10 áo `TSHIRT-BLU-M` và 7 đôi tất `SOCK-WHT-L`; gói combo gồm 1 áo và 2 đôi tất bán được tối đa `min(floor(10/1), floor(7/2)) = 3` gói. Khi bán 1 gói, hệ thống trừ 1 áo và 2 tất, tồn còn 9 áo, 5 tất và lượng combo hiển thị tự cập nhật về `min(9, floor(5/2)) = 2` gói.
  3. Thêm bảng ngắn so sánh 3 chế độ phân bổ tồn đa kênh: **Shared Pool + Buffer** (dùng chung toàn kho kèm tồn an toàn, tối ưu quay vòng vốn), **Ratio / Quota** (chia tỷ lệ hoặc hạn ngạch cố định cho từng kênh để tránh kênh lớn hút hết hàng) và **Isolated Campaign Pool** (tách rổ tồn riêng cho chiến dịch Flash Sale để không ảnh hưởng luồng bán thường).

---
trigger: glob
globs: report/**/*.md
paths:
  - "report/**/*.md"
---
# Quy tắc biên tập báo cáo học thuật trong `report/`

Áp dụng cho mọi bản nháp và bản chốt báo cáo ĐACN trong `report/`. Mỗi quy tắc đúc kết trực tiếp từ quá trình rà soát mục `2.2.1` và `2.2.2`.

1. **Không viết đoạn dẫn liệt kê dàn ý dưới tiêu đề cấp 2 (`## 2.2`):** Đi thẳng vào tiểu mục `.1` để đồng bộ với `2.1`–`2.3` của `v1`; bỏ mọi câu meta-commentary kiểu *"Mục này lần lượt..."* hay *"Tiểu mục này dừng ở việc..."*.
2. **Giữ độ sâu tối đa 3 cấp đánh số (`2.2.x`):** Không chia mục cấp 4 (`2.2.2.1`) cho các phương án ngắn; trình bày từng phương án bằng đoạn văn độc lập mở đầu cụm in đậm (`**...**`, không gạch đầu dòng, câu dẫn trước kết thúc bằng dấu `.`) kèm ví dụ cụ thể trước bảng tổng hợp.
3. **Bảng so sánh phải gọn, tự giải thích (*Self-explanatory*) và không lặp văn bản:**
   - Ô bảng chỉ chứa cụm từ súc tích (khoảng 10–20 từ), không nhồi văn dài hoặc ví dụ dài vào ô; không dùng dấu `/` viết tắt kiểu ghi chú (*"tạo/sửa"* → *"tạo và sửa"*).
   - Văn bản chỉ giải thích cơ chế kèm ví dụ và rút ra lập luận chọn phương án; không lặp lại cột đã mô tả ở đoạn văn trên và không lặp cùng một giới hạn quá hai vị trí.
   - Tiêu đề bảng và tên cột phải đọc hiểu độc lập (nêu rõ phạm vi đối chiếu, tránh đặt viết tắt chưa giải nghĩa trong tiêu đề cột); khi dàn trang sang Word/Google Docs/LaTeX ưu tiên kiểu 3 đường kẻ ngang tối giản (bỏ đường dọc, kẻ ngang xám mờ giữa các hàng nếu ô nhiều dòng).
4. **Danh sách liệt kê phải có phân tích nhân–quả và đồng nhất ngữ pháp:** Tránh gạch đầu dòng suông thiếu chiều sâu; các mục trong cùng danh sách phải song song cấu trúc ngữ pháp.
5. **Cấm tuyệt đối dấu gạch ngang dài (`—`, U+2014):** Thay hoàn toàn bằng dấu phẩy `,`, hai chấm `:`, ngoặc đơn `(...)` hoặc tách câu `.` (được chặn tự động khi chạy `scripts/check_final_lock.ps1 -Approve`).
6. **Chuẩn thuật ngữ và chữ viết tắt theo IEEE và `v1`:**
   - Từ viết tắt đã định nghĩa trước trong báo cáo (`API`, `SKU`) dùng trực tiếp; từ viết tắt mới (`SPU`, `MDM`) mở ngoặc giải nghĩa ở lần xuất hiện đầu hoặc chỉ đưa vào đúng tiểu mục chuyên sâu của nó.
   - Giữ nguyên tên tiếng Anh chuẩn ngành cho mẫu kiến trúc/thuật toán kèm diễn giải ngắn tiếng Việt (ví dụ `Kiến trúc Registry (chỉ mục ánh xạ)`), tránh dịch gượng dễ hiểu nhầm (*"Chỉ mục đăng ký"*, *"hệ thống vệ tinh"*, *"biên tập tập trung"*, *"biên tập danh mục"*, *"mức biên giới"*); giải thích ngắn thuật ngữ chuyên môn ở lần đầu xuất hiện (ví dụ *"bản ghi biến động tồn kho (bút toán kho)"*).
   - Đồng bộ tên định danh và bảng với thiết kế đồng bộ của `v1` xuyên suốt mục `3.2.4`: dùng `master_sku_id` cho biến thể nội bộ (không dùng `sku_id` để tránh đụng với `sku_id` của TikTok Shop), `shop_id` (không dùng `channel_shop_id`), `workspace_id`, `spu_id`, `warehouse_id`, `order_id`, `correlation_id`, `event_id`, `outbox_events`, `webhook_events`, `sync_logs`, `is_broken`, `inventory_balances`, `inventory_ledger`.
7. **Chuẩn trích dẫn và dẫn chiếu chéo (*Signposting*):**
   - Chỉ trích nguồn sơ cấp chuẩn học thuật (tên tác giả/tổ chức + `[Mn]`, không lấy tên sách làm chủ ngữ, không dùng mã nội bộ `FT-xxx` hay trích blog); tách bạch rõ phần trích từ tài liệu gốc với phần đề tài tự mở rộng.
   - Khi dẫn chiếu tới mục sau (*forward reference*), luôn nêu rõ chủ đề mục đó (ví dụ *"nghiên cứu cơ chế đồng bộ dữ liệu ở mục 2.3"*); không lặp ngoặc `(giải quyết tại mục 2.2.x)` trong danh sách tuần tự.
8. **Khóa phạm vi MECE khi phân loại và minh họa nhất quán:** Nêu rõ phạm vi phân hoạch (ví dụ *trong phạm vi nghiệp vụ sản phẩm và bán hàng*) để tránh lỗ hổng MECE; mọi khái niệm và lựa chọn thiết kế đều đi kèm ví dụ cụ thể xuyên suốt trên mẫu áo thun `TSHIRT-BLU-M` (hoặc số liệu thực tế).
9. **Giữ ranh giới chặt giữa `draft` và `final`:** Mọi chỉnh sửa và ghi chú `[Đề xuất sửa v1]` chỉ đặt trên `report/*_draft.md`; tuyệt đối không đụng `report/*_final.md` khi chưa có sự đồng ý rõ ràng của người dùng, và chỉ cập nhật qua `scripts/check_final_lock.ps1`.
10. **Không lặp đoạn "giới hạn cần kiểm chứng ở ĐATN" ở cuối từng tiểu mục và giữ mạch MECE một chiều:** Mỗi tiểu mục `2.2.1`–`2.2.5` mở đầu nêu rõ đủ các nhánh con sẽ phân tích theo thứ tự logic (ví dụ từ trong ra ngoài) để không mọc nhánh đột ngột ở cuối mục, kết thúc gọn bằng đánh đổi kỹ thuật trực tiếp, và gom toàn bộ danh sách điểm cần kiểm chứng thực nghiệm ở Giai đoạn 2 về một chỗ duy nhất tại cuối `2.2.6`.
11. **Đánh số trích dẫn và bảng chuẩn IEEE độc lập từng file:** Dùng trực tiếp `[1]`, `[2]`, ... theo đúng thứ tự xuất hiện đầu tiên và `Bảng 1`, `Bảng 2`, ... (không dùng mã tạm `[M1]`, `[B1]` và không để dòng chú thích "đây là mã tạm, cần đánh số lại" trong `*_final.md`); khi ghép nhiều mục vào báo cáo tổng hợp, người phụ trách hợp nhất đánh số lại một lượt.

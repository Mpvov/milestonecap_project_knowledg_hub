# PRODUCT_BACKLOG

> Nguồn đồng bộ từ Google Sheets dự án Omnichannel ([mở bảng gốc](https://docs.google.com/spreadsheets/d/1b_tbi4Tiv2dbkE9zEHgPuYmYZtNTb4bwbLdOXRJCgjQ/edit)).

| Feature ID | Module | Feature Name | Title | Nội dung | MoSCoW | Priority | Cost | P/C | PIC | Follower | Status | PR Link | DoD Check / QC | Note | PRD Link | Parent ID |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| FT-001 | Home Page | Home Page | Home page | Hiển thị trang chủ của hệ thống | Must Have | 3 | 3 | 1 | Hào | Hiếu | Process | #1 | FALSE |  |  |  |
| FT-002 | Tài khoản & Xác thực | Sign up | Đăng ký tài khoản | Cho phép người dùng đăng ký bằng email hoặc số điện thoại và cung cấp thông tin cơ bản | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-002 | Tài khoản & Xác thực | Sign up | Xác thực tài khoản | Gửi email hoặc OTP để xác thực tài khoản trước khi cho phép sử dụng đầy đủ chức năng. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-003 | Tài khoản & Xác thực | Sign in | Đăng nhập hệ thống | Cho phép đăng nhập bằng email hoặc số điện thoại và mật khẩu. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-003 | Tài khoản & Xác thực | Sign in | Giới hạn đăng nhập thất bại | Khóa tạm thời hoặc yêu cầu CAPTCHA khi có quá nhiều lần đăng nhập sai. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-003 | Tài khoản & Xác thực | Sign in | Quản lý phiên đăng nhập | Hiển thị các thiết bị đang đăng nhập và cho phép đăng xuất khỏi thiết bị khác. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-004 | Tài khoản & Xác thực | Sign out | Đăng xuất | Logout session hiện tại. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-005 | Tài khoản & Xác thực | Mật khẩu | Quên mật khẩu | Gửi liên kết hoặc OTP để người dùng thiết lập lại mật khẩu khi quên. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-005 | Tài khoản & Xác thực | Mật khẩu | Đổi mật khẩu | Cho phép người dùng đổi mật khẩu sau khi xác nhận mật khẩu hiện tại. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-006 | Tài khoản & Xác thực | Quản lý tài khoản | Cập nhật hồ sơ | Cho phép người dùng cập nhật tên, ảnh đại diện, ngôn ngữ và múi giờ. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-007 | Tài khoản & Xác thực | Xác thực nâng cấp | Xác thực hai lớp | Cho phép bật xác thực hai lớp bằng OTP hoặc ứng dụng xác thực. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-008 | Master data | Integrate & mapping category của sàn thương mại điện tử với hệ thống | Sync data category từ sàn về hệ thống | Tải và cập nhật cây category mới nhất từ từng sàn thương mại điện tử. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-008 | Master data | Integrate & mapping category của sàn thương mại điện tử với hệ thống | Mapping category | Mapping category của sàn tương ứng với hệ thống. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-008 | Master data | Integrate & mapping category của sàn thương mại điện tử với hệ thống | Xem danh sách category | Hiển thị danh sách category với mã, tên, category cha, cấp độ, trạng thái và ngày cập nhật. Hỗ trợ search theo tên, filter theo status. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-009 | Master data | Integrate & mapping atrribute của sàn thương mại điện tử với hệ thống | Sync data attribute từ sàn về hệ thống | Tải và cập nhật leaf category mới nhất từ từng sàn thương mại điện tử. (Chỉ sync attribute của category đã được map) | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-009 | Master data | Integrate & mapping atrribute của sàn thương mại điện tử với hệ thống | Mapping attribute | Mapping attribute của sàn tương ứng với hệ thống. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-009 | Master data | Integrate & mapping atrribute của sàn thương mại điện tử với hệ thống | Xem danh sách attribue | Hiển thị danh sách attribute trạng thái và ngày cập nhật. Hỗ trợ search theo tên, filter theo status. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-010 | Master data | Integrate & mapping brand của sàn thương mại điện tử với hệ thống | Sync data brand từ sàn về hệ thống | Cho phép sync data từ sàn về hệ thống, update định kì hoặc realtime. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-010 | Master data | Integrate & mapping brand của sàn thương mại điện tử với hệ thống | Mapping brand | Mapping brand của sàn tương ứng với hệ thống. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-010 | Master data | Integrate & mapping brand của sàn thương mại điện tử với hệ thống | Xem danh sách brand | Hiển thị danh sách brand, trạng thái và ngày cập nhật. Hỗ trợ search theo tên, filter theo status. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-010 | Master data | Integrate & mapping brand của sàn thương mại điện tử với hệ thống | Theo dõi thay đổi từ sàn | Phát hiện danh mục hoặc thuộc tính của sàn bị thay đổi, ngừng hỗ trợ hoặc bổ sung mới. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-011 | Master data | Attribute | Xem danh sách attribute nội bộ | Hiển thị danh sách attribute với mã, tên, kiểu dữ liệu, đơn/đa giá trị, loại (mô tả hoặc sinh biến thể), số category đang dùng, trạng thái và ngày cập nhật. Hỗ trợ search theo tên, filter theo kiểu và trạng thái. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-011 | Master data | Attribute | Tạo attribute nội bộ | Tạo attribute với tên, mã, kiểu dữ liệu (text, số, ngày, enum đơn, enum đa), đơn vị đo, loại attribute (mô tả hoặc sinh biến thể), mô tả và trạng thái. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-011 | Master data | Attribute | Cập nhật attribute nội bộ | Chỉnh sửa thông tin attribute. Chặn đổi kiểu dữ liệu khi attribute đã được gán cho sản phẩm và cảnh báo tác động. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-011 | Master data | Attribute | Xem chi tiết attribute | Hiển thị đầy đủ thông tin attribute, danh sách giá trị, danh sách category đang sử dụng và trạng thái mapping sang từng sàn | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-011 | Master data | Attribute | Xóa attribute nội bộ | Xóa mềm attribute chưa được gán cho category hoặc sản phẩm nào. | Should Have | 2 | 2 |  |  |  |  |  |  |  |  |  |
| FT-012 | Master data | Category | Xem danh sách category | Hiển thị danh sách category với mã, tên, category cha, cấp độ, trạng thái và ngày cập nhật. Hỗ trợ search theo tên, filter theo status. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-012 | Master data | Category | Tạo category | Cho phép tạo category hoặc chỉnh sửa với tên, mã, mô tả, category cha và trạng thái hoạt động. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-012 | Master data | Category | Xem chi tiết category | Hiển thị đầy đủ thông tin category và danh sách category con. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-012 | Master data | Category | Xóa category | Xóa mềm category chưa được sử dụng hoặc không có category con. khi xóa thì những product có link với category thì phải handle. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-012 | Master data | Category | Kích hoạt/ngừng sử dụng | Cho phép bật hoặc tắt category mà không xóa dữ liệu. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-012 | Master data | Category | Tìm kiếm category | Tìm kiếm theo mã, tên hoặc từ khóa. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-012 | Master data | Category | Kiểm tra category trùng | Cảnh báo khi mã hoặc tên category đã tồn tại. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-012 | Master data | Category | Xem sản phẩm thuộc category | Hiển thị danh sách sản phẩm đang được gán vào category. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-013 | Master data | Brand | Xem danh sách brand | Hiển thị danh sách brand với mã, tên, logo, trạng thái và ngày cập nhật. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-013 | Master data | Brand | Tạo brand | Tạo brand mới với tên, mã, mô tả, logo và trạng thái hoạt động. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-013 | Master data | Brand | Cập nhật brand | Chỉnh sửa tên, mô tả, logo, website và thông tin liên quan. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-013 | Master data | Brand | Xem chi tiết brand | Hiển thị đầy đủ thông tin brand và số lượng sản phẩm đang sử dụng. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-013 | Master data | Brand | Xóa brand | Xóa mềm brand chưa được gán cho sản phẩm. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-013 | Master data | Brand | Kích hoạt/ngừng sử dụng | Cho phép bật hoặc tắt brand mà không xóa dữ liệu. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-013 | Master data | Brand | Quản lý logo brand | Tải lên, thay đổi hoặc xóa logo của brand. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-013 | Master data | Brand | Tìm kiếm brand | Tìm kiếm theo mã, tên hoặc từ khóa. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-013 | Master data | Brand | Lọc brand | Lọc theo trạng thái hoạt động hoặc thời gian cập nhật. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-013 | Master data | Brand | Kiểm tra brand trùng | Cảnh báo khi mã hoặc tên brand đã tồn tại. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-013 | Master data | Brand | Xem sản phẩm theo brand | Hiển thị danh sách sản phẩm đang được gán cho brand. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-013 | Master data | Brand | Chuyển sản phẩm sang brand khác | Chuyển toàn bộ sản phẩm từ brand cũ sang brand mới trước khi ngừng sử dụng. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-013 | Master data | Brand | Đăng kí brand mới qua sàn | Cho phép đăng kí 1 brand mới qua sàn và theo dõi trạng thái. | Should Have | 2 | 2 |  |  |  |  |  |  |  |  |  |
| FT-015 | Quản lý shop | Shop management | Get list shop | Cho phép hiển thị tất cả các shop, search và filter, status. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-015 | Quản lý shop | Shop management | Xem chi tiết shop | Hiển thị mã shop, tên shop, khu vực, loại shop, trạng thái, scope được cấp và token expiration. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-015 | Quản lý shop | Shop management | Add/update shop | Cho phép tạo và cập nhật thông tin của shop. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-015 | Quản lý shop | Shop management | Kích hoạt shop | Cho phép đưa shop vào trạng thái hoạt động và thực hiện đồng bộ. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-015 | Quản lý shop | Shop management | Change status shop | Cho phép tạm dừng và ngắt kết nối với shop. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-016 | Quản lý shop | Shop dashboard | Dashboard số lượng sản phẩm | Cho phép thống kê tổng số sản phẩm của shop, filter theo status và theo kênh. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-016 | Quản lý shop | Shop dashboard | Dashboard doanh thu | Cho phép thống kê doanh thu filter theo theo range date theo từng kênh. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-016 | Quản lý shop | Shop dashboard | Dashboard số lượng đơn | Cho phép thống kê đơn hàng filter theo theo range date theo từng kênh. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-016 | Dashboard quản lí sản phẩm theo shop | Tổng quan hệ thống | Hiển thị số lượng sản phẩm | Hiển thị tổng số sản phẩm, SPU, SKU và biến thể đang được quản lý trong hệ thống. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-016 | Dashboard quản lí sản phẩm theo shop | Tổng quan hệ thống | Thống kê trạng thái sản phẩm | Thống kê sản phẩm theo trạng thái nháp, đang hoạt động, ngừng bán, lỗi và chờ đồng bộ. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-016 | Dashboard quản lí sản phẩm theo shop | Tổng quan hệ thống | Thống kê theo kênh bán | Hiển thị số lượng sản phẩm đã kết nối và đang hoạt động trên từng sàn thương mại điện tử. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-016 | Dashboard quản lí sản phẩm theo shop | Tổng quan hệ thống | Tình trạng đồng bộ | Hiển thị tổng số bản ghi đồng bộ thành công, thất bại, đang xử lý và chờ thử lại. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-017 | Dashboard quản lí sản phẩm theo shop | Báo cáo nhanh | Biểu đồ đồng bộ theo thời gian | Hiển thị số lượng lượt đồng bộ thành công và thất bại theo ngày, tuần hoặc tháng. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-017 | Dashboard quản lí sản phẩm theo shop | Báo cáo nhanh | Top sản phẩm có lỗi | Liệt kê các sản phẩm phát sinh lỗi đồng bộ nhiều nhất để ưu tiên xử lý. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-018 | Quản lý sản phẩm | Danh sách sản phẩm | Xem danh sách sản phẩm | Hiển thị danh sách sản phẩm với mã, tên, trạng thái, số biến thể, tồn kho và các kênh đã liên kết. warning nếu tồn kho dưới 5 sản phẩm. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-018 | Quản lý sản phẩm | Danh sách sản phẩm | Tìm kiếm sản phẩm | Tìm kiếm theo tên, SKU, barcode, mã sản phẩm nội bộ hoặc mã sản phẩm trên sàn. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-018 | Quản lý sản phẩm | Danh sách sản phẩm | Lọc và sắp xếp | Lọc theo trạng thái, danh mục, thương hiệu, kênh bán, lỗi đồng bộ, tồn kho và thời gian cập nhật. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-019 | Quản lý sản phẩm | Sản phẩm | Tạo sản phẩm | Tạo sản phẩm mới với thông tin cơ bản, mô tả, danh mục, thương hiệu, hình ảnh, giá và tồn kho. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-019 | Quản lý sản phẩm | Sản phẩm | Cập nhật sản phẩm | Cho phép sửa thông tin sản phẩm và lựa chọn các kênh cần đồng bộ thay đổi. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-019 | Quản lý sản phẩm | Sản phẩm | Nhân bản sản phẩm | Tạo sản phẩm mới bằng cách sao chép thông tin từ sản phẩm hiện có. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-019 | Quản lý sản phẩm | Sản phẩm | Lưu nháp | Cho phép lưu sản phẩm chưa hoàn thiện ở trạng thái nháp. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-019 | Quản lý sản phẩm | Sản phẩm | Kích hoạt hoặc ngừng bán | Thay đổi trạng thái kinh doanh của sản phẩm trong hệ thống và tùy chọn đồng bộ sang các sàn. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-019 | Quản lý sản phẩm | Sản phẩm | Xóa hoặc lưu trữ sản phẩm | Cho phép xóa mềm hoặc lưu trữ sản phẩm để giữ lại lịch sử. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-020 | Quản lý sản phẩm | Biến thể | Tạo biến thể sản phẩm | Tạo biến thể theo thuộc tính như màu sắc, kích thước hoặc dung lượng. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-020 | Quản lý sản phẩm | Biến thể | Quản lý SKU | Quản lý SKU, barcode, giá, tồn kho, trọng lượng và kích thước cho từng biến thể. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-020 | Quản lý sản phẩm | Biến thể | Tạo ma trận biến thể | Tự động sinh tổ hợp SKU từ các giá trị thuộc tính được lựa chọn. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-021 | Quản lý sản phẩm | Dữ liệu mở rộng | Quản lý thuộc tính sản phẩm | Lưu và quản lý các thuộc tính chung và thuộc tính đặc thù theo ngành hàng. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-021 | Quản lý sản phẩm | Dữ liệu mở rộng | Quản lý thương hiệu | Chọn thương hiệu có sẵn hoặc gửi yêu cầu tạo thương hiệu tùy theo quy định của từng sàn. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-021 | Quản lý sản phẩm | Dữ liệu mở rộng | Quản lý thông tin vận chuyển | Lưu cân nặng, chiều dài, chiều rộng, chiều cao, loại hàng và các cấu hình vận chuyển. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-022 | Quản lý sản phẩm | Kiểm tra dữ liệu | Validate sản phẩm | Kiểm tra trường bắt buộc, định dạng, độ dài, giới hạn hình ảnh và quy tắc nghiệp vụ trước khi đồng bộ. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-023 | Quản lý sản phẩm | Lịch sử | Xem lịch sử thay đổi | Hiển thị phiên bản, người thay đổi, thời gian và giá trị trước sau của thông tin sản phẩm. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT- 024 | Hình ảnh & Nội dung | Hình ảnh | Tải hình ảnh sản phẩm | Cho phép tải nhiều hình ảnh và thiết lập ảnh đại diện sản phẩm. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT- 024 | Hình ảnh & Nội dung | Hình ảnh | Sắp xếp hình ảnh | Kéo thả để thay đổi thứ tự hiển thị hình ảnh. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT- 024 | Hình ảnh & Nội dung | Hình ảnh | Kiểm tra tiêu chuẩn hình ảnh | Kiểm tra định dạng, dung lượng, tỷ lệ, độ phân giải và số lượng ảnh theo từng sàn. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT- 024 | Hình ảnh & Nội dung | Hình ảnh | Tối ưu hình ảnh | Nén hoặc chuyển đổi hình ảnh để phù hợp với giới hạn của kênh đích. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-025 | Hình ảnh & Nội dung | Video | Quản lý video sản phẩm | Cho phép tải video hoặc lưu liên kết video nếu được kênh bán hỗ trợ. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-026 | Hình ảnh & Nội dung | Mô tả | Soạn thảo mô tả sản phẩm | Hỗ trợ mô tả ngắn, mô tả chi tiết và nội dung rich text. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-026 | Hình ảnh & Nội dung | Mô tả | Nội dung riêng theo kênh | Cho phép tùy chỉnh tiêu đề, mô tả và từ khóa riêng cho từng sàn. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-026 | Hình ảnh & Nội dung | Mô tả | Kiểm tra nội dung bị cấm | Cảnh báo từ khóa, ký tự, đường dẫn hoặc nội dung không được sàn cho phép. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-027 | Giá bán | Giá nội bộ | Quản lý giá cơ bản | Thiết lập giá niêm yết, giá bán và giá vốn cho sản phẩm hoặc SKU. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-028 | Giá bán | Giá theo kênh | Thiết lập giá theo sàn | Cho phép mỗi SKU có giá bán khác nhau trên từng gian hàng. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-028 | Giá bán | Giá theo kênh | Thiết lập quy tắc tính giá | Tính giá theo công thức dựa trên giá cơ bản, phí sàn, lợi nhuận mục tiêu hoặc phần trăm cộng thêm. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-028 | Giá bán | Giá theo kênh | Làm tròn giá | Cấu hình quy tắc làm tròn giá theo đơn vị tiền tệ hoặc quy tắc kinh doanh. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-029 | Giá bán | Lịch giá | Lên lịch thay đổi giá | Thiết lập thời gian bắt đầu và kết thúc cho một mức giá theo sản phẩm, SKU hoặc kênh. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-029 | Giá bán | Lịch giá | Kiểm tra chồng lấn lịch giá | Ngăn nhiều mức giá có hiệu lực chồng lấn trên cùng SKU và cùng kênh. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-029 | Giá bán | Lịch giá | Theo dõi giá có hiệu lực | Xác định giá đã, đang và sẽ được áp dụng tại từng thời điểm. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-030 | Giá bán | Kiểm soát giá | Cảnh báo giá bất thường | Cảnh báo khi giá thấp hơn giá sàn nội bộ, cao hơn ngưỡng hoặc thay đổi vượt tỷ lệ cho phép. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-031 | Giá bán | Lịch sử | Lịch sử thay đổi giá | Ghi nhận người thay đổi, thời gian, giá trị trước sau, khoảng hiệu lực và nguồn thay đổi. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-032 | Giá bán | Kho hàng | Quản lý kho | Tạo và quản lý kho nội bộ, địa chỉ kho và trạng thái hoạt động. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-033 | Giá bán | Tồn kho | Quản lý tồn kho theo SKU | Theo dõi tồn khả dụng, tồn giữ chỗ, tồn thực tế và tồn an toàn theo SKU. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-033 | Giá bán | Tồn kho | Điều chỉnh tồn kho | Cho phép tăng, giảm hoặc đặt lại tồn kho kèm lý do và lịch sử thao tác. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-034 | Giá bán | Thiết lập tồn kho đệm | Thiết lập tồn kho theo sàn | Cho phép phân bổ một phần tồn kho khả dụng cho từng gian hàng | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-034 | Giá bán | Thiết lập tồn kho đệm | Thiết lập tồn kho đệm | Giữ lại số lượng an toàn không công bố lên sàn để hạn chế bán vượt tồn. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-035 | Giá bán | Đồng bộ tồn kho | Đẩy tồn kho lên sàn | Đồng bộ số lượng tồn khả dụng của SKU lên các gian hàng đã liên kết. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-035 | Giá bán | Đồng bộ tồn kho | Nhận tồn kho từ sàn | Tùy cấu hình, lấy dữ liệu tồn kho trên sàn để đối soát hoặc cập nhật về hệ thống. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-036 | Giá bán | Đối soát | Phát hiện lệch tồn kho | So sánh tồn kho nội bộ với tồn kho trên sàn và cảnh báo sai lệch. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-037 | Giá bán | Cảnh báo | Cảnh báo sắp hết hàng | Gửi cảnh báo khi tồn kho xuống dưới ngưỡng được cấu hình. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-038 | Listing theo kênh | Liên kết sản phẩm | Liên kết sản phẩm với listing | Liên kết sản phẩm nội bộ với sản phẩm hoặc listing tương ứng trên từng sàn. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-038 | Listing theo kênh | Liên kết sản phẩm | Liên kết SKU với seller SKU | Mapping SKU nội bộ với mã SKU hoặc model ID của sàn. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-039 | Listing theo kênh | Tạo listing | Tạo sản phẩm mới trên sàn | Gửi dữ liệu sản phẩm, biến thể, giá, tồn kho và hình ảnh để tạo listing mới. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-040 | Listing theo kênh | Cập nhật listing | Cập nhật sản phẩm trên sàn | Cập nhật các trường được chọn hoặc toàn bộ thông tin sản phẩm trên sàn. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-041 | Listing theo kênh | Trạng thái listing | Đồng bộ trạng thái listing | Lấy trạng thái chờ duyệt, đang bán, bị khóa, bị từ chối hoặc đã xóa từ sàn. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-041 | Listing theo kênh | Trạng thái listing | Bật hoặc tắt bán trên sàn | Gửi yêu cầu kích hoạt hoặc ngừng bán listing khi API của sàn hỗ trợ. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-042 | Listing theo kênh | Tùy chỉnh theo kênh | Ghi đè dữ liệu theo kênh | Cho phép ghi đè tiêu đề, mô tả, giá, hình ảnh, danh mục và thuộc tính cho từng gian hàng. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-043 | Listing theo kênh | Đối soát | So sánh dữ liệu nội bộ và sàn | Hiển thị khác biệt giữa dữ liệu master và dữ liệu hiện tại trên sàn theo từng trường. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-043 | Listing theo kênh | Đối soát | Chọn nguồn dữ liệu ưu tiên | Cho phép cấu hình hệ thống nội bộ hoặc sàn là nguồn dữ liệu ưu tiên cho từng nhóm thông tin. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-044 | Đồng bộ dữ liệu | Đồng bộ thủ công | Đồng bộ một sản phẩm | Cho phép người dùng chọn một sản phẩm và một hoặc nhiều gian hàng để đồng bộ ngay | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-044 | Đồng bộ dữ liệu | Đồng bộ thủ công | Đồng bộ hàng loạt | Cho phép chọn nhiều sản phẩm và thực hiện đồng bộ hàng loạt theo kênh. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-045 | Đồng bộ dữ liệu | Đồng bộ tự động | Đồng bộ khi dữ liệu thay đổi | Tự động tạo tác vụ đồng bộ khi sản phẩm, giá hoặc tồn kho được cập nhật. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-045 | Đồng bộ dữ liệu | Đồng bộ tự động | Đồng bộ theo lịch | Cho phép cấu hình lịch đồng bộ định kỳ theo phút, giờ hoặc ngày. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-046 | Đồng bộ dữ liệu | Chiến lược đồng bộ | Đồng bộ toàn bộ | Gửi lại đầy đủ dữ liệu sản phẩm khi cần khởi tạo hoặc khôi phục tính nhất quán. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-046 | Đồng bộ dữ liệu | Chiến lược đồng bộ | Đồng bộ phần thay đổi | Chỉ gửi các trường đã thay đổi để giảm số lượng request và hạn chế vượt rate limit. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-047 | Đồng bộ dữ liệu | Hàng đợi | Quản lý hàng đợi đồng bộ | Xử lý tác vụ bất đồng bộ, giới hạn số lượng xử lý đồng thời và bảo đảm thứ tự khi cần. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-047 | Đồng bộ dữ liệu | Hàng đợi | Ưu tiên tác vụ | Cho phép ưu tiên tác vụ quan trọng như cập nhật tồn kho trước nội dung sản phẩm. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-048 | Đồng bộ dữ liệu | Retry | Tự động thử lại | Tự động thử lại lỗi tạm thời theo chiến lược exponential backoff. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-048 | Đồng bộ dữ liệu | Retry | Thử lại thủ công | Cho phép người dùng chọn tác vụ thất bại để chạy lại sau khi sửa dữ liệu. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-049 | Đồng bộ dữ liệu | Idempotency | Ngăn xử lý trùng lặp | Sử dụng idempotency key hoặc khóa nghiệp vụ để tránh tạo listing hoặc cập nhật trùng. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-050 | Đồng bộ dữ liệu | Rate limit | Kiểm soát giới hạn API | Điều tiết tốc độ gọi API theo giới hạn của từng sàn, ứng dụng và gian hàng. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-051 | Đồng bộ dữ liệu | Webhook | Nhận sự kiện từ sàn | Nhận webhook liên quan đến sản phẩm, trạng thái duyệt, tồn kho hoặc thay đổi listing khi sàn hỗ trợ. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-052 | Đồng bộ dữ liệu | Polling | Lấy dữ liệu định kỳ | Thực hiện polling đối với dữ liệu hoặc trạng thái mà sàn không cung cấp webhook. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-053 | Đồng bộ dữ liệu | Xử lý xung độ | Phát hiện xung đột dữ liệu | Cảnh báo khi dữ liệu được thay đổi đồng thời ở hệ thống nội bộ và trên sàn. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-053 | Đồng bộ dữ liệu | Xử lý xung độ | Giải quyết xung đột | Cho phép chọn giữ dữ liệu nội bộ, giữ dữ liệu sàn hoặc merge thủ công. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-054 | Nhật ký & Lỗi đồng bộ | Lịch sử tác vụ | Danh sách lịch sử đồng bộ | Hiển thị thời gian, loại dữ liệu, sản phẩm, gian hàng, trạng thái và thời lượng xử lý. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-054 | Nhật ký & Lỗi đồng bộ | Lịch sử tác vụ | Chi tiết request và response | Lưu thông tin request, response đã che dữ liệu nhạy cảm và mã tham chiếu từ sàn. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-055 | Nhật ký & Lỗi đồng bộ | Lỗi | Phân loại lỗi | Phân loại lỗi dữ liệu, xác thực, quyền truy cập, rate limit, kết nối và lỗi hệ thống. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-055 | Nhật ký & Lỗi đồng bộ | Lỗi | Hiển thị lỗi dễ hiểu | Chuyển đổi mã lỗi kỹ thuật của sàn thành mô tả và hướng dẫn xử lý cho người dùng. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-055 | Nhật ký & Lỗi đồng bộ | Lỗi | Nhóm lỗi theo nguyên nhân | Nhóm nhiều tác vụ có cùng nguyên nhân để người dùng xử lý hàng loạt. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-055 | Nhật ký & Lỗi đồng bộ | Lỗi | Đánh dấu đã xử lý | Cho phép người dùng ghi chú và đánh dấu lỗi đã được xử lý. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-056 | Nhật ký & Lỗi đồng bộ | Export | Xuất lịch sử đồng bộ | Xuất dữ liệu lịch sử và lỗi ra CSV phục vụ đối soát hoặc hỗ trợ kỹ thuật. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-057 | Nhật ký & Lỗi đồng bộ | Retention | Chính sách lưu log | Cấu hình thời gian lưu nhật ký, dữ liệu request và response theo nhu cầu vận hành. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-058 | Import & Export | Import sản phẩm | Tải file mẫu | Cung cấp file CSV hoặc Excel mẫu với cấu trúc trường dữ liệu và hướng dẫn nhập. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-058 | Import & Export | Import sản phẩm | Import sản phẩm hàng loạt | Cho phép tạo hoặc cập nhật nhiều sản phẩm và SKU từ file. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-058 | Import & Export | Import sản phẩm | Kiểm tra dữ liệu import | Validate định dạng, trường bắt buộc, dữ liệu trùng và mapping trước khi ghi dữ liệu. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-058 | Import & Export | Import sản phẩm | Xem trước kết quả import | Hiển thị số dòng hợp lệ, cảnh báo và lỗi trước khi người dùng xác nhận import. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-058 | Import & Export | Import sản phẩm | Tải file lỗi | Xuất lại các dòng lỗi kèm cột mô tả nguyên nhân để người dùng sửa. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-059 | Import & Export | Export sản phẩm | Export danh sách sản phẩm | Xuất sản phẩm, SKU, giá, tồn kho, mapping và trạng thái kênh theo bộ lọc. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-059 | Import & Export | Export sản phẩm | Export theo kênh | Xuất dữ liệu đã được chuyển đổi theo cấu trúc hoặc yêu cầu của từng sàn. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-060 | Import & Export | Tác vụ nền | Theo dõi tiến độ import/export | Xuất dữ liệu đã được chuyển đổi theo cấu trúc hoặc yêu cầu của từng sàn. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-061 | Thông báo | Thông báo trong hệ thống | Trung tâm thông báo | Hiển thị thông báo về lỗi đồng bộ, token, tồn kho, trạng thái listing và kết quả import. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-062 | Thông báo | Email | Gửi thông báo qua email | Gửi email cho các sự kiện quan trọng theo cấu hình của người dùng. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-063 | Thông báo | Cấu hình | Cấu hình loại thông báo | Cho phép bật hoặc tắt từng loại thông báo theo người dùng và workspace. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-063 | Thông báo | Cấu hình | Cấu hình người nhận | Chọn vai trò hoặc thành viên nhận cảnh báo theo loại sự kiện. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-063 | Thông báo | Cấu hình | Cấu hình ngưỡng cảnh báo | Thiết lập ngưỡng tồn kho, tỷ lệ lỗi hoặc thời gian token sắp hết hạn. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-064 | Thông báo | Trạng thái | Đánh dấu đã đọc | Cho phép đánh dấu một hoặc nhiều thông báo đã đọc. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-065 | Quản trị hệ thống | Người dùng | Quản lý tài khoản | Admin hệ thống xem, tìm kiếm, khóa, mở khóa và hỗ trợ tài khoản người dùng. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-066 | Quản trị hệ thống | Workspace | Quản lý workspace | Admin xem thông tin workspace, gói dịch vụ, số thành viên và số gian hàng kết nối. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-067 | Quản trị hệ thống | Kênh tích hợp | Quản lý cấu hình sàn | Quản lý endpoint, phiên bản API, trạng thái bảo trì và cấu hình không nhạy cảm theo môi trường. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-067 | Quản trị hệ thống | Kênh tích hợp | Quản lý giới hạn tích hợp | Thiết lập giới hạn số gian hàng, số sản phẩm hoặc số lượt đồng bộ theo gói. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-068 | Quản trị hệ thống | Dữ liệu dùng chung | Quản lý danh mục và mapping chuẩn | Quản lý dữ liệu tham chiếu dùng chung và mapping đề xuất cho người dùng. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-069 | Quản trị hệ thống | Hỗ trợ | Tra cứu lỗi theo mã tham chiếu | Tra cứu tác vụ và log kỹ thuật theo correlation ID để hỗ trợ điều tra. | Should Have | 2 | 2 |  |  |  |  |  |  |  |  |  |
| FT-070 | Quản trị hệ thống | Thông báo | Thông báo bảo trì | Tạo thông báo bảo trì hoặc sự cố đến người dùng bị ảnh hưởng. | Should Have | 2 | 2 |  |  |  |  |  |  |  |  |  |
| FT-071 | Quản trị hệ thống | Audit | Audit log quản trị | Ghi nhận đầy đủ hành động quản trị có ảnh hưởng đến người dùng hoặc dữ liệu hệ thống. | Should Have | 2 | 2 |  |  |  |  |  |  |  |  |  |
| FT-072 | Báo cáo | Báo cáo sản phẩm | Báo cáo trạng thái sản phẩm | Thống kê sản phẩm theo trạng thái nội bộ, trạng thái listing, danh mục và kênh. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-073 | Báo cáo | Báo cáo đồng bộ | Báo cáo tỷ lệ đồng bộ | Tính tỷ lệ thành công, thất bại, retry và thời gian xử lý trung bình theo kênh. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-074 | Báo cáo | Báo cáo lỗi | Báo cáo nguyên nhân lỗi | Thống kê nhóm lỗi phổ biến, sản phẩm bị ảnh hưởng và xu hướng theo thời gian. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-075 | Báo cáo | Báo cáo tồn kho | Báo cáo lệch tồn kho | Liệt kê SKU có tồn kho không đồng nhất giữa hệ thống và các gian hàng. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-076 | Báo cáo | Báo cáo giá | Báo cáo chênh lệch giá | So sánh giá nội bộ với giá đang hiển thị trên từng sàn. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-077 | Báo cáo | Export | Xuất báo cáo | Cho phép xuất báo cáo theo bộ lọc ra CSV hoặc Excel. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-078 | Policy | Quy tắc sản phẩm | Cấu hình quy tắc SKU | Thiết lập quy tắc sinh mã SKU tự động theo tiền tố và chuỗi số. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-079 | Policy | Quy tắc đồng bộ | Chọn dữ liệu tự động đồng bộ | Cấu hình nhóm dữ liệu được tự động đẩy khi thay đổi như nội dung, giá hoặc tồn kho. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-079 | Policy | Quy tắc đồng bộ | Cấu hình nguồn dữ liệu chính | Chọn hệ thống nội bộ hoặc sàn làm nguồn dữ liệu chính theo từng loại dữ liệu. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-079 | Policy | Quy tắc đồng bộ | Cấu hình khung giờ đồng bộ | Thiết lập khung giờ hoặc khoảng thời gian không thực hiện tác vụ đồng bộ lớn. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-080 | Policy | Dữ liệu | Cấu hình đơn vị đo | Thiết lập đơn vị trọng lượng, kích thước, tiền tệ và định dạng ngày giờ. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-080 | Policy | Dữ liệu | Cấu hình trường tùy chỉnh | Cho phép tạo trường dữ liệu tùy chỉnh bổ sung cho sản phẩm nếu cần. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-081 | Workspace & Phân quyền | Workspace | Tạo workspace | Cho phép chủ tài khoản tạo không gian làm việc để quản lý sản phẩm, thành viên và gian hàng. | Should Have | 2 | 2 |  |  |  |  |  |  |  |  |  |
| FT-081 | Workspace & Phân quyền | Workspace | Cập nhật thông tin workspace | Cho phép cập nhật tên, logo, múi giờ, ngôn ngữ và thông tin doanh nghiệp. | Should Have | 2 | 2 |  |  |  |  |  |  |  |  |  |
| FT-082 | Workspace & Phân quyền | Thành viên | Mời thành viên | Gửi lời mời thành viên tham gia workspace bằng email. | Should Have | 2 | 2 |  |  |  |  |  |  |  |  |  |
| FT-082 | Workspace & Phân quyền | Thành viên | Quản lý thành viên | Xem danh sách, trạng thái, vai trò và thời điểm tham gia của thành viên. | Should Have | 2 | 2 |  |  |  |  |  |  |  |  |  |
| FT-082 | Workspace & Phân quyền | Thành viên | Khóa hoặc xóa thành viên | Cho phép chủ workspace khóa quyền truy cập hoặc xóa thành viên khỏi workspace. | Should Have | 2 | 2 |  |  |  |  |  |  |  |  |  |
| FT-083 | Workspace & Phân quyền | Vai trò | Quản lý vai trò | Tạo và cấu hình vai trò như Owner, Admin, Product Manager, Operator và Viewer. | Should Have | 2 | 2 |  |  |  |  |  |  |  |  |  |
| FT-083 | Workspace & Phân quyền | Vai trò | Phân quyền theo chức năng | Phân quyền xem, tạo, sửa, xóa, import, export, kết nối sàn và thực hiện đồng bộ. | Should Have | 2 | 2 |  |  |  |  |  |  |  |  |  |
| FT-084 | Workspace & Phân quyền | Audit | Theo dõi hoạt động người dùng | Ghi nhận người thực hiện, hành động, thời gian, đối tượng và dữ liệu thay đổi. | Should Have | 2 | 2 |  |  |  |  |  |  |  |  |  |
| FT-085 | Kết nối sàn TMĐT | Danh sách kênh | Hiển thị sàn được hỗ trợ | Hiển thị các kênh tích hợp như Shopee, Lazada, TikTok Shop và trạng thái khả dụng. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-086 | Kết nối sàn TMĐT | Gian hàng | Kết nối gian hàng | Cho phép người dùng thực hiện OAuth hoặc nhập thông tin được sàn yêu cầu để kết nối gian hàng. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-086 | Kết nối sàn TMĐT | Gian hàng | Kết nối nhiều gian hàng | Cho phép một workspace kết nối nhiều gian hàng trên cùng một sàn hoặc nhiều sàn khác nhau. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-086 | Kết nối sàn TMĐT | Gian hàng | Xem thông tin gian hàng | Hiển thị tên shop, mã shop, khu vực, trạng thái kết nối, quyền API và thời gian hết hạn token. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-086 | Kết nối sàn TMĐT | Gian hàng | Ngắt kết nối gian hàng | Cho phép ngắt kết nối và dừng các tác vụ đồng bộ liên quan đến gian hàng. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-087 | Kết nối sàn TMĐT | Token | Làm mới access token | Tự động làm mới token trước khi hết hạn nếu nền tảng cung cấp refresh token. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-087 | Kết nối sàn TMĐT | Token | Cảnh báo token hết hạn | Gửi thông báo khi token sắp hết hạn hoặc cần người dùng xác thực lại. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-088 | Kết nối sàn TMĐT | Quyền truy cập | Kiểm tra quyền API | Kiểm tra các scope đã được cấp và cảnh báo nếu thiếu quyền cần thiết cho đồng bộ sản phẩm. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |
| FT-089 | Kết nối sàn TMĐT | Cấu hình kênh | Cấu hình mặc định theo gian hàng | Thiết lập kho, địa chỉ, vận chuyển, thương hiệu và chính sách mặc định cho từng gian hàng. | Must Have | 3 | 2 |  |  |  |  |  |  |  |  |  |

## 2.2. Nghiên cứu quản lý dữ liệu gốc và mô hình hóa sản phẩm

### 2.2.1. Bài toán và ranh giới ba lớp dữ liệu

Kết quả khảo sát API của các sàn ở mục 2.1 cho thấy Shopee, TikTok Shop và Lazada sử dụng hệ thống định danh, cây danh mục, tập thuộc tính bắt buộc và cấu trúc phân loại khác nhau cho cùng một mặt hàng vật lý. Xét lại tình huống cửa hàng kinh doanh mẫu áo thun Cotton (3 màu sắc kết hợp 4 kích cỡ, tạo thành 12 biến thể; riêng biến thể xanh cỡ M đang có 10 chiếc trong kho) đồng thời trên ba sàn, website riêng và hệ thống bán hàng tại quầy (POS). Khi chưa có hệ thống quản trị dữ liệu tập trung, mọi thao tác tạo mới sản phẩm, cập nhật mô tả, điều chỉnh hình ảnh hoặc thay đổi giá đều phải lặp lại thủ công trên từng trang quản trị riêng lẻ. Khối lượng thao tác vì thế tăng theo tích số giữa số lượng sản phẩm và số kênh bán, làm phát sinh bốn dạng đứt gãy dữ liệu cốt lõi sau:

- **Lặp thao tác và sai lệch nội dung giữa các kênh.** Khi cửa hàng cập nhật bảng thông số kích cỡ hoặc thay đổi chính sách đổi trả, việc sửa sót trên một gian hàng dẫn đến thông tin mô tả mâu thuẫn giữa các kênh, làm tăng tỷ lệ khiếu nại và hoàn trả đơn hàng.
- **Xung đột cấu trúc danh mục, thuộc tính và tầng biến thể.** Cùng một mẫu áo thun nhưng mỗi sàn yêu cầu một cây danh mục, bộ thuộc tính ngành hàng bắt buộc và số tầng phân loại khác nhau. Nếu cấu trúc dữ liệu nội bộ bám cứng theo biểu mẫu của một sàn cụ thể, nhân viên buộc phải tách bài đăng hoặc ghép thuộc tính thủ công khi mở rộng sang sàn khác.
- **Loạn mã định danh và thoái hóa danh mục theo thời gian.** Mỗi sàn sinh một cặp mã đối tượng riêng trong khi kho hàng cần một mã dễ đọc để nhặt đúng màu sắc và kích cỡ. Khi nhiều nhân viên cùng tự do tạo mã cho hàng thời vụ, gói kết hợp (combo) hoặc tái sử dụng mã của mặt hàng đã ngừng bán, danh mục nhanh chóng xuất hiện mã trùng, mã mồ côi và mất liên kết với hàng tồn thực tế.
- **Phân mảnh số liệu tổng hợp đa kênh.** Do các đơn hàng trả về từ Shopee, TikTok Shop, Lazada và POS mang cấu trúc cột cùng mã hàng khác nhau, cửa hàng không thể tự động quy chiếu doanh số, tỷ lệ hoàn trả và tốc độ tiêu thụ về cùng một đơn vị sản phẩm để ra quyết định nhập hàng.

Bên cạnh bốn vấn đề về dữ liệu trên, việc dùng chung một nguồn hàng vật lý trên nhiều gian hàng còn kéo theo rủi ro lệch tồn kho và bán vượt tồn khi đơn hàng phát sinh đồng thời. Tuy nhiên, bài toán lệch tồn có hai nửa tách biệt: nửa thứ nhất là định nghĩa đúng đối tượng sản phẩm, ánh xạ biến thể và xác định cấu phần tồn kho khả dụng (thuộc phạm vi mô hình hóa dữ liệu của mục này); nửa thứ hai là cơ chế truyền tải và bảo đảm nhất quán giữa các kênh, thuộc phạm vi nghiên cứu cơ chế đồng bộ dữ liệu ở mục 2.3.

Nguyên nhân gốc của các đứt gãy nêu trên không chỉ nằm ở thao tác thủ công, mà bắt nguồn từ việc trộn lẫn những loại dữ liệu có vai trò nghiệp vụ, phạm vi sử dụng và tần suất biến động khác nhau vào cùng một cấu trúc lưu trữ hoặc cùng một quy trình cập nhật. Chẳng hạn, nếu nhân viên chỉnh sửa tiêu đề để tối ưu tìm kiếm cho một chiến dịch trên TikTok Shop nhưng ghi đè trực tiếp lên tên sản phẩm dùng chung, thông tin hiển thị tại website riêng và hóa đơn POS lập tức bị sai lệch. Tương tự, việc lưu chung số lượng tồn kho biến động theo từng giây với thông tin mô tả sản phẩm vốn ít thay đổi làm tăng xung đột ghi khi nhiều đơn hàng đổ về cùng lúc.

DAMA International phân tách dữ liệu doanh nghiệp theo vai trò và tần suất thay đổi, gồm dữ liệu gốc (Master Data), dữ liệu tham chiếu (Reference Data) và dữ liệu giao dịch (Transactional Data) [1]. Vận dụng nguyên tắc này vào bối cảnh bán hàng đa sàn, đề tài tách riêng lớp dữ liệu kênh (Channel Data) để cô lập phần tùy biến của từng gian hàng. Trong phạm vi dữ liệu nghiệp vụ sản phẩm và bán hàng (không xét dữ liệu danh tính, phân quyền và nhật ký kỹ thuật), vòng đời dữ liệu được phân hoạch thành ba lớp độc lập như tổng hợp trong Bảng 1.

Bảng 1. Phân tách ba lớp dữ liệu trong phạm vi nghiệp vụ sản phẩm và bán hàng

| Lớp dữ liệu | Thành phần chính | Tần suất thay đổi | Phạm vi sở hữu và kiểm soát |
| :--- | :--- | :--- | :--- |
| **Dữ liệu gốc và tham chiếu** (*Master & Reference Data*) | Danh mục nội bộ, thương hiệu, từ điển thuộc tính, sản phẩm gốc, biến thể (SKU), mã thương phẩm, giá gốc, quy cách đóng gói. | Thấp (theo tuần hoặc tháng). | Dùng chung toàn cửa hàng; nguồn chuẩn nội bộ, phân quyền tạo và sửa chặt, chỉ xóa mềm. |
| **Dữ liệu kênh** (*Channel Data*) | Ánh xạ danh mục và thuộc tính, mã đối tượng sàn cấp, nội dung tùy biến theo kênh, giá chiến dịch, trạng thái duyệt sàn. | Trung bình (theo đợt bán). | Gắn riêng từng gian hàng; kế thừa hoặc ghi đè có kiểm soát từng trường, không đổi bản gốc. |
| **Dữ liệu giao dịch** (*Transactional Data*) | Đơn hàng, dòng đơn, bản ghi biến động tồn kho bất biến (bút toán kho), số dư tồn kho dẫn xuất, giao dịch thanh toán. | Rất cao (từng giây). | Lưu lịch sử chỉ ghi thêm phục vụ đối soát và kiểm toán, tách khỏi biên tập danh mục. |

Sự tách biệt ba lớp giúp khoanh vùng chính xác phạm vi tác động của từng nghiệp vụ thực tế. Xét lại cùng chiếc áo thun xanh cỡ M có mã nội bộ `TSHIRT-BLU-M` (thuộc danh mục *Thời trang nam → Áo thun*, chất liệu *100% Cotton*): khi một phiên phát trực tiếp trên TikTok Shop chốt liên tiếp 2 đơn hàng trong vòng 10 giây, chỉ lớp *Dữ liệu giao dịch* phát sinh bản ghi biến động tồn kho (bút toán kho) và cập nhật số dư dẫn xuất; khi nhân viên bổ sung cụm từ khuyến mãi vào tiêu đề bài đăng trên Shopee, thay đổi chỉ nằm gọn trong lớp *Dữ liệu kênh* của gian hàng Shopee đó; trong khi tên chuẩn, thành phần vải *100% Cotton* và quy cách đóng gói ở lớp *Dữ liệu gốc* vẫn bất biến cho tất cả các kênh còn lại.

Từ ranh giới ba lớp dữ liệu ở Bảng 1, bài toán quản lý dữ liệu gốc và mô hình hóa sản phẩm đặt ra bốn yêu cầu thiết kế sau, lần lượt là trọng tâm phân tích của các tiểu mục kế tiếp:

1. **Quản trị nguồn chuẩn và tùy biến có kiểm soát:** Xác định kiến trúc quản trị dữ liệu gốc cho phép sửa thông tin chung một lần tại trung tâm, đồng thời hỗ trợ tùy biến riêng từng trường cho từng gian hàng mà không gây xung đột ngược về bản gốc.
2. **Định danh thống nhất và mô hình hóa thực thể sản phẩm:** Tách biệt sản phẩm gốc, biến thể lưu kho (SKU), mã thương phẩm toàn cầu và bản đăng bán trên sàn; bảo đảm một mã nội bộ ánh xạ được sang nhiều bài đăng khác nhau và không trộn tồn kho của gói sản phẩm (combo) vào hàng lẻ.
3. **Lưu trữ linh hoạt danh mục và thuộc tính đa ngành hàng:** Tổ chức cây danh mục nhiều cấp và tập thuộc tính thay đổi theo từng ngành hàng mà không phải sửa cấu trúc bảng cứng mỗi khi mở rộng mặt hàng, đồng thời giữ được khả năng kiểm định kiểu dữ liệu và tốc độ truy vấn.
4. **Chuyển đổi bất đồng cấu trúc sàn và kiểm soát biến động danh mục:** Xử lý chênh lệch về số tầng phân loại, giới hạn số biến thể và bộ thuộc tính bắt buộc giữa Shopee, TikTok Shop và Lazada, đồng thời phát hiện kịp thời khi sàn tự thay đổi cây danh mục hoặc quy tắc kiểm duyệt.

### 2.2.2. Kiến trúc quản trị dữ liệu gốc

Sau khi tách bạch dữ liệu gốc khỏi dữ liệu kênh và dữ liệu giao dịch ở mục 2.2.1, bài toán kế tiếp là xác định nơi lưu giữ nguồn dữ liệu chuẩn và cách kiểm soát luồng cập nhật giữa nền tảng quản lý với từng gian hàng. Xét cùng mẫu áo thun Cotton xanh cỡ M (`TSHIRT-BLU-M`) có tên chuẩn *"Áo thun Cotton cổ tròn"*, mô tả chất liệu *"100% Cotton, định lượng 250g"* và giá gốc 199.000 đồng. Khi đưa lên Shopee, nhân viên cần đổi tiêu đề chứa từ khóa tìm kiếm và đặt giá 209.000 đồng để bù chi phí sàn; khi đăng trên TikTok Shop, mô tả cần rút gọn cho phiên phát trực tiếp; trong khi website riêng và POS vẫn sử dụng nguyên tên và giá gốc. Ở chiều ngược lại, trong thực tế vận hành, cửa hàng thường đã có sẵn hàng trăm bài đăng cũ trên sàn trước khi kết nối nền tảng, nhân viên vẫn có thể sửa nhanh thông tin trực tiếp trên trang quản trị của sàn, và bản thân sàn có thể chủ động đổi trạng thái kiểm duyệt hoặc khóa bài đăng.

Trong lĩnh vực quản trị dữ liệu gốc (Master Data Management, MDM), DAMA International phân loại bốn phong cách kiến trúc phổ biến dựa trên nơi tạo lập, lưu trữ bản ghi chuẩn (Golden Record) và chiều trao đổi dữ liệu với các hệ thống nguồn và đích (trong bài toán này là các kênh bán như sàn thương mại điện tử, website riêng và POS) [1].

**Kiến trúc Registry (chỉ mục ánh xạ).** Nền tảng trung tâm chỉ lưu mã định danh và bảng khóa ánh xạ giữa các kênh, không lưu bản sao đầy đủ dữ liệu sản phẩm. Chẳng hạn, với mẫu áo `TSHIRT-BLU-M`, trung tâm chỉ giữ liên kết tới mã phân loại `model_id = 2001` trên Shopee và `sku_id = 9901` trên TikTok Shop; mỗi khi nhân viên mở xem chi tiết, hệ thống phải gọi API sang từng sàn để đọc ghép dữ liệu trực tiếp.

**Kiến trúc Consolidation (tổng hợp một chiều).** Dữ liệu sản phẩm và giao dịch được kéo một chiều theo lô từ các kênh về kho trung tâm để làm sạch, chuẩn hóa và phục vụ thống kê. Ví dụ, vào 23 giờ hằng ngày, hệ thống thu thập dữ liệu từ Shopee, TikTok Shop và Lazada về trung tâm nhằm tổng hợp báo cáo doanh số của `TSHIRT-BLU-M`, nhưng không đẩy bất kỳ chỉnh sửa nào ngược lại các gian hàng.

**Kiến trúc Coexistence (đồng tồn tại hai chiều).** Trung tâm duy trì bản ghi chuẩn dùng chung, đồng thời các kênh bán vẫn được phép lưu bản cục bộ và chỉnh sửa riêng; hai phía phối hợp thông qua cơ chế đồng bộ hai chiều và quy tắc ưu tiên nguồn dữ liệu. Theo đó, trung tâm giữ hồ sơ gốc `TSHIRT-BLU-M` với giá 199.000 đồng, trong khi gian hàng Shopee vẫn giữ bản đăng với tiêu đề riêng và mức giá 209.000 đồng.

**Kiến trúc Centralized Hub (trung tâm toàn quyền).** Mọi thao tác tạo mới và chỉnh sửa dữ liệu gốc chỉ được thực hiện tại nền tảng trung tâm rồi phát một chiều xuống toàn bộ các kênh bán, đồng thời khóa quyền chỉnh sửa cục bộ tại kênh. Với mẫu áo `TSHIRT-BLU-M`, mọi lần đổi tên, hình ảnh hay giá đều thực hiện duy nhất tại nền tảng quản lý rồi tự động cập nhật sang website riêng, hệ thống POS và các gian hàng kết nối.

Bảng 2 tóm tắt ưu điểm và giới hạn của bốn phong cách kiến trúc nêu trên khi đặt trong bối cảnh tích hợp đa sàn thương mại điện tử.

Bảng 2. So sánh bốn phong cách kiến trúc quản trị dữ liệu gốc theo DAMA International [1]

| Phong cách quản trị | Tạo và sửa từ trung tâm | Ưu điểm nổi bật | Giới hạn khi tích hợp sàn thương mại điện tử |
| :--- | :---: | :--- | :--- |
| **Registry** | Không | Ít xáo trộn hệ thống hiện hữu, không phát sinh bản sao dữ liệu tại trung tâm. | Phụ thuộc độ sẵn sàng và hạn mức API sàn ở mỗi lượt đọc; không đáp ứng nhu cầu đăng sản phẩm đồng loạt lên nhiều kênh. |
| **Consolidation** | Không | Hợp nhất số liệu phân tích mà không gây tải cho hệ thống vận hành. | Không ghi ngược thay đổi xuống gian hàng; tồn tại độ trễ theo chu kỳ gom và không chặn sai lệch tại nguồn. |
| **Coexistence** | Có | Cân bằng chuẩn hóa tập trung với quyền tùy biến riêng; hỗ trợ cả gian hàng mới lẫn gian hàng có sẵn bài đăng. | Tăng độ phức tạp khi phát hiện và giải quyết xung đột nếu hai phía cùng sửa một trường dữ liệu. |
| **Centralized Hub** | Có | Mức nhất quán cao nhất, hạn chế tối đa trùng lặp và xung đột ghi hai chiều. | Không khả thi toàn phần với sàn bên thứ ba do không khóa được trang quản trị sàn và không kiểm soát thay đổi trạng thái duyệt từ sàn. |

Đối chiếu các tiêu chí ở Bảng 2 cho thấy hai phong cách *Registry* và *Consolidation* không đáp ứng yêu cầu tạo lập và cập nhật thông tin sản phẩm tập trung để phân phối sang nhiều kênh bán. Phong cách *Centralized Hub* tuy đơn giản hóa luồng đồng bộ nhưng giả định trung tâm nắm độc quyền ghi đối với mọi kênh, điều kiện bị vi phạm ngay khi tích hợp Shopee, TikTok Shop và Lazada do quyền kiểm soát bất đối xứng giữa nền tảng quản lý với các sàn bên thứ ba. Vì vậy, đề tài lựa chọn **kiến trúc Coexistence theo mô hình trung tâm và nhánh (*Hub-and-Spoke Coexistence*)**, trong đó nền tảng trung tâm đóng vai trò nguồn khởi tạo bản ghi chuẩn ưu tiên, kết hợp hai cơ chế kiểm soát mở rộng cho bài toán đa sàn:

1. **Cơ chế ghi đè theo kênh ở mức từng trường (*Channel Override*):** Mỗi bản đăng bán trên từng gian hàng mặc định kế thừa giá trị từ bản ghi chuẩn trung tâm, nhưng cho phép đánh dấu ghi đè riêng trên các trường cần tối ưu theo kênh (như tiêu đề, mô tả ngắn, ảnh đại diện hoặc giá bán theo gian hàng).
2. **Quy tắc ưu tiên nguồn theo nhóm trường (*Field-level Survivorship*):** Phân định rõ thẩm quyền cho từng nhóm dữ liệu. Cụ thể, các trường định danh nội bộ và thông số kho do trung tâm quyết định; trạng thái kiểm duyệt, mã bản đăng và lý do từ chối do sàn quyết định; các trường nội dung có thể chỉnh sửa từ hai phía được đối chiếu theo phiên bản gần nhất để phát hiện xung đột thay vì tự động ghi đè lẫn nhau.

Ví dụ trên mẫu áo thun `TSHIRT-BLU-M` minh họa trực tiếp cách cơ chế này vận hành. Khi chủ cửa hàng cập nhật thông số vải từ *"250g"* lên *"260g"* tại bản ghi chuẩn trung tâm, thay đổi tự động áp dụng cho website riêng, POS và phần mô tả kỹ thuật đang ở chế độ kế thừa trên Shopee lẫn TikTok Shop; đồng thời tiêu đề tối ưu tìm kiếm và mức giá 209.000 đồng đang bật ghi đè riêng trên Shopee vẫn được bảo toàn nguyên vẹn. Ngược lại, nếu một nhân viên đăng nhập trực tiếp vào trang quản trị Shopee để sửa mô tả sản phẩm khác với lần đồng bộ gần nhất, hệ thống phát hiện sai lệch giữa hai phía và đưa về trạng thái chờ người có thẩm quyền xác nhận bản cần giữ (thay vì âm thầm ghi đè bản chuẩn dùng chung cho các kênh còn lại).

Đánh đổi của mô hình *Coexistence* là làm tăng số trạng thái cần theo dõi cho mỗi trường dữ liệu (giá trị chuẩn, giá trị ghi đè theo kênh và giá trị quan sát được từ sàn) cùng chi phí xây dựng cơ chế phát hiện xung đột. Phần truyền tải và đối soát hai chiều tương ứng được xử lý trong cơ chế đồng bộ dữ liệu ở mục 2.3. Ngoài ra, mức độ áp dụng mô hình có thể điều chỉnh linh hoạt theo quyền kiểm soát từng kênh: đối với website riêng và hệ thống POS do chính cửa hàng vận hành, luồng cập nhật dữ liệu sản phẩm có thể cấu hình theo hướng phát một chiều sát với mô hình *Centralized Hub* để giảm xung đột, trong khi các sàn bên thứ ba bắt buộc vận hành theo mô hình *Coexistence*.

### 2.2.3. Mô hình hóa thực thể sản phẩm, định danh và gói bán

Khi áp dụng kiến trúc *Coexistence* đã chọn ở mục 2.2.2, nền tảng cần một mô hình thực thể nội bộ thống nhất để nhận diện chính xác từng mặt hàng trước khi ánh xạ ra các gian hàng. Để chặn tình trạng nhặt nhầm hàng tại kho, trộn tồn kho gói bán vào hàng lẻ và sai lệch mã giữa các sàn, bài toán mô hình hóa cần giải quyết lần lượt ba vấn đề độc lập: phân tách cấu trúc các thực thể hàng hóa nội bộ và bản đăng bán, chuẩn hóa lớp định danh cùng vòng đời mã hàng, và thiết lập cơ chế ánh xạ từ mã nội bộ sang mã của từng sàn thương mại điện tử.

Về cấu trúc hàng hóa, hệ thống tách bạch bốn thực thể gắn với các vòng đời và quy tắc tồn kho khác nhau.

**Đơn vị sản phẩm chuẩn (Standard Product Unit, SPU).** Thực thể ở cấp sản phẩm cha dùng để gom toàn bộ thông tin mô tả dùng chung như tên gốc, mô tả kỹ thuật, danh mục, thương hiệu và bảng hướng dẫn chọn kích cỡ. Với ví dụ xuyên suốt của đề tài, *"Áo thun Cotton cổ tròn"* là một SPU duy nhất; thực thể này không nắm giữ tồn kho vật lý và không trực tiếp xuất hiện trên phiếu xuất kho.

**Đơn vị lưu kho (SKU) cho mặt hàng đơn lẻ.** Thực thể ở cấp biến thể cụ thể có thể đếm, định giá gốc và xuất nhập độc lập trong kho. Từ một SPU *"Áo thun Cotton cổ tròn"* với 3 màu sắc và 4 kích cỡ, hệ thống sinh 12 SKU độc lập, trong đó *Áo thun xanh dương cỡ M* mang mã nội bộ `TSHIRT-BLU-M` kèm cân nặng đóng gói, kích thước kiện hàng và giá vốn riêng.

**Đơn vị lưu kho cho gói sản phẩm (Kit và Bundle).** Trên các sàn thương mại điện tử, cửa hàng thường bán kết hợp nhiều mặt hàng trong cùng một mã đăng bán; để tránh trộn tồn kho gói với hàng lẻ, mô hình chia gói sản phẩm thành hai loại theo tiêu chí có tồn kho vật lý riêng hay không. *Gói đóng sẵn vật lý (Physical Pre-packed Kit)* gồm các sản phẩm đã đóng cố định thành hộp riêng trên kệ kho nên được quản lý như một SKU đơn lẻ có tồn kho độc lập. Ngược lại, *Gói bán ảo theo định mức thành phần (Virtual Bundle, viết tắt theo bảng định mức Bill of Materials là BOM)* chỉ tồn tại ở lớp bài đăng (ví dụ gói gồm 1 áo thun `TSHIRT-BLU-M` đang còn 10 chiếc và 2 đôi tất `SOCK-WHT-L` đang còn 7 đôi), không có kệ tồn kho riêng mà khấu trừ trực tiếp vào các SKU thành phần khi có đơn; theo đó, số gói tối đa có thể công bố bị chặn bởi thành phần cạn trước (7 đôi tất chỉ đủ ghép tối đa 3 gói dù kho vẫn còn 10 chiếc áo).

**Bản đăng bán theo kênh (Channel Listing).** Thực thể đại diện cho cách một SPU cùng các SKU đơn lẻ hoặc SKU gói được công bố tại một gian hàng cụ thể (đã giới thiệu ở mục 2.1.2). Một SPU nội bộ có thể liên kết với nhiều bản đăng bán trên cùng một sàn hoặc trên nhiều sàn khác nhau, mỗi bản mang tiêu đề, giá bán, chương trình khuyến mãi và trạng thái kiểm duyệt riêng.

Sau khi xác định cấu trúc thực thể, nền tảng chuẩn hóa lớp định danh và vòng đời mã ở cấp SKU. Theo tiêu chuẩn định danh toàn cầu của GS1, mã số thương phẩm toàn cầu (Global Trade Item Number, GTIN, gồm các định dạng 8, 12, 13 hoặc 14 chữ số như EAN13 và UPC) được cấp để nhận diện duy nhất một mặt hàng trên chuỗi cung ứng, tách biệt hoàn toàn với ký hiệu mã vạch (Barcode 1D hoặc 2D) vốn chỉ là hình ảnh mã hóa quang học giúp máy quét đọc chuỗi ký tự [2]. Trong khi đó, **SKU nội bộ** là chuỗi ký tự có cấu trúc phân cấp do chính cửa hàng quy ước (như `TSHIRT-BLU-M`) để nhân viên kho đọc hiểu ngay mặt hàng, màu sắc và kích cỡ trên phiếu đóng gói mà không cần tra bảng. Tuân theo nguyên tắc bảo toàn lịch sử định danh của GS1 [2], mỗi mã SKU nội bộ sau khi phát sinh giao dịch hoặc đã liên kết với gian hàng phải ở trạng thái bất biến; khi ngừng kinh doanh, hệ thống chỉ chuyển trạng thái sang ngừng bán hoặc lưu trữ (xóa mềm) và cấm tái sử dụng mã cũ cho sản phẩm mới để tránh trộn lẫn báo cáo lịch sử.

Ở lớp liên kết với sàn thương mại điện tử, tồn tại hai chiến lược quản trị mã: ép mọi sàn dùng chung một chuỗi SKU giống hệt nhau, hoặc duy trì một *Master SKU* nội bộ ánh xạ 1-N sang *Channel SKU* của từng gian hàng. Tài liệu API chính thức của Shopee [3], TikTok Shop [4] và Lazada [5] cho thấy mỗi sàn đều tồn tại song song hai lớp mã (mã định danh hệ thống do sàn tự sinh gọi là *Platform ID* và mã chữ do người bán tự khai báo gọi là *Seller SKU*) với những ràng buộc kỹ thuật không tương thích như tổng hợp trong Bảng 3.

Bảng 3. Ràng buộc mã định danh biến thể theo tài liệu API của ba sàn thương mại điện tử [3], [4], [5]

| Sàn | Mã do sàn cấp (Platform ID) | Mã người bán nhập (Seller SKU) | Quy tắc kiểm định và mã lỗi tiêu biểu |
| :--- | :--- | :--- | :--- |
| **Shopee** | `item_id` (cha) và `model_id` (con; bằng `0` nếu không phân loại). | `model_sku` | Tối đa 100 ký tự; vượt ngưỡng trả lỗi `product.error_input_sku_length`. |
| **TikTok Shop** | `product_id` (cha) và `sku_id` (con). | `seller_sku` | Tối đa 50 ký tự (vượt ngưỡng báo lỗi `12052054`); được phép để trống. |
| **Lazada** | `ItemId` (cha) và `SkuId` (con). | `SellerSku` | Bắt buộc duy nhất toàn gian hàng (trùng báo lỗi `4126 SellerSku repeat`); cấm các ký tự `" * ^ ~ < > / \` và dấu gạch đứng. |

Các ràng buộc ở Bảng 3 làm chiến lược ép một chuỗi SKU duy nhất cho mọi sàn bị gãy trong ba tình huống vận hành phổ biến sau:

1. **Trùng mã khi đăng một mặt hàng ở nhiều bài đăng cùng gian hàng (Multi-listing):** Kho đang có 10 chiếc `TSHIRT-BLU-M`. Khi cửa hàng tạo trên Lazada một bài bán giá thường mang mã `TSHIRT-BLU-M` và một bài thứ hai chạy phát trực tiếp cũng khai báo `TSHIRT-BLU-M`, Lazada từ chối ngay với lỗi `4126 SellerSku repeat`, buộc cửa hàng phải đặt mã khác như `TSHIRT-BLU-M-LIVE`.
2. **Xung đột giới hạn độ dài và tập ký tự cấm giữa các sàn:** Một mã nội bộ chi tiết dài 52 ký tự và có dấu gạch chéo (ví dụ `AO-THUN-COTTON-250G/XANH-DUONG/SIZE-M-BAN-CHUAN2026A`) vẫn hợp lệ trên Shopee (dưới 100 ký tự), nhưng bị TikTok Shop từ chối với lỗi `12052054` (vượt 50 ký tự) và bị Lazada từ chối vì chứa ký tự cấm `/`.
3. **Sai lệch nhập liệu ở các gian hàng đã hoạt động sẵn:** Khi kết nối một gian hàng TikTok Shop đã bán trước đó, nhân viên có thể đã để trống trường `seller_sku` hoặc gõ lệch định dạng thành `TSHIRT_BLUE_M` (dùng dấu gạch dưới thay cho gạch ngang). Nếu hệ thống dò sản phẩm bằng so khớp chuỗi chữ, đơn hàng từ sàn trả về sẽ không tìm thấy biến thể tương ứng để trừ kho.

Vì ba tình huống trên, đề tài lựa chọn chiến lược **ánh xạ 1-N giữa Master SKU nội bộ và Channel SKU của từng sàn**, sử dụng cặp *Platform ID* do sàn cấp làm khóa liên kết cứng thay vì phụ thuộc vào chuỗi `Seller SKU`. Bảng 4 minh họa năm liên kết từ cùng một mã nội bộ `TSHIRT-BLU-M` (tồn kho hiện tại bằng 10 chiếc) sang năm bản đăng phục vụ các mục đích kinh doanh khác nhau.

Bảng 4. Ví dụ ánh xạ 1-N từ một mã SKU nội bộ sang năm bản đăng trên ba sàn

| SKU nội bộ | Sàn | Mã do sàn cấp (khóa liên kết) | Mã người bán trên sàn | Mục đích bản đăng |
| :--- | :--- | :--- | :--- | :--- |
| `TSHIRT-BLU-M` | Shopee | `model_id = 2001` | `TSHIRT-BLU-M` | Bán giá thường |
| `TSHIRT-BLU-M` | Shopee | `model_id = 2099` | `TSHIRT-BLU-M-SALE` | Chạy Flash Sale |
| `TSHIRT-BLU-M` | TikTok Shop | `sku_id = 9901` | *(trống hoặc `TSHIRT_BLUE_M`)* | Bài đăng có sẵn trước tích hợp |
| `TSHIRT-BLU-M` | Lazada | `SkuId = 880101` | `TSHIRT-BLU-M` | Bán giá thường |
| `TSHIRT-BLU-M` | Lazada | `SkuId = 885501` | `TSHIRT-BLU-M-LIVE` | Chạy phát trực tiếp |

Với cấu trúc ánh xạ ở Bảng 4, khi khách hàng đặt mua 1 chiếc áo ở bài chạy phát trực tiếp trên Lazada (`SkuId = 885501`, dù chuỗi `SellerSku` là `TSHIRT-BLU-M-LIVE`), hệ thống tra trực tiếp theo khóa cứng `SkuId = 885501` để xác định đúng `TSHIRT-BLU-M`, trừ số dư tồn kho từ 10 xuống 9, rồi quét ngược toàn bộ năm dòng liên kết nhằm phát tín hiệu cập nhật tồn kho mới sang cả năm bản đăng. Cơ chế này cho phép cửa hàng duy trì nhiều chiến dịch bán hàng trên cùng nguồn tồn kho mà vẫn bảo toàn khả năng quy chiếu doanh số về một mã nội bộ duy nhất.

Đánh đổi của mô hình ánh xạ 1-N và gói bán ảo là tăng chi phí duy trì toàn vẹn liên kết và chi phí tính toán ngược. Cụ thể, nếu nhân viên xóa hoặc tái cấu trúc phân loại trực tiếp trên trang quản trị của sàn, mã *Platform ID* cũ sẽ mất hiệu lực và buộc hệ thống đánh dấu liên kết hỏng để rà soát lại trước khi gửi cập nhật tiếp theo; tương tự, mỗi lần tồn kho của một SKU thành phần thay đổi, hệ thống phải tra cứu ngược các gói ảo đang tham chiếu tới SKU đó để tính lại lượng hàng khả dụng (định mức gói ảo dự kiến giới hạn ở một cấp phẳng nhằm tránh vòng lặp đệ quy, còn công thức tồn kho đa kho và công thức tính tồn gói ảo được đặc tả chi tiết ở Chương 3).

### 2.2.4. Mô hình lưu trữ cây danh mục và thuộc tính động

Khi một cửa hàng mở rộng kinh doanh sang nhiều nhóm hàng khác nhau, hệ thống không chỉ lưu các trường thông tin cố định của SPU và SKU như đã phân tách ở mục 2.2.3, mà còn phải giải quyết hai bài toán lưu trữ độc lập: tổ chức cây danh mục nội bộ nhiều cấp và lưu trữ tập thuộc tính thay đổi mạnh theo từng ngành hàng mà không phải sửa cấu trúc bảng cơ sở dữ liệu.

Đối với bài toán thứ nhất, cây danh mục nội bộ (ví dụ nhánh *Thời trang nam → Áo → Áo thun*, thường sâu từ 3 đến 5 cấp) phải đáp ứng đồng thời ba thao tác thường xuyên: kiểm tra quan hệ cha con trực tiếp để ngăn tạo chu trình hoặc xóa nhầm danh mục còn nút con, lọc nhanh toàn bộ sản phẩm nằm dưới một nhánh cha (chẳng hạn chọn *"Thời trang nam"* phải truy xuất được cả áo thun, áo sơ mi và quần dài), và phân biệt nút cha với nút lá (*leaf category*, vì chỉ nút lá mới được gán sản phẩm và ánh xạ sang danh mục lá của sàn). Trên cơ sở dữ liệu quan hệ, Karwin phân tích ba mô hình lưu trữ cây phân cấp phổ biến gồm Adjacency List, Closure Table và Path Enumeration (Materialized Path) [6].

**Mô hình Adjacency List (liên kết nút cha trực tiếp).** Mỗi bản ghi danh mục chỉ lưu một khóa ngoại `parent_id` trỏ tới danh mục cha gần nhất (nút *Áo thun* trỏ tới *Áo*, nút *Áo* trỏ tới *Thời trang nam*). Thêm mới hoặc di chuyển một nhánh chỉ cần cập nhật một giá trị khóa, nhưng lọc toàn bộ sản phẩm dưới nhánh *Thời trang nam* buộc phải chạy truy vấn đệ quy nhiều bước (`WITH RECURSIVE`).

**Mô hình Closure Table (bảng lưu mọi cặp tổ tiên và hậu duệ).** Hệ thống tách thêm một bảng phụ chứa toàn bộ cặp quan hệ `(ancestor_id, descendant_id, depth)` ở mọi tầng; với cây sâu 4 cấp, mỗi nút lá phát sinh thêm 4 bản ghi quan hệ. Truy vấn nhánh con thực hiện nhanh bằng phép nối bảng trực tiếp, nhưng làm tăng số dòng dữ liệu phụ và đòi hỏi xóa, tính lại nhiều cặp bản ghi mỗi khi di chuyển một nhánh.

**Mô hình Materialized Path với kiểu `ltree` (đường dẫn phân cấp).** Mỗi danh mục lưu toàn bộ chuỗi nhãn đường dẫn từ gốc tới nút hiện tại thông qua kiểu dữ liệu `ltree` của PostgreSQL (ví dụ `fashion.menswear.tshirts`) kết hợp chỉ mục GiST [7]. Nhờ toán tử chứa `<@`, truy vấn toàn bộ sản phẩm thuộc nhánh `fashion.menswear` chỉ cần một lượt quét chỉ mục mà không cần đệ quy; đổi lại, khi chuyển một nhánh cha sang vị trí khác, hệ thống phải cập nhật lại tiền tố đường dẫn của các nút con.

Bảng 5 tổng hợp mức độ đáp ứng của ba mô hình lưu cây danh mục trên các tiêu chí truy vấn và bảo trì.

Bảng 5. So sánh ba mô hình lưu trữ cây danh mục nội bộ trên cơ sở dữ liệu quan hệ [6]

| Mô hình lưu cây | Cần truy vấn đệ quy | Bảng phụ quan hệ | Chi phí di chuyển nhánh | Chi phí lọc toàn nhánh cha |
| :--- | :---: | :---: | :--- | :--- |
| **Adjacency List** | Có | Không | Thấp (sửa một dòng). | Cao khi cây sâu. |
| **Closure Table** | Không | Có | Cao (cập nhật nhiều cặp). | Thấp. |
| **Materialized Path (`ltree`)** | Không | Không | Trung bình (đổi tiền tố con). | Thấp nhờ chỉ mục GiST [7]. |

Từ đối chiếu ở Bảng 5, đề tài lựa chọn **mô hình lai giữa Adjacency List (`parent_id`) và `ltree` (`path`)**, bổ sung cột đánh dấu nút lá (`is_leaf`). Trong đó, `parent_id` bảo đảm ràng buộc khóa ngoại, hỗ trợ kiểm tra danh mục con trực tiếp khi xóa mềm và chống chu trình, còn `path` kiểu `ltree` lập chỉ mục GiST đảm nhiệm truy vấn lọc nhánh tốc độ cao [7]. Đánh đổi của phương án này là phải chạy câu lệnh cập nhật tiền tố `path` cho các nút con khi di chuyển danh mục cha; tuy nhiên, cây danh mục thuộc lớp dữ liệu tham chiếu ít thay đổi (như đã phân tích ở mục 2.2.1) nên chi phí ghi phát sinh không đáng kể so với lợi ích tăng tốc truy vấn đọc.

Đối với bài toán thứ hai, tập thuộc tính sản phẩm biến thiên rất lớn giữa các ngành hàng: danh mục *Áo thun* cần *Chất liệu*, *Định lượng vải*, *Màu sắc* và *Kích cỡ*, trong khi danh mục *Phụ kiện công nghệ* lại cần *Dung lượng pin*, *Chuẩn cổng sạc* và *Thời gian bảo hành*. Hơn nữa, ngay trong cùng một ngành hàng, cần phân biệt hai vai trò thuộc tính theo cách tổ chức của Saleor [8]: *thuộc tính mô tả cấp sản phẩm* dùng chung cho mọi biến thể thuộc cùng SPU (như *Chất liệu = Cotton*, *Định lượng vải = 260g*) và *thuộc tính sinh biến thể* tạo nên sự khác biệt giữa các SKU (như *Màu sắc = Xanh dương*, *Kích cỡ = M*). Bốn phương án lưu trữ thuộc tính động thường gặp được đặt lên bàn cân.

**Mô hình Fixed Columns (cột cố định trên bảng sản phẩm).** Mỗi thuộc tính ngành hàng tương ứng với một cột vật lý (`color`, `size`, `battery_mah`). Mỗi lần cửa hàng thêm ngành hàng có thông số mới, hệ thống buộc phải sửa lược đồ bảng (`ALTER TABLE`) và tạo ra nhiều ô giá trị rỗng (`NULL`) ở các mặt hàng không cùng ngành.

**Mô hình Entity-Attribute-Value (EAV, tách dòng theo cặp khóa giá trị).** Mỗi giá trị thuộc tính của sản phẩm được tách thành một dòng riêng trên bảng phụ (một mẫu áo có 8 thuộc tính chiếm 8 dòng dữ liệu). Phương án này không cần sửa cấu trúc bảng khi thêm ngành hàng, nhưng truy xuất đầy đủ thông tin một sản phẩm hoặc lọc đồng thời nhiều điều kiện (*Chất liệu = Cotton* và *Kích cỡ = M*) phát sinh nhiều phép nối bảng liên tiếp làm giảm hiệu năng [6].

**Mô hình NoSQL thuần tài liệu (Document Store).** Lưu mỗi sản phẩm cùng toàn bộ thuộc tính dưới dạng tài liệu JSON không ép lược đồ cứng. Cách lưu này đọc chi tiết sản phẩm nhanh trong một thao tác, nhưng tách khỏi hệ quản trị quan hệ chứa cây danh mục và thương hiệu, đồng thời dễ suy giảm chất lượng dữ liệu nếu nhân viên nhập lẫn kiểu số và chuỗi cho cùng một thuộc tính.

**Mô hình Hybrid Relational và `JSONB` (quan hệ kết hợp JSON nhị phân).** Giữ các trường bất biến (danh mục, thương hiệu, mã SPU, mã SKU, giá gốc) trên cột quan hệ chuẩn và lưu tập thuộc tính đặc thù ngành hàng vào cột `jsonb` của PostgreSQL kèm chỉ mục GIN (`jsonb_path_ops`) [9]. Toàn vẹn kiểu dữ liệu được kiểm soát bằng một sổ đăng ký thuộc tính (gồm định nghĩa kiểu dữ liệu, đơn vị đo, tập giá trị hợp lệ và vai trò mô tả hay sinh biến thể theo mô hình của Saleor [8]) gắn với từng danh mục lá.

Bảng 6 so sánh bốn phương án lưu trữ thuộc tính động theo khả năng mở rộng ngành hàng, tốc độ truy vấn và mức độ kiểm soát dữ liệu.

Bảng 6. So sánh bốn phương án lưu trữ thuộc tính động theo ngành hàng

| Phương án lưu thuộc tính | Mở rộng ngành mới không sửa bảng | Tốc độ đọc chi tiết một sản phẩm | Kiểm soát kiểu dữ liệu và toàn vẹn | Hỗ trợ lọc đa thuộc tính |
| :--- | :---: | :--- | :--- | :--- |
| **Fixed Columns** | Không | Rất cao (một dòng). | Chặt ở mức lược đồ cột. | Tốt với chỉ mục B-tree. |
| **Entity-Attribute-Value (EAV)** | Có | Thấp (nhiều phép nối). | Trung bình. | Khó tối ưu khi lọc nhiều điều kiện. |
| **NoSQL thuần** | Có | Cao (một tài liệu). | Yếu nếu thiếu kiểm định ứng dụng. | Tốt với chỉ mục tài liệu. |
| **Hybrid Relational và `JSONB`** | Có | Cao (một dòng, không nối). | Chặt qua khóa ngoại và sổ đăng ký. | Tốt với chỉ mục GIN (`jsonb_path_ops`) [9]. |

Đối chiếu Bảng 6 cho thấy **mô hình Hybrid Relational và `JSONB` kết hợp sổ đăng ký thuộc tính** cân bằng tốt nhất giữa tính linh hoạt đa ngành hàng và tính toàn vẹn quan hệ. Minh họa trên mẫu áo `TSHIRT-BLU-M`: bảng SPU lưu các khóa cố định (`spu_code`, `category_id`, `brand_id`) cùng cột `jsonb` chứa thuộc tính mô tả `{"material": "Cotton", "gsm": 260}`, trong khi bảng SKU lưu `sku_code = "TSHIRT-BLU-M"` cùng cột `jsonb` chứa thuộc tính sinh biến thể `{"color": "BLU", "size": "M"}`. Trước mỗi thao tác ghi, dịch vụ sản phẩm đối chiếu các cặp khóa giá trị với sổ đăng ký thuộc tính của danh mục *Áo thun* để chặn sai kiểu dữ liệu (như nhập chuỗi chữ vào trường số `gsm`) và cấm thay đổi kiểu dữ liệu của thuộc tính đã gán cho sản phẩm đang hoạt động.

Đánh đổi của phương án này là chỉ mục GIN trên cột `jsonb` tiêu tốn dung lượng đĩa và chi phí cập nhật chỉ mục cao hơn chỉ mục B-tree truyền thống, đồng thời ràng buộc lược đồ bên trong đối tượng JSON phải được thực thi nhất quán ở tầng dịch vụ thay vì chỉ dựa vào kiểu cột SQL. Bên cạnh đó, việc tách rõ danh mục lá và vai trò thuộc tính ngay từ lớp lưu trữ nội bộ tạo đầu vào trực tiếp để xử lý bất đồng cấu trúc biến thể và kiểm soát biến động danh mục từ các sàn ở mục 2.2.5.

### 2.2.5. Lớp ánh xạ bất đồng cấu trúc sàn và kiểm soát biến động danh mục

Khi đẩy dữ liệu sản phẩm chuẩn hóa từ mô hình lưu trữ nội bộ ở mục 2.2.4 sang các gian hàng bên ngoài, lớp tích hợp đối mặt với hai bài toán tách biệt: xử lý sự không tương thích tĩnh về cấu trúc biến thể cùng thuộc tính bắt buộc giữa ba sàn tại thời điểm đăng bán, và kiểm soát biến động lược đồ danh mục cùng thoái hóa dữ liệu theo thời gian vận hành.

Đối với bài toán thứ nhất, mỗi sàn thương mại điện tử áp đặt giới hạn khác nhau về số chiều phân loại, số lượng biến thể tối đa và cách khai báo thuộc tính bắt buộc. Bảng 7 tổng hợp các ràng buộc cấu trúc chính theo tài liệu API của ba sàn mục tiêu.

Bảng 7. Ràng buộc cấu trúc phân loại và thuộc tính theo tài liệu API của ba sàn thương mại điện tử [3], [4], [5]

| Sàn | Số tầng biến thể tối đa | Giới hạn số SKU trên một sản phẩm | Quy tắc khai báo thuộc tính |
| :--- | :--- | :--- | :--- |
| **Shopee** | Tối đa 2 tầng (`tier_variation`) [3]. | Phụ thuộc tổ hợp 2 tầng theo từng ngành hàng. | Khai báo hai trục giá trị và chỉ số tổ hợp tương ứng với từng `model_id`. |
| **TikTok Shop** | Tối đa 3 loại `sales_attributes` [4]. | Tối đa 100 SKU tại khu vực Đông Nam Á [4]. | Mọi SKU cùng sản phẩm bắt buộc mang tập loại thuộc tính biến thể đồng nhất. |
| **Lazada** | Theo tập `saleProp` của từng danh mục lá [5]. | Theo ngưỡng `maxItems` quy định ở danh mục lá. | Tách thuộc tính mô tả (`Attributes`) khỏi thuộc tính biến thể (`saleProp`); lệch lược đồ trả lỗi `4143` hoặc `4144` [5]. |

Bất đồng ở Bảng 7 xuất hiện rõ khi một sản phẩm có nhiều hơn hai chiều phân loại. Giả sử SPU *"Áo thun Cotton cổ tròn"* được mở rộng lên ba chiều biến thể gồm *Màu sắc* (3 giá trị: Đen, Trắng, Xanh dương), *Kích cỡ* (4 giá trị: S, M, L, XL) và *Chất liệu* (2 giá trị: Cotton thường, Cotton hữu cơ), sinh ra 24 SKU nội bộ (trong đó `TSHIRT-BLU-M-ORG` đại diện cho Xanh dương, cỡ M, Cotton hữu cơ). Để công bố cùng SPU này lên cả ba sàn, có hai chiến lược thiết kế đối lập nhau.

**Chiến lược hạ chuẩn dữ liệu gốc theo sàn có giới hạn thấp nhất.** Hệ thống ép dữ liệu nội bộ chỉ cho phép tối đa hai chiều biến thể cho khớp Shopee, hoặc buộc nhân viên tách thủ công thành hai SPU riêng biệt (*Áo Cotton thường* và *Áo Cotton hữu cơ*). Cách này phá vỡ tính độc lập của dữ liệu gốc, khiến cửa hàng phải lặp thao tác khi sửa thông tin chung và làm phân mảnh đánh giá của người mua ngay cả trên TikTok Shop (nơi vốn hỗ trợ đầy đủ ba chiều biến thể).

**Chiến lược giữ nguyên ma trận nội bộ và gộp tầng tại bộ kết nối (Tier Flattening).** Dữ liệu gốc giữ nguyên 1 SPU và 24 SKU chuẩn; mọi phép biến đổi cấu trúc được cô lập trong bộ kết nối của từng sàn. Khi đăng lên TikTok Shop, bộ kết nối chuyển trực tiếp đủ ba trục `sales_attributes` vì 24 SKU nằm dưới trần 100 SKU [4]. Khi đăng lên Shopee (giới hạn tối đa hai tầng `tier_variation` [3]), bộ kết nối tự động gộp trục thứ hai và trục thứ ba thành một nhãn tổ hợp ở tầng thứ hai (Tầng 1 là *Màu sắc*, Tầng 2 gồm 8 nhãn kết hợp như *M - Cotton thường*, *M - Cotton hữu cơ*), đồng thời vẫn lưu liên kết 1-1 từ mỗi `model_id` Shopee cấp về đúng mã nội bộ `TSHIRT-BLU-M-ORG` theo mô hình ánh xạ ở mục 2.2.3.

Đề tài lựa chọn **chiến lược giữ nguyên ma trận nội bộ kết hợp gộp tầng tại bộ kết nối (*Tier Flattening*)**, đi kèm một **cổng kiểm tra độ đầy đủ theo kênh (*Channel Completeness Gate*)** lấy cảm hứng từ khái niệm `Family` và chỉ số `Completeness` của Akeneo PIM [10]. Trước khi đẩy lệnh đăng hoặc cập nhật sang hàng đợi gửi, cổng này đối chiếu tập thuộc tính của sản phẩm với yêu cầu bắt buộc của danh mục lá đích, kiểm tra tính đồng nhất tập `sales_attributes` cho TikTok Shop và chặn ngay các bản đăng vượt trần số SKU hoặc thiếu trường bắt buộc nhằm tránh lãng phí hạn mức API. Đánh đổi của kỹ thuật *Tier Flattening* là tên phân loại ở tầng thứ hai trên Shopee dài hơn và số giá trị tầng này tăng theo tích số các chiều gộp lại (4 kích cỡ nhân 2 chất liệu bằng 8 nhãn); nếu tổng tổ hợp vượt ngưỡng cho phép của một bản đăng trên sàn, hệ thống cảnh báo nhân viên chủ động tách nhóm bản đăng thay vì tự ý cắt bớt biến thể.

Đối với bài toán thứ hai, ngay cả khi dữ liệu đã ánh xạ hợp lệ ở thời điểm đăng bán ban đầu, các sàn thương mại điện tử vẫn thường xuyên thay đổi cây danh mục theo chu kỳ vận hành (tách nhánh danh mục lá, ngừng hỗ trợ mã danh mục cũ, đổi thuộc tính tùy chọn thành bắt buộc hoặc thu hẹp tập giá trị hợp lệ). Hiện tượng sai lệch cấu trúc danh mục theo thời gian này (*Taxonomy Drift*) khiến bản đăng đang hoạt động bất ngờ bị từ chối khi cập nhật giá hoặc mô tả (như các mã lỗi kiểm định lược đồ `4143` và `4144` trên Lazada [5]).

Để chủ động phát hiện *Taxonomy Drift* trước khi thao tác bán hàng bị lỗi, lớp ánh xạ tách riêng ba bảng đối chiếu tham chiếu gồm danh mục lá nội bộ với danh mục lá sàn, thuộc tính nội bộ với thuộc tính sàn (kèm quy tắc quy đổi đơn vị đo), và thương hiệu nội bộ với thương hiệu sàn. Một tiến trình nền định kỳ tải lại lược đồ danh mục và tập thuộc tính bắt buộc chỉ cho những danh mục lá đang có sản phẩm sử dụng, chuẩn hóa thứ tự trường rồi tính mã băm SHA-256 (`payload_hash`). Khi mã băm mới khác với giá trị đã lưu hoặc danh mục lá trên sàn không còn hiệu lực, trạng thái ánh xạ tự động chuyển sang cần rà soát lại (*needs remapping*) và phát cảnh báo tới người vận hành, đồng thời chỉ cô lập thao tác đăng mới của đúng ngành hàng bị ảnh hưởng mà không làm gián đoạn các ngành hàng còn lại.

Song song với theo dõi *Taxonomy Drift*, nền tảng tổ chức năm truy vấn kiểm toán danh mục định kỳ nhằm ngăn dữ liệu thoái hóa theo thời gian:

1. **Trùng lặp mã thương phẩm toàn cầu:** Phát hiện hai mã SKU nội bộ khác nhau nhưng cùng khai báo một mã GTIN.
2. **Thiếu liên kết với kênh bán:** Liệt kê các SKU đang hoạt động nhưng chưa ánh xạ tới gian hàng nào, hoặc bản đăng đang bán trên sàn chưa gắn về mã SKU nội bộ.
3. **Sai lệch thuộc tính biến thể giữa nội bộ và sàn:** Đối chiếu thuộc tính trong cột `jsonb` nội bộ với tên phân loại đọc về từ sàn để phát hiện các chỉnh sửa thủ công trực tiếp trên trang quản trị sàn.
4. **Bản đăng bị từ chối hoặc khóa hiển thị:** Thống kê các bản đăng đang ở trạng thái từ chối duyệt, khóa vi phạm hoặc bị chặn do thiếu thuộc tính bắt buộc sau biến động danh mục.
5. **Chênh lệch giá bán và số lượng công bố:** Ghi nhận các sai lệch tồn tại giữa giá trị dự kiến của nền tảng và dữ liệu đọc lại từ sàn để chuyển sang quy trình xử lý xung đột hoặc đối soát ở mục 2.3 (Nghiên cứu cơ chế đồng bộ dữ liệu).

Đánh đổi của cơ chế phát hiện *Taxonomy Drift* và kiểm toán danh mục định kỳ là tiêu tốn thêm lượt gọi API đọc danh mục, thuộc tính và chi tiết sản phẩm từ các sàn. Để không cạnh tranh hạn mức với luồng cập nhật tồn kho thời gian thực, các tiến trình rà soát này chỉ giới hạn trên tập danh mục lá đang được ánh xạ và lên lịch chạy trong khung giờ thấp điểm.

### 2.2.6. Đối chiếu mô hình dữ liệu thương mại và ranh giới với cơ chế đồng bộ

Để kiểm chứng chéo tính nhất quán của toàn bộ các quyết định từ mục 2.2.1 đến 2.2.5 trước khi chuyển sang bước thiết kế hệ thống, bốn mô hình dữ liệu thương mại chuẩn công nghiệp được đặt lên bàn cân, làm rõ ranh giới bàn giao với cơ chế đồng bộ dữ liệu ở mục 2.3 và tổng hợp các giả định cần xác minh thực nghiệm ở giai đoạn Đồ án tốt nghiệp.

Bốn nền tảng và hệ thống nguồn mở tiêu biểu đại diện cho những cách giải quyết đã kiểm chứng trong thương mại điện tử đa kênh được đối chiếu trực tiếp.

**Shopify.** Tách mô hình hàng hóa và tồn kho thành ba lớp nối tiếp gồm `ProductVariant` (biến thể bán hàng), `InventoryItem` (mặt hàng vật lý) và `InventoryLevel` (số lượng tại từng địa điểm kho gắn với các trạng thái tồn như thực có, đang cam kết, giữ chỗ và tồn an toàn) [11]. Chẳng hạn, cùng mã biến thể `TSHIRT-BLU-M` nhưng số dư tại kho Hà Nội và kho Thành phố Hồ Chí Minh được ghi nhận trên các bản ghi `InventoryLevel` độc lập, tránh khóa hàng trên bảng mô tả sản phẩm khi phát sinh đơn hàng tốc độ cao.

**Medusa v2.** Tổ chức theo kiến trúc thương mại ghép khối cô lập theo mô-đun (*Module-isolated*), tách hoàn toàn `Product Module`, `Pricing Module` và `Inventory Module` thành các kho dữ liệu riêng, liên kết bằng mã định danh logic thay vì khóa ngoại SQL cứng xuyên mô-đun [12]. Theo đó, thao tác cập nhật giá hoặc trừ tồn `TSHIRT-BLU-M` vận hành độc lập với bảng lưu hồ sơ SPU và hình ảnh sản phẩm.

**Saleor.** Sử dụng thực thể `ProductType` làm khuôn mẫu phân tách rõ `Product Attributes` (thuộc tính mô tả dùng chung mọi biến thể) và `Variant Attributes` có cờ `Variant Selection` (thuộc tính sinh từng SKU cụ thể) [8]. Cách tách này giải quyết trực tiếp bài toán phân biệt *Chất liệu = Cotton* (cấp SPU) với *Màu sắc = Xanh dương* và *Kích cỡ = M* (cấp SKU) của mẫu áo `TSHIRT-BLU-M`.

**Akeneo PIM.** Quản trị dữ liệu sản phẩm theo `Family` (tập thuộc tính bắt buộc theo từng nhóm hàng), phân biệt `Product Model` với `Variant` và đo lường chỉ số độ đầy đủ `Completeness` riêng theo từng kênh phân phối [10]. Trước khi gửi bài đăng `TSHIRT-BLU-M` sang Shopee hay TikTok Shop, chỉ số này chỉ rõ sản phẩm đã điền đủ 100% trường bắt buộc hay còn thiếu thông số đóng gói.

Bảng 8 đối chiếu phần giá trị kế thừa và hạn chế khi áp dụng nguyên khối từng mô hình tham chiếu vào đề tài.

Bảng 8. Đối chiếu bốn mô hình dữ liệu thương mại tiêu biểu cho nền tảng Omnichannel [8], [10], [11], [12]

| Hệ thống tham chiếu | Điểm kế thừa cho đề tài | Hạn chế khi áp dụng nguyên khối | Đích áp dụng |
| :--- | :--- | :--- | :--- |
| **Shopify** [11] | Cô lập siêu dữ liệu biến thể khỏi số dư tồn kho theo địa điểm và trạng thái tồn. | Không có lớp ánh xạ cây danh mục và gộp tầng biến thể đa sàn Đông Nam Á. | Tách ranh giới sản phẩm và tồn kho. |
| **Medusa v2** [12] | Tách độc lập mô-đun sản phẩm, giá và tồn kho, liên kết qua mã định danh logic. | Hướng tới cửa hàng bán lẻ đơn lẻ, thiếu cơ chế xử lý hạn mức API và *Taxonomy Drift*. | Ranh giới dữ liệu theo dịch vụ ở Chương 3. |
| **Saleor** [8] | Tách thuộc tính mô tả cấp sản phẩm khỏi thuộc tính sinh biến thể theo danh mục. | Lưu thuộc tính theo mô hình tách bảng quan hệ dễ phát sinh nhiều phép nối khi lọc lớn. | Sổ đăng ký thuộc tính kết hợp `JSONB` (mục 2.2.4). |
| **Akeneo PIM** [10] | Cơ chế kiểm tra độ đầy đủ trường bắt buộc theo từng kênh trước khi công bố. | Hạ tầng cồng kềnh, tách rời bài toán quản lý đơn hàng và trừ tồn kho thời gian thực. | Cổng kiểm tra trước khi đăng bán (mục 2.2.5). |

Đối chiếu ở Bảng 8 cho thấy không có mô hình đơn lẻ nào bao phủ đồng thời bài toán quản trị dữ liệu gốc, biến đổi cấu trúc đa sàn Đông Nam Á và quản lý tồn kho thời gian thực trong phạm vi đồ án. Vì vậy, thiết kế của đề tài hội tụ thành một tổ hợp có chọn lọc: kế thừa ranh giới tách dịch vụ sản phẩm, giá và tồn kho từ **Shopify** và **Medusa v2**, áp dụng phân loại vai trò thuộc tính từ **Saleor** (triển khai bằng *Hybrid Relational và `JSONB`* thay vì nhiều bảng nối), và kế thừa cổng kiểm tra độ đầy đủ theo kênh từ **Akeneo PIM**.

Từ tổ hợp đã kiểm chứng đó, ranh giới trách nhiệm giữa mục 2.2 và mục 2.3 (Nghiên cứu cơ chế đồng bộ dữ liệu) được phân định rõ ràng. Toàn bộ nghiên cứu ở mục 2.2 chịu trách nhiệm xác lập đúng đối tượng và tính hợp lệ của dữ liệu tại trung tâm: xác định `TSHIRT-BLU-M` thuộc SPU nào, đang tham gia gói bán ảo nào, trường nào đang bật ghi đè theo gian hàng (như mức giá 209.000 đồng trên Shopee), cấu trúc phân loại nào đã qua bước *Tier Flattening* và kiểm tra đủ trường, cùng danh sách khóa liên kết cứng (`model_id`, `sku_id`, `SkuId`) cần nhận cập nhật. Từ thời điểm một thay đổi hợp lệ (như sửa định lượng vải hoặc trừ tồn kho từ 10 xuống 9 chiếc) được ghi nhận cục bộ, toàn bộ bài toán phát thông điệp bền vững, chống trùng lặp và sai thứ tự, gom thay đổi, điều tiết hạn mức API, thử lại khi lỗi và đối soát hai chiều được bàn giao sang cơ chế đồng bộ dữ liệu ở mục 2.3.

Cuối cùng, bốn nhóm giả định kỹ thuật rút ra từ mục 2.2.1 đến 2.2.5 cần được kiểm chứng thực nghiệm trên môi trường thật ở giai đoạn Đồ án tốt nghiệp:

1. **Hiệu năng truy vấn và chi phí chỉ mục (từ mục 2.2.1 và 2.2.4):** Đo thời gian phản hồi thực tế khi tách dữ liệu sản phẩm, giá và tồn kho sang các dịch vụ độc lập, đồng thời đánh giá tốc độ lọc đa thuộc tính trên chỉ mục GIN (`jsonb_path_ops`) và chi phí cập nhật tiền tố đường dẫn `ltree` trên bộ dữ liệu thử tải 10.000 SKU.
2. **Siêu dữ liệu phát hiện xung đột hai chiều từ API sàn (từ mục 2.2.2):** Xác minh trên môi trường thử nghiệm việc từng sàn có cung cấp dấu thời gian cập nhật, mã phiên bản hoặc thông báo thay đổi cho từng nhóm trường hay không (đặc biệt khi sàn tự điều chỉnh giá trong chương trình trợ giá) trước khi cố định bảng quy tắc ưu tiên nguồn mặc định.
3. **Hành vi mã định danh và độ trễ tính ngược gói bán ảo (từ mục 2.2.3):** Kiểm chứng cách phản hồi `model_id`, `sku_id` và `SkuId` trong thông điệp đơn hàng khi sản phẩm chuyển đổi giữa trạng thái không phân loại (`model_id = 0` trên Shopee) và có phân loại, đồng thời đo độ trễ tính ngược tồn kho khi một SKU bán chạy tham gia đồng thời nhiều gói ảo (trong giới hạn định mức một cấp phẳng).
4. **Ngưỡng phân loại theo ngành hàng và chu kỳ biến động danh mục (từ mục 2.2.5):** Xác nhận giới hạn số lượng giá trị mỗi tầng biến thể trên Shopee ở từng ngành hàng mục tiêu và tần suất thay đổi thực tế của cây danh mục trên cả ba sàn để cấu hình chu kỳ quét *Taxonomy Drift* phù hợp hạn mức API.

### Tài liệu tham khảo (mục 2.2)

[1]  DAMA International (2017). [*DAMA-DMBOK: Data Management Body of Knowledge (2nd Edition)*](https://dama.org/learning-resources/dama-data-management-body-of-knowledge-dmbok/). Technics Publications, chương 2 (mục 2.5.10 Different Types of Data) và chương Reference and Master Data Management (Golden Record và bốn phong cách kiến trúc MDM).

[2]  GS1. [*GS1 General Specifications*](https://www.gs1.org/genspecs) và [*GTIN Management Standard*](https://www.gs1.org/standards/gtin-management-standard). Quy chuẩn mã định danh thương phẩm toàn cầu GTIN (8, 12, 13, 14 chữ số), ký hiệu mã vạch 1D và 2D và nguyên tắc không tái sử dụng mã, truy cập ngày 20/12/2026.

[3]  Shopee Open Platform. [*Product API v2: v2.product.init_tier_variation*](https://open.shopee.com/). Tài liệu cấu trúc `tier_variation` (tối đa 2 tầng phân loại), `model_id` và ràng buộc `model_sku`, truy cập ngày 20/12/2026.

[4]  TikTok Shop Partner Center. [*Product API: Create Product*](https://partner.tiktokshop.com/docv2/page/home). Tài liệu về `sales_attributes` (tối đa 3 loại), giới hạn 100 SKU trên một sản phẩm tại khu vực Đông Nam Á và ràng buộc `seller_sku`, truy cập ngày 20/12/2026.

[5]  Lazada Open Platform. [*GetCategoryAttributes và CreateProduct*](https://open.lazada.com/). Tài liệu đường dẫn `/category/attributes/get` và `/product/create` về `Attributes`, `saleProp`, `SellerSku` và mã lỗi kiểm định lược đồ (`4126`, `4143`, `4144`), truy cập ngày 20/12/2026.

[6]  B. Karwin (2010). [*SQL Antipatterns: Avoiding the Pitfalls of Database Programming*](https://pragprog.com/titles/bksqla/sql-antipatterns/). The Pragmatic Bookshelf, chương Naive Trees (Adjacency List, Closure Table, Path Enumeration) và chương Entity-Attribute-Value.

[7]  PostgreSQL Global Development Group. [*ltree*](https://www.postgresql.org/docs/current/ltree.html). PostgreSQL Documentation, kiểu dữ liệu chuỗi nhãn phân cấp, toán tử chứa `<@` và chỉ mục GiST, truy cập ngày 20/12/2026.

[8]  Saleor. [*Product Types và Attributes*](https://docs.saleor.io/). Saleor Documentation, phân tách `Product Attributes` và `Variant Attributes` (`Variant Selection`), truy cập ngày 20/12/2026.

[9]  PostgreSQL Global Development Group. [*JSON Types*](https://www.postgresql.org/docs/current/datatype-json.html). PostgreSQL Documentation, kiểu lưu trữ `jsonb` và chỉ mục GIN (`jsonb_ops`, `jsonb_path_ops`), truy cập ngày 20/12/2026.

[10]  Akeneo. [*What is a Family*](https://help.akeneo.com/en_US/serenity-your-first-steps-with-akeneo/serenity-what-is-a-family). Akeneo PIM Documentation, khái niệm `Family`, `Product Model`, `Variant` và chỉ số độ đầy đủ `Completeness` theo kênh, truy cập ngày 20/12/2026.

[11]  Shopify. [*Inventory Management Apps*](https://shopify.dev/docs/apps/build/inventory-management-apps). Shopify Developer Documentation, mô hình tách `ProductVariant`, `InventoryItem`, `InventoryLevel` và các trạng thái tồn kho theo địa điểm, truy cập ngày 20/12/2026.

[12]  MedusaJS. [*Product Module*](https://docs.medusajs.com/resources/commerce-modules/product) và [*Inventory Module*](https://docs.medusajs.com/resources/commerce-modules/inventory). Medusa v2 Documentation, kiến trúc cô lập theo mô-đun (*Module-isolated*), truy cập ngày 20/12/2026.

> **[Ghi chú nháp, xóa trước khi chốt sang file final]:**
> - **[Đề xuất sửa v1]:** (1) Bổ sung số liệu chế tài thực tế tại Việt Nam (NFR ≥ 10% phạt Sao Quả Tạ trên Shopee Việt Nam; SFCR ≥ 10% trừ AHR và giới hạn trần đơn trên TikTok Shop Việt Nam) vào mục `1.1.2. Phát biểu bài toán` để làm dẫn chứng chung cho cả mục `2.2` và `2.3`. (2) Cập nhật đoạn dẫn mở đầu Chương 2 từ 3 hướng sang 4 hướng nghiên cứu để người đọc nắm trước vị trí của mục `2.2` và `2.3`.

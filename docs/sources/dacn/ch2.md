> Bản trích xuất chỉ đọc từ [HK261-DAGD1-320_2310856_2310979_2312658.pdf](../HK261-DAGD1-320_2310856_2310979_2312658.pdf) (trang PDF 10–40). Không phải SSOT — tài liệu sống nằm tại `docs/REQUIREMENTS.md` và `docs/ARCHITECTURE.md`. Sơ đồ/bảng đối chiếu trực tiếp PDF gốc.

<!-- pdf-page: 10 -->

# CHƯƠNG 2. TỔNG QUAN NGHIÊN CỨU

Khi một khách hàng trên sàn A đặt mua chiếc áo cuối cùng trong kho hàng tổng, nền

tảng phải xác định đúng biến thể, ghi nhận thay đổi tại kho và điều chỉnh số lượng còn

bán ở sàn B. Ba vấn đề cần nghiên cứu xuất hiện trong cùng tình huống. API quyết định

hệ thống có thể đọc và ghi những gì. Cơ chế đồng bộ quyết định một thay đổi được xử

lý như thế nào khi có lỗi. Xác thực và phân quyền quyết định ai được phép khởi tạo hoặc

tiếp tục thao tác đó.

## 2.1. Nghiên cứu API của các sàn thương mại điện tử

### 2.1.1. Mục tiêu và phương pháp nghiên cứu

Mục tiêu của việc khảo sát là tìm ra những thao tác có thể dùng chung giữa Shopee,

TikTok Shop và Lazada, đồng thời nhận diện những thao tác phải được xử lý riêng theo

sàn. Đơn vị so sánh là một nghiệp vụ của người bán, chẳng hạn cập nhật tồn của một

biến thể tại một kho. Một nghiệp vụ có thể cần nhiều lần gọi API để tra cứu định danh,

kiểm tra điều kiện và xác nhận kết quả.

Quy trình khảo sát bắt đầu từ việc kết nối một gian hàng mới. Sau khi xác định được

phạm vi quyền, hệ thống cần đọc danh mục, thuộc tính và thương hiệu của sàn, nhập

sản phẩm đang bán, liên kết biến thể, cập nhật giá và số lượng tồn kho rồi tiếp nhận đơn.

Ở mỗi bước, nhóm cần trả lời bốn câu hỏi gồm dữ liệu nào là bắt buộc, sàn định danh

đối tượng bằng cách nào, phản hồi có ý nghĩa gì và có thể kiểm tra lại bằng thao tác nào.

Cần phân biệt ba mức độ xác nhận. Thứ nhất là tài liệu công khai của sàn mô tả dữ

liệu mà API nhận vào và kết quả dự kiến trả về. Thứ hai là quyền của ứng dụng cho biết

ứng dụng có được gọi API đó hay không. Thứ ba là kết quả trả về và dữ liệu đọc lại trên một gian hàng cụ thể mới cho thấy thao tác thực sự có hiệu lực trong điều kiện vận hành.

### 2.1.2. Đối tượng dữ liệu và hướng trao đổi

Một sản phẩm có thể có nhiều biến thể. Mỗi biến thể có một SKU nội bộ, trong khi

mỗi gian hàng có thể sử dụng một mã khác. Bản đăng bán (listing) là cách một sản phẩm

được công bố tại một gian hàng cụ thể. Bản đăng có thể có tiêu đề, hình ảnh, giá và trạng thái duyệt khác với dữ liệu dùng chung của cửa hàng.

Hướng trao đổi được xác định theo trường dữ liệu và quyền quyết định của mỗi bên,

thay vì sử dụng một chiều đồng bộ duy nhất cho toàn bộ sản phẩm. Cụ thể:

• Khi người bán cấp quyền kết nối, nền tảng nhận từ sàn mã gian hàng, thị trường và

phạm vi truy cập. Danh mục, thuộc tính và thương hiệu cũng được tải từ sàn để kiểm tra sản phẩm theo quy định của từng ngành hàng.

7

<!-- pdf-page: 11 -->

• Đối với sản phẩm đã đăng bán, cửa hàng có thể nhập thông tin từ sàn rồi liên kết

từng biến thể với SKU nội bộ. Khi tạo hoặc chỉnh sửa bản đăng, nền tảng gửi các

trường được phép thay đổi và lưu mã do sàn cấp. Những trạng thái như chờ duyệt,

đang bán, bị từ chối hoặc bị khóa được cập nhật theo phản hồi của sàn.

• Với giá và tồn kho, nền tảng gửi giá trị dự kiến rồi đọc lại kết quả. Khi đối chiếu, hệ

thống cần phân biệt giá bán với giá khuyến mại và xác định kho nào do người bán

quản lý, kho nào do sàn quản lý. Một chênh lệch ở kho do sàn quản lý cần được ghi

nhận để kiểm tra trước khi xem xét quyền điều chỉnh.

• Đơn hàng và các lần thay đổi trạng thái đi từ sàn về nền tảng. Mỗi dòng đơn được liên kết với một biến thể và kho cung ứng. Liên kết này cho phép dịch vụ kho xác

định khi nào cần giữ hàng, xuất hàng hoặc ghi nhận hàng hoàn.

### 2.1.3. Shopee Open Platform

Điểm cần lưu ý khi tích hợp Shopee là mối quan hệ giữa sản phẩm trong kho và sản

phẩm đăng bán. Một mặt hàng tồn kho có thể liên kết với nhiều sản phẩm được đăng ở

các gian hàng khác nhau. Vì vậy, nếu có một giao dịch làm giảm số dư kho, hệ thống

phải tìm tất cả các liên kết bị ảnh hưởng trước khi tính số lượng mới cho từng gian hàng.

Sau khi người bán cấp quyền, bộ kết nối cần lưu mã định danh gian hàng và thông

tin hiệu lực của quyền truy cập. Khi nhập dữ liệu, nền tảng tra cứu mặt hàng và các phân

loại bán hàng. Trong mô hình tích hợp dự kiến, mã gian hàng (shop_id), mã mặt hàng

(item_id) và mã phân loại (model_id) được lưu tách biệt. Sản phẩm không có phân loại

được xử lý theo quy ước của API tương ứng.

Chẳng hạn, một mặt hàng có phân loại áo xanh cỡ M và áo xanh cỡ L. Tra cứu theo

tên mặt hàng sẽ trả về cả hai phân loại. Muốn sửa riêng số lượng cỡ M, bộ kết nối cần xác định đúng mã phân loại của cỡ M trong gian hàng đang chọn. Khi người bán thay đổi cấu trúc phân loại, các liên kết cũ cần được xác minh lại trước lần ghi tiếp theo.

Nhóm thao tác cần ưu tiên xác nhận với ứng dụng được cấp quyền gồm lấy thông tin

gian hàng, đọc mặt hàng và phân loại, cập nhật số lượng và giá, đọc danh sách cùng chi

tiết đơn. Các nghiệp vụ như mã giảm giá, chương trình ưu đãi hoặc quảng cáo phải được

kiểm tra quyền riêng. Việc được phép cập nhật sản phẩm chưa đủ để kết luận ứng dụng

có thể quản lý chương trình khuyến mại.

### 2.1.4. TikTok Shop Open Platform

Đối với TikTok Shop, thao tác Get Authorized Shops trả về danh sách các gian hàng đã ủy quyền cho ứng dụng cùng thông tin nhận diện cần thiết cho các yêu cầu tiếp theo. Nếu một người bán quản lý nhiều gian hàng, nền tảng phải lưu mối liên hệ giữa từng

8

<!-- pdf-page: 12 -->

gian hàng và thông tin truy cập tương ứng. Việc dùng chung tài khoản đăng nhập không

làm các gian hàng trở thành một đối tượng duy nhất.

Khi cập nhật tồn kho, thao tác Update Inventory yêu cầu quyền chỉnh sửa sản phẩm

và phân biệt các SKU trong một sản phẩm. Tài liệu cũng phân biệt chế độ điều chỉnh

một phần danh sách kho với chế độ thay thế toàn bộ danh sách. Nếu cửa hàng chỉ muốn

sửa kho A và vẫn giữ liên kết kho B, việc chọn chế độ cập nhật ảnh hưởng trực tiếp tới

kết quả. Vì vậy, có hai câu hỏi độc lập khi chuyển đổi một lệnh tồn kho. Thứ nhất, danh

sách gửi đi bao gồm tất cả các kho hay chỉ những kho thay đổi? Thứ hai, số lượng trong

mỗi dòng là số lượng mới hay mức tăng giảm? Bộ kết nối phải giải thích đúng cả hai ý

nghĩa trước khi cho phép gửi lại một lệnh bị gián đoạn.

Đối với các sản phẩm cần được TikTok Shop xét duyệt trước khi đăng bán, nền tảng

cần theo dõi toàn bộ quá trình từ thời điểm gửi yêu cầu đăng bán, nhận phản hồi xác

nhận tiếp nhận đến khi có kết quả xét duyệt. Việc sàn tiếp nhận thành công yêu cầu chưa

đồng nghĩa với việc sản phẩm đã được phép kinh doanh. Do đó, hệ thống cần tiếp tục

cập nhật trạng thái sản phẩm dựa trên phản hồi của sàn, giúp người bán phân biệt các sản phẩm đang chờ xét duyệt, đã được phê duyệt hoặc bị từ chối.

### 2.1.5. Lazada Open Platform

Khi người bán tham gia nhiều thị trường, bộ kết nối Lazada cần sử dụng đúng địa

chỉ dịch vụ cho thị trường của gian hàng. Thao tác UpdatePriceQuantity hỗ trợ cập nhật giá và số lượng cho sản phẩm hiện hữu, với giới hạn tối đa 50 sản phẩm mỗi yêu cầu và

mức khuyến nghị là 20 sản phẩm.

Giới hạn số sản phẩm trong một yêu cầu và giới hạn số lần gọi trong một khoảng

thời gian là hai ràng buộc khác nhau. Chẳng hạn, nếu dùng lô 20 sản phẩm để cập nhật 45 sản phẩm hợp lệ, bộ kết nối cần ba yêu cầu gồm hai lô 20 và một lô 5. Ngoài ra, thời

điểm gửi từng lô còn phụ thuộc hạn mức mà ứng dụng và gian hàng đang có. Trong quá trình này, nếu một lô chỉ thành công một phần, hệ thống cần giữ được kết quả theo từng

phần tử khi phản hồi cung cấp thông tin đó. Khi không đủ căn cứ để biết phần tử nào đã

được cập nhật, bộ kết nối phải đọc lại dữ liệu trước khi gửi tiếp. Việc gửi lại toàn bộ lô

một cách tự động có thể ghi đè những thay đổi vừa phát sinh.

Khi trạng thái đơn hàng thay đổi, Lazada có thể chủ động gửi thông báo đến hệ thống

thông qua Lazada Push Mechanism. Dựa trên thông tin nhận được, bộ kết nối xác định

đơn hàng cần cập nhật và gọi API của Lazada để truy xuất thông tin chi tiết về đơn hàng,

bao gồm các sản phẩm, biến thể và số lượng tương ứng. Hệ thống sau đó đối chiếu mã biến thể trên sàn với mã SKU nội bộ, xác định kho cung ứng và thực hiện các điều chỉnh

tồn kho phù hợp với trạng thái đơn hàng. Chẳng hạn, khi một đơn hàng bị hủy, hệ thống

9

<!-- pdf-page: 13 -->

cần giải phóng số lượng hàng đã giữ trước đó tại kho tương ứng để có thể tiếp tục phân

bổ cho các kênh bán hàng khác.

### 2.1.6. So sánh và lựa chọn phương án tích hợp

Qua quá trình khảo sát API của Shopee, TikTok Shop và Lazada, nhóm nhận thấy

cả ba nền tảng đều hỗ trợ các nghiệp vụ phổ biến như quản lý gian hàng, sản phẩm, giá

bán, tồn kho và đơn hàng. Tuy nhiên, mỗi nền tảng có những quy định riêng về cơ chế

xác thực và ủy quyền, cấu trúc dữ liệu, phương thức định danh đối tượng, giới hạn tần

suất gọi API và cách thức xử lý yêu cầu. Những khác biệt này ảnh hưởng trực tiếp đến

quá trình thiết kế giải pháp tích hợp và đồng bộ dữ liệu của hệ thống Omnichannel. Dựa

trên kết quả khảo sát, nhóm xác định một số vấn đề cần lưu ý khi tích hợp với từng sàn

thương mại điện tử.

Đối với Shopee, hệ thống cần xác định chính xác mối quan hệ giữa mã gian hàng,

mã sản phẩm và mã phân loại trên sàn với mã SKU nội bộ. Khi cấu trúc phân loại sản

phẩm thay đổi, các liên kết hiện có cần được kiểm tra lại để tránh cập nhật sai dữ liệu.

Ngoài ra, cần xác định quyền quản lý kho, phân biệt giá bán thông thường với giá khuyến mại và kiểm tra phạm vi tiếp nhận các sự kiện liên quan đến đơn hàng.

Đối với TikTok Shop, hệ thống cần quản lý riêng thông tin ủy quyền và phạm vi

truy cập của từng gian hàng. Khi cập nhật tồn kho, cần lựa chọn phương thức cập nhật

phù hợp để tránh vô tình thay thế toàn bộ danh sách kho khi chỉ cần điều chỉnh số lượng tại một kho cụ thể. Bên cạnh đó, cần kiểm tra quyền cập nhật giá bán, đơn vị tiền tệ,

trạng thái xét duyệt sản phẩm và quyền truy xuất dữ liệu đơn hàng.

Đối với Lazada, hệ thống cần xác định thị trường hoạt động và địa chỉ API tương

ứng với từng gian hàng, đồng thời tuân thủ giới hạn số lượng sản phẩm trong mỗi yêu cầu cập nhật. Khi xử lý dữ liệu theo lô, cần theo dõi kết quả của từng sản phẩm để thực

hiện lại những thao tác thất bại. Đối với đơn hàng, cần kết hợp cơ chế tiếp nhận thông báo từ Lazada Push Mechanism với việc truy vấn thông tin chi tiết nhằm bảo đảm tính

đầy đủ và chính xác của dữ liệu.

Từ những đặc điểm trên, nhóm xem xét ba phương án tích hợp API nhằm đáp ứng

yêu cầu về tính linh hoạt, khả năng bảo trì và khả năng mở rộng của hệ thống. Cụ thể:

• Phương án thứ nhất là tích hợp trực tiếp API của từng sàn vào các mô-đun

nghiệp vụ. Phương án này có ưu điểm là dễ triển khai khi số lượng kênh tích hợp còn hạn chế. Tuy nhiên, các cơ chế xác thực, kiểm soát tần suất gọi API và xử lý lỗi

có thể bị triển khai trùng lặp giữa nhiều mô-đun. Khi một sàn thay đổi đặc tả API, hệ thống có thể phải điều chỉnh đồng thời nhiều thành phần, làm tăng chi phí bảo trì.

10

<!-- pdf-page: 14 -->

• Phương án thứ hai là xây dựng một cấu trúc yêu cầu và phản hồi thống nhất

cho tất cả các sàn. Phương án này giúp đơn giản hóa việc triển khai các nghiệp vụ

có cấu trúc dữ liệu tương đồng giữa các nền tảng. Tuy nhiên, việc sử dụng một cấu

trúc cố định gặp nhiều hạn chế khi biểu diễn các quy tắc đặc thù như cập nhật danh

sách kho của TikTok Shop hoặc cập nhật sản phẩm theo lô của Lazada. Việc bổ sung

quá nhiều điều kiện xử lý riêng cho từng sàn có thể khiến cấu trúc chung trở nên

phức tạp và khó bảo trì.

• Phương án thứ ba là xây dựng mô hình dữ liệu nghiệp vụ chung kết hợp với bộ

chuyển đổi riêng cho từng sàn (Adapter Pattern). Các mô-đun nghiệp vụ sử dụng

mô hình dữ liệu nội bộ thống nhất, trong khi mỗi bộ chuyển đổi chịu trách nhiệm ánh xạ dữ liệu, chuyển đổi cấu trúc yêu cầu và phản hồi, đồng thời xử lý các quy tắc

tích hợp đặc thù của từng sàn. Phương án này giúp giảm sự phụ thuộc giữa các mô-

đun nghiệp vụ và API của các nền tảng bên ngoài.

Sau khi phân tích các phương án, nhóm lựa chọn phương án thứ ba để triển khai cho hệ thống Omnichannel. Mặc dù đòi hỏi nhiều công sức hơn trong giai đoạn thiết kế ban

đầu, phương án này cho phép hệ thống có thể dễ dàng mở rộng khi tích hợp thêm các

sàn thương mại điện tử mới. Khi một sàn thay đổi đặc tả API, việc điều chỉnh chủ yếu

được thực hiện tại bộ chuyển đổi tương ứng, qua đó hạn chế ảnh hưởng đến các thành

phần nghiệp vụ hiện có.

Kết quả khảo sát cũng cho thấy một thay đổi dữ liệu nội bộ có thể phát sinh nhiều

yêu cầu cập nhật đến các gian hàng khác nhau. Do sự khác biệt về giới hạn API, tình

trạng kết nối và thời gian xử lý của từng sàn, các yêu cầu này có thể hoàn tất tại những

thời điểm khác nhau. Vì vậy, hệ thống cần có cơ chế điều phối tác vụ, theo dõi trạng thái

xử lý độc lập theo từng gian hàng, khôi phục sau sự cố và đối soát dữ liệu. Đây là cơ sở

để nhóm tiếp tục nghiên cứu cơ chế đồng bộ dữ liệu được trình bày trong mục 2.3.

## 2.2. Nghiên cứu quản lý dữ liệu gốc và mô hình hóa sản phẩm

### 2.2.1. Bài toán và ranh giới ba lớp dữ liệu

Kết quả khảo sát API các sàn ở mục 2.1 cho thấy Shopee, TikTok Shop và Lazada sử dụng hệ thống định danh, cây danh mục, tập thuộc tính bắt buộc và cấu trúc phân loại

khác nhau cho cùng một mặt hàng vật lý. Xét lại tình huống cửa hàng kinh doanh mẫu

áo thun Cotton (3 màu sắc kết hợp 4 kích cỡ, tạo thành 12 biến thể; riêng biến thể xanh

cỡ M đang có 10 chiếc trong kho) đồng thời trên ba sàn, website riêng và hệ thống POS.

Khi chưa có hệ thống quản trị dữ liệu tập trung, mọi thao tác tạo mới sản phẩm, cập nhật mô tả, điều chỉnh hình ảnh hoặc thay đổi giá đều phải lặp lại thủ công trên từng trang

quản trị riêng lẻ. Khối lượng thao tác vì thế tăng theo tích số giữa số lượng sản phẩm và

số kênh bán, làm phát sinh bốn dạng đứt gãy dữ liệu cốt lõi sau:

11

<!-- pdf-page: 15 -->

• Lặp thao tác và sai lệch nội dung giữa các kênh. Khi cửa hàng cập nhật bảng

thông số kích cỡ hoặc thay đổi chính sách đổi trả, việc sửa sót trên một gian hàng

dẫn đến thông tin mô tả mâu thuẫn giữa các kênh, làm tăng tỷ lệ khiếu nại và

hoàn trả đơn hàng.

• Xung đột cấu trúc danh mục, thuộc tính và tầng biến thể. Cùng một mẫu áo

thun nhưng mỗi sàn yêu cầu một cây danh mục, bộ thuộc tính ngành hàng bắt

buộc và số tầng phân loại khác nhau. Nếu cấu trúc dữ liệu nội bộ bám cứng theo

biểu mẫu của một sàn cụ thể, nhân viên buộc phải tách bài đăng hoặc ghép thuộc

tính thủ công khi mở rộng sang sàn khác.

• Loạn mã định danh và thoái hóa danh mục theo thời gian. Mỗi sàn sinh một cặp mã đối tượng riêng trong khi kho hàng cần một mã dễ đọc để nhặt đúng màu

sắc và kích cỡ. Khi nhiều nhân viên cùng tự do tạo mã cho hàng thời vụ, gói kết

hợp (combo) hoặc tái sử dụng mã của mặt hàng đã ngừng bán, danh mục nhanh

chóng xuất hiện mã trùng, mã mồ côi và mất liên kết với hàng tồn thực tế.

• Phân mảnh số liệu tổng hợp đa kênh. Do các đơn hàng được trả về từ Shopee, TikTok Shop, Lazada và POS mang cấu trúc cột cùng mã hàng khác nhau, cửa

hàng không thể tự động quy chiếu doanh số, tỷ lệ hoàn trả và tốc độ tiêu thụ về

cùng một đơn vị sản phẩm để ra quyết định nhập hàng.

Bên cạnh bốn vấn đề về dữ liệu trên, việc dùng chung một nguồn hàng vật lý trên

nhiều gian hàng còn kéo theo rủi ro lệch tồn kho và bán vượt tồn khi đơn hàng phát sinh đồng thời. Tuy nhiên, bài toán lệch tồn có hai nửa tách biệt: nửa thứ nhất là định nghĩa

đúng đối tượng sản phẩm, ánh xạ biến thể và xác định cấu phần tồn kho khả dụng (thuộc

phạm vi mô hình hóa dữ liệu của mục này); nửa thứ hai là cơ chế truyền tải và bảo đảm

nhất quán giữa các kênh, thuộc phạm vi nghiên cứu cơ chế đồng bộ dữ liệu ở mục 2.3.

Nguyên nhân gốc của các đứt gãy nêu trên không chỉ nằm ở thao tác thủ công, mà

bắt nguồn từ việc trộn lẫn những loại dữ liệu có vai trò nghiệp vụ, phạm vi sử dụng và

tần suất biến động khác nhau vào cùng một cấu trúc lưu trữ hoặc cùng một quy trình cập

nhật. Chẳng hạn, nếu nhân viên chỉnh sửa tiêu đề để tối ưu tìm kiếm cho một chiến dịch

trên TikTok Shop nhưng ghi đè trực tiếp lên tên sản phẩm dùng chung, thông tin hiển

thị tại website riêng và hóa đơn POS lập tức bị sai lệch. Tương tự, việc lưu chung số

lượng tồn kho biến động theo từng giây với thông tin mô tả sản phẩm vốn ít thay đổi

làm tăng xung đột ghi khi nhiều đơn hàng đổ về cùng lúc.

DAMA International phân tách dữ liệu doanh nghiệp theo vai trò và tần suất thay

đổi, gồm dữ liệu gốc (Master Data), dữ liệu tham chiếu (Reference Data) và dữ liệu giao dịch (Transactional Data) [7]. Vận dụng nguyên tắc này vào bối cảnh bán hàng đa sàn, đề tài tách riêng lớp dữ liệu kênh (Channel Data) để cô lập phần tùy biến của từng gian

12

<!-- pdf-page: 16 -->

hàng. Trong phạm vi dữ liệu nghiệp vụ sản phẩm và bán hàng (không xét dữ liệu danh

tính, phân quyền và nhật ký kỹ thuật), vòng đời dữ liệu được phân hoạch thành ba lớp

độc lập như tổng hợp trong Bảng 2.1.

Bảng 2.1. Phân tách ba lớp dữ liệu trong phạm vi nghiệp vụ sản phẩm và bán hàng

Lớp dữ liệu Thành phần chính Tần suất

Phạm vi sở hữu và

thay đổi

kiểm soát

Dữ liệu gốc và tham chiếu

Danh mục nội bộ, thương hiệu, từ điển thuộc tính,

Thấp (theo tuần hoặc

Dùng chung toàn cửa hàng; nguồn

(Master &

sản phẩm gốc, SKU, mã

tháng).

chuẩn nội bộ, phân

Reference Data)

thương phẩm, giá gốc,

quyền tạo và sửa

quy cách đóng gói.

chặt, chỉ xóa mềm.

Dữ liệu kênh

Ánh xạ danh mục và thuộc

Trung bình

Gắn riêng từng gian

(Channel Data)

tính, mã đối tượng sàn cấp,

(theo đợt

hàng; kế thừa hoặc

nội dung tùy biến theo kênh, giá chiến dịch, trạng

bán).

ghi đè có kiểm soát từng trường, không

thái duyệt sàn.

đổi bản gốc.

Dữ liệu giao dịch

Đơn hàng, dòng đơn, bản

Rất cao

Lưu lịch sử chỉ ghi

(Transactional

ghi biến động tồn kho bất

(từng giây).

thêm phục vụ đối

Data)

biến (bút toán kho), số dư

soát và kiểm toán,

tồn kho dẫn xuất, giao dịch

tách khỏi biên tập

thanh toán.

danh mục.

Sự tách biệt ba lớp giúp khoanh vùng chính xác phạm vi tác động của từng nghiệp

vụ thực tế. Xét lại cùng chiếc áo thun xanh cỡ M có mã nội bộ TSHIRT-BLU-M (thuộc

danh mục Thời trang nam → Áo thun, chất liệu 100% Cotton): khi một phiên phát trực

tiếp trên TikTok Shop chốt liên tiếp 2 đơn hàng trong vòng 10 giây, chỉ lớp Dữ liệu giao

dịch phát sinh bản ghi biến động tồn kho (bút toán kho) và cập nhật số dư dẫn xuất; khi nhân viên bổ sung cụm từ khuyến mãi vào tiêu đề bài đăng trên Shopee, thay đổi chỉ

nằm gọn trong lớp Dữ liệu kênh của gian hàng Shopee đó; trong khi tên chuẩn, thành phần vải 100% Cotton và quy cách đóng gói ở lớp Dữ liệu gốc vẫn bất biến cho tất cả

các kênh còn lại.

Từ ranh giới ba lớp dữ liệu ở Bảng 2.1, bài toán quản lý dữ liệu gốc và mô hình hóa sản phẩm đặt ra bốn yêu cầu thiết kế sau, lần lượt là trọng tâm phân tích của các tiểu

mục kế tiếp:

13

<!-- pdf-page: 17 -->

• Quản trị nguồn chuẩn và tùy biến có kiểm soát: Xác định kiến trúc quản trị

dữ liệu gốc cho phép sửa thông tin chung một lần tại trung tâm, đồng thời hỗ trợ

tùy biến riêng từng trường cho từng gian hàng mà không gây xung đột ngược về

bản gốc.

• Định danh thống nhất và mô hình hóa thực thể sản phẩm: Tách biệt sản phẩm

gốc, biến thể lưu kho (SKU), mã thương phẩm toàn cầu và bản đăng bán trên sàn;

bảo đảm một mã nội bộ ánh xạ được sang nhiều bài đăng khác nhau và không

trộn tồn kho của gói sản phẩm (combo) vào hàng lẻ.

• Lưu trữ linh hoạt danh mục và thuộc tính đa ngành hàng: Tổ chức cây danh mục nhiều cấp và tập thuộc tính thay đổi theo từng ngành hàng mà không phải

sửa cấu trúc bảng cứng mỗi khi mở rộng mặt hàng, đồng thời giữ được khả năng

kiểm định kiểu dữ liệu và tốc độ truy vấn.

• Chuyển đổi bất đồng cấu trúc sàn và kiểm soát biến động danh mục: Xử lý

chênh lệch về số tầng phân loại, giới hạn số biến thể và bộ thuộc tính bắt buộc

giữa Shopee, TikTok Shop và Lazada, đồng thời phát hiện kịp thời khi sàn tự thay đổi cây danh mục hoặc quy tắc kiểm duyệt.

### 2.2.2. Kiến trúc quản trị dữ liệu gốc

Sau khi tách bạch dữ liệu gốc khỏi dữ liệu kênh và dữ liệu giao dịch ở mục 2.2.1, bài

toán kế tiếp là xác định nơi lưu giữ nguồn dữ liệu chuẩn và cách kiểm soát luồng cập

nhật giữa nền tảng quản lý với từng gian hàng. Xét cùng mẫu áo thun Cotton xanh cỡ M (TSHIRT-BLU-M) có tên chuẩn “Áo thun Cotton cổ tròn”, mô tả chất liệu “100%

Cotton, định lượng 250g” và giá gốc 199.000 đồng. Khi đưa lên Shopee, nhân viên cần

đổi tiêu đề chứa từ khóa tìm kiếm và đặt giá 209.000 đồng để bù chi phí sàn; khi đăng

trên TikTok Shop, mô tả cần rút gọn cho phiên phát trực tiếp; trong khi website riêng

và POS vẫn sử dụng nguyên tên và giá gốc. Ở chiều ngược lại, trong thực tế vận hành,

cửa hàng thường đã có sẵn hàng trăm bài đăng cũ trên sàn trước khi kết nối nền tảng,

nhân viên vẫn có thể sửa nhanh thông tin trực tiếp trên trang quản trị của sàn, và bản

thân sàn có thể chủ động đổi trạng thái kiểm duyệt hoặc khóa bài đăng.

Trong lĩnh vực quản trị dữ liệu gốc (Master Data Management, MDM), DAMA

International phân loại bốn phong cách kiến trúc phổ biến dựa trên nơi tạo lập, lưu trữ

bản ghi chuẩn (Golden Record) và chiều trao đổi dữ liệu với các hệ thống nguồn và đích

(trong bài toán này là các kênh bán như sàn thương mại điện tử, website riêng và

POS) [7].

Kiến trúc Registry (chỉ mục ánh xạ). Nền tảng trung tâm chỉ lưu mã định danh và bảng khóa ánh xạ giữa các kênh, không lưu bản sao đầy đủ dữ liệu sản phẩm. Chẳng hạn, với mẫu áo TSHIRT-BLU-M, trung tâm chỉ giữ liên kết tới mã phân loại model_id

14

<!-- pdf-page: 18 -->

= 2001 trên Shopee và sku_id = 9901 trên TikTok Shop; mỗi khi nhân viên mở xem chi

tiết, hệ thống phải gọi API sang từng sàn để đọc ghép dữ liệu trực tiếp.

Kiến trúc Consolidation (tổng hợp một chiều). Dữ liệu sản phẩm và giao dịch

được kéo một chiều theo lô từ các kênh về kho trung tâm để làm sạch, chuẩn hóa và

phục vụ thống kê. Ví dụ, vào 23 giờ hằng ngày, hệ thống thu thập dữ liệu từ Shopee,

TikTok Shop và Lazada về trung tâm nhằm tổng hợp báo cáo doanh số của TSHIRT-

BLU-M, nhưng không đẩy bất kỳ chỉnh sửa nào ngược lại các gian hàng.

Kiến trúc Coexistence (đồng tồn tại hai chiều). Trung tâm duy trì bản ghi chuẩn

dùng chung, đồng thời các kênh bán vẫn được phép lưu bản cục bộ và chỉnh sửa riêng;

hai phía phối hợp thông qua cơ chế đồng bộ hai chiều và quy tắc ưu tiên nguồn dữ liệu.

Theo đó, trung tâm giữ hồ sơ gốc TSHIRT-BLU-M với giá 199.000 đồng, trong khi gian

hàng Shopee vẫn giữ bản đăng với tiêu đề riêng và mức giá 209.000 đồng.

Kiến trúc Centralized Hub (trung tâm toàn quyền). Mọi thao tác tạo mới và chỉnh

sửa dữ liệu gốc chỉ được thực hiện tại nền tảng trung tâm rồi phát một chiều xuống toàn

bộ các kênh bán, đồng thời khóa quyền chỉnh sửa cục bộ tại kênh. Với mẫu áo TSHIRT- BLU-M, mọi lần đổi tên, hình ảnh hay giá đều thực hiện duy nhất tại nền tảng quản lý

rồi tự động cập nhật sang website riêng, hệ thống POS và các gian hàng kết nối.

Bảng 2.2 tóm tắt ưu điểm và giới hạn của bốn phong cách kiến trúc nêu trên khi đặt

trong bối cảnh tích hợp đa sàn thương mại điện tử.

Bảng 2.2. So sánh bốn phong cách kiến trúc quản trị dữ liệu gốc theo DAMA

International [7]

Phong cách quản trị

Tạo và

Ưu điểm nổi bật Giới hạn khi tích hợp sàn thương mại điện tử

sửa từ

trung tâm

Registry Không Ít xáo trộn hệ thống hiện hữu, không phát

Phụ thuộc độ sẵn sàng và hạn mức API sàn ở mỗi lượt

sinh bản sao dữ liệu tại trung tâm.

đọc; không đáp ứng nhu cầu đăng sản phẩm đồng loạt lên

nhiều kênh.

Consolidation Không Hợp nhất số liệu phân

Không ghi ngược thay đổi

tích mà không gây tải

xuống gian hàng; tồn tại độ

cho hệ thống vận hành.

trễ theo chu kỳ gom; không chặn sai lệch tại nguồn.

15

<!-- pdf-page: 19 -->

Coexistence Có Cân bằng chuẩn hóa

Tăng độ phức tạp khi phát

tập trung với quyền tùy

hiện và giải quyết xung đột

biến riêng; hỗ trợ cả

nếu hai phía cùng sửa một

gian hàng mới lẫn gian hàng có sẵn bài đăng.

trường dữ liệu.

Centralized

Có Mức nhất quán cao

Không khả thi toàn phần với

Hub

nhất, hạn chế tối đa trùng lặp và xung đột

sàn bên thứ ba do không khóa được trang quản trị sàn

ghi hai chiều.

và không kiểm soát thay đổi

trạng thái duyệt từ sàn.

Đối chiếu các tiêu chí ở Bảng 2.2 cho thấy hai phong cách Registry và Consolidation

không đáp ứng yêu cầu tạo lập và cập nhật thông tin sản phẩm tập trung để phân phối

sang nhiều kênh bán. Phong cách Centralized Hub tuy đơn giản hóa luồng đồng bộ

nhưng giả định trung tâm nắm độc quyền ghi đối với mọi kênh, điều kiện bị vi phạm ngay khi tích hợp Shopee, TikTok Shop và Lazada do quyền kiểm soát bất đối xứng

giữa nền tảng quản lý tập trung với các sàn bên thứ ba. Vì vậy, đề tài lựa chọn kiến trúc

Coexistence theo mô hình trung tâm và nhánh (Hub-and-Spoke Coexistence), trong

đó nền tảng trung tâm đóng vai trò nguồn khởi tạo bản ghi chuẩn ưu tiên, kết hợp hai cơ

chế kiểm soát mở rộng cho bài toán đa sàn:

• Cơ chế ghi đè theo kênh ở mức từng trường (Channel Override): Mỗi bản

đăng bán trên từng gian hàng mặc định kế thừa giá trị từ bản ghi chuẩn trung tâm, nhưng cho phép đánh dấu ghi đè riêng trên các trường cần tối ưu theo kênh (như

tiêu đề, mô tả ngắn, ảnh đại diện hoặc giá bán theo gian hàng).

• Quy tắc ưu tiên nguồn theo nhóm trường (Field-level Survivorship): Phân định rõ thẩm quyền cho từng nhóm dữ liệu. Cụ thể, các trường định danh nội bộ

và thông số kho do trung tâm quyết định; trạng thái kiểm duyệt, mã bản đăng và

lý do từ chối do sàn quyết định; các trường nội dung có thể chỉnh sửa từ hai phía

được đối chiếu theo phiên bản gần nhất để phát hiện xung đột thay vì tự động ghi

đè lẫn nhau.

Ví dụ trên mẫu áo thun TSHIRT-BLU-M minh họa trực tiếp cách cơ chế này vận

hành. Khi chủ cửa hàng cập nhật thông số vải từ “250g” lên “260g” tại bản ghi chuẩn

trung tâm, thay đổi tự động áp dụng cho website riêng, POS và phần mô tả kỹ thuật đang

ở chế độ kế thừa trên Shopee lẫn TikTok Shop; đồng thời tiêu đề tối ưu tìm kiếm và mức giá 209.000 đồng đang bật ghi đè riêng trên Shopee vẫn được bảo toàn nguyên vẹn.

Ngược lại, nếu một nhân viên đăng nhập trực tiếp vào trang quản trị Shopee để sửa mô

16

<!-- pdf-page: 20 -->

tả sản phẩm khác với lần đồng bộ gần nhất, hệ thống phát hiện sai lệch giữa hai phía và

đưa về trạng thái chờ người có thẩm quyền xác nhận bản cần giữ (thay vì âm thầm ghi

đè bản chuẩn dùng chung cho các kênh còn lại).

Đánh đổi của mô hình Coexistence là làm tăng số trạng thái cần theo dõi cho mỗi

trường dữ liệu (giá trị chuẩn, giá trị ghi đè theo kênh và giá trị quan sát được từ sàn)

cùng chi phí xây dựng cơ chế phát hiện xung đột. Phần truyền tải và đối soát hai chiều

tương ứng được xử lý trong cơ chế đồng bộ dữ liệu ở mục 2.3. Ngoài ra, mức độ áp

dụng mô hình có thể điều chỉnh linh hoạt theo quyền kiểm soát từng kênh: đối với

website riêng và hệ thống POS do chính cửa hàng vận hành, luồng cập nhật dữ liệu sản

phẩm có thể cấu hình theo hướng phát một chiều sát với mô hình Centralized Hub để

giảm xung đột, trong khi các sàn bắt buộc vận hành theo mô hình Coexistence.

### 2.2.3. Mô hình hóa thực thể sản phẩm, định danh và gói bán

Khi áp dụng kiến trúc Coexistence đã chọn ở mục 2.2.2, nền tảng cần một mô hình

thực thể nội bộ thống nhất để nhận diện chính xác từng mặt hàng trước khi ánh xạ ra các

gian hàng. Để chặn tình trạng nhặt nhầm hàng tại kho, trộn tồn kho gói bán vào hàng lẻ và sai lệch mã giữa các sàn, bài toán mô hình hóa cần giải quyết lần lượt ba vấn đề độc

lập: phân tách cấu trúc các thực thể hàng hóa nội bộ và bản đăng bán, chuẩn hóa lớp

định danh cùng vòng đời mã hàng, và thiết lập cơ chế ánh xạ từ mã nội bộ sang mã của

từng sàn thương mại điện tử.

Về cấu trúc hàng hóa, hệ thống tách bạch bốn thực thể gắn với các vòng đời và quy

tắc tồn kho khác nhau.

Đơn vị sản phẩm chuẩn (Standard Product Unit, SPU). Thực thể ở cấp sản phẩm

cha dùng để gom toàn bộ thông tin mô tả dùng chung như tên gốc, mô tả kỹ thuật, danh mục, thương hiệu và bảng hướng dẫn chọn kích cỡ. Với ví dụ xuyên suốt của đề tài, “Áo

thun Cotton cổ tròn” là một SPU duy nhất; thực thể này không nắm giữ tồn kho vật lý và không trực tiếp xuất hiện trên phiếu xuất kho.

Đơn vị lưu kho (SKU) cho mặt hàng đơn lẻ. Thực thể ở cấp biến thể cụ thể có thể

đếm, định giá gốc và xuất nhập độc lập trong kho. Từ một SPU “Áo thun Cotton cổ

tròn” với 3 màu sắc và 4 kích cỡ, hệ thống sinh 12 SKU độc lập, trong đó Áo thun xanh

dương cỡ M mang mã nội bộ TSHIRT-BLU-M kèm cân nặng đóng gói, kích thước kiện

hàng và giá vốn riêng.

Đơn vị lưu kho cho gói sản phẩm (Kit và Bundle). Trên các sàn thương mại điện

tử, cửa hàng thường bán kết hợp nhiều mặt hàng trong cùng một mã đăng bán; để tránh trộn tồn kho gói với hàng lẻ, mô hình chia gói sản phẩm thành hai loại theo tiêu chí có

tồn kho vật lý riêng hay không. Gói đóng sẵn vật lý (Physical Pre-packed Kit) gồm các

17

<!-- pdf-page: 21 -->

sản phẩm đã đóng cố định thành hộp riêng trên kệ kho nên được quản lý như một SKU

đơn lẻ có tồn kho độc lập. Ngược lại, Gói bán ảo theo định mức thành phần (Virtual

Bundle, viết tắt theo bảng định mức Bill of Materials là BOM) chỉ tồn tại ở lớp bài đăng

(ví dụ gói gồm 1 áo thun TSHIRT-BLU-M đang còn 10 chiếc và 2 đôi tất SOCK-WHT-

L đang còn 7 đôi), không có kệ tồn kho riêng mà khấu trừ trực tiếp vào các SKU thành

phần khi có đơn; theo đó, số gói tối đa có thể công bố bị chặn bởi thành phần cạn trước

(7 đôi tất chỉ đủ ghép tối đa 3 gói dù kho vẫn còn 10 chiếc áo).

Bản đăng bán theo kênh (Channel Listing). Thực thể đại diện cho cách một SPU

cùng các SKU đơn lẻ hoặc SKU gói được công bố tại một gian hàng cụ thể (đã giới thiệu

ở mục 2.1.2). Một SPU nội bộ có thể liên kết với nhiều bản đăng bán trên cùng một sàn

hoặc trên nhiều sàn khác nhau, mỗi bản mang tiêu đề, giá bán, chương trình khuyến mãi

và trạng thái kiểm duyệt riêng.

Sau khi xác định cấu trúc thực thể, nền tảng chuẩn hóa lớp định danh và vòng đời

mã ở cấp SKU. Theo tiêu chuẩn định danh toàn cầu của GS1, mã số thương phẩm toàn

cầu (Global Trade Item Number, GTIN, gồm các định dạng 8, 12, 13 hoặc 14 chữ số như EAN13 và UPC) được cấp để nhận diện duy nhất một mặt hàng trên chuỗi cung

ứng, tách biệt hoàn toàn với ký hiệu mã vạch (Barcode 1D hoặc 2D) vốn chỉ là hình ảnh

mã hóa quang học giúp máy quét đọc chuỗi ký tự [8]. Trong khi đó, SKU nội bộ là

chuỗi ký tự có cấu trúc phân cấp do chính cửa hàng quy ước (như TSHIRT-BLU-M) để nhân viên kho đọc hiểu ngay mặt hàng, màu sắc và kích cỡ trên phiếu đóng gói mà

không cần tra bảng. Tuân theo nguyên tắc bảo toàn lịch sử định danh của GS1 [8], mỗi

mã SKU nội bộ sau khi phát sinh giao dịch hoặc đã liên kết với gian hàng phải ở trạng

thái bất biến; khi ngừng kinh doanh, hệ thống chỉ chuyển trạng thái sang ngừng bán hoặc lưu trữ (xóa mềm) và cấm tái sử dụng mã cũ cho sản phẩm mới để tránh trộn lẫn báo

cáo lịch sử.

Ở lớp liên kết với sàn thương mại điện tử, tồn tại hai chiến lược quản trị mã: ép mọi

sàn dùng chung một chuỗi SKU giống hệt nhau, hoặc duy trì một Master SKU nội bộ ánh xạ 1-N sang Channel SKU của từng gian hàng. Tài liệu API chính thức của Shopee

[9], TikTok Shop [10] và Lazada [11] cho thấy mỗi sàn đều tồn tại song song hai lớp

mã (mã định danh hệ thống do sàn tự sinh gọi là Platform ID và mã chữ do người bán

tự khai báo gọi là Seller SKU) với những ràng buộc kỹ thuật không tương thích như tổng

hợp trong Bảng 2.3.

Bảng 2.3. Ràng buộc mã định danh biến thể theo tài liệu API của ba sàn thương mại

điện tử [9], [10], [11]

18

<!-- pdf-page: 22 -->

Sàn Mã do sàn cấp

Mã người

Quy tắc kiểm định và mã lỗi tiêu

(Platform ID)

bán nhập

biểu

(Seller SKU)

Shopee item_id (cha)

model_sku Tối đa 100 ký tự; vượt ngưỡng trả

và model_id (con;

lỗi product.error_input_sku_length.

bằng 0 nếu không

phân loại).

TikTok

product_id (cha)

seller_sku Tối đa 50 ký tự (vượt ngưỡng báo

Shop

và sku_id (con).

lỗi 12052054); được phép để trống.

Lazada ItemId (cha)

SellerSku Bắt buộc duy nhất toàn gian hàng

và SkuId (con).

(trùng báo lỗi 4126 SellerSku

repeat); cấm các ký tự " * ^ ~ < > / \ và dấu gạch đứng.

Các ràng buộc ở Bảng 3 làm chiến lược ép một chuỗi SKU duy nhất cho mọi sàn bị

gãy trong ba tình huống vận hành phổ biến sau:

• Trùng mã khi đăng một mặt hàng ở nhiều bài đăng cùng gian hàng (Multi- listing): Kho đang có 10 chiếc TSHIRT-BLU-M. Khi cửa hàng tạo trên Lazada

một bài bán giá thường mang mã TSHIRT-BLU-M và một bài thứ hai chạy phát

trực tiếp cũng khai báo TSHIRT-BLU-M, Lazada từ chối ngay với lỗi 4126

SellerSku repeat, buộc cửa hàng phải đặt mã khác như TSHIRT-BLU-M-LIVE.

• Xung đột giới hạn độ dài và tập ký tự cấm giữa các sàn: Một mã nội bộ chi

tiết dài 52 ký tự và có dấu gạch chéo (ví dụ AO-THUN-COTTON-250G/XANH- DUONG/SIZE-M-BAN-CHUAN2026A) vẫn hợp lệ trên Shopee (dưới 100 ký

tự), nhưng bị TikTok Shop từ chối với lỗi 12052054 (vượt 50 ký tự) và bị Lazada từ chối vì chứa ký tự cấm /.

• Sai lệch nhập liệu ở các gian hàng đã hoạt động sẵn: Khi kết nối một gian hàng trên TikTok Shop đã bán trước đó, nhân viên có thể đã để trống trường

seller_sku hoặc gõ lệch định dạng thành TSHIRT_BLUE_M (dùng dấu gạch dưới thay cho gạch ngang). Nếu hệ thống dò sản phẩm bằng so khớp chuỗi chữ,

đơn hàng từ sàn trả về sẽ không tìm thấy biến thể tương ứng để trừ kho.

Vì ba tình huống trên, đề tài lựa chọn chiến lược ánh xạ 1-N giữa Master SKU nội bộ và Channel SKU của từng sàn, sử dụng cặp Platform ID do sàn cấp làm khóa liên

kết cứng thay vì phụ thuộc chuỗi Seller SKU. Bảng 2.4 minh họa năm liên kết từ cùng

19

<!-- pdf-page: 23 -->

một mã nội bộ TSHIRT-BLU-M (tồn kho hiện tại bằng 10 chiếc) sang năm bản đăng

phục vụ các mục đích kinh doanh khác nhau.

Bảng 2.4. Ví dụ ánh xạ 1-N từ một mã SKU nội bộ sang năm bản đăng trên ba sàn

SKU nội bộ Sàn Mã do sàn cấp (khóa liên kết)

Mã người bán trên sàn

Mục đích

TSHIRT-

Shopee model_id = 2001 TSHIRT-BLU-M Bán giá thường

BLU-M

TSHIRT-

Shopee model_id = 2099 TSHIRT-BLU-M-

Chạy Flash Sale

BLU-M

SALE

TSHIRT-

TikTok

sku_id = 9901 (trống hoặc

Bài đăng có sẵn

BLU-M

Shop

TSHIRT_BLUE_M)

trước tích hợp

TSHIRT-

Lazada SkuId = 880101 TSHIRT-BLU-M Bán giá thường

BLU-M

TSHIRT-

Lazada SkuId = 885501 TSHIRT-BLU-M-

Chạy phát trực tiếp

BLU-M

LIVE

Với cấu trúc ánh xạ ở Bảng 2.4, khi khách hàng đặt mua 1 chiếc áo ở bài chạy phát

trực tiếp trên Lazada (SkuId = 885501, dù chuỗi SellerSku là TSHIRT-BLU-M-LIVE),

hệ thống tra trực tiếp theo khóa cứng SkuId = 885501 để xác định đúng TSHIRT-BLU-

M, trừ số dư tồn kho từ 10 xuống 9, rồi quét ngược toàn bộ năm dòng liên kết nhằm phát

tín hiệu cập nhật tồn kho mới sang cả năm bản đăng. Cơ chế này cho phép cửa hàng duy

trì nhiều chiến dịch bán hàng trên cùng nguồn tồn kho mà vẫn bảo toàn khả năng quy

chiếu doanh số về một mã nội bộ duy nhất.

Đánh đổi của mô hình ánh xạ 1-N và gói bán ảo là tăng chi phí duy trì toàn vẹn liên

kết và chi phí tính toán ngược. Cụ thể, nếu nhân viên xóa hoặc tái cấu trúc phân loại trực

tiếp trên trang quản trị của sàn, mã Platform ID cũ sẽ mất hiệu lực và buộc hệ thống

đánh dấu liên kết hỏng để rà soát lại trước khi gửi cập nhật tiếp theo; tương tự, mỗi lần

tồn kho của một SKU thành phần thay đổi, hệ thống phải tra cứu ngược các gói ảo đang

tham chiếu tới SKU đó để tính lại lượng hàng khả dụng.

### 2.2.4. Mô hình lưu trữ cây danh mục và thuộc tính động

Khi một cửa hàng mở rộng kinh doanh sang nhiều nhóm hàng khác nhau, hệ thống

không chỉ lưu các trường thông tin cố định của SPU và SKU như đã phân tách ở mục

20

<!-- pdf-page: 24 -->

2.2.3, mà còn phải giải quyết hai bài toán lưu trữ độc lập: tổ chức cây danh mục nội bộ

nhiều cấp và lưu trữ tập thuộc tính thay đổi mạnh theo từng ngành hàng mà không phải

sửa cấu trúc bảng cơ sở dữ liệu.

Đối với bài toán thứ nhất, cây danh mục nội bộ (ví dụ nhánh Thời trang nam → Áo

→ Áo thun, thường sâu từ 3 đến 5 cấp) phải đáp ứng đồng thời ba thao tác thường xuyên:

kiểm tra quan hệ cha con trực tiếp để ngăn tạo chu trình hoặc xóa nhầm danh mục còn

nút con, lọc nhanh toàn bộ sản phẩm nằm dưới một nhánh cha (chẳng hạn chọn “Thời

trang nam” phải truy xuất được cả áo thun, áo sơ mi và quần dài), và phân biệt nút cha

với nút lá (leaf category, vì chỉ nút lá mới được gán sản phẩm và ánh xạ sang danh mục

lá của sàn). Trên cơ sở dữ liệu quan hệ, Karwin phân tích ba mô hình lưu trữ cây phân

cấp phổ biến gồm Adjacency List, Closure Table và Path Enumeration (Materialized

Path) [12].

Mô hình Adjacency List (liên kết nút cha trực tiếp). Mỗi bản ghi danh mục chỉ

lưu một khóa ngoại parent_id trỏ tới danh mục cha gần nhất (nút Áo thun trỏ tới Áo,

nút Áo trỏ tới Thời trang nam). Thêm mới hoặc di chuyển một nhánh chỉ cần cập nhật một giá trị khóa, nhưng lọc toàn bộ sản phẩm dưới nhánh Thời trang nam buộc phải

chạy truy vấn đệ quy nhiều bước (WITH RECURSIVE).

Mô hình Closure Table (bảng lưu mọi cặp tổ tiên và hậu duệ). Hệ thống tách

thêm một bảng phụ chứa toàn bộ cặp quan hệ (ancestor_id, descendant_id, depth) ở mọi tầng; với cây sâu 4 cấp, mỗi nút lá phát sinh thêm 4 bản ghi quan hệ. Truy vấn nhánh

con thực hiện nhanh bằng phép nối bảng trực tiếp, nhưng làm tăng số dòng dữ liệu phụ

và đòi hỏi xóa, tính lại nhiều cặp bản ghi mỗi khi di chuyển một nhánh.

Mô hình Materialized Path với kiểu ltree (đường dẫn phân cấp). Mỗi danh mục lưu toàn bộ chuỗi nhãn đường dẫn từ gốc tới nút hiện tại thông qua kiểu dữ liệu ltree của

PostgreSQL (ví dụ fashion.menswear.tshirts) kết hợp chỉ mục GiST [13]. Nhờ toán tử chứa <@, truy vấn toàn bộ sản phẩm thuộc nhánh fashion.menswear chỉ cần một lượt

quét chỉ mục mà không cần đệ quy; đổi lại, khi chuyển một nhánh cha sang vị trí khác,

hệ thống phải cập nhật lại tiền tố đường dẫn của các nút con.

Bảng 2.5 tổng hợp mức độ đáp ứng của ba mô hình lưu cây danh mục trên các tiêu

chí truy vấn và bảo trì.

21

<!-- pdf-page: 25 -->

Bảng 2.5. So sánh ba mô hình lưu trữ cây danh mục nội bộ trên cơ sở dữ liệu quan hệ

Mô hình lưu cây Cần truy

Bảng phụ

Chi phí di

Chi phí lọc toàn

vấn đệ quy

quan hệ

chuyển nhánh

nhánh cha

Adjacency List Có Không Thấp (sửa một

Cao khi cây sâu.

dòng).

Closure Table Không Có Cao (cập nhật

Thấp.

nhiều cặp).

Materialized

Không Không Trung bình (đổi

Thấp nhờ chỉ

Path (ltree)

tiền tố con).

mục GiST [13].

Từ đối chiếu ở trên, đề tài lựa chọn mô hình lai giữa Adjacency List (parent_id)

và ltree (path), bổ sung cột đánh dấu nút lá (is_leaf). Trong đó, parent_id bảo đảm ràng

buộc khóa ngoại, hỗ trợ kiểm tra danh mục con trực tiếp khi xóa mềm và chống chu

trình, còn path kiểu ltree lập chỉ mục GiST đảm nhiệm truy vấn lọc nhánh tốc độ

cao [13]. Đánh đổi của phương án này là phải chạy câu lệnh cập nhật tiền tố path cho

các nút con khi di chuyển danh mục cha; tuy nhiên, cây danh mục thuộc lớp dữ liệu

tham chiếu ít thay đổi (như đã phân tích ở mục 2.2.1) nên chi phí ghi phát sinh không đáng kể so với lợi ích tăng tốc truy vấn đọc.

Đối với bài toán thứ hai, tập thuộc tính sản phẩm biến thiên rất lớn giữa các ngành

hàng: danh mục Áo thun cần Chất liệu, Định lượng vải, Màu sắc và Kích cỡ, trong khi

danh mục Phụ kiện công nghệ lại cần Dung lượng pin, Chuẩn cổng sạc và Thời gian

bảo hành. Hơn nữa, ngay trong cùng một ngành hàng, cần phân biệt hai vai trò thuộc tính theo cách tổ chức của Saleor [14]: thuộc tính mô tả cấp sản phẩm dùng chung cho

mọi biến thể thuộc cùng SPU (như Chất liệu = Cotton, Định lượng vải = 260g) và thuộc

tính sinh biến thể tạo nên sự khác biệt giữa các SKU (như Màu sắc = Xanh dương, Kích

cỡ = M). Bốn phương án lưu trữ thuộc tính động thường gặp được đặt lên bàn cân.

Mô hình Fixed Columns (cột cố định trên bảng sản phẩm). Mỗi thuộc tính ngành hàng tương ứng với một cột vật lý (color, size, battery_mah). Mỗi lần cửa hàng thêm

ngành hàng có thông số mới, hệ thống buộc phải sửa lược đồ bảng (ALTER TABLE) và tạo ra nhiều ô giá trị rỗng (NULL) ở các mặt hàng không cùng ngành.

Mô hình Entity-Attribute-Value (EAV, tách dòng theo cặp khóa giá trị). Mỗi giá trị thuộc tính của sản phẩm được tách thành một dòng riêng trên bảng phụ (một mẫu áo có 8 thuộc tính chiếm 8 dòng dữ liệu). Phương án này không cần sửa cấu trúc bảng

khi thêm ngành hàng, nhưng truy xuất đầy đủ thông tin một sản phẩm hoặc lọc đồng

22

<!-- pdf-page: 26 -->

thời nhiều điều kiện (Chất liệu = Cotton và Kích cỡ = M) phát sinh nhiều phép nối bảng

liên tiếp làm giảm hiệu năng [12].

Mô hình NoSQL thuần tài liệu (Document Store). Lưu mỗi sản phẩm cùng toàn

bộ thuộc tính dưới dạng tài liệu JSON không ép lược đồ cứng. Cách lưu này đọc chi tiết

sản phẩm nhanh trong một thao tác, nhưng tách khỏi hệ quản trị quan hệ chứa cây danh

mục và thương hiệu, đồng thời dễ suy giảm chất lượng dữ liệu nếu nhân viên nhập lẫn

kiểu số và chuỗi cho cùng một thuộc tính.

Mô hình Hybrid Relational và JSONB (quan hệ kết hợp JSON nhị phân). Giữ

các trường bất biến (danh mục, thương hiệu, mã SPU, mã SKU, giá gốc) trên cột quan

hệ chuẩn và lưu tập thuộc tính đặc thù ngành hàng vào cột jsonb của PostgreSQL kèm

chỉ mục GIN (jsonb_path_ops) [15]. Toàn vẹn kiểu dữ liệu được kiểm soát bằng một sổ

đăng ký thuộc tính (gồm định nghĩa kiểu dữ liệu, đơn vị đo, tập giá trị hợp lệ và vai trò

mô tả hay sinh biến thể theo mô hình của Saleor [14]) gắn với từng danh mục lá.

Bảng 2.6 so sánh bốn phương án lưu trữ thuộc tính động theo khả năng mở rộng

ngành hàng, tốc độ truy vấn và mức độ kiểm soát dữ liệu.

Bảng 2.6. So sánh bốn phương án lưu trữ thuộc tính động theo ngành hàng

Phương án Mở rộng ngành

Tốc độ đọc

Kiểm soát

Hỗ trợ lọc đa

mới không sửa

chi tiết một

kiểu dữ liệu

thuộc tính

bảng

sản phẩm

và toàn vẹn

Fixed

Không Rất cao (một

Chặt ở mức

Tốt với chỉ mục

Columns

dòng).

lược đồ cột.

B-tree.

Entity- Attribute-

Có Thấp (nhiều phép nối).

Trung bình. Khó tối ưu khi lọc nhiều điều

Value (EAV)

kiện.

NoSQL

Có Cao (một tài

Yếu nếu thiếu

Tốt với chỉ mục

thuần

liệu).

kiểm định ứng

tài liệu.

dụng.

Hybrid

Có Cao (một

Chặt qua khóa

Tốt với chỉ mục

Relational và JSONB

dòng, không nối).

ngoại và sổ đăng ký.

GIN (jsonb_path_ops).

23

<!-- pdf-page: 27 -->

Đối chiếu Bảng 2.6 cho thấy mô hình Hybrid Relational và JSONB kết hợp sổ

đăng ký thuộc tính cân bằng tốt nhất giữa tính linh hoạt đa ngành hàng và tính toàn

vẹn quan hệ. Minh họa trên mẫu áo TSHIRT-BLU-M: bảng SPU lưu các khóa cố định

(spu_code, category_id, brand_id) cùng cột jsonb chứa thuộc tính mô tả {“material”:

“Cotton”, “gsm”: 260}, trong khi bảng SKU lưu sku_code = “TSHIRT-BLU-M” cùng

cột jsonb chứa thuộc tính sinh biến thể {“color”: “BLU”, “size”: “M”}. Trước mỗi thao

tác ghi, dịch vụ sản phẩm đối chiếu các cặp khóa giá trị với sổ đăng ký thuộc tính của

danh mục Áo thun để chặn sai kiểu dữ liệu (như nhập chuỗi chữ vào trường số gsm) và

cấm thay đổi kiểu dữ liệu của thuộc tính đã gán cho sản phẩm đang hoạt động.

Đánh đổi của phương án này là chỉ mục GIN trên cột jsonb tiêu tốn dung lượng đĩa

và chi phí cập nhật chỉ mục cao hơn chỉ mục B-tree truyền thống, đồng thời ràng buộc

lược đồ bên trong đối tượng JSON phải được thực thi nhất quán ở tầng dịch vụ thay vì

chỉ dựa vào kiểu cột SQL. Bên cạnh đó, việc tách rõ danh mục lá và vai trò thuộc tính

ngay từ lớp lưu trữ nội bộ tạo đầu vào trực tiếp để xử lý bất đồng cấu trúc biến thể và

kiểm soát biến động danh mục từ các sàn ở mục 2.2.5.

### 2.2.5. Lớp ánh xạ bất đồng cấu trúc sàn và kiểm soát biến động danh mục

Khi đẩy dữ liệu sản phẩm chuẩn hóa từ mô hình lưu trữ nội bộ ở mục 2.2.4 sang các

gian hàng bên ngoài, lớp tích hợp đối mặt với hai bài toán tách biệt: xử lý sự không

tương thích tĩnh về cấu trúc biến thể cùng thuộc tính bắt buộc giữa ba sàn tại thời điểm đăng bán, và kiểm soát biến động lược đồ danh mục cùng thoái hóa dữ liệu theo thời

gian vận hành.

Đối với bài toán thứ nhất, mỗi sàn thương mại điện tử áp đặt giới hạn khác nhau về

số chiều phân loại, số lượng biến thể tối đa và cách khai báo thuộc tính bắt buộc. Bảng 2.7 tổng hợp các ràng buộc cấu trúc chính theo tài liệu API của ba sàn mục tiêu.

Bảng 2.7. Ràng buộc cấu trúc phân loại và thuộc tính theo tài liệu API của ba sàn

thương mại điện tử

Sàn Số tầng biến thể

Giới hạn số SKU

Quy tắc khai báo thuộc tính

tối đa

trên một sản phẩm

Shopee Tối đa 2 tầng (tier_variation)

Phụ thuộc tổ hợp 2 tầng theo từng

Khai báo hai trục giá trị và chỉ số tổ hợp tương ứng với

ngành hàng.

từng model_id.

24

<!-- pdf-page: 28 -->

TikTok

Tối đa 3 loại

Tối đa 100 SKU tại

Mọi SKU cùng sản phẩm bắt

Shop

sales_attributes

khu vực Đông Nam

buộc mang tập loại thuộc

Á.

tính biến thể đồng nhất.

Lazada Theo tập saleProp

Theo ngưỡng

Tách thuộc tính mô tả

từng danh mục lá

maxItems quy định

(Attributes) khỏi thuộc tính

ở danh mục lá.

biến thể (saleProp); lệch lược

đồ trả lỗi 4143 hoặc 4144.

Bất đồng ở trên xuất hiện rõ khi một sản phẩm có nhiều hơn hai chiều phân loại. Giả

sử SPU “Áo thun Cotton cổ tròn” được mở rộng lên ba chiều biến thể gồm Màu sắc (3

giá trị: Đen, Trắng, Xanh dương), Kích cỡ (4 giá trị: S, M, L, XL) và Chất liệu (2 giá trị: Cotton thường, Cotton hữu cơ), sinh ra 24 SKU nội bộ (trong đó TSHIRT-BLU-M-

ORG đại diện cho Xanh dương, cỡ M, Cotton hữu cơ). Để công bố cùng SPU này lên

cả ba sàn, có hai chiến lược thiết kế đối lập nhau.

Chiến lược thứ nhất là hạ chuẩn dữ liệu gốc theo sàn có giới hạn thấp nhất. Hệ thống ép dữ liệu nội bộ chỉ cho phép tối đa hai chiều biến thể cho khớp Shopee, hoặc

buộc nhân viên tách thủ công thành hai SPU riêng biệt (Áo Cotton thường và Áo Cotton

hữu cơ). Cách này phá vỡ tính độc lập của dữ liệu gốc, khiến cửa hàng phải lặp thao tác

khi sửa thông tin chung và làm phân mảnh đánh giá của người mua ngay cả trên TikTok

Shop (nơi vốn hỗ trợ đầy đủ ba chiều biến thể).

Chiến lược thứ hai là giữ nguyên ma trận nội bộ và gộp tầng tại bộ kết nối (Tier

Flattening). Dữ liệu gốc giữ nguyên 1 SPU và 24 SKU chuẩn; mọi phép biến đổi cấu

trúc được cô lập trong bộ kết nối của từng sàn. Khi đăng lên TikTok Shop, bộ kết nối chuyển trực tiếp đủ ba trục sales_attributes vì 24 SKU nằm dưới trần 100 SKU [10]. Khi

đăng lên Shopee (giới hạn tối đa hai tầng tier_variation [9]), bộ kết nối tự động gộp trục thứ hai và trục thứ ba thành một nhãn tổ hợp ở tầng thứ hai (Tầng 1 là Màu sắc, Tầng 2

gồm 8 nhãn kết hợp như M - Cotton thường, M - Cotton hữu cơ), đồng thời vẫn lưu liên

kết 1-1 từ mỗi model_id Shopee cấp về đúng mã nội bộ TSHIRT-BLU-M-ORG theo

mô hình ánh xạ ở mục 2.2.3.

Đề tài lựa chọn chiến lược giữ nguyên ma trận nội bộ kết hợp gộp tầng tại bộ kết

nối (Tier Flattening), đi kèm một cổng kiểm tra độ đầy đủ theo kênh (Channel

Completeness Gate) lấy cảm hứng từ khái niệm Family và chỉ số Completeness của

Akeneo PIM [16]. Trước khi đẩy lệnh đăng hoặc cập nhật sang hàng đợi gửi, cổng này

đối chiếu tập thuộc tính của sản phẩm với yêu cầu bắt buộc của danh mục lá đích, kiểm tra tính đồng nhất tập sales_attributes cho TikTok Shop và chặn ngay các bản đăng vượt

trần số SKU hoặc thiếu trường bắt buộc nhằm tránh lãng phí hạn mức API. Đánh đổi

25

<!-- pdf-page: 29 -->

của kỹ thuật Tier Flattening là tên phân loại ở tầng thứ hai trên Shopee dài hơn và số

giá trị tầng này tăng theo tích số các chiều gộp lại (4 kích cỡ nhân 2 chất liệu bằng 8

nhãn); nếu tổng tổ hợp vượt ngưỡng cho phép của một bản đăng trên sàn, hệ thống cảnh

báo nhân viên chủ động tách nhóm bản đăng thay vì tự ý cắt bớt biến thể.

Đối với bài toán thứ hai, ngay cả khi dữ liệu đã ánh xạ hợp lệ ở thời điểm đăng bán

ban đầu, các sàn thương mại điện tử vẫn thường xuyên thay đổi cây danh mục theo chu

kỳ vận hành (tách nhánh danh mục lá, ngừng hỗ trợ mã danh mục cũ, đổi thuộc tính tùy

chọn thành bắt buộc hoặc thu hẹp tập giá trị hợp lệ). Hiện tượng sai lệch cấu trúc danh

mục theo thời gian này (Taxonomy Drift) khiến bản đăng đang hoạt động bất ngờ bị từ

chối khi cập nhật giá hoặc mô tả (như các mã lỗi kiểm định lược đồ 4143 và 4144 trên

Lazada [11]).

Để chủ động phát hiện Taxonomy Drift trước khi thao tác bán hàng bị lỗi, lớp ánh xạ

tách riêng ba bảng đối chiếu tham chiếu gồm danh mục lá nội bộ với danh mục lá sàn,

thuộc tính nội bộ với thuộc tính sàn (kèm quy tắc quy đổi đơn vị đo), và thương hiệu nội

bộ với thương hiệu sàn. Một tiến trình nền định kỳ tải lại lược đồ danh mục và tập thuộc tính bắt buộc chỉ cho những danh mục lá đang có sản phẩm sử dụng, chuẩn hóa thứ tự

trường rồi tính mã băm SHA-256 (payload_hash). Khi mã băm mới khác với giá trị đã

lưu hoặc danh mục lá trên sàn không còn hiệu lực, trạng thái ánh xạ tự động chuyển

sang cần rà soát lại (needs remapping) và phát cảnh báo tới người vận hành, đồng thời chỉ cô lập thao tác đăng mới của đúng ngành hàng bị ảnh hưởng mà không làm gián

đoạn các ngành hàng còn lại.

Song song với theo dõi Taxonomy Drift, nền tảng tổ chức năm truy vấn kiểm toán

danh mục định kỳ nhằm ngăn dữ liệu thoái hóa theo thời gian:

• Trùng lặp mã thương phẩm toàn cầu: Phát hiện hai mã SKU nội bộ khác nhau

nhưng cùng khai báo một mã GTIN.

• Thiếu liên kết với kênh bán: Liệt kê các SKU đang hoạt động nhưng chưa ánh

xạ tới gian hàng nào, hoặc bản đăng bán trên sàn chưa gắn về mã SKU nội bộ.

• Sai lệch thuộc tính biến thể giữa nội bộ và sàn: Đối chiếu thuộc tính trong cột jsonb nội bộ với tên phân loại đọc về từ sàn để phát hiện các chỉnh sửa thủ

công trực tiếp trên trang quản trị sàn.

• Bản đăng bị từ chối hoặc khóa hiển thị: Thống kê các bản đăng đang ở trạng

thái từ chối duyệt, khóa vi phạm hoặc bị chặn do thiếu thuộc tính bắt buộc sau

biến động danh mục.

• Chênh lệch giá bán và số lượng công bố: Ghi nhận các sai lệch tồn tại giữa giá trị dự kiến của nền tảng và dữ liệu đọc lại từ sàn để chuyển sang quy trình xử lý

xung đột hoặc đối soát ở mục 2.3 (Nghiên cứu cơ chế đồng bộ dữ liệu).

26

<!-- pdf-page: 30 -->

Đánh đổi của cơ chế phát hiện Taxonomy Drift và kiểm toán danh mục định kỳ là

tiêu tốn thêm lượt gọi API đọc danh mục, thuộc tính và chi tiết sản phẩm từ các sàn. Để

không cạnh tranh hạn mức với luồng cập nhật tồn kho thời gian thực, các tiến trình rà

soát này chỉ giới hạn trên tập danh mục lá đang được ánh xạ và lên lịch chạy trong khung

giờ thấp điểm.

### 2.2.6. Đối chiếu mô hình dữ liệu thương mại và ranh giới với cơ chế đồng bộ

Để kiểm chứng chéo tính nhất quán của toàn bộ các quyết định từ mục 2.2.1 đến

2.2.5 trước khi chuyển sang bước thiết kế hệ thống, bốn mô hình dữ liệu thương mại

chuẩn công nghiệp được đặt lên bàn cân, làm rõ ranh giới bàn giao với cơ chế đồng bộ

dữ liệu ở mục 2.3 và tổng hợp các giả định cần xác minh thực nghiệm ở giai đoạn Đồ

án tốt nghiệp.

Bốn nền tảng và hệ thống nguồn mở tiêu biểu đại diện cho những cách giải quyết đã

kiểm chứng trong thương mại điện tử đa kênh được đối chiếu trực tiếp.

Shopify. Tách mô hình hàng hóa và tồn kho thành ba lớp nối tiếp: ProductVariant

(biến thể bán hàng), InventoryItem (mặt hàng vật lý) và InventoryLevel (số lượng tại từng địa điểm kho gắn với các trạng thái tồn như thực có, đang cam kết, giữ chỗ và tồn

an toàn) [17]. Chẳng hạn, cùng mã biến thể TSHIRT-BLU-M nhưng số dư tại kho Hà

Nội và kho Thành phố Hồ Chí Minh được ghi nhận trên các bản ghi InventoryLevel độc

lập, tránh khóa hàng trên bảng mô tả sản phẩm khi phát sinh đơn hàng tốc độ cao.

Medusa v2. Tổ chức theo mô hình kiến trúc thương mại ghép khối cô lập theo mô-

đun (Module-isolated), tách Product Module, Pricing Module và Inventory Module

thành các kho dữ liệu riêng, liên kết bằng mã định danh logic thay vì khóa ngoại SQL

cứng xuyên mô-đun [18]. Theo đó, thao tác cập nhật giá hoặc trừ tồn TSHIRT-BLU- M vận hành độc lập với bảng lưu hồ sơ SPU và hình ảnh sản phẩm.

Saleor. Sử dụng thực thể ProductType làm khuôn mẫu phân tách Product Attributes (thuộc tính mô tả dùng chung mọi biến thể) và Variant Attributes có cờ Variant Selection

(thuộc tính sinh từng SKU cụ thể) [14]. Cách tách này giải quyết trực tiếp bài toán phân

biệt Chất liệu = Cotton (cấp SPU) với Màu sắc = Xanh dương và Kích cỡ = M (cấp

SKU) của mẫu áo TSHIRT-BLU-M.

Akeneo PIM. Quản trị dữ liệu sản phẩm theo Family (tập thuộc tính bắt buộc theo

từng nhóm hàng), phân biệt Product Model với Variant và đo lường chỉ số độ đầy đủ

Completeness riêng theo từng kênh phân phối [16]. Trước khi gửi bài đăng TSHIRT-

BLU-M sang Shopee hay TikTok Shop, chỉ số này chỉ rõ sản phẩm đã điền đủ 100% trường bắt buộc hay còn thiếu thông số đóng gói.

27

<!-- pdf-page: 31 -->

Bảng 2.8 đối chiếu phần giá trị kế thừa và hạn chế khi áp dụng nguyên khối từng mô

hình tham chiếu vào đề tài.

Bảng 2.8. Đối chiếu bốn mô hình dữ liệu thương mại tiêu biểu cho nền tảng

Omnichannel

Hệ thống

Điểm kế thừa cho

Hạn chế khi áp dụng

Đích áp dụng

tham chiếu

đề tài

nguyên khối

Shopify Cô lập siêu dữ liệu biến thể khỏi số dư

Không có lớp ánh xạ cây danh mục và gộp

Tách ranh giới sản phẩm và tồn

tồn kho theo địa

tầng biến thể đa sàn

kho.

điểm và trạng thái.

Đông Nam Á.

Medusa v2 Tách độc lập mô-

Hướng tới cửa hàng bán

Ranh giới dữ liệu

đun sản phẩm, giá và

lẻ đơn lẻ, thiếu cơ chế

theo dịch vụ ở

tồn kho, liên kết qua

xử lý hạn mức API

Chương 3.

mã định danh logic.

và Taxonomy Drift.

Saleor Tách thuộc tính mô

Lưu thuộc tính theo mô

Sổ đăng ký thuộc

tả cấp sản phẩm khỏi

hình tách bảng quan hệ

tính kết hợp

thuộc tính sinh biến

dễ phát sinh nhiều phép

JSONB (mục

thể theo danh mục.

nối khi lọc lớn.

2.2.4).

Akeneo PIM Cơ chế kiểm tra độ

Hạ tầng cồng kềnh, tách

Cổng kiểm tra

đầy đủ trường bắt

rời bài toán quản lý đơn

trước khi đăng

buộc theo từng kênh trước khi công bố.

hàng và trừ tồn kho thời gian thực.

bán (mục 2.2.5).

Đối chiếu ở Bảng 2.8 cho thấy không có mô hình đơn lẻ nào bao phủ đồng thời bài toán quản trị dữ liệu gốc, biến đổi cấu trúc đa sàn Đông Nam Á và quản lý tồn kho thời

gian thực trong phạm vi đồ án. Vì vậy, thiết kế của đề tài hội tụ thành một tổ hợp có

chọn lọc: kế thừa ranh giới tách dịch vụ sản phẩm, giá và tồn kho từ Shopify và Medusa

v2, áp dụng phân loại vai trò thuộc tính từ Saleor (triển khai bằng Hybrid Relational

và JSONB thay vì nhiều bảng nối), và kế thừa cổng kiểm tra độ đầy đủ theo kênh

từ Akeneo PIM.

Từ tổ hợp đã kiểm chứng đó, ranh giới trách nhiệm giữa mục 2.2 và mục 2.3 (Nghiên

cứu cơ chế đồng bộ dữ liệu) được phân định rõ ràng. Toàn bộ nghiên cứu ở mục 2.2 chịu trách nhiệm xác lập đúng đối tượng và tính hợp lệ của dữ liệu tại trung tâm: xác định

TSHIRT-BLU-M thuộc SPU nào, đang tham gia gói bán ảo nào, trường nào đang bật

28

<!-- pdf-page: 32 -->

ghi đè theo gian hàng (như mức giá 209.000 đồng trên Shopee), cấu trúc phân loại nào

đã qua bước Tier Flattening và kiểm tra đủ trường, cùng danh sách khóa liên kết cứng

(model_id, sku_id, SkuId) cần nhận cập nhật. Từ thời điểm một thay đổi hợp lệ (như

sửa định lượng vải hoặc trừ tồn kho từ 10 xuống 9 chiếc) được ghi nhận cục bộ, toàn bộ

bài toán phát thông điệp bền vững, chống trùng lặp và sai thứ tự, gom thay đổi, điều tiết

hạn mức API, thử lại khi lỗi và đối soát hai chiều được bàn giao sang cơ chế đồng bộ

dữ liệu ở mục 2.3.

Cuối cùng, bốn nhóm giả định kỹ thuật rút ra từ mục 2.2.1 đến 2.2.5 cần được kiểm

chứng thực nghiệm trên môi trường thật ở giai đoạn Đồ án tốt nghiệp:

• Hiệu năng truy vấn và chi phí chỉ mục (từ mục 2.2.1 và 2.2.4): Đo thời gian

phản hồi thực tế khi tách dữ liệu sản phẩm, giá và tồn kho sang các dịch vụ độc

lập; đánh giá tốc độ lọc đa thuộc tính trên chỉ mục GIN (jsonb_path_ops) và chi

phí cập nhật tiền tố đường dẫn ltree trên bộ dữ liệu thử tải 10.000 SKU.

• Siêu dữ liệu phát hiện xung đột hai chiều từ API sàn (từ mục 2.2.2): Xác minh trên môi trường thử nghiệm việc từng sàn có cung cấp dấu thời gian cập

nhật, mã phiên bản hoặc thông báo thay đổi cho từng nhóm trường hay không

(đặc biệt khi sàn tự điều chỉnh giá trong chương trình trợ giá) trước khi cố định

bảng quy tắc ưu tiên nguồn mặc định.

• Hành vi mã định danh và độ trễ tính ngược gói bán ảo (từ mục 2.2.3): Kiểm

chứng cách phản hồi model_id, sku_id và SkuId trong thông điệp đơn hàng khi

sản phẩm chuyển đổi giữa trạng thái không phân loại (model_id = 0 trên Shopee)

và có phân loại, đồng thời đo độ trễ tính ngược tồn kho khi một SKU bán chạy

tham gia đồng thời nhiều gói ảo (trong giới hạn định mức một cấp phẳng).

• Ngưỡng phân loại theo ngành hàng và chu kỳ biến động danh mục (từ mục 2.2.5): Xác nhận giới hạn số lượng giá trị mỗi tầng biến thể trên Shopee ở từng

ngành hàng mục tiêu và tần suất thay đổi thực tế của cây danh mục trên cả ba sàn

để cấu hình chu kỳ quét Taxonomy Drift phù hợp hạn mức API.

## 2.3. Nghiên cứu cơ chế đồng bộ dữ liệu

Hệ thống không gọi API của các sàn trực tiếp trong luồng xử lý đơn hàng đồng bộ

(synchronous). Thay vào đó, cơ chế đồng bộ được thiết kế theo kiến trúc 3 lớp độc lập

theo luồng dữ liệu Inbound → Core → Outbound trên nền tảng PostgreSQL, RabbitMQ

và Redis nhằm bảo đảm độ tin cậy, chống mất dữ liệu và kiểm soát hạn mức gọi API.

### 2.3.1. Kiến trúc Queue-First và nguyên tắc tách rời tại lớp tiếp nhận

Bản chất của kiến trúc Queue-First: Thay vì thực thi toàn bộ logic nghiệp vụ (phân

tích dữ liệu, cập nhật tồn kho, ghi log nhiều bảng) trực tiếp trong chu kỳ sống của một

29

<!-- pdf-page: 33 -->

HTTP request, kiến trúc ưu tiên đẩy dữ liệu vào hàng đợi thông điệp (Message Queue)

ngay tại ranh giới tiếp nhận. Hàng đợi đóng vai trò bộ đệm lưu lượng (Traffic Buffer)

hấp thụ các đợt lưu lượng tăng đột biến trong các đợt Flash Sale hoặc chiến dịch khuyến

mãi, đồng thời cách ly sự cố hạ nguồn nhờ cơ chế lưu trữ bền vững.

Nguyên tắc Tách rời hoàn toàn (Decoupling):

• Tách rời thời gian thực thi: Producer không cần chờ Consumer sẵn sàng hoặc

hoàn thành xử lý; vòng đời HTTP request kết thúc ngay sau khi đưa payload an

toàn vào hàng đợi.

• Phân định rõ ràng trách nhiệm: Tầng tiếp nhận giữ trạng thái phi trạng thái và

tinh gọn, chỉ làm cổng bảo vệ biên (Gatekeeper), bàn giao toàn bộ tác vụ nặng cho tầng Worker xử lý nền.

• Khả năng co giãn độc lập: Tầng Web/API và tầng Worker co giãn độc lập dựa

trên chỉ số riêng (số kết nối HTTP đồng thời ở cổng vào và độ sâu hàng đợi

backlog ở cổng ra).

Yêu cầu phi chức năng và rủi ro kỹ thuật: Tuyệt đối không thực thi logic nặng

đồng bộ trong vòng đời Inbound HTTP Request để ngăn chặn bão gửi lại (Retry Storm).

Do các sàn TMĐT triển khai phân phát At-least-once, nếu endpoint phản hồi chậm quá

ngưỡng timeout là 3 giây, sàn sẽ liên tục gửi lại tạo ra chuỗi retry dồn dập, gây quá tải

máy chủ và sai lệch dữ liệu nếu thiếu xử lý lũy đẳng (Idempotent).

### 2.3.2. Inventory Ledger, Transactional Outbox và lựa chọn Message Relay

Inventory Ledger (Sổ cái tồn kho): Không chỉ chạy lệnh ghi đè trực tiếp (ví dụ:

UPDATE inventory SET stock = 9), hệ thống lưu lịch sử biến động dạng chỉ ghi nối

(append-only, ví dụ: -1 | order_shopee_123 | available: 10 → 9). Đây là bằng chứng duy nhất để đối soát và debug khi phát sinh lệch kho.

Transactional Outbox Pattern: Giải quyết bài toán giao dịch phân tán khi vừa cập nhật dữ liệu vừa gửi thông điệp. Dịch vụ ghi đồng thời cập nhật nghiệp vụ và thông điệp

vào bảng outbox_events (chứa master_sku_id và sự kiện STOCK_CHANGED) trong

cùng một DB Transaction. Thông điệp chỉ được gửi đi khi transaction xác nhận thành

công, đồng thời giữ đúng thứ tự phát sinh. Một tiến trình riêng biệt (Message Relay) sẽ

đọc từ bảng outbox để chuyển tiếp sang Message Broker sử dụng RabbitMQ có bật Publisher Confirms.

So sánh và lựa chọn Message Relay: Có hai mẫu thiết kế chính là Polling Publisher và Transaction Log Tailing (CDC), được đối chiếu trong Bảng 2.9.

30

<!-- pdf-page: 34 -->

Bảng 2.9. So sánh Polling Publisher và Transaction Log Tailing (CDC)

Tiêu chí Polling Publisher Transaction Log Tailing (CDC)

Hạ tầng

Không. Chạy trực tiếp bằng

Rất nặng. Thường phải dựng thêm

cần thêm

một background worker/cron

Debezium + Kafka Connect (hoặc

trong chính backend hiện tại.

dịch vụ CDC riêng), tốn nhiều

RAM/CPU.

Cấu hình

Hoạt động trên mọi DB (kể cả

Bắt buộc DB hỗ trợ và bật Logical

Database

các gói cloud miễn phí/giá rẻ).

Replication (wal_level = logical trên

Postgres hoặc Binlog trên MySQL).

Độ trễ 0,5 – 2 giây (tùy chu kỳ poll). Gần real-time (vài chục mili-giây).

Tải lên

Có thêm query đọc nhẹ định kỳ,

Không tốn query đọc bảng Outbox,

Database

không đáng kể ở quy mô shop

nhưng WAL log có thể phình to nếu

cá nhân/vừa.

replication slot bị treo.

Độ khó khi

Dễ. Nhìn thẳng vào bảng

Khó. Phải debug qua log của

Debug

outbox_events là thấy trạng thái PENDING / FAILED.

Debezium, offset, schema registry và kết nối replication.

Lý do chọn Polling Publisher: (1) Độ trễ 1–2 giây không phải nút thắt cổ chai vì

thời gian gọi API qua mạng và cơ chế gom lệnh để né Rate Limit vốn đã mất 1–5 giây;

(2) Giúp tối ưu thời gian phát triển và chi phí hạ tầng; (3) Dễ nâng cấp về sau vì bảng

outbox_events đã thiết kế chuẩn, khi mở rộng lên quy mô SaaS lớn chỉ cần tắt Worker

Polling và cắm CDC vào đọc đúng bảng đó mà không sửa logic của Sender.

### 2.3.3. Kiểm soát hạn mức API (Rate Limiting) và lựa chọn Token Bucket

Rate Limiting giúp phía Server chống các mối đe dọa như DDoS, Brute Force, Data

Scraping, Inventory Hoarding và giúp phía Client (Outbound Sync Worker) điều tiết tốc

độ gọi API theo hạn mức từng sàn/gian hàng để tránh lỗi HTTP 429 Too Many Requests.

Bảng 2.12 so sánh bốn thuật toán phổ biến cho bài toán Outbound Sync.

31

<!-- pdf-page: 35 -->

Bảng 2.10. So sánh các thuật toán Rate Limiting cho Outbound Sync

Thuật toán Xử lý Burst Nguy cơ lỗi 429

Độ trễ đồng

Độ phức tạp

từ sàn

bộ tồn kho

trên Redis

Cửa sổ cố

Kém (dễ bị

Cao (nếu bắn 2

Thấp Rất thấp (1 key

định

dồn cục ở ranh

đợt sát ranh giới

INCR +

(Fixed-

giới chuyển

khung giờ).

EXPIRE).

window)

phút/giây).

Cửa sổ

Tốt (chặn chặt

Rất thấp (khớp

Thấp Trung bình –

trượt

theo cửa sổ

nhất với cách

Cao (tốn RAM

(Sliding- window)

trượt).

sàn đếm quota).

nếu lưu log timestamp).

Token Bucket

Rất tốt (xả ngay lượng burst bằng

Thấp (nếu đặt dung tích xô <= giới hạn/

Thấp nhất (không bị delay vô ích).

Thấp (chỉ cần lưu 2 giá trị: tokens và

dung tích xô).

giây của sàn).

last_refill).

Leaky Bucket

Xếp hàng xả đều đặn, triệt

Rất thấp (không gây sốc cho API

Cao hơn (ép request phải

Trung bình (cần duy trì hàng đợi

tiêu hoàn toàn

của sàn).

chờ đều đặn

xả cố định).

burst.

kể cả khi hệ

thống rảnh).

Lý do chọn Token Bucket: Khắc phục bẫy ranh giới của Fixed-window (ví dụ gửi 50 yêu cầu ở giây 00:58 và 50 yêu cầu ở giây 01:02 gây quá hạn mức 60 yêu cầu/phút);

không ép chờ đều tăm tắp làm tăng nguy cơ bán âm kho khi đơn nổ đột ngột như Leaky Bucket; và nhẹ bộ nhớ hơn Sliding-window vì chỉ lưu 2 biến tokens và last_refill thay

vì danh sách timestamp.

### 2.3.4. Cơ chế xử lý lỗi đồng bộ và khả năng chịu lỗi (Fault Tolerance)

Thay vì thử lại không kiểm soát, mọi lỗi khi gọi API sàn được phân thành ba nhóm:

• Lỗi tạm thời (Transient Errors – Network timeout, HTTP 429, 502/503/504):

Áp dụng Capped Exponential Backoff kết hợp Full Jitter theo khuyến nghị AWS sleep = random(0, min(cap, base * 2^attempt)) nhằm khử hiện tượng đồng pha, tuân thủ nguyên tắc Single-point Retry (chỉ retry ở một tầng duy nhất tránh nhân

lũy thừa yêu cầu) và đảm bảo Idempotency.

32

<!-- pdf-page: 36 -->

• Lỗi xác thực (Authentication – HTTP 401 Unauthorized, Token hết hạn):

Dùng Distributed Lock trên Redis theo shop_id (dạng efficiency lock) để chỉ một

worker gọi API Refresh Token, tránh gọi lặp gây tốn kém chi phí.

• Lỗi nghiệp vụ / Vĩnh viễn (Permanent / Client Errors – HTTP 400, SKU

chưa map, sản phẩm bị xóa, gian hàng bị khóa): Không retry. Cô lập thông

điệp qua Quorum Queue và Dead Letter Exchange (DLX) của RabbitMQ để

tránh poison messages làm nghẽn hàng đợi, đánh dấu mapping is_broken = true

và phát cảnh báo xử lý thủ công.

## 2.4. Nghiên cứu cơ chế xác thực và phân quyền

Một nhân viên được giao sửa mô tả sản phẩm tại gian hàng A và chỉ được xem sản phẩm tại gian hàng B. Khi nhân viên chọn cả hai gian hàng để đăng nội dung, hệ thống

cần xác định người gửi yêu cầu, quyền của người đó trên từng bản đăng và quyền mà

từng sàn đã cấp cho ứng dụng. Ba thông tin này có nguồn gốc và thời điểm hết hiệu lực khác nhau.

### 2.4.1. Danh tính người dùng và phạm vi ủy quyền

Xác thực (Authentication) giúp hệ thống xác định người đang sử dụng tài khoản.

Phân quyền (Authorization) quyết định người đó được thực hiện thao tác nào trên một

tài nguyên cụ thể. Trong hệ thống Omnichannel, một người có thể là chủ của một cửa

hàng và đồng thời là nhân viên của cửa hàng khác. Vì vậy, vai trò phải gắn với quan hệ

thành viên trong từng không gian làm việc.

Đối với người dùng, nhóm sử dụng OpenID Connect (OIDC) để xác nhận danh tính

khi đăng nhập. Hệ thống liên kết tài khoản nội bộ với cặp định danh gồm bên phát hành

(iss) và chủ thể (sub). Cách liên kết này cho phép người dùng thay đổi email mà vẫn giữ

được lịch sử hoạt động và tư cách thành viên của mình.

Đối với gian hàng, chủ cửa hàng cấp quyền để ứng dụng gọi API của sàn. Quyền này

gắn với kết nối của từng gian hàng và có thể chỉ cho phép đọc một số nhóm dữ liệu.

Chẳng hạn, nhân viên có quyền điều chỉnh tồn kho nội bộ vẫn chưa thể công bố số lượng

mới nếu sàn chưa cấp quyền ghi tồn kho cho ứng dụng. Việc ngắt kết nối một gian hàng cũng chỉ ảnh hưởng đến các tác vụ sử dụng kết nối đó.

### 2.4.2. So sánh các phương án quản lý danh tính

Nhóm xem xét ba phương án cung cấp dịch vụ xác thực dùng chung cho các ứng

dụng và dịch vụ nghiệp vụ. Điểm khác biệt chính nằm ở phần việc nhóm phải tự đảm

nhận khi triển khai, quản lý tài khoản và khôi phục dịch vụ sau sự cố.

33

<!-- pdf-page: 37 -->

Tự triển khai Keycloak. Keycloak có sẵn chức năng đăng nhập một lần (SSO),

quản lý phiên và xác thực nhiều yếu tố. Nhóm chủ động cấu hình quy trình đăng nhập

và nơi lưu dữ liệu danh tính, đồng thời phải giám sát, sao lưu, nâng cấp và khôi phục

dịch vụ xác thực.

Sử dụng dịch vụ quản lý danh tính (Managed IdP). Nhà cung cấp như Auth0 vận

hành hạ tầng xác thực. Nhóm tập trung tích hợp đăng nhập và quản lý quyền nghiệp vụ.

Chi phí còn phụ thuộc số người dùng hoạt động và các tính năng trong gói dịch vụ, đặc

biệt là xác thực nhiều yếu tố, thu hồi phiên và tra cứu nhật ký.

Tự phát triển máy chủ cấp quyền. Với Spring Authorization Server, nhóm có thể

tùy chỉnh cách cấp token và tích hợp với các dịch vụ Spring Boot. Phương án này đòi

hỏi nhóm phát triển hoặc tích hợp thêm các chức năng đăng ký, xác minh, khôi phục tài

khoản và quản trị người dùng.

Bảng 2.13 sử dụng thang điểm từ 1 đến 5. Điểm càng cao thì phương án càng phù

hợp với điều kiện của nhóm. Với các tiêu chí về chi phí và công sức, điểm cao thể hiện

gánh nặng thấp hơn. Nhóm nhân điểm từng tiêu chí với trọng số tương ứng, cộng các tích và quy đổi về thang 100. Chẳng hạn, mức 4 trên 5 ở tiêu chí có trọng số 25% đóng

góp 20 điểm.

Bảng 2.11. Đánh giá các phương án quản lý danh tính

Tiêu chí Trọng

Keycloak Managed

Spring

số

IdP

Authorization

Server

Bảo mật và quản lý danh tính

25% 4 4 3

Vận hành và bảo trì 20% 2 5 2

Tổng chi phí sở hữu 20% 4 3 4

Công sức phát triển 15% 4 5 2

SSO và chức năng quản

10% 5 4 2

lý tài khoản

Khả năng tùy chỉnh 5% 4 3 5

34

<!-- pdf-page: 38 -->

Tiêu chí Trọng

Keycloak Managed

Spring

số

IdP

Authorization

Server

Khả năng chuyển đổi nhà

5% 4 2 5

cung cấp

Tổng điểm trên 100 100% 74 80 59

Managed IdP đạt 80 điểm, cao hơn Keycloak 6 điểm. Riêng hai tiêu chí vận hành và

phát triển tạo ra lợi thế 15 điểm cho Managed IdP. Keycloak thu hẹp chênh lệch nhờ chi

phí sở hữu, khả năng tùy chỉnh, khả năng chuyển đổi nhà cung cấp và các chức năng

quản lý tài khoản. Các điểm số phản ánh mức độ phù hợp với đề tài. Việc đánh giá an

toàn bảo mật của từng sản phẩm cần có kết quả kiểm thử riêng.

Với ba thành viên, nhóm ưu tiên Managed IdP nếu gói dịch vụ đáp ứng yêu cầu về chi phí, xác thực hai yếu tố, quản lý phiên và khả năng xuất dữ liệu. Keycloak là phương án thay thế khi cần tự quản lý dữ liệu danh tính hoặc khi chi phí dịch vụ vượt ngân sách.

Nhóm giữ thông tin thành viên và phạm vi gian hàng trong cơ sở dữ liệu nghiệp vụ để

có thể thay đổi nhà cung cấp mà vẫn bảo toàn các quan hệ phân quyền.

### 2.4.3. Xác thực hai yếu tố và quản lý phiên đăng nhập

Khi đăng ký, người dùng xác minh email hoặc số điện thoại để kích hoạt tài khoản.

Trong những lần đăng nhập tiếp theo, xác thực hai yếu tố (2FA) yêu cầu hai yếu tố độc

lập, chẳng hạn mật khẩu mà người dùng biết và mã dùng một lần do ứng dụng xác thực

trên thiết bị của họ tạo ra. Việc xác minh địa chỉ liên hệ khi đăng ký và việc xác thực

khi đăng nhập có mục đích khác nhau.

Nhóm đề xuất áp dụng 2FA bắt buộc cho chủ cửa hàng và quản trị viên, đồng thời

cho phép nhân viên kích hoạt trong phần bảo mật tài khoản. Hệ thống chỉ ghi nhận

phương thức mới sau khi người dùng nhập đúng mã xác minh. Nếu mất thiết bị, người

dùng có thể sử dụng mã dự phòng một lần để khôi phục quyền truy cập và đăng ký lại

thiết bị.

Sau khi người dùng hoàn tất các bước xác thực, ứng dụng nhận thông tin danh tính

và dùng access token để gọi API. Khi dịch vụ nhận access token dạng JWT, dịch vụ

kiểm tra chữ ký, bên phát hành, đối tượng tiếp nhận và thời hạn hiệu lực. Với thao tác

nhạy cảm như thay đổi quyền quản trị hoặc kết nối gian hàng, hệ thống yêu cầu người dùng xác minh lại trước khi thực hiện.

35

<!-- pdf-page: 39 -->

Người dùng có thể đăng xuất khỏi một thiết bị mà vẫn duy trì phiên trên các thiết bị

khác. Khi thu hồi phiên, hệ thống chặn việc cấp mới token cho phiên đó. Do token đã

phát hành có thể còn hạn, dịch vụ nghiệp vụ phải kiểm tra trạng thái phiên và tư cách

thành viên hiện tại trước khi chấp nhận lệnh mới. Nếu một thành viên bị khóa tại cửa

hàng A, quyền hợp lệ của người đó tại cửa hàng B vẫn được giữ nguyên.

Xác thực đa yếu tố thích ứng có thể thay đổi yêu cầu xác minh theo thiết bị hoặc mức

độ rủi ro của phiên. Để áp dụng, nhóm cần xác định tín hiệu đáng tin cậy và đánh giá số

lần người dùng hợp lệ bị yêu cầu xác minh thêm. Trong giai đoạn đầu, nhóm chọn 2FA

với các điều kiện áp dụng rõ ràng để thuận tiện cho việc kiểm thử và hỗ trợ người dùng.

### 2.4.4. Lựa chọn cơ chế phân quyền theo vai trò và tài nguyên

Nhóm so sánh bốn cách tổ chức việc kiểm tra quyền. Keycloak Authorization

Services quản lý tài nguyên, phạm vi và chính sách tập trung. Open Policy Agent (OPA)

cho phép nhiều dịch vụ dùng chung quy tắc được quản lý độc lập với mã nghiệp vụ. Cả

hai phương án đều cần cơ chế cung cấp thông tin cập nhật về quan hệ giữa thành viên,

cửa hàng và tài nguyên.

Spring Security cung cấp điểm kiểm tra quyền tại yêu cầu HTTP và phương thức xử

lý nghiệp vụ. Tại các điểm này, dịch vụ có thể kết hợp phân quyền theo vai trò (Role-

Based Access Control, RBAC) với phân quyền theo thuộc tính (Attribute-Based Access

Control, ABAC). RBAC xác định nhóm thao tác được phép. ABAC giới hạn các thao tác đó theo không gian làm việc, gian hàng, kho và trạng thái tài nguyên.

Bảng 2.14 áp dụng cùng cách tính điểm với Bảng 2.13. Khả năng kiểm soát quyền

và mức độ phù hợp với mô hình nhiều gian hàng chiếm tổng cộng 50% trọng số do sai

phạm vi truy cập có thể ảnh hưởng trực tiếp đến dữ liệu của cửa hàng khác.

Bảng 2.12. Đánh giá các phương án kiểm soát quyền truy cập

Tiêu chí Trọng

Keycloak

Spring

RBAC và

OPA

số

AuthZ

Security

ABAC tại

dịch vụ

Kiểm soát quyền

30% 4 4 4 4

truy cập

Công sức triển khai 20% 2 5 4 2

Công sức vận hành 20% 2 5 4 2

36

<!-- pdf-page: 40 -->

Tiêu chí Trọng

Keycloak

Spring

RBAC và

OPA

số

AuthZ

Security

ABAC tại

dịch vụ

Phù hợp với cửa

20% 3 3 5 4

hàng và gian hàng

Mở rộng chính sách 10% 5 3 3 5

Tổng điểm trên 100 100% 62 82 82 66

Spring Security và mô hình RBAC kết hợp ABAC cùng đạt 82 điểm và đảm nhận

hai nhiệm vụ bổ trợ nhau. Nhóm chọn Spring Security để thực thi quyết định truy cập.

Dịch vụ quản lý tài nguyên chịu trách nhiệm xác định vai trò hiện hành và đối chiếu các

thuộc tính liên quan. Khi nhiều dịch vụ cùng sử dụng một chính sách thay đổi thường

xuyên, nhóm sẽ xem xét chuyển phần đánh giá chính sách đó sang OPA hoặc Keycloak

Authorization Services.

### 2.4.5. Áp dụng phân quyền cho thao tác trên nhiều gian hàng

Với mỗi yêu cầu, dịch vụ xác định người dùng từ thông tin đã xác thực, tra cứu tư

cách thành viên đang có hiệu lực rồi tải tài nguyên trong đúng không gian làm việc. Dịch vụ đối chiếu hành động với quyền của vai trò và phạm vi được giao. Nếu thiếu căn cứ

cấp quyền, dịch vụ từ chối yêu cầu và ghi nhận lý do. Việc ẩn nút thao tác trên giao diện

chỉ hỗ trợ người dùng nhận biết chức năng được phép.

Trở lại tình huống ở đầu mục 2.4, nhân viên được sửa mô tả tại gian hàng A có thể

lưu nội dung riêng cho A. Nếu mô tả gốc đang được nhiều gian hàng kế thừa, việc sửa trực tiếp bản gốc có thể làm thay đổi cả gian hàng B. Hệ thống phải xác định các bản

đăng chịu ảnh hưởng và kiểm tra quyền trên từng bản trước khi tạo tác vụ đồng bộ.

Khi người dùng chọn đồng thời A và B, hệ thống chỉ ra gian hàng B nằm ngoài phạm

vi được sửa và cho phép người dùng xác nhận lại phạm vi chỉ gồm A. Trước khi gửi

lệnh đã xếp hàng, tiến trình xử lý kiểm tra lại quyền thực hiện và hiệu lực kết nối của A. Nếu quyền đã bị thu hồi, tác vụ dừng và nhật ký ghi rõ người yêu cầu, gian hàng, thao

tác, thời điểm và nguyên nhân.

37

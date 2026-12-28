> Bản trích xuất chỉ đọc từ [HK261-DAGD1-320_2310856_2310979_2312658.pdf](../HK261-DAGD1-320_2310856_2310979_2312658.pdf) (trang PDF 4–9). Không phải SSOT — tài liệu sống nằm tại `docs/REQUIREMENTS.md` và `docs/ARCHITECTURE.md`. Sơ đồ/bảng đối chiếu trực tiếp PDF gốc.

<!-- pdf-page: 4 -->

# CHƯƠNG 1. GIỚI THIỆU

## 1.1. Tổng quan về đề tài

### 1.1.1. Bối cảnh nghiên cứu

Một cửa hàng thời trang bán cùng một mẫu áo trên Shopee, TikTok Shop, Lazada,

website riêng và tại quầy. Khách hàng có thể xem sản phẩm trên một kênh, hỏi về kích

cỡ trên kênh khác rồi đến cửa hàng nhận hàng. Để phục vụ khách hàng xuyên suốt quá

trình đó, nhân viên phải nhận diện đúng mẫu áo, kiểm tra được số lượng tồn kho và biết

mức giá nào đang áp dụng tại từng nơi.

Khi mở rộng sang nhiều kênh bán hàng, cửa hàng có thể giao cho mỗi nhân viên phụ trách một gian hàng. Cách tổ chức này giúp nhân viên xử lý các yêu cầu riêng của từng

sàn. Khó khăn xuất hiện khi một quyết định tại cửa hàng có thể ảnh hưởng đến nhiều

kênh cùng lúc. Chẳng hạn, sau khi chiếc áo cuối cùng trong kho hàng tổng được bán

cho khách hàng tại quầy, nhân viên phải cập nhật tất cả các gian hàng đang sử dụng

chung nguồn hàng đó.

Trong mô hình bán hàng đa kênh, doanh nghiệp tiếp cận người mua qua nhiều kênh.

Với mô hình bán hàng hợp kênh (Omnichannel), doanh nghiệp còn phối hợp thông tin

và quy trình giữa các kênh để người mua có thể tiếp tục giao dịch tại một điểm tiếp xúc

khác. Đề tài tập trung vào điều kiện kỹ thuật để thực hiện sự phối hợp này, gồm quản lý

dữ liệu dùng chung, đồng bộ các thay đổi và giải thích được chênh lệch khi phát sinh.

### 1.1.2. Phát biểu bài toán

Giả sử kho còn mười chiếc áo xanh cỡ M. Hai chiếc đã được giữ cho đơn hàng chờ

đóng gói. Cửa hàng dành một chiếc làm tồn kho an toàn, nên còn bảy chiếc có thể bán. Nếu mỗi gian hàng đều hiển thị bảy chiếc, hai gian hàng có thể cùng nhận đơn vượt khả

năng đáp ứng của kho. Nếu người bán chia số lượng cho từng gian hàng, hệ thống phải biết phần phân bổ nào đã được sàn xác nhận và phần nào còn đang chờ cập nhật.

Việc xác định đúng số lượng mới giải quyết một phần bài toán. Trên sàn thứ nhất,

một mã phân loại có thể đại diện cho cả màu sắc và kích cỡ. Trên sàn thứ hai, cùng biến thể lại có mã khác và được liên kết với một kho cụ thể. Trong khi đó, nhân viên tại quầy

sử dụng mã SKU của cửa hàng. Trước mỗi lần cập nhật, hệ thống cần xác định các mã

nào cùng chỉ một biến thể và kho nào thực sự cung ứng hàng.

Một thay đổi còn có thể được thông báo nhiều lần hoặc đến muộn. Chẳng hạn, sàn

đã gửi thông báo về một đơn hàng nhưng chưa nhận được phản hồi nên gửi lại. Nếu nền tảng coi hai thông báo là hai đơn độc lập, lượng hàng giữ cho khách sẽ tăng gấp đôi.

1

<!-- pdf-page: 5 -->

Ngược lại, nếu bỏ qua mọi thông báo có cùng mã đơn, nền tảng có thể bỏ sót yêu cầu

hủy phát sinh sau đó.

Trong cả hai trường hợp, mã đơn chỉ cho biết giao dịch liên quan. Để quyết định có

cần giữ thêm hàng hay không, hệ thống phải xác định dòng hàng nào vừa thay đổi và

kiểm tra những biến động đã ghi cho dòng đó. Tương tự, nếu hai cửa hàng cùng dùng

một mã SKU, hệ thống phải dựa vào cả cửa hàng, gian hàng và kho cung ứng để tìm

đúng số dư cần cập nhật.

Ở chiều gửi dữ liệu lên sàn, người bán cũng cần biết kết quả thực tế của từng yêu

cầu. Nếu mất phản hồi sau khi gửi lệnh tạo sản phẩm, nhân viên cần tra cứu bản đăng

bằng mã tham chiếu trước khi gửi lại. Nếu sàn đã thu hồi quyền ghi, người quản lý phải

cấp lại quyền cho gian hàng bị ảnh hưởng. Trong trường hợp nhân viên đã sửa mô tả ở

cả hai nơi, hệ thống cần hiển thị nội dung ở lần đồng bộ gần nhất cùng hai bản mới để

người có thẩm quyền quyết định giữ bản nào.

Bài toán đặt ra là xây dựng một nền tảng để người bán quản lý dữ liệu tại một nơi,

xác định phần thông tin riêng của từng kênh và theo dõi từng thay đổi cho đến khi biết kết quả. Đầu vào bao gồm dữ liệu sản phẩm, giá, tồn kho, đơn hàng, thông tin cấp quyền

và chính sách của cửa hàng. Đầu ra gồm dữ liệu cần công bố cho từng gian hàng, trạng

thái quan sát được tại sàn và các chênh lệch cần xử lý.

### 1.1.3. Mục tiêu của đề tài

Mục tiêu tổng quát của đề tài “Nền tảng quản lý Omnichannel và đồng bộ dữ liệu

cho các sàn thương mại điện tử” là giúp người bán quản lý tập trung nhiều gian hàng,

đồng thời duy trì sự nhất quán của dữ liệu sản phẩm, giá và tồn kho trong phạm vi mà

từng kênh cho phép.

Ở giai đoạn Đồ án chuyên ngành, nhóm tập trung trả lời ba câu hỏi. Thứ nhất, các

sàn cung cấp những API nào để nhận diện và cập nhật đúng đối tượng? Thứ hai, làm thế nào để một biến động kho được ghi nhận đúng một lần về mặt nghiệp vụ khi thông báo

có thể đến trùng, đến muộn hoặc bị bỏ sót? Thứ ba, hệ thống dựa vào đâu để quyết định

người dùng nào được phép thao tác trên một gian hàng cụ thể? Những câu hỏi này lần

lượt xác định phạm vi tích hợp, nguyên tắc đồng bộ và điều kiện truy cập của hệ thống.

Kết quả nghiên cứu là cơ sở để đặc tả yêu cầu và lựa chọn kiến trúc trước khi phát triển

phần mềm trong giai đoạn Đồ án tốt nghiệp.

### 1.1.4. Phạm vi của đề tài

Đề tài tập trung nghiên cứu và xây dựng một nền tảng quản lý bán hàng hợp kênh (Omnichannel), hỗ trợ các đơn vị kinh doanh quản lý tập trung dữ liệu và phối hợp hoạt

động bán hàng trên nhiều kênh khác nhau. Trong đó, trọng tâm của đề tài là giải quyết

2

<!-- pdf-page: 6 -->

bài toán tích hợp với các sàn thương mại điện tử, chuẩn hóa dữ liệu, duy trì tính nhất

quán giữa các kênh bán hàng và kiểm soát quyền truy cập trong hệ thống.

Về đối tượng sử dụng, nền tảng hướng đến ba nhóm người dùng chính gồm chủ cửa

hàng, nhân viên cửa hàng và quản trị viên hệ thống. Mỗi nhóm người dùng được cung

cấp các chức năng phù hợp với vai trò và phạm vi quyền hạn của mình. Hệ thống được

thiết kế để hỗ trợ nhiều đơn vị kinh doanh cùng sử dụng nền tảng, bảo đảm sự độc lập

về dữ liệu và quyền quản lý giữa các đơn vị.

Về nghiệp vụ, đề tài tập trung vào các chức năng quản lý tài khoản và phân quyền,

quản lý cửa hàng và gian hàng, quản lý sản phẩm, giá bán, chương trình khuyến mại,

tồn kho và đơn hàng. Bên cạnh đó, các chức năng hỗ trợ thanh toán, thông báo, thống

kê và báo cáo được xem xét nhằm đáp ứng nhu cầu quản lý và theo dõi hoạt động kinh

doanh. Trong phạm vi các nghiệp vụ trên, nhóm ưu tiên nghiên cứu cơ chế đồng bộ dữ

liệu sản phẩm, giá bán, tồn kho và đơn hàng, bao gồm ánh xạ dữ liệu giữa các kênh,

phát hiện và xử lý xung đột, khôi phục sau sự cố và đối soát dữ liệu.

Về phạm vi tích hợp, đề tài lựa chọn ba sàn thương mại điện tử gồm Shopee, TikTok Shop và Lazada để khảo sát khả năng kết nối và trao đổi dữ liệu thông qua các API do

từng sàn cung cấp. Website bán hàng riêng và hệ thống bán hàng tại điểm bán (Point of

Sale, POS) được xem xét như các kênh bán hàng bên ngoài có khả năng trao đổi dữ liệu

với nền tảng. Các dịch vụ thanh toán và thông báo cũng được tích hợp thông qua giao diện do nhà cung cấp hỗ trợ. Việc phát triển website bán hàng, phần mềm POS, hệ thống

xử lý giao dịch ngân hàng và hạ tầng cung cấp dịch vụ thông báo nằm ngoài phạm vi

của đề tài.

## 1.2. Tình hình nghiên cứu trong và ngoài nước

### 1.2.1. Nghiên cứu về chất lượng tích hợp kênh tại Việt Nam

Nguyễn Lê Xuân Doanh (2019) đã khảo sát 312 khách hàng của các nhà bán lẻ hợp kênh tại Việt Nam [1]. Tác giả sử dụng mô hình phương trình cấu trúc bình phương tối

thiểu từng phần (PLS-SEM) theo hai bước để phân tích quan hệ giữa chất lượng tích

hợp kênh và trải nghiệm khách hàng. Kết quả cho thấy cách tổ chức dịch vụ trên các

kênh và mức độ gắn kết giữa các tương tác đều có liên hệ đáng kể với trải nghiệm của

người mua.

Điểm phù hợp với đề tài là cách nghiên cứu xem xét quá trình mua hàng qua nhiều

điểm tiếp xúc. Khi khách đã chọn một biến thể trên website, nhân viên tại quầy cần tra

cứu được chính biến thể đó và giải thích được sự khác biệt về giá hoặc số lượng. Để hỗ trợ tình huống này, nền tảng phải lưu liên kết giữa các mã sản phẩm và thời điểm dữ

liệu được cập nhật.

3

<!-- pdf-page: 7 -->

Khảo sát chỉ phản ánh cảm nhận của người dùng trong bối cảnh nghiên cứu. Kết quả

chưa xác định một đơn hàng được phép chậm bao lâu hoặc giới hạn sai lệch kho nào có

thể chấp nhận. Đề tài cụ thể hóa các vấn đề này bằng yêu cầu về độ trễ, khả năng đối

soát và thời gian phục hồi.

### 1.2.2. Các giải pháp đang được sử dụng trong nước

Haravan mô tả quy trình quản lý tập trung đơn từ các kênh bán lẻ và trao đổi thông

tin sản phẩm, giá, tồn kho với các sàn [2]. Mô hình này giúp người bán theo dõi nhiều

kênh trên cùng giao diện. Khi đưa đơn về một nơi, hệ thống vẫn cần giữ kênh phát sinh

và mã đơn gốc để người vận hành tra cứu lại được giao dịch.

Sapo Omni hỗ trợ liên kết nhanh sản phẩm theo SKU và phân biệt hàng do nhà bán

vận hành với hàng do Shopee vận hành [3]. Hướng dẫn của Sapo nêu rõ sự khác nhau

về khả năng cập nhật tồn kho đối với hai loại kho này. Như vậy, ngay cả khi đã ghép

đúng biến thể, nền tảng vẫn phải kiểm tra quyền điều chỉnh số lượng của kho đích.

Hai giải pháp cho thấy giá trị của giao diện quản lý tập trung và sự cần thiết của các

quy tắc theo kênh. Tài liệu công khai chủ yếu mô tả chức năng dành cho người dùng. Từ các mô tả đó, chưa thể kết luận về thuật toán nội bộ, độ trễ xử lý hay khả năng chịu

tải của từng sản phẩm.

### 1.2.3. Nghiên cứu về thông tin tồn kho

Santiago Gallino và Antonio Moreno (2014) phân tích dữ liệu của một nhà bán lẻ khi triển khai hình thức đặt hàng trực tuyến và nhận tại cửa hàng [4]. Các tác giả ghi

nhận doanh số trực tuyến giảm trong khi lưu lượng khách và doanh số tại cửa hàng tăng. Họ xem xét khả năng khách chuyển kênh mua hàng hoặc mua thêm khi đến nhận, đồng

thời phân tích tỷ lệ bỏ giỏ hàng và tỷ lệ chuyển đổi để giải thích kết quả.

Điểm mạnh của nghiên cứu là quan sát nhiều kênh trong cùng một thay đổi vận hành.

Nếu chỉ xem doanh số trực tuyến, người quản lý có thể đánh giá sai tác động của việc chia sẻ thông tin tồn kho. Đề tài vận dụng kết quả này bằng cách tách kênh phát sinh

đơn khỏi nơi thực hiện đơn và xác định rõ quy tắc đếm trong báo cáo.

Bối cảnh nhận hàng tại cửa hàng khác với mô hình tích hợp sàn bên thứ ba, nơi người

bán không kiểm soát toàn bộ quá trình nhận đơn. Vì vậy, kết quả nghiên cứu giúp xác

định dữ liệu cần theo dõi, còn thời điểm một sàn xác nhận thay đổi phải được làm rõ qua

tài liệu kỹ thuật tích hợp của sàn đó.

### 1.2.4. Nghiên cứu về sai lệch tồn kho

Nicole DeHoratius và Ananth Raman (2008) phân tích gần 370.000 bản ghi ở 37 cửa

hàng của một nhà bán lẻ [5]. Trong mẫu nghiên cứu, khoảng 65% bản ghi có sai lệch.

4

<!-- pdf-page: 8 -->

Các tác giả chỉ ra mối liên hệ giữa độ chính xác của hồ sơ tồn kho với hoạt động kiểm

kê, mức độ phức tạp tại cửa hàng và cơ cấu phân phối. Tỷ lệ trên chỉ phản ánh tập dữ

liệu được khảo sát.

Khi số lượng trên sàn khác với số lượng trong kho, người vận hành cần xác định sai

lệch phát sinh ở đâu. Nếu kho thực tế còn tám chiếc nhưng sổ kho ghi mười, cửa hàng

phải kiểm kê và lập phiếu điều chỉnh. Nếu sổ kho đã ghi đúng nhưng sàn chưa cập nhật

lượng được phân bổ, hệ thống cần kiểm tra quá trình truyền dữ liệu. Do đó, thiết kế cần

tách lịch sử biến động kho khỏi lịch sử gửi dữ liệu. Nhân viên kho sử dụng lịch sử biến

động để giải thích số dư. Nhân viên vận hành kênh sử dụng lịch sử đồng bộ để xác định

lần cập nhật nào chưa được sàn xác nhận.

### 1.2.5. Nghiên cứu về tính nhất quán trong hệ phân tán

Peter Bailis và cộng sự (2014) nghiên cứu điều kiện để các thao tác độc lập vẫn bảo

toàn những ràng buộc phải luôn đúng, còn gọi là bất biến dữ liệu [6]. Nhóm tác giả phân

tích khả năng hợp nhất các trạng thái được tạo độc lập từ cùng một trạng thái ban đầu

và đánh giá phương pháp trên nguyên mẫu cơ sở dữ liệu.

Giả sử kho chỉ còn một chiếc áo và hai yêu cầu giữ hàng cùng đọc được số dư bằng

một. Từng yêu cầu đều có thể được chấp nhận nếu xét riêng, nhưng khi hợp nhất, tổng

số lượng đã giữ là hai. Ví dụ này cho thấy quyết định giữ hàng cần được phối hợp tại

nơi quản lý số dư hoặc dựa trên hạn ngạch đã cấp riêng cho từng kênh. Nghiên cứu đã cung cấp cách xác định những thao tác cần phối hợp chặt chẽ, nhưng việc áp dụng kết

quả đó cho các sàn còn phụ thuộc khả năng kiểm soát giao dịch và phiên bản dữ liệu

qua API.

### 1.2.6. Nhận xét và định hướng giải quyết

Các kết quả khảo sát cho thấy việc theo dõi một giao dịch qua nhiều kênh bắt đầu từ

khả năng nhận diện đúng sản phẩm và nơi phát sinh đơn. Khi khách đặt hàng trực tuyến rồi nhận tại quầy, báo cáo phải ghi nhận được cả hai điểm tiếp xúc mà vẫn chỉ tính một

đơn hàng. Để nhân viên tra cứu được giao dịch đó, nền tảng cần lưu mã biến thể ở từng

gian hàng, thời điểm cập nhật và quyền điều chỉnh kho tương ứng.

Khi có chênh lệch, câu hỏi đầu tiên là số lượng thực tế có khớp với sổ kho hay không.

Nếu hai số này đã khớp, người vận hành có thể tập trung kiểm tra việc phân bổ và truyền

dữ liệu lên từng sàn. Việc quyết định có đủ hàng cho một đơn mới cần được thực hiện

tại nơi quản lý số dư, trước khi công bố số lượng còn bán cho các kênh.

Trên cơ sở đó, nhóm xác định trọng tâm cốt lõi của đồ án là kết nối các quyết định này thành một quy trình có thể kiểm tra. Với một chênh lệch cụ thể, người vận hành cần

5

<!-- pdf-page: 9 -->

lần ngược từ số liệu hiển thị ở sàn tới liên kết biến thể, quy tắc phân bổ, giao dịch nguồn

và người hoặc tiến trình đã phát lệnh.

## 1.3. Nhiệm vụ đồ án

Từ những phân tích trên, nhóm xác định năm nhiệm vụ cho đồ án. Ba nhiệm vụ đầu

cung cấp cơ sở cho việc lựa chọn giải pháp. Hai nhiệm vụ còn lại cụ thể hóa giải pháp

thành thiết kế và kế hoạch triển khai.

• Nhiệm vụ 1: Khảo sát khả năng tích hợp của các sàn. Nhóm đối chiếu cùng một

quy trình bán hàng trên Shopee, TikTok Shop và Lazada để xác định dữ liệu có thể

trao đổi, quyền cần có và những thao tác còn phải kiểm tra trên từng sàn.

• Nhiệm vụ 2: Đề xuất cơ chế đồng bộ. Nhóm phân tích các trường hợp thông báo đến trùng, đến muộn, bị bỏ sót hoặc chứa dữ liệu xung đột. Kết quả cần đạt là quy

trình tiếp nhận, ghi biến động, cập nhật từng kênh và đối soát sau khi gửi.

• Nhiệm vụ 3: Xác định cơ chế kiểm soát truy cập. Nhóm phân biệt danh tính người

dùng, tư cách thành viên của cửa hàng và quyền sàn cấp cho ứng dụng. Từ đó, nhóm

xác định cách xác thực, cấp và thu hồi quyền theo từng gian hàng.

• Nhiệm vụ 4: Đặc tả yêu cầu và thiết kế hệ thống. Nhóm mô hình hóa nghiệp vụ,

so sánh các phương án kiến trúc và xác định trách nhiệm của từng thành phần.

• Nhiệm vụ 5: Lập kế hoạch cho giai đoạn tiếp theo. Nhóm sắp xếp công việc cho ba thành viên trong 15 tuần và xác định kết quả cần kiểm tra vào cuối mỗi tuần.

6

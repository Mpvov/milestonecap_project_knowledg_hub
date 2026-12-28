> Bản trích xuất chỉ đọc từ [HK261-DAGD1-320_2310856_2310979_2312658.pdf](../HK261-DAGD1-320_2310856_2310979_2312658.pdf) (trang PDF 133–138). Không phải SSOT — tài liệu sống nằm tại `docs/REQUIREMENTS.md` và `docs/ARCHITECTURE.md`. Sơ đồ/bảng đối chiếu trực tiếp PDF gốc.

<!-- pdf-page: 133 -->

# CHƯƠNG 4. KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN

## 4.1. Kết luận

Đề tài xuất phát từ khó khăn của cửa hàng khi cùng một sản phẩm được bán trên

nhiều kênh nhưng mỗi kênh lại sử dụng mã định danh, quy tắc đăng bán và quyền truy

cập riêng. Qua khảo sát Shopee, TikTok Shop và Lazada, nhóm đã xác định cách nhận

diện một biến thể, cách ghi nhận một thay đổi của đơn hàng và điều kiện để một người

dùng được phép cập nhật dữ liệu trên từng gian hàng.

Về dữ liệu, nhóm chọn SKU nội bộ làm điểm liên kết giữa sản phẩm của cửa hàng

và các bản đăng trên sàn. Mỗi liên kết xác định rõ gian hàng, bản đăng, biến thể và kho cung ứng. Cách tổ chức này cho phép cửa hàng duy trì thông tin dùng chung, đồng thời

giữ lại tiêu đề, giá bán và số lượng phân bổ riêng cho từng kênh.

Về đồng bộ, nhóm đề xuất cơ chế ba lớp để tách việc tiếp nhận thông báo, ghi nhận

biến động nghiệp vụ và gửi dữ liệu đến sàn. Điểm cần kiểm tra là tác động của từng thay

đổi lên số dư. Trong ví dụ tại Bảng 3.58, thông báo trùng không làm phát sinh thêm lần giữ hàng, còn thông báo hủy hợp lệ vẫn giải phóng đúng số lượng đã giữ. Việc đối soát

theo từng đích giúp xác định gian hàng nào chưa phản ánh đúng kết quả.

Về kiểm soát truy cập, nhóm phân biệt danh tính người dùng, vai trò thành viên trong

không gian làm việc và quyền mà sàn cấp cho ứng dụng. Phương án kết hợp Spring

Security với RBAC và ABAC cho phép kiểm tra đồng thời thao tác được yêu cầu và phạm vi tài nguyên ảnh hưởng, kể cả với tác vụ xử lý sau thời điểm người dùng gửi lệnh.

Kết quả của giai đoạn Đồ án chuyên ngành gồm 45 yêu cầu chức năng, 12 yêu cầu

phi chức năng, 49 đặc tả use case và phương án thiết kế cơ chế đồng bộ. Các tình huống và số liệu minh họa trong báo cáo mô tả kết quả mong đợi của thiết kế. Hiệu năng thực

tế, khả năng phục hồi khi gián đoạn và mức độ đáp ứng của từng API còn cần được kiểm chứng khi triển khai.

## 4.2. Hướng phát triển

a) Kế hoạch thực hiện Đồ án chuyên ngành

Trong giai đoạn Đồ án chuyên ngành, nhóm tập trung hoàn thiện đặc tả, thiết kế và

các tình huống kiểm chứng trước khi phát triển hệ thống. Bảng 4.1 trình bày phương án

phân công dự kiến trong 15 tuần. Trần Anh Hào phụ trách khảo sát kênh bán và mô hình

dữ liệu. Trần Phạm Minh Hiếu phụ trách kiến trúc và cơ chế đồng bộ. Nguyễn Miên Phú

phụ trách yêu cầu, xác thực và phân quyền. Các thành viên cùng rà soát kết quả vào cuối mỗi tuần.

130

<!-- pdf-page: 134 -->

Bảng 4.1. Kế hoạch thực hiện Đồ án chuyên ngành trong 15 tuần

Tuần Anh Hào Minh Hiếu Miên Phú Kết quả cần kiểm

tra

1 Khảo sát quy

Phân tích tình

Xác định tác

Thống nhất phạm vi

trình bán hàng

huống sai lệch

nhân và mục

và ba câu hỏi

đa kênh.

tồn kho.

tiêu sử dụng.

nghiên cứu.

2 Khảo sát API

Khảo sát API

Khảo sát quyền

Có danh sách tài

sản phẩm trên

đơn hàng trên

kết nối và API

liệu và nhóm API

Shopee.

TikTok Shop.

của Lazada.

cần đối chiếu trên

ba sàn.

3 Đối chiếu mã

So sánh

Đối chiếu quyền

Lập ma trận API,

sản phẩm và biến thể.

webhook và truy vấn thay đổi.

đọc, ghi và thời hạn cấp quyền.

dữ liệu và quyền theo từng sàn.

4 Xác định mô

Phân tích quan

Mô tả phạm vi

Theo dõi được một

hình sản phẩm gốc và SKU.

hệ giữa đơn, kho và gian

dữ liệu của từng cửa hàng.

SKU nội bộ qua ba bản đăng.

hàng.

5 So sánh cách lưu danh mục

Xác định quy tắc giữ hàng và

Đặc tả yêu cầu về danh mục và

Có quy tắc ánh xạ và ví dụ tính lượng

và thuộc tính.

phân bổ tồn kho.

sản phẩm.

có thể bán.

6 Phân tích giá và

Khảo sát hàng

So sánh các

Xác định nguồn dữ

nội dung riêng

đợi và cơ chế

phương án quản

liệu ưu tiên và tiêu

theo kênh.

tiếp nhận.

lý danh tính.

chí chọn giải pháp.

7 Mô tả vòng đời

Thiết kế sổ cái

Phân tích 2FA

Có luồng ghi kho

bản đăng và biến thể.

và giao dịch ghi Outbox.

và thu hồi phiên.

và điều kiện kết thúc phiên.

8 Xác định các trường cần đối

Thiết kế cách gộp lệnh và đọc

Lập ma trận quyền theo vai

Rà soát được dữ liệu gửi đi và quyền

soát.

trạng thái mới.

trò và gian hàng.

trên từng đích.

131

<!-- pdf-page: 135 -->

Tuần Anh Hào Minh Hiếu Miên Phú Kết quả cần kiểm

tra

9 Đối chiếu hạn

Thiết kế hàng

Mô tả việc cấp

Có quy tắc xử lý

mức API từng

đợi theo kênh và

lại quyền cho

khi hết lượt gọi

sàn.

giới hạn tốc độ.

gian hàng.

hoặc hết hạn token.

10 Phân loại lỗi dữ

Thiết kế thử lại

Đặc tả luồng

Phân biệt được lỗi

liệu và lỗi ánh

và đối soát sau

thay thế và

có thể thử lại và lỗi

xạ.

gián đoạn.

ngoại lệ.

cần can thiệp.

11 Rà soát thực thể

Dựng sơ đồ ngữ

Rà soát yêu cầu

Đối chiếu trách

và khóa liên

cảnh và sơ đồ

chức năng và

nhiệm từng thành

kết.

container.

phi chức năng.

phần với yêu cầu.

12 Hoàn thiện mô

Mô tả luồng xử

Đối chiếu use

Truy vết được một

hình dữ liệu

lý xuyên suốt ba

case với tác

yêu cầu từ tác nhân

logic.

lớp.

nhân và quyền.

đến dữ liệu và kết

quả.

13 Chuẩn bị dữ

Mô phỏng thông

Xây dựng tình

Có bộ tình huống

liệu mẫu cho

báo đến trùng,

huống truy cập

kèm số dư và quyết

SKU và kho.

đến trễ hoặc bị

sai phạm vi.

định truy cập dự

mất.

kiến.

14 Kiểm tra lại

Rà soát luồng

Kiểm tra độ bao

Ghi nhận sai khác

quy tắc ánh xạ

phục hồi và tiêu

phủ của đặc tả

còn lại và nội dung

và tài liệu API.

chí đánh giá.

và các giới hạn.

cần kiểm chứng khi triển khai.

15 Hoàn chỉnh

Tổng hợp thiết

Chuẩn hóa báo

Hoàn tất báo cáo,

phần dữ liệu và tài liệu tham

kế và chuẩn bị phần trình bày.

cáo và rà soát câu hỏi phản

bài trình bày và kế hoạch kiểm chứng

khảo.

biện.

tiếp theo.

132

<!-- pdf-page: 136 -->

b) Kiểm chứng thiết kế và mở rộng hệ thống

Sang giai đoạn Đồ án tốt nghiệp, nhóm dự kiến triển khai trước một quy trình bán

hàng trên hai gian hàng dùng chung một kho. Sau khi kết nối gian hàng, liên kết SKU

và phân bổ số lượng, nhóm sẽ tạo đơn trên một kênh rồi đối chiếu số dư trong sổ kho

với lượng còn bán trên từng kênh. Bảng 3.58 là cơ sở xây dựng các trường hợp kiểm thử

khi nhận thông báo trùng, nhận thông báo đến muộn và hủy đơn.

Để kiểm tra khả năng phục hồi, nhóm sẽ cho tiến trình dừng ngay sau khi ghi biến

động kho nhưng trước khi gửi yêu cầu đến sàn. Khi tiến trình chạy lại, yêu cầu còn chờ

phải được chuyển tiếp và sổ kho chỉ ghi nhận một lần giữ hàng. Với trường hợp sàn đã

tạo bản đăng nhưng phản hồi bị mất, nhóm sẽ kiểm tra xem hệ thống có tìm lại được

bản đăng theo mã tham chiếu hay không.

Đối với phân quyền, nhóm sẽ thử thu hồi quyền của một nhân viên tại gian hàng A

trong lúc lệnh cập nhật còn chờ. Kết quả cần đạt là lệnh chưa gửi đến A bị chặn, nhật

ký nêu rõ lý do và nhân viên vẫn thực hiện được những thao tác được cấp phép tại gian

hàng B.

Nhóm cũng sẽ kiểm chứng bốn vấn đề đã nêu tại mục 2.2.6. Với dữ liệu nội bộ,

nhóm đo thời gian lọc theo nhiều thuộc tính, chi phí cập nhật cây danh mục và độ trễ

khi tính lại tồn kho của các gói bán chung một SKU. Với dữ liệu từ sàn, nhóm đối chiếu

mã biến thể trước và sau khi đổi phân loại, kiểm tra thông tin phiên bản phục vụ xử lý xung đột và theo dõi các thay đổi về danh mục, thuộc tính bắt buộc.

Khi luồng cơ bản đáp ứng các điều kiện kiểm tra, nhóm sẽ mở rộng sang các sàn còn

lại, website riêng và điểm bán tại quầy. Các chỉ số cần theo dõi gồm thời gian xác nhận

webhook, thời gian từ khi ghi biến động đến khi sàn phản ánh đúng số lượng, số lần thử lại và số chênh lệch còn tồn tại sau đối soát. Kết quả đo sẽ giúp nhóm điều chỉnh chu kỳ

đọc, cách gộp yêu cầu và mức xử lý đồng thời của từng kênh.

133

<!-- pdf-page: 137 -->

# TÀI LIỆU THAM KHẢO

[1] Nguyễn Lê Xuân Doanh (2019). How does channel integration quality enrich

customer experiences with omnichannel retailers? An examination of mediating

and moderating mechanisms. Luận văn thạc sĩ, Trường Đại học Kinh tế Thành

phố Hồ Chí Minh.

[2] Haravan. Tạo đơn hàng từ nhiều kênh bán lẻ tại Haravan. Haravan Help, truy

cập ngày 01/12/2026.

[3] Sapo. Quản lý Danh sách sản phẩm Vận hành bởi Shopee trên Sapo Omni.

Trung tâm trợ giúp Sapo, truy cập ngày 01/12/2026.

[4] S. Gallino và A. Moreno (2014). Integration of Online and Offline Channels in

Retail: The Impact of Sharing Reliable Inventory Availability Information.

Management Science, 60(6), tr. 1434–1451. DOI 10.1287/mnsc.2014.1951.

[5] N. DeHoratius và A. Raman (2008). Inventory Record Inaccuracy: An Empirical

Analysis. Management Science, 54(4), tr. 627–641. DOI 10.1287/mnsc.1070.0789.

[6] P. Bailis, A. Fekete, M. J. Franklin, A. Ghodsi, J. M. Hellerstein và I. Stoica

(2014). Coordination Avoidance in Database Systems. Proceedings of the VLDB

Endowment, 8(3), tr. 185–196. DOI 10.14778/2735508.2735509.

[7] DAMA International (2017). DAMA-DMBOK: Data Management Body of

Knowledge (2nd Edition). Technics Publications, chương 2 (mục 2.5.10 Different

Types of Data) và chương Reference and Master Data Management (Golden

Record và bốn phong cách kiến trúc MDM).

[8] GS1. GS1 General Specifications và GTIN Management Standard. Quy chuẩn

mã định danh thương phẩm toàn cầu GTIN (8, 12, 13, 14 chữ số), ký hiệu mã vạch 1D và 2D và nguyên tắc không tái sử dụng mã, truy cập ngày 20/11/2026.

[9] Shopee Open Platform. Product API v2: v2.product.init_tier_variation. Tài liệu

cấu trúc tier_variation (tối đa 2 tầng phân loại), model_id và ràng buộc model_sku, truy cập ngày 20/11/2026.

[10] TikTok Shop Partner Center. Product API: Create Product. Tài liệu về

sales_attributes (tối đa 3 loại), giới hạn 100 SKU trên một sản phẩm tại khu vực

Đông Nam Á và ràng buộc seller_sku, truy cập ngày 20/11/2026.

[11] Lazada Open Platform. GetCategoryAttributes và CreateProduct. Tài liệu đường

dẫn /category/attributes/get và /product/create về Attributes, saleProp, SellerSku

và mã lỗi kiểm định lược đồ (4126, 4143, 4144), truy cập ngày 20/11/2026.

134

<!-- pdf-page: 138 -->

[12] B. Karwin (2010). SQL Antipatterns: Avoiding the Pitfalls of Database

Programming. The Pragmatic Bookshelf, chương Naive Trees (Adjacency List,

Closure Table, Path Enumeration) và chương Entity-Attribute-Value.

[13] PostgreSQL Global Development Group. ltree. PostgreSQL Documentation, kiểu

dữ liệu chuỗi nhãn phân cấp, toán tử chứa <@ và chỉ mục GiST, truy cập ngày

21/11/2026.

[14] Saleor. Product Types và Attributes. Saleor Documentation, phân tách Product

Attributes và Variant Attributes (Variant Selection), truy cập ngày 25/11/2026.

[15] PostgreSQL Global Development Group. JSON Types. PostgreSQL

Documentation, kiểu lưu trữ jsonb và chỉ mục GIN (jsonb_ops, jsonb_path_ops),

truy cập ngày 21/11/2026.

[16] Akeneo. What is a Family. Akeneo PIM Documentation, khái niệm Family,

Product Model, Variant và chỉ số độ đầy đủ Completeness theo kênh, truy cập

ngày 29/11/2026.

[17] Shopify. Inventory Management Apps. Shopify Developer Documentation, mô

hình tách ProductVariant, InventoryItem, InventoryLevel và các trạng thái tồn

kho theo địa điểm, truy cập ngày 29/11/2026.

[18] MedusaJS. Product Module và Inventory Module. Medusa v2 Documentation,

kiến trúc cô lập theo mô-đun (Module-isolated), truy cập ngày 25/11/2026.

[19] C. Richardson. Microservices Pattern: Database per Service. Microservices.io,

truy cập ngày 25/11/2026.

[20] PostgreSQL Global Development Group. Constraints. PostgreSQL

Documentation, ràng buộc duy nhất (UNIQUE), khóa chính, khóa ngoại và ràng buộc kiểm tra (CHECK), truy cập ngày 21/11/2026.

[21] PostgreSQL Global Development Group. Table Partitioning. PostgreSQL

Documentation, phân vùng bảng khai báo theo miền thời gian và quy tắc khóa

duy nhất trên bảng phân vùng, truy cập ngày 21/11/2026.

135

import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

wb = openpyxl.Workbook()
# remove default sheet
wb.remove(wb.active)

# Color Palette (Modern Executive / Tech Navy & Slate)
PRIMARY_COLOR = "1E3A8A"      # Dark Navy Blue
SECONDARY_COLOR = "3B82F6"    # Royal Blue
ACCENT_COLOR = "0D9488"       # Teal
HEADER_FILL = PatternFill(start_color=PRIMARY_COLOR, end_color=PRIMARY_COLOR, fill_type="solid")
HEADER_FONT = Font(name="Segoe UI", size=11, bold=True, color="FFFFFF")

SUBHEADER_FILL = PatternFill(start_color="E2E8F0", end_color="E2E8F0", fill_type="solid")
SUBHEADER_FONT = Font(name="Segoe UI", size=10, bold=True, color="1E293B")

REGULAR_FONT = Font(name="Segoe UI", size=10, color="0F172A")
BOLD_FONT = Font(name="Segoe UI", size=10, bold=True, color="0F172A")
TITLE_FONT = Font(name="Segoe UI", size=16, bold=True, color="1E3A8A")
SUBTITLE_FONT = Font(name="Segoe UI", size=11, italic=True, color="475569")

THIN_BORDER = Border(
    left=Side(style='thin', color='CBD5E1'),
    right=Side(style='thin', color='CBD5E1'),
    top=Side(style='thin', color='CBD5E1'),
    bottom=Side(style='thin', color='CBD5E1')
)

def style_header_row(ws, row_num, col_count):
    for col in range(1, col_count + 1):
        cell = ws.cell(row=row_num, column=col)
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = THIN_BORDER
    ws.row_dimensions[row_num].height = 28

def auto_fit_columns(ws, max_len_dict=None):
    ws.views.sheetView[0].showGridLines = True
    for col in ws.columns:
        col_letter = get_column_letter(col[0].column)
        max_len = 0
        for cell in col:
            val_str = str(cell.value or '')
            if '\n' in val_str:
                lines = val_str.split('\n')
                max_len = max(max_len, max(len(l) for l in lines))
            else:
                max_len = max(max_len, len(val_str))
        if max_len_dict and col_letter in max_len_dict:
            ws.column_dimensions[col_letter].width = max_len_dict[col_letter]
        else:
            ws.column_dimensions[col_letter].width = min(max(max_len + 4, 12), 50)

# ==========================================
# 1. TAB 0: TỔNG QUAN & THÀNH VIÊN (00_Overview)
# ==========================================
ws0 = wb.create_sheet(title="00_Project_Overview")
ws0.append(["DỰ ÁN: OMNICHANNEL - NỀN TẢNG QUẢN LÝ OMNICHANNEL & ĐỒNG BỘ DỮ LIỆU SÀN TMĐT"])
ws0.append(["Đồ án Cử nhân / Kỹ sư - Mô hình Agile Scrum (Nhóm 3 thành viên)"])
ws0.append([])

ws0.cell(row=1, column=1).font = TITLE_FONT
ws0.cell(row=2, column=1).font = SUBTITLE_FONT

# Team Table
ws0.append(["DANH SÁCH THÀNH VIÊN & PHÂN CÔNG VAI TRÒ CHÍNH"])
ws0.cell(row=4, column=1).font = Font(name="Segoe UI", size=12, bold=True, color="0F172A")
headers_team = ["STT", "Họ & Tên", "MSSV", "Vai trò Agile", "Trách nhiệm chính (Phạm vi công việc)", "Kênh liên lạc"]
ws0.append(headers_team)
style_header_row(ws0, 5, len(headers_team))

team_data = [
    [1, "Bạn (User)", "...", "Data Lead & Sync Engine Architect", "Data Modeling (PostgreSQL), Message Queue, Sync Engine (Retry, Idempotency, Rate Limit), Reconciliation, Import/Export Batch, BI Reporting", "Discord / Zalo / Email"],
    [2, "Thành viên 2", "...", "Fullstack Dev A (Marketplace Lead)", "Tích hợp Open API Shopee & TikTok Shop (OAuth 2.0, Webhooks), Data Transformer/Adapter, Màn hình kết nối gian hàng & Mapping Category/Attribute", "Discord / Zalo / Email"],
    [3, "Thành viên 3", "...", "Fullstack Dev B (Core Product Lead)", "Quản lý Workspace, Phân quyền RBAC, Quản lý Master Data (Category/Brand), Quản lý Sản phẩm & Ma trận SKU, Form UI/UX, Notification Center", "Discord / Zalo / Email"]
]
for row in team_data:
    ws0.append(row)
    r = ws0.max_row
    for c in range(1, len(headers_team) + 1):
        cell = ws0.cell(row=r, column=c)
        cell.font = REGULAR_FONT
        cell.border = THIN_BORDER
        if c in [1, 3]:
            cell.alignment = Alignment(horizontal="center", vertical="center")
        elif c in [4, 6]:
            cell.alignment = Alignment(horizontal="left", vertical="center")
        else:
            cell.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)

ws0.append([])
ws0.append(["QUY ƯỚC QUẢN LÝ DỰ ÁN & ĐỊNH NGHĨA HOÀN THÀNH (DEFINITION OF DONE - DoD)"])
ws0.cell(row=ws0.max_row, column=1).font = Font(name="Segoe UI", size=12, bold=True, color="0F172A")
dod_headers = ["Hạng mục", "Tiêu chuẩn bắt buộc trước khi chuyển sang 'Done'", "Ghi chú"]
ws0.append(dod_headers)
style_header_row(ws0, ws0.max_row, len(dod_headers))

dod_data = [
    ["Coding Standard & PR", "Mỗi feature làm trên 1 branch riêng (feature/ten-task), tạo Pull Request và phải có ít nhất 1 thành viên khác approve mới được merge.", "Không commit trực tiếp vào branch main/develop"],
    ["Unit/Integration Test", "Tính năng Sync và API sàn bắt buộc có test case chạy pass trên môi trường Sandbox/Mock trước khi tích hợp thực tế.", "Đặc biệt là xử lý lỗi 429, timeout, token expire"],
    ["Database Migration", "Bất kỳ thay đổi schema nào đều phải tạo migration script và đồng bộ lên repository, không chỉnh sửa chay trực tiếp trên database chung.", "Áp dụng cho PostgreSQL / Prisma / TypeORM / Alembic"],
    ["Tài liệu & Log", "Mỗi API mới tạo cần cập nhật tài liệu Swagger/Postman; các hàm xử lý đồng bộ phải ghi kèm log correlation_id để debug.", "Hỗ trợ tra cứu lỗi theo mã tham chiếu"]
]
for row in dod_data:
    ws0.append(row)
    r = ws0.max_row
    for c in range(1, len(dod_headers) + 1):
        cell = ws0.cell(row=r, column=c)
        cell.font = REGULAR_FONT
        cell.border = THIN_BORDER
        cell.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)

auto_fit_columns(ws0, {"A": 8, "B": 25, "C": 15, "D": 32, "E": 55, "F": 25})

# ==========================================
# 2. TAB 1: PRODUCT BACKLOG & SPRINT TRACKING (01_Backlog_Sprint)
# ==========================================
ws1 = wb.create_sheet(title="01_Product_Backlog")
headers_backlog = [
    "Task ID", "Epic / Module", "User Story / Tính năng", "Nội dung kỹ thuật cụ thể (Tasks)",
    "MoSCoW", "Sprint", "Assignee", "Est (h)", "Trạng thái", "PR Link / Ticket", "DoD Check", "Ghi chú & Rủi ro"
]
ws1.append(headers_backlog)
style_header_row(ws1, 1, len(headers_backlog))

sample_tasks = [
    ["TASK-001", "Architecture & Setup", "Khởi tạo môi trường phát triển & DB", "Cấu hình Docker compose (Postgres, Redis, App), setup repo, linter", "Must have", "Sprint 0", "Data Lead", 8, "Done", "#1", "Yes", "Hoàn thành môi trường chuẩn"],
    ["TASK-002", "Marketplace API", "Nghiên cứu & Sandbox Open API Sàn", "Đăng ký Partner App Shopee & TikTok, test sandbox API category/product", "Must have", "Sprint 0", "Fullstack A", 12, "Done", "#2", "Yes", "Đã có credentials sandbox"],
    ["TASK-003", "UI/UX & FE Boilerplate", "Khởi tạo Design System & Layout chính", "Setup React/Next.js hoặc Vue, TailwindCSS, sidebar navigation, layout", "Must have", "Sprint 0", "Fullstack B", 10, "Done", "#3", "Yes", "Layout chuẩn responsive"],
    ["TASK-004", "Data Modeling", "Thiết kế ERD Database chi tiết", "Thiết kế bảng Master data, Sản phẩm, Biến thể SPU-SKU, Workspace, Listing", "Must have", "Sprint 0", "Data Lead", 12, "Done", "#4", "Yes", "Đã chốt mô hình EAV/JSONB cho attribute"],
    ["TASK-005", "Auth & RBAC", "Đăng nhập, đăng ký và phân quyền Workspace", "JWT auth, Refresh token, phân quyền (Owner, Admin, Operator, Viewer)", "Must have", "Sprint 1", "Fullstack B", 14, "In Progress", "#5", "No", "Đang làm màn hình mời thành viên"],
    ["TASK-006", "Marketplace Integration", "Xây dựng luồng OAuth 2.0 Shopee & TikTok", "Redirect OAuth, callback nhận auth code, exchange access/refresh token, cron tự refresh", "Must have", "Sprint 1", "Fullstack A", 16, "In Progress", "#6", "No", "Cần test luồng token expire"],
    ["TASK-007", "Master Data", "Quản lý Category & Brand nội bộ", "CRUD Category tree (cha-con), CRUD Brand, upload logo, tìm kiếm/lọc", "Must have", "Sprint 1", "Fullstack B", 12, "To Do", "", "No", ""],
    ["TASK-008", "Data Sync Engine", "Cấu trúc Schema Log đồng bộ & Correlation ID", "Tạo bảng sync_logs, audit_logs, middleware sinh correlation_id cho mỗi request/job", "Must have", "Sprint 1", "Data Lead", 10, "To Do", "", "No", "Phục vụ truy vết lỗi sàn"],
    ["TASK-009", "Product Management", "Mô hình hóa Sản phẩm & Ma trận biến thể SKU", "Logic sinh tổ hợp Cartesian Product cho các thuộc tính (Size, Color -> SKU)", "Must have", "Sprint 2", "Data Lead", 14, "To Do", "", "No", "Hỗ trợ gán barcode & giá riêng từng SKU"],
    ["TASK-010", "Product Management", "UI Form tạo/chỉnh sửa sản phẩm nâng cao", "Form nhập thông tin cơ bản, upload nhiều ảnh, bảng biến thể inline editing", "Must have", "Sprint 2", "Fullstack B", 18, "To Do", "", "No", "Form phức tạp nhiều validation"],
    ["TASK-011", "Marketplace Integration", "Sync Danh mục & Thuộc tính từ sàn về local", "API kéo toàn bộ category tree & attributes của Shopee/TikTok về DB", "Must have", "Sprint 2", "Fullstack A", 16, "To Do", "", "No", "Dữ liệu sàn khá lớn, cần phân trang"],
    ["TASK-012", "Marketplace Integration", "Giao diện Mapping Category & Attribute", "UI cho phép user chọn category sàn tương ứng với category nội bộ và map thuộc tính", "Must have", "Sprint 2", "Fullstack A", 14, "To Do", "", "No", "Quyết định tính tương thích listing"],
    ["TASK-013", "Sync Engine Core", "Xây dựng Message Queue & Worker với Redis", "Cấu hình BullMQ/RabbitMQ: Queue sản phẩm, Queue tồn kho, Queue giá", "Must have", "Sprint 3", "Data Lead", 16, "To Do", "", "No", "Cần tách queue ưu tiên cao cho tồn kho"],
    ["TASK-014", "Sync Engine Core", "Cơ chế Exponential Backoff & Idempotency Key", "Tự động retry khi sàn lỗi tạm thời, sinh key chống gọi trùng lặp", "Must have", "Sprint 3", "Data Lead", 14, "To Do", "", "No", "Rất quan trọng cho báo cáo đề tài"],
    ["TASK-015", "Marketplace Integration", "Adapter chuyển đổi dữ liệu và Đăng bài (Listing)", "Format dữ liệu nội bộ sang payload chuẩn của Shopee API & TikTok Shop API", "Must have", "Sprint 3", "Fullstack A", 18, "To Do", "", "No", "Xử lý lỗi validate sàn trả về"],
    ["TASK-016", "Inventory Sync", "Đồng bộ Tồn kho tự động lên nhiều sàn", "Bắt sự kiện đổi tồn kho -> gửi job cập nhật tồn lên các shop đã liên kết", "Must have", "Sprint 3", "Fullstack B", 12, "To Do", "", "No", "Tích hợp tồn kho an toàn (buffer stock)"],
    ["TASK-017", "Webhook & Polling", "Xây dựng Webhook Endpoint nhận event từ sàn", "Nhận thông báo khi có đơn hàng mới (trừ tồn) hoặc listing được duyệt/khóa", "Must have", "Sprint 4", "Fullstack A", 16, "To Do", "", "No", "Verify HMAC signature của sàn"],
    ["TASK-018", "Data Reconciliation", "Job Đối soát dữ liệu (Reconciliation Engine)", "Job quét định kỳ so sánh tồn kho/giá nội bộ vs sàn, phát hiện sai lệch", "Must have", "Sprint 4", "Data Lead", 16, "To Do", "", "No", "Cảnh báo lệch tồn để tránh overselling"],
    ["TASK-019", "Batch Processing", "Import / Export Sản phẩm hàng loạt (Excel/CSV)", "Worker xử lý file lớn, validate cấu trúc, preview lỗi và xuất file lỗi", "Must have", "Sprint 4", "Data Lead", 14, "To Do", "", "No", "Phục vụ onboarding dữ liệu nhanh"],
    ["TASK-020", "Sync Log & Error UI", "UI Trung tâm xử lý lỗi đồng bộ & Retry thủ công", "Màn hình liệt kê log, phân loại nhóm lỗi, hướng dẫn khắc phục và nút Retry", "Must have", "Sprint 4", "Fullstack B", 12, "To Do", "", "No", "Người dùng dễ xử lý khi bị sàn reject"],
    ["TASK-021", "Analytics & Reporting", "Dashboard Tổng quan & Báo cáo tỷ lệ Sync", "Query tổng hợp: Tỷ lệ sync thành công, top SKU lỗi, doanh thu/đơn theo shop", "Must have", "Sprint 5", "Data Lead", 14, "To Do", "", "No", "Tối ưu aggregate query / view"],
    ["TASK-022", "Reliability Evaluation", "Stress Testing & Đánh giá độ tin cậy hệ thống", "Mô phỏng ngắt mạng, sàn trả về 429/500, đo thời gian hồi phục và tính nhất quán", "Must have", "Sprint 5", "Data Lead", 12, "To Do", "", "No", "Số liệu trọng tâm cho cuốn luận văn"],
    ["TASK-023", "Demo & Presentation", "Chuẩn bị Kịch bản Demo & Slide bảo vệ đồ án", "Kịch bản end-to-end: Kết nối shop -> Tạo SP -> Listing lên Shopee/TikTok -> Bán hàng -> Trừ tồn kho đồng bộ", "Must have", "Sprint 5", "Cả 3 thành viên", 16, "To Do", "", "No", "Quay video dự phòng"]
]

for row in sample_tasks:
    ws1.append(row)
    r = ws1.max_row
    for c in range(1, len(headers_backlog) + 1):
        cell = ws1.cell(row=r, column=c)
        cell.font = REGULAR_FONT
        cell.border = THIN_BORDER
        if c in [1, 5, 6, 8, 9, 11]:
            cell.alignment = Alignment(horizontal="center", vertical="center")
        else:
            cell.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)

auto_fit_columns(ws1, {"A": 12, "B": 22, "C": 30, "D": 45, "E": 12, "F": 12, "G": 16, "H": 10, "I": 14, "J": 14, "K": 12, "L": 30})

# ==========================================
# 3. TAB 2: MARKETPLACE API TRACKER (02_Marketplace_API)
# ==========================================
ws2 = wb.create_sheet(title="02_Marketplace_API_Tracker")
headers_api = [
    "Sàn TMĐT", "Nhóm API", "Tên API / Nghiệp vụ", "Endpoint (Sandbox / Production)",
    "HTTP Method", "Cơ chế Xác thực (Auth)", "Rate Limit Quota", "Trạng thái Test", "Người phụ trách", "Tài liệu kỹ thuật / Link Docs", "Ghi chú xử lý lỗi"
]
ws2.append(headers_api)
style_header_row(ws2, 1, len(headers_api))

api_data = [
    ["Shopee", "Auth", "Get Access Token via Code", "/api/v2/auth/token/get", "POST", "Partner ID + HMAC-SHA256", "Chung theo app", "Pass", "Fullstack A", "open.shopee.com/documents", "Lưu expire_in để hẹn giờ refresh"],
    ["Shopee", "Auth", "Refresh Access Token", "/api/v2/auth/access_token/get", "POST", "Partner ID + Refresh Token", "Chung theo app", "Pass", "Fullstack A", "open.shopee.com/documents", "Tự động gọi trước khi hết hạn 2 tiếng"],
    ["Shopee", "Category", "Get Category List", "/api/v2/product/get_category", "GET", "Access Token + Shop ID", "100 req/min", "Pass", "Fullstack A", "open.shopee.com/documents", "Kéo về lưu DB để làm cây danh mục"],
    ["Shopee", "Attribute", "Get Attributes by Category", "/api/v2/product/get_attributes", "GET", "Access Token + Shop ID", "100 req/min", "Pass", "Fullstack A", "open.shopee.com/documents", "Chỉ gọi cho leaf category"],
    ["Shopee", "Product", "Add Item (Tạo Listing)", "/api/v2/product/add_item", "POST", "Access Token + Shop ID", "50 req/min", "In Progress", "Fullstack A", "open.shopee.com/documents", "Yêu cầu validate chặt hình ảnh & attributes"],
    ["Shopee", "Product", "Init Tier Variation (Biến thể)", "/api/v2/product/init_tier_variation", "POST", "Access Token + Shop ID", "50 req/min", "To Do", "Fullstack A", "open.shopee.com/documents", "Dùng cho sản phẩm có 2 cấp phân loại (Màu, Size)"],
    ["Shopee", "Inventory", "Update Stock", "/api/v2/product/update_stock", "POST", "Access Token + Shop ID", "200 req/min", "To Do", "Fullstack A / Data", "open.shopee.com/documents", "Ưu tiên cao nhất trong Message Queue"],
    ["Shopee", "Price", "Update Price", "/api/v2/product/update_price", "POST", "Access Token + Shop ID", "100 req/min", "To Do", "Fullstack A", "open.shopee.com/documents", "Cần kiểm tra cảnh báo trượt giá bất thường"],
    ["Shopee", "Webhook", "Receive Push Events", "Endpoint của Omnichannel (/webhook/shopee)", "POST", "Authorization Header / Signature", "Realtime", "To Do", "Fullstack A", "open.shopee.com/documents", "Event đơn hàng mới, thay đổi duyệt sản phẩm"],
    ["TikTok Shop", "Auth", "Get Access Token", "/api/v2/token/get", "GET", "App Key + App Secret", "Chung theo app", "Pass", "Fullstack A", "partner.tiktokshop.com/doc", "Thời hạn token thường ngắn, chú ý refresh"],
    ["TikTok Shop", "Category", "Get Categories", "/api/products/categories", "GET", "Access Token + Cipher", "10 req/s", "Pass", "Fullstack A", "partner.tiktokshop.com/doc", "Cấu trúc danh mục dạng cây"],
    ["TikTok Shop", "Product", "Create Product Listing", "/api/products", "POST", "Access Token + Cipher", "5 req/s", "To Do", "Fullstack A", "partner.tiktokshop.com/doc", "Yêu cầu size chart, warranty, package dimensions"],
    ["TikTok Shop", "Inventory", "Update Inventory", "/api/products/stocks", "PUT", "Access Token + Cipher", "20 req/s", "To Do", "Fullstack A / Data", "partner.tiktokshop.com/doc", "Cập nhật theo SKU ID của TikTok"],
    ["TikTok Shop", "Webhook", "Order / Product Notification", "Endpoint của Omnichannel (/webhook/tiktok)", "POST", "X-TTS-Signature", "Realtime", "To Do", "Fullstack A", "partner.tiktokshop.com/doc", "Xử lý event trừ tồn khi có đơn TikTok"]
]

for row in api_data:
    ws2.append(row)
    r = ws2.max_row
    for c in range(1, len(headers_api) + 1):
        cell = ws2.cell(row=r, column=c)
        cell.font = REGULAR_FONT
        cell.border = THIN_BORDER
        if c in [1, 5, 7, 8, 9]:
            cell.alignment = Alignment(horizontal="center", vertical="center")
        else:
            cell.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)

auto_fit_columns(ws2, {"A": 14, "B": 15, "C": 28, "D": 35, "E": 12, "F": 25, "G": 18, "H": 14, "I": 16, "J": 30, "K": 35})

# ==========================================
# 4. TAB 3: DATA MAPPING DICTIONARY (03_Data_Mapping)
# ==========================================
ws3 = wb.create_sheet(title="03_Data_Mapping_Dictionary")
headers_map = [
    "Thực thể (Entity)", "Trường Dữ liệu Nội bộ (Internal Field)", "Kiểu dữ liệu & Ràng buộc",
    "Trường Shopee Tương ứng", "Kiểu & Giới hạn Shopee", "Trường TikTok Shop Tương ứng", "Kiểu & Giới hạn TikTok",
    "Quy tắc Chuyển đổi / Logic Chuẩn hóa", "Người thiết kế", "Trạng thái Hoàn thiện"
]
ws3.append(headers_map)
style_header_row(ws3, 1, len(headers_map))

map_data = [
    ["Product", "product_name", "VARCHAR(255), Not Null", "item_name", "String (10 - 120 ký tự)", "title", "String (1 - 255 ký tự)", "Tự động cắt hoặc cảnh báo nếu tiêu đề dài hơn 120 ký tự khi đẩy sang Shopee", "Data Lead", "Done"],
    ["Product", "description_html", "TEXT, Rich text", "description", "Text thuần hoặc BBCode theo category", "description", "HTML format", "Tách text thuần cho Shopee nếu category không hỗ trợ HTML; giữ HTML cho TikTok", "Data Lead", "Done"],
    ["Product", "category_id", "BIGINT, Foreign Key nội bộ", "category_id", "Integer (Shopee category tree)", "category_id", "String (TikTok category tree)", "Tra cứu qua bảng trung gian category_mappings (nội bộ -> sàn)", "Data Lead", "Done"],
    ["Product", "brand_id", "BIGINT, Nullable", "brand_id", "Integer (Shopee brand ID)", "brand_id", "String (TikTok brand ID)", "Nếu không có brand map thì gửi 'NoBrand' (id = 0)", "Data Lead", "Done"],
    ["Product", "images", "JSONB Array URLs (min 1, max 9)", "image_list", "Array string URLs, 1:1 ratio, min 500px", "images", "Array URLs, max 9 ảnh, max 5MB", "Validate độ phân giải và dung lượng trước khi đẩy vào queue", "Data Lead", "Done"],
    ["SKU", "sku_code", "VARCHAR(64), Unique", "seller_sku", "String (max 100)", "seller_sku", "String (max 50)", "Khóa chính nghiệp vụ để liên kết và đối soát giữa các hệ thống", "Data Lead", "Done"],
    ["SKU", "price", "DECIMAL(12,2), Not Null", "original_price", "Float, Không nhỏ hơn giá tối thiểu", "original_price", "Float", "Áp dụng công thức tính giá theo kênh (cộng phí sàn hoặc % lợi nhuận)", "Data Lead", "In Progress"],
    ["SKU", "stock_available", "INTEGER, >= 0", "normal_stock", "Integer", "available_stock", "Integer", "Số lượng tồn đẩy lên sàn = stock_available - buffer_stock (tồn kho an toàn)", "Data Lead", "In Progress"],
    ["SKU", "weight_gram", "INTEGER (gram)", "weight", "Float (kg)", "package_weight", "Float (kg)", "Quy đổi: kg = weight_gram / 1000", "Data Lead", "Done"],
    ["SKU", "dimensions (L, W, H)", "JSONB (cm)", "package_dimensions", "Object (length, width, height) cm", "package_dimensions", "Object (length, width, height) cm", "Lưu chuẩn theo đơn vị centimet (cm)", "Data Lead", "Done"],
    ["Attribute", "attributes_values", "JSONB Key-Value dynamic", "attribute_list", "Array {attribute_id, value_id}", "product_attributes", "Array {attribute_id, values}", "Dựa trên bảng attribute_mappings để chuyển đổi ID thuộc tính và giá trị enum", "Data Lead", "In Progress"]
]

for row in map_data:
    ws3.append(row)
    r = ws3.max_row
    for c in range(1, len(headers_map) + 1):
        cell = ws3.cell(row=r, column=c)
        cell.font = REGULAR_FONT
        cell.border = THIN_BORDER
        if c in [1, 9, 10]:
            cell.alignment = Alignment(horizontal="center", vertical="center")
        else:
            cell.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)

auto_fit_columns(ws3, {"A": 12, "B": 22, "C": 22, "D": 18, "E": 25, "F": 18, "G": 25, "H": 40, "I": 14, "J": 14})

# ==========================================
# 5. TAB 4: BUG & ISSUE TRACKER (04_Bug_Tracker)
# ==========================================
ws4 = wb.create_sheet(title="04_Bug_Issue_Tracker")
headers_bug = [
    "Mã Lỗi (ID)", "Ngày phát hiện", "Module / Tính năng", "Mức độ (Severity)",
    "Correlation ID / Request ID", "Kênh / Đối tượng", "Mô tả lỗi & Mã lỗi sàn",
    "Nguyên nhân gốc rễ (Root Cause)", "Người xử lý", "Trạng thái", "Giải pháp & Bài học rút ra"
]
ws4.append(headers_bug)
style_header_row(ws4, 1, len(headers_bug))

sample_bugs = [
    ["BUG-001", "2026-10-01", "Marketplace Auth", "Critical", "CORR-88912-AUTH", "Shopee", "Lỗi 403 Invalid Signature khi gọi refresh token", "Công thức hash HMAC-SHA256 thiếu tham số timestamp trong chuỗi base string", "Fullstack A", "Fixed", "Chuẩn hóa hàm ký chữ ký số dùng chung cho mọi request Shopee"],
    ["BUG-002", "2026-10-15", "Listing Sync", "High", "CORR-99231-SYNC", "Shopee", "Sản phẩm bị từ chối với lỗi: 'Item name contains banned words'", "Người dùng nhập từ khóa thương hiệu chưa được cấp phép hoặc từ khóa quảng cáo", "Fullstack B", "Fixed", "Bổ sung module tiền kiểm tra từ khóa bị cấm (Blacklist keywords) trước khi gửi"],
    ["BUG-003", "2026-10-28", "Inventory Sync", "Critical", "CORR-10293-STOCK", "TikTok Shop", "Gọi cập nhật tồn kho bị lỗi 429 Too Many Requests khi sync đồng loạt", "Chưa có cơ chế Rate Limiter cho từng Shop ID, đẩy 100 request cùng lúc", "Data Lead", "Fixed", "Tích hợp Token Bucket Rate Limiter trong Queue Worker của Redis BullMQ"],
    ["BUG-004", "2026-11-02", "Data Reconciliation", "Medium", "CORR-33219-RECON", "Hệ thống nội bộ", "Phát hiện lệch tồn kho giữa sàn và local sau khi mất kết nối mạng 15 phút", "Sàn có đơn hàng mới nhưng Webhook gửi đến bị timeout nên event bị rớt", "Data Lead", "Fixed", "Thêm tác vụ Polling định kỳ 1 tiếng/lần quét đối soát và kéo đơn bù"]
]

for row in sample_bugs:
    ws4.append(row)
    r = ws4.max_row
    for c in range(1, len(headers_bug) + 1):
        cell = ws4.cell(row=r, column=c)
        cell.font = REGULAR_FONT
        cell.border = THIN_BORDER
        if c in [1, 2, 4, 9, 10]:
            cell.alignment = Alignment(horizontal="center", vertical="center")
        else:
            cell.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)

auto_fit_columns(ws4, {"A": 12, "B": 14, "C": 18, "D": 14, "E": 22, "F": 16, "G": 35, "H": 35, "I": 14, "J": 14, "K": 35})

# ==========================================
# 6. TAB 5: SPRINT RITUALS & DAILY LOG (05_Rituals_Log)
# ==========================================
ws5 = wb.create_sheet(title="05_Sprint_Rituals_Log")
headers_rituals = [
    "Ngày họp", "Sprint", "Nghi thức (Ritual)", "Chủ tọa / Ghi biên bản",
    "Tóm tắt tiến độ & Nội dung thảo luận", "Các khó khăn / Điểm nghẽn (Blockers)", "Hành động tiếp theo (Action Items)", "Hạn chót (Deadline)"
]
ws5.append(headers_rituals)
style_header_row(ws5, 1, len(headers_rituals))

sample_rituals = [
    ["2026-09-15", "Sprint 0", "Sprint Planning 0", "Data Lead", "Thống nhất phạm vi MVP: Chốt kết nối Shopee & TikTok Shop. Thống nhất kiến trúc DB và tech stack (NodeJS/NestJS + React + Postgres + Redis).", "Chờ duyệt tài khoản TikTok Shop Partner Center", "Fullstack A gửi email đốc thúc hỗ trợ mở sandbox TikTok", "2026-09-18"],
    ["2026-09-22", "Sprint 0", "Daily Sync", "Fullstack B", "Data Lead xong bản thảo ERD; Dev B dựng xong khung FE; Dev A đã gọi được API Shopee lấy danh mục.", "Chưa có quy ước chuẩn về tên mã SKU", "Data Lead đề xuất quy tắc sinh SKU chuẩn cho hệ thống", "2026-09-23"],
    ["2026-09-29", "Sprint 1", "Sprint Review 0 & Retro", "Data Lead", "Demo thành công luồng gọi API Sandbox và kết nối DB. Rút kinh nghiệm: Cần viết tài liệu API sớm hơn để FE không phải đợi BE.", "Không có", "Dev A và Data Lead viết trước Mock Data cho FE làm giao diện", "2026-09-30"]
]

for row in sample_rituals:
    ws5.append(row)
    r = ws5.max_row
    for c in range(1, len(headers_rituals) + 1):
        cell = ws5.cell(row=r, column=c)
        cell.font = REGULAR_FONT
        cell.border = THIN_BORDER
        if c in [1, 2, 3, 4, 8]:
            cell.alignment = Alignment(horizontal="center", vertical="center")
        else:
            cell.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)

auto_fit_columns(ws5, {"A": 14, "B": 12, "C": 20, "D": 18, "E": 40, "F": 35, "G": 35, "H": 14})

# Save file
output_path = r"d:\omnichannel\docs\sources\Omnichannel_Agile_Management_Template.xlsx"
wb.save(output_path)
print(f"Successfully generated: {output_path}")

---
title: "0001 · Docs-in-Repo + VitePress + Agent Index"
summary: "Chốt kiến trúc quản trị tài liệu Docs-as-Code một nguồn sự thật với VitePress, Sveltia Web CMS, llms.txt cho AI Agent và cổng kiểm check.ps1."
owner: Nguyễn Miên Phú
status: final
updated: 2026-12-16
---

# 0001 · Chuẩn hóa tri thức dự án theo Docs-in-Repo + VitePress + Agent Index

- Ngày: 2026-12-14
- Trạng thái: đã chốt

## Bối cảnh

Nhóm 3 thành viên nghiên cứu song song các mảng khác nhau (Database/Sync Engine, Marketplace Open API, Core Product/UI) dẫn đến phân mảnh ngữ cảnh, trưởng nhóm khó kiểm soát tiến độ kỹ thuật tổng thể. Tài liệu cần đáp ứng đồng thời: dễ đọc cho người (hỗ trợ tìm kiếm, Mermaid, LaTeX), dễ nạp cho nhiều AI coding agent (Antigravity, Claude Code), có cơ chế kiểm duyệt qua Pull Request và xuất được sang báo cáo đồ án PDF.

## Quyết định

Áp dụng mô hình **Docs-as-Code một nguồn sự thật** ngay trong `docs/` của repo chính:

1. **Quản trị tri thức & Agent:** Áp dụng khung `agent-friendly-repo` với `AGENTS.md` làm nguồn luật duy nhất, `CLAUDE.md` trỏ `@AGENTS.md`, `docs/README.md` làm bản đồ tài liệu và `scripts/check.ps1` làm cổng kiểm tra bắt buộc.
2. **Đồng bộ & Chỉ mục tự động:** Giữ `scripts/sync_sheets.py` kéo dữ liệu Google Sheets về `docs/context/`, bổ sung `scripts/build_index.py` kiểm tra liên kết và sinh `docs/llms.txt` cho AI Agent.
3. **Đầu ra cho người đọc & báo cáo:** Dùng **VitePress** build trực tiếp `docs/` thành Web Portal có full-text search, Mermaid và LaTeX; dùng `scripts/convert_to_pdf.py` xuất Markdown (đơn lẻ hoặc gộp nhiều chương) thành PDF qua Chrome/Edge Headless.

## Phương án đã loại

- **GitHub Wiki:** Tách thành repo `*.wiki.git` riêng biệt, không có Pull Request review để kiểm soát thay đổi và AI coding agent cục bộ không đọc/cập nhật đồng thời cùng code được.
- **Obsidian Vault riêng + Quartz v4:** Quartz tối ưu cho ghi chú mạng nhện (`[[Wikilinks]]`) hơn là tài liệu kỹ thuật phân chương; dùng cú pháp `[[Wikilinks]]` dễ gãy link trên GitHub Web UI và VitePress.

## Hệ quả

- Mọi tài liệu research, quyết định kiến trúc và contract phải đi qua Git branch + PR có review trước khi vào nhánh chính.
- Bắt buộc chạy `powershell -ExecutionPolicy Bypass -File scripts/check.ps1` trước khi hoàn tất công việc để đảm bảo không vỡ link, không trùng ID và `docs/llms.txt` luôn mới.
- Có thể mở trực tiếp thư mục `docs/` bằng Obsidian nếu tắt `[[Wikilinks]]` và bật Relative Path Links.
- **Tương thích VitePress + Mermaid v11 (2026-12-14):** `mermaid@11.17.2` import mặc định từ hai module UMD/CommonJS là `fastdom` và `fastdom/extensions/fastdom-promised.js`, trong khi `vitepress-plugin-mermaid@2.0.17` chưa khai báo chúng trong `optimizeDeps.include` khiến `npm run docs:dev` lỗi `Uncaught SyntaxError` (trắng trang). Bắt buộc giữ `vite.optimizeDeps.include: ['fastdom', 'fastdom/extensions/fastdom-promised.js']` trong `.vitepress/config.mts` cho đến khi plugin upstream hỗ trợ đầy đủ Mermaid v11.
- **Tương thích VitePress 1.x + `markdown-it-mathjax3` (2026-12-18):** `markdown-it-mathjax3@5.x` bọc công thức toán trong thẻ `<style>`, gây lỗi `@vue/compiler-dom` (*"Tags with side effect (`<script>` and `<style>`) are ignored in client component templates"*) khi trang có công thức LaTeX (`$...$` / `$$...$$`). Bắt buộc giữ `markdown-it-mathjax3` ở `^4.3.2` theo đúng `peerDependencies` của VitePress 1.6.x.

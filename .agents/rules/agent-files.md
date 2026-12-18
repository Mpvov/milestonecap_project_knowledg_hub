---
trigger: always_on
---
# Khi sửa AGENTS.md, CLAUDE.md, rule hoặc skill

- Một nguồn luật: AGENTS.md. CLAUDE.md chỉ chứa `@AGENTS.md`. Không tạo GEMINI.md trong repo.
- Mọi file trong .agents/rules/ phải mở đầu bằng frontmatter `trigger:` (always_on | model_decision | glob | manual). Thiếu thì Antigravity bỏ file mà không báo. Claude Code đọc cùng file qua junction .claude/rules.
- Bảng Layout chỉ ghi "chứa gì". "Luật cứng" chỉ chứa ràng buộc mà vi phạm thì đắt, kiểm được bằng lệnh hoặc review. Thói quen làm việc đặt ở "Khi nào hỏi, khi nào tự làm". Sở thích cá nhân đặt ngoài repo.
- Mỗi luật cứng có một dòng "Vì:".
- Cột phụ trách ghi tên thật.
- Mọi đường dẫn nhắc tới phải tồn tại; dùng đường dẫn đầy đủ từ gốc repo.
- Lệnh phải chạy được trên Windows: `powershell -ExecutionPolicy Bypass -File ...`.
- README.md là cho người đọc. Luật cho agent đặt trong AGENTS.md.
- Không ghi số đếm cứng ("5 loại"); dùng ID và để danh sách tự nói.
- Sửa xong chạy scripts/check.ps1, phải ra OK.

# Nơi lưu bài học khi chạy /learn

| Bài học về | Lưu vào |
| :--- | :--- |
| Văn phong, sở thích riêng của người dùng | `~/.gemini/GEMINI.md` hoặc `~/.claude/CLAUDE.md` (toàn cục, không commit) |
| Văn phong viết tài liệu dự án cho người đọc | `.agents/rules/human-docs.md` |
| Luật chung cả repo | `AGENTS.md` gốc |
| Riêng một module | `<module>/AGENTS.md`, mục Bài học |
| Cách viết file agent | file này |
| Quy trình nhiều bước hay lặp lại | `.agents/skills/<tên>/SKILL.md` |

- Trước khi thêm: tìm luật trùng. Có thì sửa luật cũ, không thêm dòng mới.
- Mỗi bài học một dòng, dạng mệnh lệnh, kèm lý do ngắn.
- Bài học kiểm được bằng lệnh: đề xuất thêm vào `scripts/check.ps1`.
- Module mới chưa có AGENTS.md: tạo kèm `CLAUDE.md` chứa `@AGENTS.md`.

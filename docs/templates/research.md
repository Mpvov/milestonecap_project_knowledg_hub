---
title: "[Tên chủ đề nghiên cứu]"
owner: "[Tên thành viên]"
status: draft
updated: YYYY-MM-DD
---

# [Tên chủ đề nghiên cứu]

## 1. Tóm tắt (tối đa 5 dòng)

[Nêu ngắn gọn bài toán, kết luận chính và khuyến nghị áp dụng cho Omnichannel.]

## 2. Chi tiết kỹ thuật

[Phân tích cơ chế, giới hạn rate limit, edge case, bảng so sánh hoặc quy tắc nghiệp vụ.]

## 3. Payload mẫu / Sơ đồ Mermaid

```mermaid
sequenceDiagram
    participant Client
    participant Omnichannel
    participant Marketplace
    Client->>Omnichannel: Request mẫu
    Omnichannel->>Marketplace: API Call
```

## 4. Điểm ảnh hưởng tới module khác & Câu hỏi mở

- Ảnh hưởng tới `DATA` (Database/Master Data): [...]
- Ảnh hưởng tới `SYNC` (Queue/Retry/Reconciliation): [...]
- Ảnh hưởng tới `MKT` / `CORE`: [...]
- Câu hỏi mở cần chốt: [...]

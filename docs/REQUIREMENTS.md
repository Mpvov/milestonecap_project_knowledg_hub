---
title: Yêu cầu chức năng (FR)
summary: "Đặc tả yêu cầu chức năng (FR) bất biến theo 4 module SYNC, DATA, MKT, CORE kèm tiêu chí kiểm thử và truy vết Use Case."
owner: Nguyễn Miên Phú
status: draft
updated: 2026-12-16
---

# Yêu cầu chức năng

ID không bao giờ đổi hay tái dùng. Yêu cầu bỏ đi thì ghi "(bỏ, YYYY-MM-DD: lý do)", không xoá.
Mã module: `SYNC` (Sync Engine), `DATA` (Master Data & DB), `MKT` (Marketplace API), `CORE` (Auth, Workspace, Catalog UI). ID mới = số lớn nhất của module + 1.
Mỗi yêu cầu: một câu "Hệ thống phải …", tiêu chí kiểm được, use case phục vụ.

## SYNC — Sync Engine & Reconciliation

<!-- Ví dụ:
**FR-SYNC-01 · Idempotency cho tác vụ cập nhật tồn kho**
Hệ thống phải bỏ qua yêu cầu trùng lặp có cùng Idempotency Key trong cửa sổ xử lý.
- Kiểm: test gọi API/worker 2 lần cùng key chỉ trừ/cập nhật tồn 1 lần.
- Phục vụ: UC-01
-->

## DATA — Master Data & Database

## MKT — Marketplace Integration (Shopee & TikTok Shop)

## CORE — Auth, Workspace & Product Catalog

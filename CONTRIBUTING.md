# Cách làm việc với git (Omnichannel)

Áp dụng cho người và agent. Ý chính: **bắt đầu từ `origin/main` mới nhất, rebase thay vì merge, không push thẳng `main`.**

## 1. Bắt đầu một việc

```bash
git fetch origin
git switch -c <loại>/<tên-ngắn> origin/main
```

Loại: `feat/` tính năng · `fix/` sửa lỗi · `docs/` tài liệu · `chore/` dọn dẹp, cập nhật thư viện · `test/` chỉ thêm test.
Mỗi việc một branch. Không làm hai việc không liên quan trên cùng một branch.

## 2. Commit

- Mỗi commit một ý. Message: `type(scope): mô tả`, có ID yêu cầu nếu đổi hành vi.
  Ví dụ: `feat(sync): FR-SYNC-01 thêm idempotency key cho job tồn kho`.
- Doc đi cùng code trong cùng commit (luật 1 trong `AGENTS.md`).

## 3. Trước khi push

```bash
git fetch origin
git rebase origin/main
powershell -ExecutionPolicy Bypass -File scripts/check.ps1
git push -u origin HEAD              # lần đầu
git push --force-with-lease          # sau khi rebase một branch đã push
```

`--force-with-lease` chỉ ghi đè khi remote đúng là bản bạn thấy lần cuối. Không dùng `--force` trần.

## 4. Pull request

- Mở PR vào `main`. Mô tả: làm gì, ID yêu cầu liên quan, kết quả `scripts/check.ps1`.
- Ít nhất một người khác đọc qua trước khi merge (thay đổi trong `docs/` hoặc `contracts/` cần Data Lead review).
- Merge bằng **Squash and merge**, rồi xoá branch.
- `main` có commit mới trong lúc PR đang mở: rebase lại (mục 3), đừng merge `main` vào branch.

## 5. Conflict khi rebase

```bash
# sửa file bị conflict, rồi:
git add <file>
git rebase --continue
# muốn bỏ, quay về trước khi rebase:
git rebase --abort
```

Sửa xong chạy lại `scripts/check.ps1` trước khi push.

## 6. Không làm

- Push thẳng lên `main`.
- `git merge origin/main` hoặc `git pull` kiểu merge vào branch của mình.
- Force-push lên branch của người khác.
- Commit `.env`, key, mật khẩu.
- Mở hai agent trên cùng một thư mục làm việc.
- Dùng worktree khi chỉ chạy một agent. Mặc định: một thư mục, một agent, mỗi việc một branch.

## 6b. Test

- Mọi thay đổi: chạy `scripts/check.ps1` (chạy toàn bộ test và kiểm tài liệu). Đỏ thì không commit.
- Sửa bug: thêm test tái hiện bug trong cùng commit.
- Không xoá test, không skip. Check FAIL khi số test giảm hoặc có skip sai dạng.

## 7. Cấu hình một lần

```bash
git config --global pull.rebase true
git config --global rebase.autoStash true
git config --global fetch.prune true
```

Chủ repo bật thêm trên GitHub: Settings → Branches → rule cho `main`: *Require a pull request before merging*.

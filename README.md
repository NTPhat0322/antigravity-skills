# antigravity-skills — Hướng dẫn

Repository cung cấp thư mục **`.agents/`** (skills, rules, workflows, agents, …) để **copy vào project** và dùng trong **Google Antigravity**. Cấu trúc & cách dùng từng phần:

- **Rules (`.agents/rules/`)**: Quy tắc hoạt động của agent, tự động áp dụng dựa trên file globs hoặc kích hoạt bằng AI.
- **Workflows (`.agents/workflows/`)**: Quy trình mẫu/slash commands (như `/ck-plan`, `/ck-cook`, `/ck-fix`) để điều phối công việc.
- **Skills (`.agents/skills/`)**: Kỹ năng chuyên biệt/nhiệm vụ kỹ thuật chạy theo ngữ cảnh (ví dụ: `caveman` để viết ngắn gọn).
- **Agents (`.agents/agents/`)**: Các sub-agents phụ trợ (như `debugger`, `tester`, `researcher`).
- **Hooks (`.agents/hooks/`)**: Các trigger tự động chạy theo vòng đời sự kiện (ví dụ: kiểm tra lỗi build sau khi sửa file).

---

## Cách cài đặt và sử dụng

### 1. Đồng bộ vào dự án hiện tại
Sao chép thư mục `.agents/` vào thư mục gốc (root) của repository của bạn (cùng cấp với `.git`).

```bash
cp -r .agents /đường/dẫn/dự/án/của/bạn/
```

### 2. Đồng bộ kỹ năng toàn cục (Global Scope)
Để sử dụng các kỹ năng này trên mọi dự án của Antigravity, bạn đồng bộ chúng vào thư mục config của hệ thống:

- **Windows (PowerShell)**: Chạy file `scripts/sync-skills-to-home.ps1`
- **macOS/Linux (Bash)**: Chạy script `./scripts/sync-skills-to-home.sh`

---

## Hướng dẫn sử dụng Slash Commands (Workflows)

| Lệnh | Mục đích |
|---|---|
| `/ck-brainstorm` | Lên ý tưởng và đặc tả kỹ thuật |
| `/ck-plan` | Lập kế hoạch triển khai chi tiết từng phase |
| `/ck-cook` | Thực thi mã nguồn theo kế hoạch |
| `/ck-fix` | Quy trình sửa lỗi có kiểm tra và red-team |
| `/ck-init` | Trình khởi tạo cấu hình dự án mới |

---

## Kiểm tra tính hợp lệ

Để đảm bảo bộ công cụ hoạt động hoàn hảo và không bị lỗi cú pháp:

```bash
python scripts/verify_kit.py
```

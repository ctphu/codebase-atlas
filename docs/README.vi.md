# Codebase Atlas: skill map code và database, cài bằng copy file .md

[English README](../README.md)

Skill này cho AI (Claude Code, Copilot, Codex, Cursor...) đọc toàn bộ repository và schema database một lần, rồi ghi lại thành một "bản đồ" bằng file Markdown trong `docs/atlas/`. Những lần hỏi sau, AI đọc bản đồ trước và chỉ mở đúng file source cần thiết, không phải đọc lại cả repo.

Toàn bộ skill chỉ là file `.md`. Không có script, không cài gói, không chạy CLI, không cần MCP server.

## Bản đồ gồm những gì

| File | Nội dung |
|---|---|
| `docs/atlas/INDEX.md` | Trang vào: hệ thống làm gì, công nghệ, entry point, danh sách module, thống kê, commit tương ứng |
| `docs/atlas/LOOKUP.md` | Bảng "muốn làm X thì mở file nào", chỉ mục symbol, nơi đọc cấu hình |
| `docs/atlas/modules/*.md` | Mỗi module một trang: trách nhiệm, các file, symbol chính, bảng dữ liệu dùng tới, liên kết sang module khác |
| `docs/atlas/graph/edges.md` | Graph phụ thuộc ở mức file/hàm, **mỗi dòng một cạnh** (import, gọi hàm, gọi API, publish/consume event) để tìm "ai gọi X" bằng một lần search |
| `docs/atlas/graph/modules.md` | Sơ đồ Mermaid giữa các module |
| `docs/atlas/db/schema.md` | Từ điển dữ liệu: bảng, cột, kiểu, khóa, index, ràng buộc, view, stored procedure |
| `docs/atlas/db/er.md` | Sơ đồ ER bằng Mermaid, chia theo domain |
| `docs/atlas/db/table-usage.md` | Bảng nào được file/hàm nào đọc, ghi, xóa, **mỗi dòng một cặp** |
| `docs/atlas/flows/*.md` | 3 đến 6 luồng chính đi từ request tới tận bảng dữ liệu, kèm nhánh lỗi |
| `docs/atlas/OPEN-QUESTIONS.md` | Những gì chưa rõ, chưa khám phá, hoặc chỉ là suy đoán |
| `docs/atlas/CHANGELOG.md` | Lịch sử cập nhật bản đồ theo commit |

## Cài đặt (chỉ copy)

Copy cả thư mục `skills/codebase-atlas` trong repo này (gồm `SKILL.md` và thư mục `references/`) vào một trong các chỗ sau:

| Công cụ | Cho riêng một repo | Cho mọi repo của mình |
|---|---|---|
| Claude Code | `<repo>/.claude/skills/codebase-atlas/` | `~/.claude/skills/codebase-atlas/` |
| GitHub Copilot (agent mode) | `<repo>/.github/skills/codebase-atlas/` | `~/.copilot/skills/codebase-atlas/` |
| Codex | `<repo>/.agents/skills/codebase-atlas/` | `~/.agents/skills/codebase-atlas/` |

Trên Windows, `~` là `C:\Users\<tên>\`.

Với công cụ không hỗ trợ skill: copy thư mục vào repo ở bất kỳ đâu (ví dụ `tools/codebase-atlas/`), rồi nói với AI: "Đọc `tools/codebase-atlas/SKILL.md` và làm theo để xây atlas cho repo này."

Mở phiên mới sau khi copy để công cụ nhận skill.

## Cách dùng

| Bạn nói | AI làm |
|---|---|
| "map this repo" / "xây atlas cho repo này" / `/codebase-atlas` | Xây toàn bộ bản đồ (INIT), rồi thêm một đoạn quy tắc vào `CLAUDE.md` / `AGENTS.md` để mọi phiên sau tự đọc atlas trước |
| "update the atlas" / "cập nhật atlas" | Chỉ cập nhật các trang bị ảnh hưởng bởi thay đổi |
| "map the database" | Chỉ làm phần database |
| "atlas còn mới không?" | Kiểm tra độ lệch, không ghi gì |
| Hỏi bình thường: "ai gọi hàm X?", "bảng Y được ghi ở đâu?", "đổi Z thì ảnh hưởng gì?" | Trả lời từ atlas, chỉ mở source để xác nhận |

Sau lần xây đầu, đoạn quy tắc trong `CLAUDE.md` / `AGENTS.md` bảo AI tự cập nhật atlas mỗi khi sửa code có ảnh hưởng tới cấu trúc, nên thường bạn không cần gọi lại skill.

## Database khi không được cài gì

Skill đọc schema từ những gì có sẵn trong repo: file migration (Flyway, Liquibase, EF Core, Django, Rails, Alembic, Laravel, Prisma...), entity/model của ORM, file `schema.sql`, và câu SQL trong code.

Nếu database thật đã lệch so với migration, bạn có thể xuất DDL bằng chính công cụ đang dùng (SSMS: Tasks → Generate Scripts → Schema only; DBeaver / pgAdmin / SQL Developer: Generate DDL) và thả file vào `docs/atlas/db/_source/`. Skill sẽ ưu tiên file đó. Trong `references/database.md` có sẵn câu truy vấn metadata cho SQL Server, PostgreSQL, MySQL, Oracle để bạn tự chạy.

Atlas chỉ chứa cấu trúc, không bao giờ chứa dữ liệu thật, mật khẩu hay connection string.

## Nên commit `docs/atlas/` không

Nên, nếu muốn cả nhóm và mọi phiên AI sau dùng chung bản đồ. Nếu chỉ dùng cá nhân, thêm `docs/atlas/` vào `.gitignore`. Skill sẽ hỏi bạn ở cuối lần xây đầu.

## Lưu ý

- Lần xây đầu tốn nhiều token nhất vì AI phải đọc cả repo. Với repo lớn, skill chia việc theo module và ghi từng trang ngay khi xong, nên nếu phiên bị ngắt thì phiên sau làm tiếp được.
- Skill dùng `git diff` để biết file nào thay đổi nếu môi trường cho chạy git trong agent. Nếu không, AI so danh sách file với atlas, hoặc hỏi bạn file nào đã đổi.
- Mọi nhận định được gắn nhãn CONFIRMED (đã thấy trong code), INFERRED (suy ra) hoặc UNKNOWN, để bạn biết chỗ nào nên kiểm lại.

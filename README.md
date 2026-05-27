# Second Brain (Theme 02)

"Bộ não thứ hai": một **Obsidian Vault** + lớp **AI tự tổ chức** (auto-tag, auto-link, weekly digest) + lớp **Personal Knowledge Graph (PKG) / GraphRAG** để hỏi-đáp tri thức cá nhân bằng ngôn ngữ tự nhiên.

> Nguyên tắc cốt lõi: **thiết kế ngược từ truy xuất** — trước khi tạo note, hỏi *"tôi sẽ tìm lại nó bằng cách nào?"*.

## Bắt đầu nhanh

```bash
# 1. Cài tooling (base — đủ cho Phase 0/1)
uv sync

# 2. Kiểm tra / tạo cấu trúc vault
uv run sb init --create
uv run sb validate

# 3. Mở thư mục vault/ bằng Obsidian (xem docs/plugin-setup.md để cài plugin)
```

Phase 2 cần `uv sync --extra ai`; Phase 3 cần thêm `--extra graph` và `docker compose up -d neo4j`.

## Tài liệu

- **[CLAUDE.md](CLAUDE.md)** — hướng dẫn đầy đủ cho AI agent: tech stack, quy ước, lộ trình Phase 0–4 + task con. **Đọc file này trước khi code.**
- [Plan.md](Plan.md) — bản tham khảo SOTA gốc (tầm nhìn chiến lược).
- [docs/workflow-diagram.md](docs/workflow-diagram.md) — luồng Capture → Process → Link → Graph → Query.
- [docs/plugin-setup.md](docs/plugin-setup.md) — hướng dẫn cài plugin Obsidian.
- [docs/measurement-report.md](docs/measurement-report.md) — mẫu báo cáo 5 chỉ số đánh giá.

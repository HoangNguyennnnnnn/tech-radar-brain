---
aliases:
- Persona
- Hồ sơ chủ nhân
- Owner persona
source_count: 0
sources: []
status: draft
summary: Hồ sơ tổng hợp mối quan tâm/cách nghĩ/dự án của chủ nhân, tiêm vào câu trả
  lời để AI 'trở thành' chủ nhân.
tags: ["type/guide", "domain/dev"]
type: "guide"
updated: '2026-07-12'
---

# Hồ sơ chủ nhân (persona)

**Hồ sơ chủ nhân (persona)** là bản tổng hợp *mối quan tâm, cách nghĩ, lĩnh vực và dự án* của chủ nhân, được chắt lọc từ chính vault (trang wiki + note thô) rồi **tiêm vào mọi câu trả lời**. Nó biến "AI *biết* dữ liệu của X" thành "AI *trả lời như* X" — mảnh ghép làm nên "AI của [Tên]".

## Cơ chế trong hệ
- `sb wiki persona` đọc toàn vault → tổng hợp hồ sơ → ghi `_Wiki/_meta/_Persona.md`.
- `load_persona` nạp hồ sơ đó vào ngữ cảnh mỗi lần `ingest`/`ask`/answer → giọng văn, thứ tự ưu tiên và khung tham chiếu phản ánh chủ nhân.
- Nguồn là vault đã chắt lọc → persona chỉ tốt khi vault sạch: note rác/lỗi thời → hồ sơ lệch → AI "giả giọng" sai người.

## Giữ persona luôn đúng
Persona bám sát chủ nhân nhờ **bộ nhớ tiến hoá**: khi bị nhắc thông tin sai, AI chủ động dùng `wiki_update`/`wiki_supersede` để sửa/thay claim ngay (đưa claim cũ vào phần lịch sử) thay vì chỉ xin lỗi hay giải thích suông — xem [[A-MEM (Agentic Memory)]], [[Mem0]].

## Liên quan
- [[Personal Knowledge Management]]
- [[LLM Wiki Pattern by Andrej Karpathy]]

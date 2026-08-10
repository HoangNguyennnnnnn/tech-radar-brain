---
source_count: 8
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-08-09
---

# Khung phát triển, Bộ nhớ và Kỹ năng cho AI Agent (Agent Frameworks, Memory & — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung phát triển, Bộ nhớ và Kỹ năng cho AI Agent (Agent Frameworks, Memory &]] · 8 nguồn · 🗓 2026-08-09

## Tổng hợp đầy đủ

Sự phát triển của AI Agent đòi hỏi các công cụ lập trình phải chuyển từ việc viết prompt thủ công (prompt engineering) sang các phương pháp mang tính hệ thống và có thể lập trình được. Khung phát triển **DSPy** của Stanford đi đầu trong triết lý này bằng cách cho phép nhà phát triển viết mã Python có tính cấu trúc, sau đó tự động biên dịch và tối ưu hóa các chỉ dẫn (instructions) cũng như trọng số của mô hình ngôn ngữ lớn (LM).

Về mặt lưu trữ và xử lý ngữ cảnh, **[[Radar — Khung phát triển, Bộ nhớ và Kỹ năng cho AI Agent (Agent Frameworks, Memory &|Hindsight]]** giải quyết điểm nghẽn của RAG truyền thống bằng một hệ thống bộ nhớ Agent có khả năng tự học hỏi theo thời gian, đạt điểm số tối ưu trên benchmark LongMemEval. Trong khi đó, **Semantica** xây dựng hạ tầng đồ thị ngữ nghĩa (Context Graph) đóng vai trò như một lớp xác định tính minh bạch bên dưới LLM, giúp mọi quyết định của Agent đều có thể được giải thích và kiểm toán—một yếu tố sống còn trong các lĩnh vực pháp lý hoặc tài chính.

Để chuẩn hóa cách thức Agent tương tác với các công nghệ cụ thể, Google và Android đã ra mắt các kho lưu trữ **Agent Skills** (như `android/skills` và `google/skills`). Đây là các tài liệu đặc tả kỹ thuật dạng Markdown giúp LLM hiểu sâu và thực thi chính xác các quy trình phát triển Android hoặc dịch vụ Google Cloud. Về mặt giao diện, **CopilotKit** cung cấp bộ SDK hoàn chỉnh để xây dựng ứng dụng tích hợp Agent và Generative UI, đồng thời là đơn vị đứng sau giao thức [[Radar — Giao thức & Hạ tầng cho AI Agent|AG-UI]] được AWS, Microsoft và Google đồng thuận áp dụng. Các công cụ như **Rivet Actors** (quản lý tiến trình Agent có trạng thái) và **PraisonAI** (triển khai lực lượng lao động AI tự trị chỉ với 5 dòng lệnh) giúp đơn giản hóa việc vận hành Agent trong môi trường sản xuất.

---

## Nguồn (8)
- [[2026-08-09_radar_rivet-devrivet|rivet-dev/rivet]] · [link](https://github.com/rivet-dev/rivet)
- [[2026-08-09_radar_stanfordnlpdspy|stanfordnlp/dspy]] · [link](https://github.com/stanfordnlp/dspy)
- [[2026-08-09_radar_vectorize-iohindsight|vectorize-io/hindsight]] · [link](https://github.com/vectorize-io/hindsight)
- [[2026-08-09_radar_MervinPraisonPraisonAI|MervinPraison/PraisonAI]] · [link](https://github.com/MervinPraison/PraisonAI)
- [[2026-08-08_radar_semantica-agisemantica|semantica-agi/semantica]] · [link](https://github.com/semantica-agi/semantica)
- [[2026-08-08_radar_androidskills|android/skills]] · [link](https://github.com/android/skills)
- [[2026-08-08_radar_googleskills|google/skills]] · [link](https://github.com/google/skills)
- [[2026-08-08_radar_CopilotKitCopilotKit|CopilotKit/CopilotKit]] · [link](https://github.com/CopilotKit/CopilotKit)
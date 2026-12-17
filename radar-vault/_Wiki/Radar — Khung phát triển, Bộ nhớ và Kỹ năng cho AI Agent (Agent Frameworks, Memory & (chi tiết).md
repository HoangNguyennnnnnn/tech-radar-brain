---
source_count: 9
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-08-10
---

# Khung phát triển, Bộ nhớ và Kỹ năng cho AI Agent (Agent Frameworks, Memory & — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung phát triển, Bộ nhớ và Kỹ năng cho AI Agent (Agent Frameworks, Memory &]] · 9 nguồn · 🗓 2026-08-10

## Tổng hợp đầy đủ

Dưới đây là bản cập nhật tích hợp toàn bộ thông tin cũ và mới, được tối ưu hóa dưới dạng các gạch đầu dòng gọn gàng, giữ nguyên mọi số liệu, tên riêng và liên kết nguồn:

### **Phát triển và Tối ưu hóa Prompt**
*   **DSPy (Stanford NLP)**: Khung phát triển đi đầu trong triết lý chuyển từ viết prompt thủ công (prompt engineering) sang các phương pháp mang tính hệ thống và có thể lập trình được. 
    *   Cho phép nhà phát triển viết mã Python có tính cấu trúc, biên dịch các khai báo Python thành các đường ống tự cải tiến (self-improving pipelines), từ đó tự động tối ưu hóa các chỉ dẫn (instructions) và trọng số của mô hình ngôn ngữ lớn (LM).
    *   Nghiên cứu mới nhất như GEPA (tháng 7/2025) chỉ ra rằng việc tiến hóa prompt phản xạ (reflective prompt evolution) có thể mang lại hiệu quả vượt trội hơn so với học tăng cường (RL).

### **Lưu trữ, Quản lý Ngữ cảnh và Truy xuất**
*   **[[Radar — Khung phát triển, Bộ nhớ và Kỹ năng cho AI Agent (Agent Frameworks, Memory &|Hindsight]]**: Hệ thống [[Radar — Bộ nhớ dài hạn và quản lý ngữ cảnh cho agent LLM|bộ nhớ Agent]] giải quyết triệt để điểm nghẽn của RAG truyền thống và [[Radar — Hệ thống RAG và Cơ sở dữ liệu đồ thị tri thức cho AI|Knowledge Graph]]. 
    *   Tập trung vào việc giúp Agent tự học hỏi theo thời gian thay vì chỉ ghi nhớ lịch sử trò chuyện đơn thuần.
    *   Đạt điểm số tối ưu trên [[Radar — Đánh giá hiệu năng và Bảo mật cho AI Agent doanh nghiệp|benchmark]] [[Radar — Bộ nhớ bền vững cho AI|LongMemEval]] và đã được kiểm chứng độc lập bởi Đại học Virginia Tech và The [[Radar — Đề xuất ngân sách 50 tỷ USD cho AI của Bộ Quốc phòng Mỹ|Washington Post]].
*   **Semantica**: Hạ tầng đồ thị gốc (graph-native) và đồ thị ngữ nghĩa (Context Graph) đóng vai trò như một lớp xác định tính minh bạch bên dưới LLM.
    *   Cung cấp khả năng quản lý ngữ cảnh và suy luận nhân quả cho [[AI Agent]] mà không cần LLM tham gia vào quá trình dựng đồ thị.
    *   Giúp mọi quyết định của Agent đều có thể được giải thích, kiểm toán và đảm bảo tuân thủ quy định — yếu tố sống còn trong các lĩnh vực pháp lý hoặc tài chính.
*   **LanceDB**: Thư viện truy xuất nhúng (embedded retrieval) mã nguồn mở dành cho AI đa phương tiện, hỗ trợ tìm kiếm vector tốc độ cao trên định dạng cột Lance.

### **Chuẩn hóa Kỹ năng và Giao diện Agent**
*   **Agent Skills (Google & Android)**: Các kho lưu trữ kỹ năng (như `android/skills` và `google/skills`) được tối ưu hóa dưới dạng tài liệu đặc tả kỹ thuật chuẩn Markdown (`SKILL.md`). Chúng giúp LLM hiểu sâu và thực thi chính xác các quy trình kỹ thuật, phát triển Android hoặc dịch vụ Google Cloud theo đúng thực tế khuyến nghị.
*   **CopilotKit**: Bộ SDK hoàn chỉnh để xây dựng ứng dụng tích hợp Agent (agentic full-stack) và [[Radar — Mô hình AI Tạo sinh và Chỉ thị Hệ thống|Generative UI]] trên nhiều nền tảng ([[Radar — Framework & Công cụ phát triển phần mềm|React]], [[Radar — Framework & Công cụ phát triển phần mềm|Angular]], Mobile, Slack). Đây là đơn vị khởi xướng giao thức [[Radar — Giao thức & Hạ tầng cho AI Agent|AG-UI]] được các ông lớn công nghệ như [[Radar — Tăng trưởng và Dự báo Thị trường Bán dẫn AI|AWS]], Microsoft và Google đồng thuận áp dụng.

### **Vận hành và Triển khai Agent**
*   **[[Radar — Khung phát triển, Bộ nhớ và Kỹ năng cho AI Agent (Agent Frameworks, Memory &|Rivet Actors]]**: Đơn vị cơ bản để quản lý các tiến trình Agent có trạng thái (stateful workloads). Mỗi actor là một tiến trình chạy nền gọn nhẹ, tự động lưu trữ trạng thái vào bộ nhớ, hỗ trợ hàng đợi và lập lịch, giúp tối ưu hóa cho các phiên làm việc của Agent.
*   **PraisonAI**: Khung phát triển giúp đơn giản hóa việc vận hành Agent trong môi trường sản xuất, cho phép triển khai lực lượng lao động AI tự trị và tự cải tiến chỉ với 5 dòng mã/lệnh, đồng thời hỗ trợ hơn 100 LLM khác nhau.

## Nguồn (9)
- [[2026-08-09_radar_stanfordnlpdspy|stanfordnlp/dspy]] · [link](https://github.com/stanfordnlp/dspy)
- [[2026-08-09_radar_rivet-devrivet|rivet-dev/rivet]] · [link](https://github.com/rivet-dev/rivet)
- [[2026-08-09_radar_vectorize-iohindsight|vectorize-io/hindsight]] · [link](https://github.com/vectorize-io/hindsight)
- [[2026-08-09_radar_lancedblancedb|lancedb/lancedb]] · [link](https://github.com/lancedb/lancedb)
- [[2026-08-09_radar_MervinPraisonPraisonAI|MervinPraison/PraisonAI]] · [link](https://github.com/MervinPraison/PraisonAI)
- [[2026-08-08_radar_semantica-agisemantica|semantica-agi/semantica]] · [link](https://github.com/semantica-agi/semantica)
- [[2026-08-08_radar_googleskills|google/skills]] · [link](https://github.com/google/skills)
- [[2026-08-08_radar_androidskills|android/skills]] · [link](https://github.com/android/skills)
- [[2026-08-08_radar_CopilotKitCopilotKit|CopilotKit/CopilotKit]] · [link](https://github.com/CopilotKit/CopilotKit)
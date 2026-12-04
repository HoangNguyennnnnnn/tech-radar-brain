---
source_count: 9
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-09-04
---

# Khung phát triển, Suy luận và Công nghệ RAG — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung phát triển, Suy luận và Công nghệ RAG]] · 9 nguồn · 🗓 2026-09-04

## Tổng hợp đầy đủ

- **Huấn luyện và [[Radar — Đo và hiểu năng lực suy luận của LLM — câu đố, không gian, theo dõi trạng thái|Suy luận LLM]]**:
  - **MiniMind**: Dự án mã nguồn mở cung cấp toàn bộ chuỗi huấn luyện cực kỳ gọn nhẹ (MoE, Pretrain, SFT, LoRA, RLHF, DPO, PPO/GRPO) để người dùng tự huấn luyện một mô hình 64M từ đầu bằng PyTorch nguyên bản.
  - **WebLLM**: Trình suy luận LLM trực tiếp trong trình duyệt sử dụng WebGPU để tăng tốc phần cứng, tương thích hoàn toàn với API của OpenAI (hỗ trợ streaming, JSON-mode, function-calling).
  - **Superlinked Inference Engine (SIE)**: Máy chủ suy luận tự lưu trữ (self-hosted) dành cho các tác vụ của Agent (tìm kiếm, chuyển đổi tài liệu sang markdown, lọc an toàn), hỗ trợ phục vụ đồng thời hơn 100 mô hình.
- **Công nghệ RAG và Trích xuất dữ liệu**:
  - **PageIndex**: Giải pháp RAG dựa trên suy luận ngữ cảnh thay vì tìm kiếm tương đồng vector truyền thống. PageIndex SDK hỗ trợ chế độ chạy cục bộ và tính năng PageIndex Flash giúp trích xuất cấu trúc cây từ [[Radar — Dịch Thuật Tự Động, OCR & Xử Lý Tài Liệu Bằng AI|PDF]] trong vài giây.
  - **Code-Graph-RAG**: Công cụ phân tích mã nguồn [[Radar — LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ|đa ngôn ngữ]] bằng Tree-sitter, xây dựng đồ thị tri thức cấu trúc mã nguồn trong Memgraph để hỗ trợ truy vấn, chỉnh sửa và tối ưu hóa mã nguồn bằng ngôn ngữ tự nhiên.
  - **Scrapegraph-ai**: Thư viện Python cào dữ liệu web sử dụng LLM và logic đồ thị trực tiếp để tự động trích xuất thông tin theo yêu cầu từ các trang web hoặc tài liệu cục bộ.
- **Nền tảng và Giao diện Agent**:
  - **Dify**: Nền tảng phát triển ứng dụng LLM mã nguồn mở hỗ trợ xây dựng quy trình Agentic, đường ống RAG, quản lý mô hình và giám sát vận hành.
  - **A2UI**: Chuẩn mở và thư viện định dạng JSON khai báo giúp các Agent truyền tải ý định giao diện, cho phép ứng dụng khách tự dựng giao diện tương tác bằng thư viện gốc (Flutter, Angular, Lit).
  - **hello-agents**: Giáo trình hệ thống của cộng đồng Datawhale hướng dẫn xây dựng các AI Native Agent từ nguyên lý cốt lõi đến thực hành đa tác nhân.

---

## Nguồn (9)
- [[2026-09-04_radar_a2ui-projecta2ui|a2ui-project/a2ui]] · [link](https://github.com/a2ui-project/a2ui)
- [[2026-09-04_radar_mlc-aiweb-llm|mlc-ai/web-llm]] · [link](https://github.com/mlc-ai/web-llm)
- [[2026-09-04_radar_ScrapeGraphAIScrapegraph-ai|ScrapeGraphAI/Scrapegraph-ai]] · [link](https://github.com/ScrapeGraphAI/Scrapegraph-ai)
- [[2026-09-04_radar_datawhalechinahello-agents|datawhalechina/hello-agents]] · [link](https://github.com/datawhalechina/hello-agents)
- [[2026-09-04_radar_superlinkedsie|superlinked/sie]] · [link](https://github.com/superlinked/sie)
- [[2026-09-03_radar_vitali87code-graph-rag|vitali87/code-graph-rag]] · [link](https://github.com/vitali87/code-graph-rag)
- [[2026-09-03_radar_langgeniusdify|langgenius/dify]] · [link](https://github.com/langgenius/dify)
- [[2026-09-03_radar_jingyaogongminimind|jingyaogong/minimind]] · [link](https://github.com/jingyaogong/minimind)
- [[2026-09-03_radar_VectifyAIPageIndex|VectifyAI/PageIndex]] · [link](https://github.com/VectifyAI/PageIndex)
---
type: concept
source_count: 1
sources:
- 2026-06-20_GitHub_-_SingggggYeeawesome-llm-knowledg
status: draft
tags:
- type/concept
updated: '2026-10-03'
summary: Tổng hợp các khung công cụ, cơ sở dữ liệu vector và trình soạn thảo hỗ trợ
  phát triển ứng dụng AI và quản lý tri thức cá nhân.
aliases:
- LLM Knowledge Tools Ecosystem
- Hệ sinh thái công cụ LLM
---

# Hệ sinh thái Công cụ Quản lý Tri thức và Hỗ trợ Lập trình LLM

Tổng hợp toàn diện các khung công cụ (framework), [[Vector Database|cơ sở dữ liệu vector]], trình soạn thảo Markdown và giải pháp tinh chỉnh mô hình phục vụ phát triển ứng dụng AI và [[Personal Knowledge Management]].

## Nền tảng Tri thức và Soạn thảo Markdown

Hệ sinh thái hỗ trợ [[Personal Knowledge Management]] bao gồm các công cụ quản lý ghi chú tiên tiến cùng các giải pháp RAG mã nguồn mở:
- **SiYuan**: Hệ thống [[Personal Knowledge Management|quản lý tri thức cá nhân]] đặt quyền riêng tư lên hàng đầu (`privacy-first`), tích hợp tham chiếu cấp độ khối (`block-level references`) và đồng bộ hóa.
- **Zettlr**: Trình soạn thảo Markdown tối ưu cho nghiên cứu học thuật và ghi chú theo phương pháp [[Zettelkasten]].
- **Marktext**: Trình soạn thảo Markdown mã nguồn mở hỗ trợ xem trước thời gian thực (`real-time preview`).
- **[[LlamaIndex]]**: Khung dữ liệu kết nối nguồn dữ liệu tùy chỉnh với [[Large Language Model]] thông qua cơ chế indexing, retrieval và query engines.
- **[[LangChain]]**: Khung phát triển ứng dụng [[Large Language Model]] sử dụng chains, agents và các cơ chế truy hồi.
- **Haystack**: Khung NLP đầu cuối xây dựng các hệ thống RAG, tìm kiếm và hỏi đáp (`question answering engines`).
- **RAGFlow**: Động cơ RAG mã nguồn mở cung cấp khả năng hiểu tài liệu sâu (`deep document understanding`) và trích dẫn cấp độ đoạn (`chunk-level citations`).

## Cơ sở Dữ liệu Vector và Trích xuất Dữ liệu

Để tối ưu hóa [[Semantic Search|tìm kiếm ngữ nghĩa]] trong các [[Agentic RAG|hệ thống RAG]] nâng cao, hệ sinh thái tích hợp các giải pháp lưu trữ vector:
- **Chroma**: Cơ sở dữ liệu embedding mã nguồn mở cung cấp API lưu trữ và truy vấn embedding tài liệu.
- **Qdrant**: Công cụ tìm kiếm độ tương đồng vector hiệu suất cao hỗ trợ lọc dữ liệu và payload.
- **Milvus**: [[Vector Database|Cơ sở dữ liệu vector]] kiến trúc đám mây (`cloud-native`) thiết kế cho tìm kiếm độ tương đồng quy mô lớn và ứng dụng AI.
- **txtai**: Cơ sở dữ liệu embedding phục vụ [[Semantic Search|tìm kiếm ngữ nghĩa]], điều phối LLM và quy trình mô hình ngôn ngữ.
- **Vanna**: Khung RAG sinh mã SQL huấn luyện dựa trên database schemas và tài liệu kỹ thuật.
- **Marker**: Công cụ chuyển đổi bố cục tài liệu phức tạp, bảng biểu và phương trình sang Markdown với độ [[Thuật toán — Reranker (Cross-Encoder)|chính xác cao]].
- **Zerox**: Giải pháp OCR không cần huấn luyện trước (`zero-shot OCR`) trích xuất tài liệu sử dụng mô hình thị giác (`vision models`).
- **Docling**: Công cụ IBM xử lý các đường ống tài liệu định dạng hỗn hợp (`mixed-format document pipelines`).

## Tác nhân AI và Trợ lý Lập trình

Các công cụ tương tác dòng lệnh và môi trường phát triển tích hợp AI hỗ trợ tự động hóa quy trình kỹ thuật:
- **[[Claude Code]]**: Tác nhân CLI của Anthropic thao tác trực tiếp trên tệp, thực thi lệnh và tối ưu hóa mã nguồn.
- **Cursor**: Trình soạn thảo mã nguồn tích hợp AI cho phép trò chuyện, chỉnh sửa và sinh nội dung trên nhiều tệp.
- **Aider**: Trợ lý lập trình cặp (`pair programming`) trực tiếp trong terminal, tương thích kho lưu trữ Git cục bộ và nhiều nhà cung cấp [[Frontier LLMs]].
- **OpenAI Codex CLI**: Tác nhân lập trình nhẹ thực thi tác vụ trong môi trường terminal cách ly (`sandboxed`).
- **Continue**: Trợ lý mã nguồn mở hỗ trợ nhiều mô hình tích hợp với VS Code và JetBrains.
- **Open Interpreter**: Giao diện máy tính ngôn ngữ tự nhiên thực thi mã cục bộ để hoàn thành nhiệm vụ.
- **CrewAI**: Khung điều phối [[AI Agent|tác nhân AI]] đóng vai trò chuyên gia (`role-playing agents`) cộng tác giải quyết tác vụ phức tạp.
- **AutoGen**: Khung Microsoft xây dựng hệ thống AI hội thoại đa tác nhân (`multi-agent conversational AI`).
- **Pydantic AI**: Khung tác nhân xây dựng trên Pydantic phát triển ứng dụng AI an toàn kiểu dữ liệu (`type-safe`).

## Trực quan hóa và Trình bày Dữ liệu

Khả năng trực quan hóa cấu trúc tri thức và báo cáo dựa trên Markdown:
- **[[Marp]]**: Hệ sinh thái thuyết trình Markdown chuyển đổi tệp Markdown thành slide, PDF và bản trình bày HTML.
- **Mermaid**: Công cụ sinh biểu đồ và sơ đồ dòng từ văn bản dạng Markdown, hỗ trợ native trên GitHub.
- **D3.js**: Thư viện JavaScript tạo biểu đồ và đồ họa trực quan tương tác dựa trên dữ liệu.
- **Markmap**: Trực quan hóa tài liệu Markdown thành bản đồ tư duy tương tác (`interactive mind maps`).
- **Matplotlib**: Thư viện vẽ biểu đồ Python sinh đồ thị và hình vẽ từ tập dữ liệu.
- **Excalidraw**: Bảng trắng ảo phác thảo sơ đồ dạng vẽ tay tích hợp trong [[Obsidian (software)|Obsidian]].
- **Slidev**: Tạo slide thuyết trình cho nhà phát triển bằng Markdown và các thành phần Vue.
- **reveal.js**: Khung thuyết trình HTML hỗ trợ Markdown và hệ sinh thái plugin.

## Huấn luyện và Tinh chỉnh Mô hình (Fine-Tuning & Distillation)

Quy trình tối ưu hóa và sinh [[Synthetic Data|dữ liệu tổng hợp]] cho mô hình ngôn ngữ lớn:
- **Distilabel**: Khung sinh dữ liệu tổng hợp (`synthetic data generation`) và phản hồi AI kiến tạo tập dữ liệu huấn luyện.
- **Axolotl**: Công cụ tinh chỉnh hỗ trợ [[LoRA (Low-Rank Adaptation)|LoRA]], QLoRA và full fine-tuning trên nhiều kiến trúc.
- **Unsloth**: Giải pháp tối ưu hóa mang lại tốc độ fine-tuning nhanh gấp 2 lần và giúp giảm 60% mức sử dụng bộ nhớ khi thực hiện fine-tuning.
- **LitGPT**: Bản cài đặt mã nguồn mở tiền huấn luyện, tinh chỉnh và triển khai mô hình.
- **MLX**: Khung mảng của Apple thiết kế cho [[Machine Learning|học máy]] và tinh chỉnh cục bộ trên Apple Silicon.
- **Argilla**: Nền tảng cộng tác xây dựng tập dữ liệu cho kỹ sư AI và chuyên gia miền (`domain experts`).
- **[[Obsidian (software)|Obsidian]] Copilot**: Tiện ích bổ sung trò chuyện tích hợp AI và khám phá ghi chú trực tiếp trong [[Obsidian (software)]].

## Liên quan
- [[Prompt engineering]]
- [[qmd]]
- [[LLM Wiki Pattern by Andrej Karpathy]]
- [[Triển khai Thực tế và Hệ sinh thái LLM Wiki]]
- [[llmwiki (Compiler và Hệ sinh thái)]]
- [[Công cụ và Thực thi LLM Wiki]]
- [[SingggggYee-awesome-llm-knowledge-bases]]
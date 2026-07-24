---
aliases:
- A-MEM
- Agentic Memory
- Bộ nhớ tác tử
source_count: 3
sources:
- '[[2026-06-21_250212110_A-MEM_Agentic_Memory_for_LLM_A|A-MEM (arXiv 2502.12110)]]'
- '[[2026-07-23_260609877_OnlineWiCER-Streaming|2026-07-23 260609877 OnlineWiCER-Streaming]]'
- '[[2026-06-21_250212110_A-MEM_Agentic_Memory_for_LLM_A|2026-06-21 250212110 A-MEM
  Agentic Memory for LLM A]]'
status: review
summary: Hệ thống bộ nhớ tự quản cho LLM agent, tổ chức ký ức thành mạng note liên
  kết kiểu Zettelkasten (arXiv 2502.12110).
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# A-MEM (Agentic Memory)

**A-MEM** (Agentic Memory, arXiv 2502.12110, NeurIPS 2025) là hệ thống **bộ nhớ tự quản** cho
[[Large Language Model|LLM]] agent: tổ chức ký ức thành **mạng note liên kết kiểu [[Zettelkasten]]** thay vì kho phẳng.

## Cơ chế
- **Note có cấu trúc:** mỗi ký ức mới → 1 note kèm mô tả ngữ cảnh, keyword, tag.
- **Tự liên kết:** phân tích ký ức cũ, tạo link khi có tương đồng ý nghĩa.
- **Memory evolution (cốt lõi):** ký ức mới **kích hoạt cập nhật NGƯỢC** nội dung + tag của note
  CŨ → mạng tự tinh chỉnh, giữ nhất quán. Kết hợp cấu trúc [[Zettelkasten]] + quyết định do agent
  điều khiển. Thực nghiệm 6 foundation model vượt baseline SOTA.

## Liên hệ Second Brain
Đây là nền lý thuyết cho lớp **Memory Evolution v4.0** (xem [[Tool — Memory Evolution (tổng quan)]]):
note [[Zettelkasten]] ↔ trang wiki nối bằng wikilink; "cập nhật ngược note cũ" ↔ `evolve_neighbors`
+ `merge_page`/`supersede_claim`. So với [[Mem0]] (thiên extract→update fact), A-MEM thiên
**tổ chức mạng + tiến hoá liên kết**.

## Liên quan
- [[LLM Wiki Pattern by Andrej Karpathy]]
- [[Retrieval Augmented Generation]]
- [[Long-Context Language Model Inference]]
- [[Agentic RAG Taxonomy]]
- [[Agentic System with Latent Context]]
- [[AI Hermes (Nous Research)]]
- [[Agentic RAG]]
- [[AI Agent]]
- [[Long-Term Memory (AI)]]
- [[Pattern Completion (Memory)]]
- [[Neocortex (HippoRAG)]]
- [[Hippocampal Memory Indexing Theory]]

## Cập nhật [2026-07-23]

ARCH models (Autoregressive Conditional Heteroskedasticity models) là một lớp các mô hình thống kê được giới thiệu bởi Robert Engle vào năm 1982. Chúng được sử dụng để mô hình hóa và dự báo biến động (volatility) của chuỗi thời gian tài chính.

**Đặc điểm chính:**
*   **Heteroskedasticity có điều kiện:** Đặc điểm nổi bật của ARCH models là chúng cho phép phương sai của các sai số (error terms) trong một chuỗi thời gian thay đổi theo thời gian, phụ thuộc vào độ lớn của các sai số trong quá khứ. Điều này phản ánh thực tế rằng biến động thị trường thường có xu hướng cụm lại (volatility clustering) – các giai đoạn biến động cao có xu hướng theo sau các giai đoạn biến động cao, và ngược lại.
*   **Tự hồi quy (Autoregressive):** Phương sai có điều kiện (conditional variance) được mô hình hóa như một hàm của các bình phương sai số trong quá khứ.

**Lịch sử và tầm quan trọng:**
*   **Giải Nobel Kinh tế:** Robert Engle đã được trao giải Nobel Kinh tế năm 2003 cho công trình của mình về ARCH models, chứng minh rằng phương sai lợi nhuận là thay đổi theo thời gian và có thể tự dự báo.
*   **Nền tảng cho [[GARCH models]]:** ARCH models là tiền thân của [[GARCH models]] (Generalized Autoregressive Conditional Heteroskedasticity models), được Bollerslev (1986) tổng quát hóa và hiện là công cụ tiêu chuẩn cho định giá phái sinh và quản lý rủi ro thị trường.

**Liên quan đến [[Streaming Knowledge Compilation]]:**
Trong bối cảnh [[Streaming Knowledge Compilation]] và [[Online WiCER]], sự tồn tại của ARCH models và các mô hình biến động khác củng cố vai trò nền tảng của biến động trong tài chính định lượng. Điều này thúc đẩy việc sử dụng [[Abnormal Stock Volatility]] (dựa trên [[Realized Volatility]]) làm [[Materiality Signal (ϕt)]] để xác định các sự kiện tin tức quan trọng. Các mô hình này chứng minh rằng biến động không phải là ngẫu nhiên mà có thể được mô hình hóa và dự đoán, làm cho nó trở thành một tín hiệu có giá trị cho việc quản lý tri thức.

## Cập nhật [2026-07-24]

A-MEM (Agentic Memory) là hệ thống trí nhớ mang tính tác nhân (agentic memory system) dành cho các [[AI Agent]] dựa trên [[Large Language Model]], được công bố tại NeurIPS 2025 bởi Wujiang Xu và các cộng sự (arXiv:2502.12110). Hệ thống này giải quyết hạn chế của các phương pháp lưu trữ truyền thống vốn thiếu khả năng tổ chức phức tạp và độ thích ứng linh hoạt trên nhiều tác vụ khác nhau.

### Nguyên lý hoạt động và Cấu trúc
Lấy cảm hứng từ phương pháp [[Zettelkasten]] và [[Personal Knowledge Management]], A-MEM (Agentic Memory) tổ chức tri thức thành một mạng lưới liên kết chặt chẽ thông qua cơ chế lập chỉ mục và liên kết động (dynamic indexing and linking):
1. **Tạo ghi chú có cấu trúc:** Khi một ký ức mới được đưa vào, hệ thống tạo ra một ghi chú toàn diện chứa nhiều thuộc tính cấu trúc bao gồm mô tả ngữ cảnh, từ khóa (keywords) và thẻ (tags).
2. **Thiết lập liên kết ngữ nghĩa:** Hệ thống phân tích lịch sử trí nhớ để tìm ra các điểm tương đồng ý nghĩa và thiết lập các mối nối (links) tương ứng.
3. **Tiến hóa trí nhớ (Memory Evolution):** Quá trình nạp ký ức mới có thể kích hoạt việc cập nhật ngữ cảnh và thuộc tính của các ký ức lịch sử sẵn có, giúp hệ thống liên tục tinh chỉnh và làm sâu sắc thêm hiểu biết của mạng lưới [[Knowledge Graph]].

### Đánh giá hiệu quả
Các thử nghiệm thực nghiệm trên 6 mô hình nền tảng ([[Frontier LLMs]]) cho thấy A-MEM (Agentic Memory) mang lại sự cải thiện vượt trội so với các [[Long-Term Memory (AI)]] và baseline SOTA hiện có.

Xem thêm các khái niệm liên quan: [[Agentic RAG]], [[Mem0]], [[Zettelkasten]].
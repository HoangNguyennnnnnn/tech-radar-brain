---
type: concept
aliases:
- A-MEM
- Agentic Memory
- Bộ nhớ tác tử
source_count: 2
sources:
- 2026-06-21_250212110_A-MEM_Agentic_Memory_for_LLM_A
- 2026-07-23_260609877_OnlineWiCER-Streaming
status: review
tags:
- type/concept
updated: '2026-12-05'
summary: Hệ thống bộ nhớ tác nhân (AI Agent) tiên tiến giúp LLM tổ chức bộ nhớ linh
  hoạt, đạt hiệu năng vượt trội so với các baseline SOTA hiện có.
---

# A-MEM (Agentic Memory)

**A-MEM (Agentic Memory)** (còn gọi là *A-Mem*, *Agentic Memory*, *Bộ nhớ Agentic A-Mem*) là hệ thống bộ nhớ tác nhân ([[AI Agent]]) dành cho các [[Large Language Model|mô hình ngôn ngữ lớn]], lấy cảm hứng từ phương pháp ghi chú [[Zettelkasten]]. Hệ thống được thiết kế nhằm tối ưu hóa khả năng suy luận đa chặng phức tạp thông qua mạng lưới ghi chú nguyên tử và cơ chế tiến hóa bộ nhớ liên tục, đạt cải tiến vượt trội so với các baseline SOTA hiện có trong việc tổ chức bộ nhớ linh hoạt.

## Tổng quan và Quá trình Phát triển
A-MEM (Agentic Memory) (được biết đến qua bài báo khoa học *A-MEM: Agentic Memory for LLM Agents*, mã định danh `arXiv:2502.12110`) là một hệ thống bộ nhớ tác nhân tiên tiến. Nghiên cứu này được nộp lần đầu vào ngày 17 tháng 2 năm 2025 và trải qua lần sửa đổi cuối cùng vào ngày 8 tháng 10 năm 2025. Về mặt học thuật, công trình đã được chính thức chấp nhận tại hội nghị Neural Information Processing Systems (NeurIPS 2025).

## Kiến trúc Cốt lõi và Cơ chế Vận hành
A-MEM duy trì và phát triển hiệu quả thông qua hai cải tiến kiến trúc cốt lõi:
1. **Mạng lưới bộ nhớ liên kết qua ghi chú nguyên tử (atomic notes):** Các ghi chú mang nội dung nguyên tử được trang bị mô tả ngữ cảnh phong phú, hỗ trợ suy luận đa chặng (multi-hop) hiệu quả hơn. Hệ thống có khả năng thiết lập liên kết động (dynamic links) giữa các đơn vị bộ nhớ dựa trên thuộc tính chung và liên tục cập nhật mô tả bộ nhớ với thông tin ngữ cảnh mới nhận được.
2. **Cơ chế truy xuất có chọn lọc top-$k$ (selective top-$k$ retrieval):** Giúp tổ chức, duy trì và thực hiện [[Tool — Memory Evolution (tổng quan)|Memory Evolution]] một cách linh hoạt theo thời gian thực (công thức + ảnh hưởng của $k$: [[Retrieve Relative Memory]]).

Về mặt biểu diễn không gian ngữ nghĩa, trực quan hóa t-SNE chứng minh A-MEM tạo ra cấu trúc phân cụm embedding mạch lạc hơn đáng kể so với Base Memory (khi không có cơ chế tạo liên kết và tiến hóa bộ nhớ). Trong toàn bộ các thiết lập thực nghiệm, mô hình nhúng văn bản `all-minilm-l6-v2` được áp dụng đồng nhất.

## Hiệu quả Tài nguyên và Chi phí Vận hành
A-MEM đạt hiệu quả tính toán vượt trội nhờ khả năng tối ưu hóa token và độ trễ truy xuất:
- **Tiêu thụ Token:** Mỗi thao tác bộ nhớ chỉ yêu cầu khoảng 1,200 token (dao động từ 1,200–2,500 token tùy cấu hình tác vụ), giúp giảm 85–93% lượng token so với mức 16,900 token ở các phương pháp baseline như [[LoCoMo]] và MemGPT.
- **Chi phí Tài chính:** Chi phí tính toán cho mỗi thao tác bộ nhớ duy trì ở mức dưới $0.0003 khi gọi qua các dịch vụ API thương mại.
- **Thời gian Xử lý:** Đạt trung bình 5.4 giây trên mô hình GPT-4o-mini và giảm xuống còn 1.1 giây khi triển khai với Llama 3.2 1B lưu trữ cục bộ trên một GPU duy nhất.
- **Mức Sử dụng Bộ nhớ và Độ trễ Truy xuất (Bảng 4):**
  - A-MEM: Tiêu tốn 1.46 MB dung lượng bộ nhớ với thời gian truy xuất trung bình là $0.31 \pm 0.30\ \mu\text{s}$.
  - MemoryBank (đối chứng): Sử dụng cùng dung lượng 1.46 MB với thời gian truy xuất đạt $0.24 \pm 0.20\ \mu\text{s}$.

## Thực nghiệm và Hiệu năng
Các thí nghiệm thực nghiệm chuyên sâu được tiến hành trên sáu mô hình nền tảng ([[Frontier LLMs]]) khác nhau đã chứng minh rằng A-MEM đạt được những cải tiến vượt trội về hiệu năng so với các phương pháp và mô hình cơ sở tiên tiến hiện có trong việc quản lý và tổ chức [[Long-Term Memory (AI)]] cho các hệ thống [[Agentic RAG]] và [[LLM Agents & Frameworks]].

### Đánh giá Thực nghiệm trên Benchmark LoCoMo
Hệ thống A-MEM được đánh giá trên tập dữ liệu [[LoCoMo]] qua 5 danh mục tác vụ QA: Multi Hop, Temporal, Open Domain, Single Hop và Adversarial (Adversial), sử dụng các chỉ số chính gồm [[F1 Score]] (cân bằng giữa precision và recall) và [[BLEU]]-1 (đo độ trùng khớp từ vựng với đáp án gốc).

#### Hiệu năng trên các Mô hình Ngôn ngữ Nền tảng
- **So với các baseline:** Trên các mô hình không phải GPT, A-MEM luôn vượt trội hơn 4 phương pháp baseline ([[LoCoMo]], ReadAgent, MemoryBank, MemGPT) trên mọi danh mục tác vụ. Đối với các mô hình nền tảng dựa trên GPT, A-MEM đạt hiệu suất ít nhất gấp đôi so với các baseline trong các nhiệm vụ Multi-Hop đòi hỏi chuỗi suy luận phức tạp.

| Mô hình Nền tảng | [[F1 Score]] Trung bình (%) | [[BLEU]]-1 (%) | Độ dài Token Trung bình |
| :--- | :--- | :--- | :--- |
| GPT-4o | 32.86% | 23.76% | 1,216 |
| GPT-4o-mini | 27.02% | 20.09% | 2,520 |
| Qwen2.5 1.5b | 18.23% | 11.94% | 1,300 |
| 3b | 12.57% | 9.01% | 1,137 |

#### Đánh giá Chi tiết theo Danh mục Tác vụ (F1 Score)
Khi tích hợp với Claude 3.5 Haiku và DeepSeek-R1-32B trên tập dữ liệu [[LoCoMo]], hiệu năng [[F1 Score]] chi tiết theo từng loại tác vụ được ghi nhận:

| Mô hình | Multi Hop | Temporal | Open Domain | Single Hop | Adversarial |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Claude 3.5 Haiku | 29.70 | 31.54 | 11.42 | 42.60 | 13.65 |
| DeepSeek-R1-32B | 15.02 | 14.64 | 14.81 | 15.37 | 27.92 |

#### Hiệu năng Chuyên sâu trong Tác vụ Suy luận Multi-Hop
- **Với Qwen2.5-1.5b:** A-MEM đạt điểm [[ROUGE]]-L là 27.23, vượt trội gấp gần 6 lần so với 4.68 của baseline [[LoCoMo]] và 2.81 của ReadAgent.
- **Với GPT-4o-mini:** A-MEM đạt kết quả vượt bậc so với [[LoCoMo]] trên nhiều thang đo:
  - [[ROUGE]]-L: 44.27 (so với 18.09 của LoCoMo).
  - [[METEOR]]: 23.43 (so với 7.61 của LoCoMo).
  - [[SBERT Similarity]]: 70.49 (so với 52.30 của LoCoMo).

### Hiệu năng trên Benchmark DialSim
Trên tập dữ liệu [[DialSim]], A-MEM đạt điểm [[F1 Score]] là 3.45, ghi nhận mức cải thiện 35% so với [[LoCoMo]] (2.55) và cao hơn 192% so với MemGPT (1.18).

Các chỉ số toàn diện của A-MEM trên [[DialSim]] (theo Bảng 2):

| Chỉ số Đánh giá | Kết quả Đạt được |
| :--- | :--- |
| [[F1 Score]] | 3.45 |
| [[BLEU]]-1 | 3.37 |
| [[ROUGE]]-L | 3.54 |
| [[ROUGE]]-2 | 3.60 |
| [[METEOR]] | 2.05 |
| [[SBERT Similarity]] | 19.51 |

### Nghiên cứu Triệt tiêu (Ablation Study)
Nghiên cứu triệt tiêu cấu trúc đã chứng minh vai trò thiết yếu của hai thành phần: Link Generation (LG - Tạo liên kết) và [[Tool — Memory Evolution (tổng quan)|Memory Evolution]] (ME - Tiến hóa bộ nhớ).

- Khi loại bỏ đồng thời cả hai mô-đun (w/o LG & ME), hiệu suất hệ thống suy giảm nghiêm trọng, rõ rệt nhất ở các nhiệm vụ Multi-Hop và Open Domain:
  - Điểm [[F1 Score]] tổng thể giảm sút từ 27.02 xuống còn 9.65.
  - Riêng trong tác vụ Multi-Hop (theo Bảng 3), cấu hình đầy đủ của A-MEM đạt $\text{F1} = 27.02$ và $\text{BLEU-1} = 20.09$, trong khi phiên bản loại bỏ hoàn toàn (w/o LG & ME) chỉ đạt $\text{F1} = 9.65$ và $\text{BLEU-1} = 7.09$.
- Khi phân tích biến thể chỉ giữ lại mô-đun LG (w/o ME), kết quả trung bình vẫn cao hơn rõ rệt so với phương án loại bỏ cả hai thành phần, khẳng định việc tạo dựng mạng lưới liên kết giữa các bộ nhớ là nền tảng cốt lõi cho khả năng truy xuất chính xác.

## Liên quan
- [[Vòng designer tiến hoá skill từ ca khó]]
- [[Bộ nhớ ưu tiên episode thô (gated consolidation)]]
- [[ARC-AGI Stream]]
- [[Memcached]]
- [[Mem0]]
- [[Ứng dụng Thực tế của Biên dịch Ngữ cảnh Tiềm ẩn]]
- [[samflipppy (.brain folder)]]
- [[Kiến trúc — Trí nhớ hội thoại (chọn hướng SOTA)]]
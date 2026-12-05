---
type: concept
aliases:
- Lượng tử hóa sau huấn luyện
- PTQ
tags:
- type/concept
sources:
- 2026-09-19_arxiv_221017323_GPTQ_Accurate_Post-Training_Qu
updated: '2026-12-06'
status: draft
source_count: 1
summary: Lượng tử hoá mô hình ĐÃ huấn luyện bằng ít dữ liệu hiệu chỉnh, không huấn
  luyện lại — đối lập quantization-aware training.
---

# Post-Training Quantization (PTQ)

**Post-Training Quantization** (lượng tử hoá sau huấn luyện) là kỹ thuật lượng tử hoá mô hình **đã huấn luyện** bằng tài nguyên khiêm tốn — thường vài nghìn mẫu dữ liệu và vài giờ tính toán — thay vì huấn luyện lại. PTQ cho phép giảm độ chính xác số học (bit‑width) của trọng số và/hoặc activation mà không cần tái‑huấn luyện toàn bộ mô hình, nhờ đó **giảm kích thước và tăng tốc độ suy luận** của các mô hình ngôn ngữ lớn (LLM).  

Nhóm còn lại là **lượng tử hoá trong huấn luyện** (quantization‑aware training): lượng tử khi huấn luyện lại / finetune, dùng một cơ chế xấp xỉ đạo hàm cho phép làm tròn. PTQ đặc biệt hấp dẫn với mô hình khổng lồ ([[Large Language Model]]), nơi cả huấn luyện lại lẫn finetune đều rất đắt [GPTQ paper](https://arxiv.org/abs/2210.17323).

## Cách làm phổ biến
Các phương pháp chính xác lượng tử **từng lớp** hoặc từng khối nhỏ các lớp liên tiếp, mỗi lớp giải một bài toán tái tạo đầu ra (xem [[Optimal Brain Quantization (OBQ)]]) [GPTQ paper](https://arxiv.org/abs/2210.17323):

- **AdaRound** — làm tròn phụ thuộc dữ liệu, ủ (annealing) một số hạng phạt kéo trọng số về điểm lưới.  
- **BitSplit** — dựng giá trị lượng tử từng bit với mục tiêu bình phương lỗi phần dư.  
- **AdaQuant** — tối ưu trực tiếp bằng straight‑through estimate.  
- **BRECQ** — đưa Fisher information vào mục tiêu, tối ưu chung các lớp trong một residual block.  
- **OBQ** — tổng quát hoá Optimal Brain Surgeon (bậc hai) cho lượng tử hoá.  

Các phương pháp này tốt tới khoảng 100 triệu tham số trong vài giờ GPU nhưng khó mở rộng lớn hơn [GPTQ paper](https://arxiv.org/abs/2210.17323).

## Quy trình PTQ
Quy trình PTQ thường bao gồm các bước sau:

1. **Thu thập mẫu**: Lấy một tập con ngẫu nhiên (few‑thousand samples) từ tập dữ liệu gốc.  
2. **Thu thập thống kê**: Chạy mô hình trên các mẫu này để ghi lại phân phối của activation và trọng số.  
3. **Lựa chọn chiến lược lượng tử hoá**: Áp dụng các thuật toán như **[[GPTQ]]**, **[[AWQ (Activation-aware Weight Quantization)]]**, **[[ZeroQuant]]**, **[[RTN (Round-to-Nearest)]]**, hoặc **[[Layer-wise quantization]]** để quyết định cách giảm bit‑width (ví dụ: 8‑bit, 4‑bit).  
4. **Áp dụng và kiểm tra**: Thực hiện lượng tử hoá, sau đó đánh giá độ suy giảm hiệu năng (accuracy drop) trên tập validation.  

Với yêu cầu **vài nghìn mẫu** và **vài giờ** tính toán, PTQ trở thành một giải pháp thực tiễn cho việc **triển khai nhanh** các mô hình như **[[OPT (Open Pre-trained Transformer)]]**, **[[Llama 3.1 8B]]**, hoặc các mô hình tùy chỉnh trong môi trường doanh nghiệp. Nhờ giảm kích thước mô hình, PTQ còn giúp giảm chi phí bộ nhớ và băng thông khi truyền tải mô hình qua mạng, đồng thời giảm thời gian khởi tạo (cold‑start) trong các hệ thống **[[AI Agent]]** và **RAG (Retrieval‑Augmented Generation)**.

## PTQ cho mô hình ngôn ngữ lớn
- **ZeroQuant**, **LLM.int8()**, **nuQmm** chọn kỹ độ mịn lượng tử (vd vector‑wise) nhưng rốt cuộc chỉ làm tròn tới mức gần nhất (RTN) để giữ thời gian chạy [GPTQ paper](https://arxiv.org/abs/2210.17323).  
- LLM.int8() nhận thấy vài chiều activation có outlier phá hỏng lượng tử ở mô hình lớn, nên giữ các chiều đó ở độ chính xác cao hơn; ZeroQuant thêm knowledge distillation theo lớp nhưng chỉ tới mô hình 1.3B (khoảng 3 giờ) [GPTQ paper](https://arxiv.org/abs/2210.17323).  
- RTN chỉ giữ được chính xác ở khoảng 8‑bit; [[GPTQ]] là PTQ đầu tiên đưa mô hình trăm tỷ tham số xuống **3–4 bit** mà gần như không mất perplexity (OPT‑175B trong khoảng 4 giờ GPU) [GPTQ paper](https://arxiv.org/abs/2210.17323).

## Liên quan
- [[AWQ (Activation-aware Weight Quantization)]]
- [[Amortized Compression]]
- [[Kỹ thuật Tokenization và Biểu diễn Không gian Vector trong LLM]]
- [[Huấn luyện tiền liên tục (Continual Pre-training)]]
- [[GPTQ]]
- [[Optimal Brain Quantization (OBQ)]]
- [[Nén mô hình ngôn ngữ lớn]]
- [[KV Cache Optimization]] — lượng tử hoá cũng được dùng cho [[KV Cache|KV cache]]

---  

*Liên kết liên quan*: [[GPTQ]], [[GPTQ — Bảng số liệu (nguồn)]], [[AWQ (Activation-aware Weight Quantization)]], [[AWQ (Activation-aware Weight Quantization) — Bảng số liệu (nguồn)]], [[ZeroQuant]], [[RTN (Round-to-Nearest)]], [[Layer-wise quantization]], [[OPT (Open Pre-trained Transformer)]].
---
source_count: 1
sources:
- '[[2026-07-23_220513147_Matryoshka|2026-07-23 220513147 Matryoshka]]'
status: draft
summary: Kỹ thuật học biểu diễn vector đa tỉ lệ lồng nhau, giúp giảm kích thước embedding
  mà không làm giảm độ chính xác.
tags:
- type/concept
type: concept
updated: '2026-07-24'
aliases: []
---

# Matryoshka Representation Learning (MRL)

- **Type:** Kỹ thuật Biểu diễn Vector & Nén Không gian Đặc trưng (Vector Embedding Compression Technique)
- **Aliases:** [[Matryoshka Representation Learning|MRL]], [[Matryoshka Representations]], MRL-AC, MRL-E
- **Tóm tắt:** [[Matryoshka Representation Learning]] (MRL) cho phép học các biểu diễn vector đa tỉ lệ (multi-scale [[Thuật toán — Embeddings (EmbeddingGemma)|embeddings]]) lồng nhau, giúp giảm kích thước embedding tới $14\times$ trên [[ImageNet Benchmark and Datasets|ImageNet-1K]] mà không làm giảm độ chính xác.

## Kiến trúc và Phương pháp Tối ưu hóa

[[Matryoshka Representation Learning]] được thiết kế dựa trên ý tưởng búp bê Nga, nơi các chiều vector nhỏ hơn nằm gọn bên trong các chiều vector lớn hơn. Cụ thể, tập hợp các chiều không gian lồng nhau được tối ưu hóa cho ResNet50 bao gồm:
\[ M = \{8, 16, 32, 64, 128, 256, 512, 1024, 2048\} \]
Trong khi đó, đối với ViT-B/16 và BERT-Base, các chiều lồng nhau được chọn là:
\[ M = \{12, 24, 48, 96, 192, 384, 768\} \]

Độ phức tạp của tập hợp các chiều được chọn $M$ thỏa mãn điều kiện lực lượng tập hợp nhỏ hơn logarit của tổng số chiều $d$:
\[ |M| \leq \lfloor \log(d) \rfloor \]

Các biến thể huấn luyện của MRL bao gồm:
- **MRL chuẩn:** Thêm các đầu ra tuyến tính (fully connected heads) tương ứng với từng kích thước trong $M$, gây ra khoảng $8\text{MB}$ chi phí lưu trữ phụ trội so với mô hình gốc.
- **MRL-E:** Sử dụng chung một đầu ra duy nhất (shared head) cho lớp fully connected cuối cùng, giúp loại bỏ hoàn toàn chi phí lưu trữ phụ trội so với ResNet50.
- **MRL-8boost / MRL-8+16boost:** Các biến thể tăng cường trọng số tầm quan trọng tương ứng với vector trọng số tầm quan trọng $c_m$ trong khoảng $M = [2, 1, 1, 1, 1, 1, 1, 1, 1]$ hoặc $M = [2, 1.5, 1, 1, 1, 1, 1, 1, 1]$, giúp cải thiện độ chính xác Top-1 tới $3\%$ ở chiều $d = 8$.

## Cấu hình Thực nghiệm và Hiệu năng Hứng chịu

Các mô hình sử dụng ResNet50 trên [[ImageNet Benchmark and Datasets|ImageNet-1K]] (khoảng $1.3\text{M}$ mẫu huấn luyện, $50\text{K}$ mẫu truy vấn qua $1000$ lớp) được huấn luyện với tốc độ học $0.475$ dùng lịch trình cyclic, kích thước batch $256$ mỗi GPU, hệ số momentum $0.9$, bộ tối ưu hóa SGD cùng weight decay $1e-4$. Các thực nghiệm tìm kiếm lân cận gần nhất gần đúng ([[Approximate Nearest Neighbor]] Search) qua [[Approximate Nearest Neighbor]] sử dụng chỉ mục HNSW (với tham số $M = 32$) chạy trên CPU Intel Xeon $2.20\text{GHz}$ $24$ nhân, trong khi tìm kiếm chính xác thực hiện trên $2\times$ GPU [[NVIDIA]] A100-SXM4 ($40\text{GB}$ RAM mỗi card) với [[FlashAttention|CUDA 11.0]].

Độ phức tạp tính toán thời gian tìm kiếm được phân định rõ giữa tìm kiếm chính xác và tìm kiếm qua HNSW:
- **Tìm kiếm chính xác (Exact Search):** $\mathcal{O}(dkN)$
- **Tìm kiếm HNSW:** $\mathcal{O}(dk \log(N))$

Trong đó $N$ là kích thước cơ sở dữ liệu, $d$ là kích thước biểu diễn, và $k$ là số lượng láng giềng.

Bảng so sánh hiệu năng của các mô hình MRL tại các kích thước biểu diễn khác nhau trên tập kiểm tra bao gồm:

| Mô hình | Kích thước Biểu diễn ($d$) | Top-1 Accuracy (%) | Độ đo / Ghi chú |
| :--- | :--- | :--- | :--- |
| ALIGN (Gốc) | 12 | 11.90% | [[Cosine similarity]]: $0.27$ |
| ALIGN-MRL | 12 | 43.57% | [[Cosine similarity]]: $0.49$ |
| JFT-ViT | 12 | 27.07% | - |
| JFT-ViT-MRL | 12 | 53.61% | - |
| JFT-ViT-MRL-E | 12 | 51.54% | - |
| ALIGN (Gốc) | 768 | 68.00% | - |
| ALIGN-MRL | 768 | 67.85% | - |
| JFT-ViT | 768 | 72.10% | - |
| JFT-ViT-MRL | 768 | 71.85% | - |
| JFT-ViT-MRL-E | 768 | 71.31% | - |
| BERT-FF (Baseline) | 12 | 60.12% | MLM validation accuracy |
| BERT-MRL | 12 | 59.92% | MLM validation accuracy |
| BERT-FF (Baseline) | 768 | 65.54% | MLM validation accuracy |
| BERT-MRL | 768 | 65.00% | MLM validation accuracy |

## Hệ thống Truy hồi và Phân loại Thích ứng (Adaptive Retrieval & Cascade)

Kết hợp MRL với [[Adaptive Retrieval (MRL)|Adaptive Retrieval]] và phân loại thích ứng ([[Adaptive Classification (MRL)]]) cho phép hệ thống đạt được hiệu suất vượt trội. Hệ thống [[Adaptive Retrieval and Classification|truy hồi thích ứng]] sử dụng chiều lọc ngắn (shortlist dimension $D_s$) và chiều truy hồi đầy đủ ($D_r$). 

- Trên [[ImageNet Benchmark and Datasets|ImageNet-1K]] ($1.3\text{M}$ mẫu database, $50\text{K}$ mẫu query), hệ thống [[Adaptive Retrieval (MRL)]] với $D_s = 16$ và $D_r = 2048$ đạt độ chính xác Top-1 tương đương tìm kiếm đơn nhịp (single-shot retrieval) với $d = 2048$, nhưng tiết kiệm khoảng $128\times$ chi phí FLOPs lý thuyết và tăng tốc độ thực tế lên tới $14\times$ wall-clock time.
- Trên [[ImageNet Benchmark and Datasets|ImageNet-4K]] (~$4.2\text{M}$ mẫu database, ~$200\text{K}$ mẫu query qua $4202$ lớp), phương pháp mang lại tốc độ lý thuyết nhanh hơn $\sim 32\times$ và tốc độ thực tế nhanh hơn $\sim 6\times$. Chi phí tìm kiếm chính xác cho ImageNet-4K là $8.6\text{ GFLOPs}$ mỗi query (so với $2.6\text{ GFLOPs}$ của ResNet50 trên [[ImageNet Benchmark and Datasets|ImageNet-1K]]).
- Mô hình MRL-AC đạt độ chính xác $76.30\%$, tương đương mô hình Feed-Forward cố định $512$ chiều trong khi kích thước kỳ vọng chỉ khoảng $37$ chiều.

Các cấu hình tầng lọc (shortlist cascade) với kích thước biểu diễn $d = 8$ cho kết quả cụ thể:
- Cascade `200→100→50→25→10`: Top-1 đạt $70.22\%$, mAP@10 đạt $64.06\%$.
- Cascade `400→200→50→25→10`: Top-1 đạt $70.46\%$, mAP@10 đạt $64.43\%$.
- Cascade `800→400→200→50→10`: Top-1 đạt $70.58\%$, mAP@10 đạt $64.62\%$.

## Đánh giá Oracle và Cải thiện Học liên tục Dài hạn (Long-tail Continual Learning)

Phân tích tập xác thực [[ImageNet Benchmark and Datasets|ImageNet-1K]] cho thấy có $18.46\%$ mẫu bị dự đoán sai ở mọi kích thước biểu diễn (luôn sai), trong khi $81.54\%$ còn lại cấu thành độ chính xác Oracle. Tỷ lệ mẫu được dự đoán đúng lần đầu tiên tại các kích thước lần lượt là: $67.46\%$ ($d=8$), $8.78\%$ ($d=16$), $2.58\%$ ($d=32$), $1.35\%$ ($d=64$), $0.64\%$ ($d=128$), $0.31\%$ ($d=256$), $0.20\%$ ($d=512$), $0.12\%$ ($d=1024$), và $0.06\%$ ($d=2048$).

Trong các thiết lập học liên tục long-tail, MRL giúp cải thiện độ chính xác tới $2\%$ cho các lớp mới thuộc phần đuôi phân bố (novel-tail classes) và nâng cao hiệu năng trên ImageNet-A thêm $0.6\%$ (tương đương mức tăng tương đối $20\%$). Mã nguồn và các mô hình tiền huấn luyện được mã nguồn mở tại [GitHub RAIVNLab MRL](https://github.com/RAIVNLab/MRL).

## Liên quan
- [[Latent Context Compilation]]
- [[Encoder-decoder compressor]]
- [[Nén mô hình ngôn ngữ lớn]]
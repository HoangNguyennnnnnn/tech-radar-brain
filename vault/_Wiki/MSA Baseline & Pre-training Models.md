---
type: concept
tags:
- type/concept
sources:
- 2026-09-21_arxiv_260613392_MiniMax_Sparse_Attention
updated: '2026-12-06'
status: draft
source_count: 1
aliases: ["MSA Baseline Model", "MSA Pre-training Models", "MSA Pilot Model", "MSA-PT", "MSA-CPT"]
summary: "Tổng quan chi tiết về mô hình baseline, mô hình pilot và hai chiến lược tiền huấn luyện (MSA-PT, MSA-CPT) trong MiniMax Sparse Attention."
---

# MSA Baseline & Pre-training Models

**Loại:** Sub-page / Thông số Kỹ thuật
**Tóm tắt:** Tổng quan chi tiết về cấu trúc mô hình thử nghiệm (baseline model), mô hình pilot và hai chiến lược tiền huấn luyện (MSA-PT và MSA-CPT) trong kiến trúc chú ý thưa [[MiniMax Sparse Attention]].
**Aliases:** MSA Baseline Model, MSA Pre-training Models, MSA Pilot Model, MSA-PT, MSA-CPT.

## Kiến trúc Mô hình Baseline và Pilot

Trong nghiên cứu phát triển [[MiniMax Sparse Attention]], các thực nghiệm được tiến hành trên hai quy hình mô hình chính: mô hình thử nghiệm tiêu chuẩn (MSA Baseline Model) và mô hình pilot (MSA Pilot Model). Cả hai mô hình đều kết hợp cơ chế chú ý thưa với kiến trúc Mixture-of-Experts (MoE).

* **MSA Baseline Model**: Mô hình thử nghiệm có quy mô lớn gồm 41 lớp Transformer (bao gồm 3 lớp dense đầu tiên và 38 lớp MoE). Tổng số tham số của mô hình đạt khoảng 109B (tỷ) tham số, với 6B tham số kích hoạt trên mỗi token.
  * Kích thước không gian ẩn: $d_{\rm model}=3072$.
  * Kích thước từ vựng (vocabulary): 200K token.
  * Cấu hình Attention: Áp dụng [[Grouped-Query Attention]] (GQA) với 64 query head, 4 KV head, chiều mỗi head (head dimension) là 128 và chiều RoPE là 64.
  * Cấu hình MoE: Mỗi lớp MoE bao gồm 128 routed expert và 1 shared expert, chọn top-4 routed expert trong quá trình định tuyến.

* **MSA Pilot Model**: Mô hình pilot có tổng cộng 10.53B tham số và 1.47B tham số kích hoạt cho mỗi token, phục vụ các thử nghiệm cấu hình thu nhỏ.
  * Số lớp: 16 lớp.
  * Kích thước không gian ẩn: $d_{\rm model}=2048$.
  * Kích thước từ vựng: 200K token.
  * Cấu hình Attention: Cơ chế GQA gồm 32 query head và 4 KV head.
  * Cấu hình MoE: Gồm 64 expert và sử dụng chiến lược định tuyến top-4.

| Chi tiết thông số | MSA Baseline Model | MSA Pilot Model |
| :--- | :--- | :--- |
| **Tổng số tham số** | ~109B | 10.53B |
| **Tham số kích hoạt / token** | 6B | 1.47B |
| **Cấu trúc Lớp** | 41 lớp (3 dense + 38 MoE) | 16 lớp |
| **Kích thước ẩn ($d_{\rm model}$)** | 3072 | 2048 |
| **Kích thước Từ vựng** | 200K token | 200K token |
| **Query Head / KV Head** | 64 / 4 | 32 / 4 |
| **Chiều Head / Chiều RoPE** | Head dim: 128 / RoPE dim: 64 | Không công bố chi tiết |
| **Cấu hình MoE Expert** | 128 routed + 1 shared (Top-4) | 64 experts (Top-4) |

## Thiết lập Huấn luyện Thưa và Chú ý theo Block

Trong quá trình huấn luyện và đánh giá thưa, các mô hình MSA chia nhỏ chuỗi ngữ cảnh thành các block key-value:
* Kích thước block key-value được cố định ở mức $B_{k}=128$.
* Mô hình duy trì $k=16$ block key-value cho mỗi query và nhóm GQA.

Trong thực nghiệm mở rộng ngữ cảnh dài (long-context extension), tổng số key-value token được mô hình tham chiếu cho mỗi query và nhóm GQA được xác định theo công thức:
\[
kB_{k} = 16 \times 128 = 2{,}048
\]

## Phương pháp Tiền Huấn luyện: MSA-PT và MSA-CPT

Tất cả các mô hình MSA đều được đào tạo dưới tổng ngân sách huấn luyện (total training budget) là 3T (trillion) token. Quá trình tiền huấn luyện được chia thành hai nhánh tiếp cận chính:

### 1. MSA-PT (Pre-trained from Scratch)
Mô hình MSA-PT được huấn luyện từ đầu (from scratch) với quy trình được phân bổ như sau:
* **Khởi động Indexer**: Dành 40B token đầu tiên để tiến hành khởi động indexer (xem [[Indexer Warmup]]).
* **Duy trì Huấn luyện Thưa**: Sau 40B token khởi động, mô hình duy trì huấn luyện thưa (sparse training) liên tục cho toàn bộ phần còn lại của tổng ngân sách 3T token.

### 2. MSA-CPT (Continual Pre-training)
MSA-CPT thực hiện quy trình [[Huấn luyện tiền liên tục (Continual Pre-training)]] dựa trên một mô hình nền tảng đã qua đào tạo trước đó:
* **Checkpoint ban đầu**: Bắt đầu từ một checkpoint GQA Full-Attention đã trải qua huấn luyện trên 2.6T token.
* **Chuyển đổi lớp Attention**: Thay thế hoàn toàn cơ chế dense attention bằng lớp chú ý thưa MSA.
* **Đào tạo tiếp nối**: Tiếp tục huấn luyện mô hình trong 400B token tiếp theo để cán mốc tổng ngân sách 3T token. In 400B token này, 40B token đầu tiên được sử dụng làm giai đoạn [[Indexer Warmup]] cho indexer.
* **Thực nghiệm Ngữ cảnh Dài**: Trong giai đoạn mở rộng ngữ cảnh dài cho MSA-CPT, mô hình chạy khoảng 140B token huấn luyện ngữ cảnh dài xuất phát từ checkpoint sparse CPT, duy trì tham chiếu $kB_{k}=16\times 128=2{,}048$ key-value token cho mỗi query và nhóm GQA.

## Liên quan
- [[MiniMax Sparse Attention — Bảng số liệu (nguồn)]]
- [[Sparse KL Alignment Loss]]
- [[Attention Sink in MSA]]
- [[MSA GPU Kernels & Acceleration]]
- [[MSA Main Branch]]
- [[MSA Index Branch]]
---
type: concept
tags:
- type/concept
sources:
- 2026-10-14_arxiv_240419756_KAN_Kolmogorov-Arnold_Networks
updated: '2026-12-06'
status: draft
source_count: 1
aliases: ["MLPs", "Multi-Layer Perceptrons", "Mạng Perceptron Đa Lớp"]
summary: "Multi-Layer Perceptrons (MLP) là mạng neuron truyền thẳng đa lớp độ rộng cố định, chịu ảnh hưởng bởi quên thảm khốc và Curse of Dimensionality."
---

# Multi-Layer Perceptrons (MLP)

Multi-Layer Perceptrons (MLP) là các mạng neuron truyền thẳng đa lớp hoạt động với độ rộng cố định, chịu ảnh hưởng bởi hiện tượng quên thảm khốc và khác biệt so với các kiến trúc như [[Kolmogorov-Arnold Networks (KAN)]] hay [[Learnable Activation Networks|Learnable activation networks (LANs)]].

## Đặc điểm Kiến trúc và Cấu hình

Trong các nghiên cứu và so sánh mô hình, các **MLPs** thường được thiết lập với độ rộng cố định là 5, trong khi độ sâu được quét trong tập hợp $\{2,3,4,5,6\}$ và các hàm kích hoạt được chọn từ tập $\{\text{Tanh},\text{ReLU},\text{SiLU}\}$. 

Khác với [[Kolmogorov-Arnold Networks (KAN)]] – vốn tận dụng biểu diễn thấp chiều nội tại của hàm số để vượt qua [[Kolmogorov-Arnold Representation Theorem|Kolmogorov-Arnold representation theorem]] và Định lý xấpซỉ phổ quát (Universal Approximation Theorem - UAT) – MLP vốn chịu ảnh hưởng bởi Lời nguyền số chiều (Curse of Dimensionality - COD) khiến số lượng neuron $N$ tăng theo hàm mũ với chiều dữ liệu $d$. Bên cạnh đó, MLP hoàn toàn không có khái niệm "làm mịn" (fine-graining) giống như KAN.

## Luật Tỷ lệ Thần kinh (Neural Scaling Laws)

Luật tỷ lệ thần kinh của các mô hình liên quan được mô tả bởi công thức tổng quát:
\[ \ell \propto N^{-\alpha} \]
Trong đó:
- $\ell$ là test RMSE (sai số bình phương trung bình trên tập kiểm tra).
- $N$ là số lượng tham số của mô hình.
- $\alpha$ là số mũ tỷ lệ.

## Vấn đề Cập nhật và Quên Thảm khốc

Một hạn chế lớn của **MLP** là khi tiếp nhận các mẫu dữ liệu mới, MLP sẽ tiến hành tái mô hình hóa toàn bộ vùng không gian miền giá trị, dẫn trực tiếp đến hiện tượng quên thảm khốc ([[Catastrophic Forgetting]]).

## Liên quan
- [[Kolmogorov-Arnold Networks (KAN) — Bảng số liệu (nguồn) — 1. Các hàm đặc biệt (Special Functions) và Kiểm định hình thái]]
- [[Multi-Layer Perceptron]]
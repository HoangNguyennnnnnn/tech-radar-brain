---
type: concept
tags:
- type/concept
sources:
- 2026-10-04_arxiv_260803244_UniNav_A_Unified_World-Action_
updated: '2026-12-06'
status: draft
source_count: 1
aliases: ["Mục tiêu Flow-Matching hợp nhất", "UniNav Flow-Matching Loss"]
summary: "Unified Flow-Matching Objective là hàm mục tiêu tối ưu đồng thời sinh video và dự đoán quỹ đạo hành động trong khung UniNav."
---

# Unified Flow-Matching Objective

**Unified Flow-Matching Objective** là hàm mục tiêu hợp nhất được thiết kế để tối ưu hóa đồng thời khả năng sinh video và dự đoán quỹ đạo hành động trong khung quản lý tri thức của [[UniNav]].

*   **Aliases**: Mục tiêu Flow-Matching hợp nhất, UniNav Flow-Matching Loss.
*   **Trang cha**: [[UniNav]]
*   **Các khái niệm liên quan**: [[Flow Matching]], [[Waypoint tokens]], [[Geometry-aware camera tokens]].

## Cơ sở toán học của Flow-Matching

Trong kiến trúc [[UniNav]], cơ chế [[Flow Matching]] được áp dụng cho từng phương thức (modality) $m$. Đối với mỗi modality, trạng thái nhiễu $\mathbf{z}_{m}$ và vận tốc mục tiêu (target velocity) $\mathbf{u}_{m}$ được định nghĩa cụ thể như sau:

*   **Trạng thái nhiễu**:
    \[\mathbf{z}_{m}=(1-\sigma_{m})\mathbf{x}_{m}+\sigma_{m}\boldsymbol{\epsilon}_{m}\]
*   **Vận tốc mục tiêu**:
    \[\mathbf{u}_{m}=\boldsymbol{\epsilon}_{m}-\mathbf{x}_{m}\]

Trong đó, $\mathbf{x}_{m}$ đại diện cho dữ liệu sạch và $\boldsymbol{\epsilon}_{m}$ là nhiễu Gaussian.

## Các thành phần hàm mất mát (Loss Components)

Hệ thống tối ưu hóa song song hai nhiệm vụ chính thông qua các hàm mất mát thành phần:

### Mất mát Video (Video Loss)
Mất mát video $\mathcal{L}_{\mathrm{vid}}$ được sử dụng để huấn luyện khả năng tạo sinh các khung hình, tối ưu hóa theo công thức:
\[\mathcal{L}_{\mathrm{vid}}=\left\|v_{\theta,\mathrm{vid}}(\mathbf{z},\sigma)-\mathbf{u}_{\mathrm{vid}}\right\|_{2}^{2}\]

### Mất mát Quỹ đạo (Trajectory Loss)
Việc dự đoán các [[Waypoint tokens]] (quỹ đạo điểm mốc) được giám sát chặt chẽ bởi SmoothL1 loss. Công thức tính toán cho $K$ điểm mốc trên 3 chiều không gian ($d=1$ đến $3$) là:
\[\mathcal{L}_{\mathrm{traj}}=\sum_{k=1}^{K}\sum_{d=1}^{3}\mathrm{SmoothL1}\left(v_{\theta,\mathrm{traj},k,d}(\mathbf{z},\sigma),\mathbf{u}_{\mathrm{traj},k,d}\right)\]

## Tổng mục tiêu và Chiến lược huấn luyện hỗn hợp

Tổng mục tiêu huấn luyện ($\mathcal{L}$) của [[UniNav]] là sự kết hợp có trọng số của các thành phần mất mát video, quỹ đạo và camera (liên quan đến [[Geometry-aware camera tokens]]):

\[\mathcal{L}=\lambda_{\mathrm{vid}}m_{\mathrm{vid}}\mathcal{L}_{\mathrm{vid}}+\lambda_{\mathrm{traj}}m_{\mathrm{traj}}\mathcal{L}_{\mathrm{traj}}+\lambda_{\mathrm{cam}}m_{\mathrm{cam}}\mathcal{L}_{\mathrm{cam}}\]

### So sánh các biến thể trong Mixed training strategy

Để tận dụng tối đa các nguồn dữ liệu khác nhau, [[UniNav]] áp dụng chiến lược huấn luyện hỗn hợp (Mixed training strategy) thông qua việc điều chỉnh các tham số mặt nạ ($m$):

| Loại dữ liệu | Thành phần giám sát | Cấu hình tham số mặt nạ | Mục tiêu chính |
| :--- | :--- | :--- | :--- |
| **Video-only** | Chỉ Video | $m_{\mathrm{traj}}=0$ | Tận dụng dữ liệu video quy mô lớn không có nhãn quỹ đạo. |
| **Full-labeled** | Video + Trajectory + Camera | $m_{\mathrm{vid}}, m_{\mathrm{traj}}, m_{\mathrm{cam}} = 1$ | Tối ưu hóa toàn diện khả năng hiểu thế giới và điều hướng. |

Chiến lược này cho phép mô hình học được các đặc trưng thị giác mạnh mẽ từ dữ liệu video đại trà trong khi vẫn đảm bảo độ chính xác của các hành động điều hướng thông qua dữ liệu có nhãn quỹ đạo chuyên biệt.

## Liên quan
- [[UniNav-Full]]
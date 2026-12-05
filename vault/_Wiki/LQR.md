---
type: concept
tags:
- type/concept
sources:
- 2026-10-04_arxiv_260903602_SV-WAM_An_Efficient_Surround-V
updated: '2026-12-06'
status: draft
source_count: 1
aliases: ["Linear Quadratic Regulator"]
summary: "LQR là bộ điều khiển tuyến tính bậc hai được SV-WAM ứng dụng để thực hiện rollout quỹ đạo và tối ưu hóa chuỗi điều khiển."
---

# LQR

Thuật toán điều khiển tối ưu tuyến tính bậc hai được ứng dụng trong SV-WAM để thực hiện rollout quỹ đạo và tối ưu hóa chuỗi điều khiển.

## Tổng quan và Vai trò trong SV-WAM

LQR (Linear Quadratic Regulator) là bộ điều khiển tuyến tính bậc hai, được [[SV-WAM]] sử dụng để thực hiện rollout quỹ đạo kết hợp cùng mô hình kinematic bicycle [[SV-WAM]]. 

## Mục tiêu toán học

Mục tiêu của LQR được xác định bởi hàm chi phí:
\[u_{0:H-1}^{\star}=\arg\min_{u_{0:H-1}}\sum_{h=0}^{H-1}\left(e_{h}^{\top}Qe_{h}+u_{h}^{\top}Ru_{h}\right)\]

## Tham số mô phỏng và Tích hợp PyTorch

Trong quá trình mô phỏng, hệ thống thực hiện $N_{q}=60$ poses với LQR horizon là 10 bước. [[SV-WAM]] triển khai lại rollout và footprint queries dưới dạng các thao tác tensor PyTorch batch nhằm cho phép $\mathcal{L}_{\mathrm{dac}}$ lan truyền ngược qua LQR rollout đến các action dự đoán.
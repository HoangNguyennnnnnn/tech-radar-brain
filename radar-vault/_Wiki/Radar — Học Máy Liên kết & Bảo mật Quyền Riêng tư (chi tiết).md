---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
updated: '2026-12-15'
status: draft
source_count: 2
---

# Học Máy Liên kết & Bảo mật Quyền Riêng tư — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Học Máy Liên kết & Bảo mật Quyền Riêng tư]] · 2 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Học máy liên kết (FL) đối mặt với thách thức lớn về bảo mật và tính dị thể của dữ liệu. Khung Fed-LgDb thiết kế dành riêng cho mạng lưới Internet of Vehicles (IoV) bao gồm: giai đoạn 1 lọc nhanh các client đại diện dựa trên loss vòng trước, giai đoạn 2 đo khoảng cách Euclidean giữa tham số mô hình của các client để xác minh độ nhất quán đa số, ngăn chặn các xe bị chiếm quyền can thiệp vào mô hình chung. Với bài toán quyền riêng tư vi sai, DP-CondFL cho phép mô hình FL học trên dữ liệu phân phối khác nhau bằng cách gửi dấu vân tay dữ liệu (fingerprint) được bảo vệ bởi cơ chế Gaussian ($\epsilon_s$), kết hợp huấn luyện DP-SGD ($\epsilon_g$). Tổng ngân sách privacy $\epsilon \approx 16$ giúp mô hình hoạt động hiệu quả vượt trội so với các phương pháp gom cụm (clustering) bảo mật khác.

---

## Nguồn (2)
- [[2026-12-04_radar_Fed-LgDb_Loss-guided_and_Dista|Fed-LgDb: Loss-guided and Distance-based Client Selection for Robust IoV Federated Learning]] · [link](https://arxiv.org/abs/2612.02523) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_DP-CondFL_Differentially_Priva|DP-CondFL: Differentially Private Client-Conditional Federated Learning for Heterogeneous Data]] · [link](https://arxiv.org/abs/2612.03728) · 📅 Thu, 03 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Học liên kết một vòng (One-Shot Federated Learning) với FedLatMix]]
---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- Soft-DTW Failure
- Cross-Modal Numerical Anchoring
- Loss Function Distortion
- VLM Vulnerability
updated: '2026-12-21'
status: draft
source_count: 2
---

# Hạn chế và Rủi ro Nhận thức trong Mô hình AI

> ⚠️ Vấn đề · 2 nguồn · 🗓 🆕 Mới 2026-12-21

## Vấn đề

- Hàm mất mát Soft-DTW (cả bản thường và sharp) bị chứng minh là thưởng cho các tín hiệu dự báo bị bóp méo thay vì ưu tiên kết quả khớp hoàn hảo, khiến quá trình huấn luyện mô hình làm suy giảm độ chính xác khôi phục thực tế. · 🗓 2026-12-21
- Các mô hình thị giác-ngôn ngữ (VLM) mắc phải hiện tượng "neo số liệu đa thức" (Cross-Modal Numerical Anchoring): sự xuất hiện của các chữ số trong ảnh không liên quan sẽ kéo lệch kết quả dự báo định lượng của mô hình về phía chữ số đó. · 🗓 2026-12-21

## Điểm chính

- Hàm mất mát Soft-DTW có thể coi một kết quả khớp hoàn hảo là điểm yên ngựa hoặc cực tiểu địa phương yếu, dẫn đến việc tối ưu hóa loss làm giảm chất lượng mô hình.
- Hiện tượng Cross-Modal Numerical Anchoring xuất hiện trên cả 6 dòng VLM được thử nghiệm với tỷ lệ Signed Direction-Follow (SDF) từ 3% đến 24%.
- Tác động neo số liệu diễn ra mạnh nhất khi mô hình có độ tin cậy thấp đối với câu trả lời gốc.
- Loại bỏ không gian con neo số liệu bằng phép chiếu vector tại một vị trí tích hợp giúp giảm 30% hiệu ứng lệch câu trả lời mà không ảnh hưởng đến độ chính xác tổng thể.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Hạn chế và Rủi ro Nhận thức trong Mô hình AI (chi tiết)|Hạn chế và Rủi ro Nhận thức trong Mô hình AI — chi tiết]]

## Nguồn (2)
- [[2026-12-19_radar_Better_Than_a_Perfect_Match_Wh|Better Than a Perfect Match? When Soft-DTW Divergences Reward Distortion]] · [link](https://arxiv.org/abs/2612.28056) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Anchored_by_an_Afterthought_Cr|Anchored by an Afterthought: Cross-Modal Numerical Anchoring in VLMs]] · [link](https://arxiv.org/abs/2612.28088) · 📅 Fri, 18 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tấn công đối kháng lên mô hình thị giác và sinh trắc khuôn mặt]]
- [[Radar — Nghiên cứu mô hình thị giác và biểu diễn dữ liệu]]
- [[Radar — Vấn đề và Thách thức trong triển khai AI]]
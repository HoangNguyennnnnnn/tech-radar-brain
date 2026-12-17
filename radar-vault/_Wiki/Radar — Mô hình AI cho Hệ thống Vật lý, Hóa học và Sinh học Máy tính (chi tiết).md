---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-17
status: draft
source_count: 4
---

# Mô hình AI cho Hệ thống Vật lý, Hóa học và Sinh học Máy tính — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình AI cho Hệ thống Vật lý, Hóa học và Sinh học Máy tính]] · 4 nguồn · 🗓 2026-12-17

## Tổng hợp đầy đủ

Hệ thống AI phục vụ khoa học tự nhiên đang chuyển dịch sang các mô hình nhắm trúng bản chất vật lý và hóa học. Saturn giải quyết hạn chế của các mô hình chuỗi thời gian thông thường (vốn chỉ tập trung dự báo tài chính/bán lẻ) bằng cách học biểu diễn thu gọn động lực học của hệ thống cảm biến nhà máy. Đi kèm với Saturn là CAFE — tập dữ liệu chuẩn gồm 46 nguồn công khai để đánh giá khả năng nhận diện trạng thái vận chuyển, độ lệch nominal và sự cố sắp xảy ra của máy móc.

Trong hóa học và sinh học máy tính, UniMS hợp nhất hai tác vụ ngược nhau: dự đoán phổ khối từ phân tử và truy vấn cấu trúc phân tử từ phổ khối. Tận dụng mạng Transformer chia sẻ bộ nhớ và các adapter Rank thấp (LoRA), UniMS đạt độ chính xác de novo Top-10 tới 20.35% trên tập kiểm thử MassSpecGym. Đối với thiết kế protein, R2E sử dụng flow-matching (R2E-Flow) phối hợp cùng Agent-RAG để biên dịch cơ chế phản ứng thành cấu hình hình học nguyên tử, tạo ra các enzyme với độ chính xác vị trí vị trí gốc Histidine cải thiện đáng kể (Ca-RMSD giảm từ 1.30 xuống 0.76 Å). Ở mảng năng lượng hạt nhân, nghiên cứu bài 43 giải quyết triệt để lỗi sụp đổ về nghiệm hằng số của PINN khi mô phỏng dòng neutron 1D bằng cách tách biệt quá trình huấn luyện mật độ neutron và chất tiền thân qua tích phân Gaussian Quadrature.

---

## Nguồn (4)
- [[2026-12-17_radar_Training_PINNs_to_Model_the_Ne|Training PINNs to Model the Neutron Flux during a Reactor Transient over a 1-d Slab]] · [link](https://arxiv.org/abs/2612.23560) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Saturn_the_frontier_time-serie|Saturn: the frontier time-series foundation model for physical systems]] · [link](https://arxiv.org/abs/2612.23735) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_UniMS_Unified_Bidirectional_Mo|UniMS: Unified Bidirectional Modeling of Molecules and Mass Spectra]] · [link](https://arxiv.org/abs/2612.23572) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_R2E_Reaction-Grounded_Catalyti|R2E: Reaction-Grounded Catalytic Specifications for All-Atom Enzyme Co-Design]] · [link](https://arxiv.org/abs/2612.23698) · 📅 Wed, 16 Dec 2026 00:00:00 -0500

---
source_count: 6
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-07-15'
---

# Nghiên cứu AI: Học máy Lý thuyết & Thuật toán Tối ưu — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nghiên cứu AI- Học máy Lý thuyết & Thuật toán Tối ưu]] · 6 nguồn · 🗓 2026-07-12

## Tổng hợp đầy đủ

- **Hồi quy thứ tự ConOrd**: Khung học tập tương phản thứ tự (Contrastive Order Learning) giải quyết hạn chế của các phương pháp cũ bằng cách đưa vào hàm mất mát tương phản thứ tự với trọng số tương đồng mềm và trọng số khác biệt dựa trên khoảng cách thứ hạng, đạt hiệu năng vượt trội trong ước tính tuổi qua khuôn mặt và đánh giá chất lượng hình ảnh/video.
- **Học máy ký hiệu ASP + EBM**: Nghiên cứu đề xuất phương pháp tích hợp mô-đun giữa ASP và nền tảng mô hình dựa trên năng lượng (EBM), hỗ trợ tối ưu hóa liên tục trong không gian ẩn đồng thời tuân thủ các ràng buộc logic phi đơn điệu và tri thức nền tảng, thử nghiệm thành công trên các tác vụ theo dõi đa đối tượng (MOT) và trả lời câu hỏi hình ảnh (Clevr).
- **Tự tổ chức trọng số với MetaNCA**: MetaNCA sử dụng kiến trúc Weight Transformer để học các quy tắc cục bộ nhằm tự động cập nhật và tổ chức trọng số cho các mạng đích (như MLP, CNN, ResNet) lên tới 2 triệu tham số mà không cần tính toán đạo hàm ngược, đồng thời có khả năng tổng quát hóa tốt sang các kiến trúc mạng chưa từng thấy trong quá trình meta-training.
- **[[Radar — Dữ liệu huấn luyện — chọn bằng mô hình proxy, prompt tổng hợp, gán nhãn có AI|Dữ liệu tổng hợp]] bảo mật causal**: Đề xuất phương pháp tạo [[Radar — Dữ liệu huấn luyện — chọn bằng mô hình proxy, prompt tổng hợp, gán nhãn có AI|dữ liệu tổng hợp]] bảo mật vi sai (DP) hướng công việc (workload-preserving) phục vụ cho suy luận nhân quả (causal inference), giúp bảo toàn các mô-men nhân quả quan trọng để ước tính chính xác hiệu ứng điều trị trung bình (ATE) ngay cả dưới ngân sách bảo mật nghiêm ngặt.
- **Hồi quy ký hiệu DeepPySR**: Khung công việc mới giúp tìm ra các phương trình giải tích tường minh từ dữ liệu thực tế. DeepPySR vượt trội hơn công cụ PySR truyền thống nhờ cơ chế cắt tỉa biến động động, tiêu chí lựa chọn Pareto loại bỏ sự đánh đổi giữa độ chính xác và độ phức tạp, áp dụng thành công trên các bộ dữ liệu y sinh và vật lý Feynman.
- **MobiDiff**: Khung khuếch tán rời rạc đa kênh (multi-channel [[Radar — Mô hình Sinh Ảnh-Video Dựa trên Diffusion & Autoregressive|discrete diffusion]]) giúp tạo ra dữ liệu di chuyển của con người (human mobility) một cách hiệu quả và bảo mật quyền riêng tư, phân rã các sự kiện check-in thành các kênh không gian, hoạt động và thời gian để tăng tốc độ tạo mẫu so với các phương pháp khuếch tán liên tục truyền thống.

## Nguồn (6)
- [[2026-07-11_radar_Contrastive_Order_Learning_A_G|Contrastive Order Learning: A General Framework for Ordinal Regression]] · [link](https://arxiv.org/abs/2607.08109) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_Answer_Set_Programming_Energis|Answer Set Programming Energised! End-to-End Neurosymbolic Reasoning and Learning with ASP and Energy Based Models]] · [link](https://arxiv.org/abs/2607.08136) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_Architecture_Generalization_wi|Architecture Generalization with MetaNCA]] · [link](https://arxiv.org/abs/2607.07743) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_Workload-Preserving_Differenti|Workload-Preserving Differentially Private Synthetic Data for Causal Inference via Maximum-Entropy Calibration]] · [link](https://arxiv.org/abs/2607.08122) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_DeepPySR_--_A_Symbolic_Regress|DeepPySR -- A Symbolic Regression Framework with Dynamic Pruning, Pareto Selection, and Hierarchical Composition for Real-World Scientific Discovery]] · [link](https://arxiv.org/abs/2607.08150) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_MobiDiff_Semantic-Aware_Multi-|MobiDiff: Semantic-Aware Multi-Channel Discrete Diffusion for Human Mobility Data Generation]] · [link](https://arxiv.org/abs/2607.08357) · 📅 Fri, 10 Jul 2026 00:00:00 -0400

## Liên quan
- [[Radar — Nghiên cứu khoa học và các tiến bộ kỹ thuật trong công nghệ AI]]
- [[Radar — Tranh luận về triết lý phát triển AI và mô hình cục bộ]]
- [[Radar — Nghiên cứu AI- Lý thuyết học máy, thuật toán Bandit, MDP và Causal Discovery]]
- [[Radar — Nghiên cứu AI- Thị giác Máy tính & Xử lý Đa phương thức]]
---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2027-01-02
status: draft
source_count: 9
---

# Đào tạo và Tối ưu hóa AI Agent trong Điều khiển Robot — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Đào tạo và Tối ưu hóa AI Agent trong Điều khiển Robot]] · 9 nguồn · 🗓 2027-01-02

## Tổng hợp đầy đủ

Lĩnh vực Robot-Use Agent (RUA) đạt được nhiều tiến bộ đột phá trong xử lý thời gian thực, phục hồi lỗi và tối ưu chi phí suy luận:

- **Tối ưu hóa huấn luyện và Suy luận (GoodRUA, Robota-PD, Tenkai)**: GoodRUA giải quyết vấn đề tín hiệu thưởng thưa bằng cách phân bổ ngân sách rollout động và chắt lọc sửa lỗi. Robota-PD dùng giáo viên sở hữu thông tin đặc quyền (như dữ liệu thực tế từ bộ giả lập) để huấn luyện học sinh, đạt độ chính xác cao trên LIBERO mà tốn ít giờ GPU hơn 3 lần. Tenkai tận dụng GPU để tính toán hàng loạt bài toán chuyển động RRT-Connect với tốc độ vượt trội gấp 160 lần nền tảng đơn luồng.
- **Phục hồi lỗi và Tương tác (RoboITT, RecoverScope, Reflex-RUA)**: RoboITT phát lại các lỗi thất bại ở hai mốc (chủ động trước lỗi và phản ứng khi xảy ra lỗi) để can thiệp điều chỉnh. RecoverScope xây dựng thư viện kỹ năng cứu hộ dựa trên không gian trạng thái vật lý 4D, giúp giảm 29,6% thời gian thực thi và 50,2% lượng token tiêu thụ. Reflex-RUA định tuyến các thao tác thường nhật qua mô hình ReflexWAM và chỉ kích hoạt VLM lớn khi gặp lỗi hoặc thao tác đòi hỏi độ chính xác cao.
- **Mô hình thế giới và Chuẩn đánh giá (DreamOne, TOWER, Ora)**: DreamOne áp dụng cơ chế tự tưởng tượng tương lai qua video mà không cần nhãn hành động để tinh chỉnh mô hình thời điểm test-time. Ora (9B) tích hợp trực tiếp 5 token hành động vào từ vựng LLM để ra quyết định điều khiển bimanual trong 166,7 ms. Đội ngũ nghiên cứu cũng ra mắt TOWER - bộ chuẩn đánh giá thao tác hai tay dài hạn dựa trên cấu trúc tháp Jenga.

---

## Nguồn (9)
- [[2027-01-02_radar_GoodRUA_A_Practical_Recipe_for|GoodRUA: A Practical Recipe for Efficient Post-Training of Robot-Use Agents]] · [link](https://arxiv.org/abs/2612.44628) · 📅 2026-12-31T00:00:00.000Z
- [[2027-01-02_radar_It_Takes_Two_Learning_from_Rep|It Takes Two: Learning from Replayed Robot Failures via Proactive and Reactive Takeovers]] · [link](https://arxiv.org/abs/2612.51119) · 📅 2027-01-01T00:00:00.000Z
- [[2027-01-02_radar_Robota-PD_Compressing_Reasonin|Robota-PD: Compressing Reasoning and Accelerating Training in Robot-Use Agents via Privileged Distillation]] · [link](https://arxiv.org/abs/2612.46308) · 📅 2026-12-30T00:00:00.000Z
- [[2027-01-02_radar_Reflex-RUA_Fast_and_Cost-Effec|Reflex-RUA: Fast and Cost-Effective Robot Use Agents via Co-Evolved Wrappers and Mixture-of-Policies]] · [link](https://arxiv.org/abs/2612.47935) · 📅 2027-01-01T00:00:00.000Z
- [[2027-01-02_radar_RecoverScope_Physical-State_Sc|RecoverScope: Physical-State Scoped Skill Recovery for Robot-Use Agents]] · [link](https://arxiv.org/abs/2612.49571) · 📅 Fri, 01 Jan 2027 00:00:00 -0500
- [[2027-01-02_radar_DreamOne_Video-Only_Dreaming_E|DreamOne: Video-Only Dreaming Enables Self-Improving Unified World-Action Models]] · [link](https://arxiv.org/abs/2612.51192) · 📅 2027-01-01T00:00:00.000Z
- [[2027-01-02_radar_TOWER_A_Physically_Grounded_Be|TOWER: A Physically Grounded Benchmark for Contact-Rich, Long-Horizon Bimanual Manipulation]] · [link](https://arxiv.org/abs/2612.47800) · 📅 2026-12-31T00:00:00.000Z
- [[2027-01-02_radar_tenkai_Throughput-Oriented_Bat|tenkai: Throughput-Oriented Batched Sampling-Based Motion Planning on GPUs]] · [link](https://arxiv.org/abs/2612.49310) · 📅 Fri, 01 Jan 2027 00:00:00 -0500
- [[2027-01-02_radar_Ora_Real-Time_Long-Context_Rob|Ora: Real-Time, Long-Context Robot Intelligence]] · [link](https://arxiv.org/abs/2612.49210) · 📅 Fri, 01 Jan 2027 00:00:00 -0500

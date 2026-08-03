---
source_count: 6
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-07-22
---

# Cạnh tranh Mô hình ngôn ngữ lớn & Định tuyến AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Cạnh tranh Mô hình ngôn ngữ lớn & Định tuyến AI]] · 6 nguồn · 🗓 2026-07-22

## Tổng hợp đầy đủ

- **Xu hướng định tuyến mô hình (Model Routing):** Moonshot AI công bố vòng gọi vốn Series D và đạt mốc doanh thu định kỳ năm (ARR) 1 tỷ USD, đồng thời ra mắt mô hình nguồn mở Kimi K3. Thử nghiệm trên 1.030 tác vụ dạng agent (SWE-bench, Terminal, thuật toán, pháp lý, đa ngôn ngữ) cho thấy Kimi K3 có khả năng cạnh tranh trực tiếp với mô hình đóng [[Radar — Cuộc chiến mô hình AI bảo mật- Claude Mythos, Fable 5 và các đối thủ châu Á|Fable 5]]. Bằng cách sử dụng phương pháp định tuyến (routing) giữa [[Radar — Công nghệ Giọng nói, Hình ảnh và Video AI|Kimi K3]] và [[Radar — Cuộc chiến mô hình AI bảo mật- Claude Mythos, Fable 5 và các đối thủ châu Á|Fable 5]], hệ thống đạt độ chính xác 93% nhưng tối ưu hóa chi phí lên tới 50 lần trên nền tảng Fireworks đối với các vòng lặp agent dài hạn, chứng minh rằng việc kết hợp mô hình mở và đóng hiệu quả hơn sử dụng một mô hình đơn lẻ.
- **Căng thẳng địa chính trị Mỹ - Trung về AI nguồn mở:** Bộ trưởng Tài chính Mỹ [[Radar — Cạnh tranh Mô hình ngôn ngữ lớn & Định tuyến AI|Scott Bessent]] tuyên bố chính quyền sẽ kiểm tra các mô hình nguồn mở từ Trung Quốc để tìm kiếm dấu hiệu đánh cắp sở hữu trí tuệ (IP) và đe dọa áp đặt các biện pháp trừng phạt. Tuyên bố này được đưa ra trong bối cảnh các mô hình Trung Quốc, tiêu biểu là Kimi K3, đang gia tăng nhanh chóng về năng lực, đe dọa mô hình [[Radar — Xu hướng đầu tư, kinh doanh và triển khai AI trong doanh nghiệp|kinh doanh]] và khả năng gọi vốn của các công ty AI hàng đầu Mỹ như OpenAI và [[Radar — Cuộc chiến mô hình AI nguồn mở Trung Quốc và phản ứng chính sách của Mỹ|Anthropic]]. Chính quyền Trump cũng được cho là đang cân nhắc một lệnh cấm toàn diện đối với các mô hình nguồn mở của Trung Quốc.
- **Google cập nhật dòng Gemini Flash:** Google DeepMind phát hành ba mô hình mới: Gemini 3.6 Flash, 3.5 Flash-Lite và 3.5 Flash Cyber. Gemini 3.6 Flash giảm lượng token đầu ra tới 17% so với bản 3.5 Flash (và giảm tới 65% trên một số benchmark như DeepSWE), giúp hạ giá thành đáng kể. Gemini 3.5 Flash-Lite đạt tốc độ 350 token/giây, tối ưu cho độ trễ thấp. Gemini 3.5 Flash Cyber là phiên bản chuyên biệt được tinh chỉnh để tìm và sửa lỗi bảo mật, cung cấp giới hạn cho chính phủ và đối tác tin cậy. Đáng chú ý, Google vẫn chưa tung ra bản cập nhật cho dòng flagship Gemini Pro (vốn chưa được cập nhật từ tháng 2), trong khi các đối thủ đã liên tục ra mắt GPT-5.5/5.6 (OpenAI) và Claude Opus 4.8/Sonnet 5/[[Radar — Cuộc chiến mô hình AI bảo mật- Claude Mythos, Fable 5 và các đối thủ châu Á|Fable 5]] (Anthropic).
- **poolside ra mắt Laguna S 2.1:** Mô hình hỗn hợp chuyên gia (MoE) có tổng dung lượng tham số 118B (kích hoạt 8B tham số mỗi token), hỗ trợ cửa sổ ngữ cảnh lên tới 1M token ở cả chế độ suy nghĩ (thinking) và không suy nghĩ. Mô hình hoàn thành huấn luyện và ra mắt trong chưa đầy 9 tuần, đạt kết quả cạnh tranh với các mô hình lớn hơn nhiều lần trên các benchmark lập trình dài hạn như Terminal-Bench 2.1 và SWE-Bench Multilingual.
- **Dân chủ hóa AI với mô hình ngôn ngữ nhỏ (SLM):** Nghiên cứu đánh giá 9 mô hình nguồn mở có kích thước từ 135M đến 3B tham số trên benchmark 16 chủ đề cho thấy Qwen Coder 3B dẫn đầu với độ chính xác 75,67%, theo sau là Qwen2.5 1.5B (67,10%). Việc áp dụng quy trình tinh chỉnh hiệu quả tham số (PEFT) sử dụng định dạng lượng tử hóa 4-bit NF4 với các bộ điều hợp DoRA/[[Radar — Huấn luyện và Chạy mô hình AI cục bộ (Local LLM Training & Inference)|LoRA]] trên ngân sách phần cứng một GPU [[NVIDIA]] L4 giúp cải thiện đáng kể hiệu năng của các mô hình nhỏ (Qwen Coder 3B tăng thêm 26,85 điểm), mở ra cơ hội triển khai AI cục bộ cho các tổ chức có tài nguyên hạn chế.

---

## Nguồn (6)
- [[2026-07-21_radar_Kimi_K3_Is_Competitive_with_Fa|Kimi K3 Is Competitive with Fable; Kimi K3 and Fable Is SoTA]] · [link](https://fireworks.ai/blog/kimik3-fable) · 📅 Tue, 21 Jul 2026 22:35:24 +0000
- [[2026-07-21_radar_Laguna_S_21|Laguna S 2.1]] · [link](https://poolside.ai/blog/introducing-laguna-s-2-1) · 📅 Tue, 21 Jul 2026 17:17:06 +0000
- [[2026-07-21_radar_Google_releases_three_new_Gemi|Google releases three new Gemini models — but no 3.5 Pro]] · [link](https://techcrunch.com/2026/07/21/google-releases-three-new-gemini-models-but-no-3-5-pro/) · 📅 Tue, 21 Jul 2026 17:11:50 +0000
- [[2026-07-21_radar_US_threatens_sanctions_against|US threatens sanctions against Chinese AI models over IP theft]] · [link](https://techcrunch.com/2026/07/21/us-threatens-sanctions-against-chinese-ai-models-over-ip-theft/) · 📅 Tue, 21 Jul 2026 15:37:05 +0000
- [[2026-07-21_radar_Gemini_36_Flash_35_Flash-Lite_|Gemini 3.6 Flash, 3.5 Flash-Lite, and 3.5 Flash Cyber]] · [link](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-6-flash-3-5-flash-lite-3-5-flash-cyber/) · 📅 Tue, 21 Jul 2026 15:17:16 +0000
- [[2026-07-21_radar_Democratizing_AI_with_Small_La|Democratizing AI with Small Language Models: Structured Benchmarking and Parameter-Efficient Fine-Tuning for Local Deployment]] · [link](https://arxiv.org/abs/2607.16202) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
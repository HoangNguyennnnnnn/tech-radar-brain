---
source_count: 5
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-07-21
---

# Hạ tầng phần cứng, chip AI và các vấn đề năng lượng, môi trường — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạ tầng phần cứng, chip AI và các vấn đề năng lượng, môi trường]] · 5 nguồn · 🗓 2026-07-21

## Tổng hợp đầy đủ

- **Chip "[[Radar — Hạ tầng phần cứng, chip AI và các vấn đề năng lượng, môi trường|Frozen v2]]" của [[Radar — Hạ tầng phần cứng, chip AI và các vấn đề năng lượng, môi trường|Google]]:** Nhằm giảm sự phụ thuộc vào [[NVIDIA]] và tối ưu hóa chi phí vận hành mô hình Gemini, Google đang phát triển chip "[[Radar — Hạ tầng phần cứng, chip AI và các vấn đề năng lượng, môi trường|Frozen v2]]". Chip này hướng tới mục tiêu cải thiện hiệu suất năng lượng (đo bằng số lượng token tạo ra trên mỗi đơn vị điện năng) gấp 6 đến 10 lần so với các chip hiện tại của hãng. Dự án dự kiến hoàn thiện vào năm 2028.
- **Nỗ lực thay thế CUDA:** [[NVIDIA]] hiện thống trị nhờ hệ sinh thái phần cứng kết hợp phần mềm CUDA. Startup Infinity (sáng lập bởi cựu nghiên cứu viên Jeremy Nixon) đã gọi vốn 15 triệu USD với định giá 100 triệu USD từ Touring Capital và các nhà nghiên cứu của OpenAI, Anthropic. Infinity đang xây dựng một thư viện suy luận vạn năng chạy được trên nhiều loại chip khác nhau (SRAM, GPU, chip điện thoại), giúp các nhà phát triển không phải tự viết lại mã nguồn cấp thấp khi chuyển đổi phần cứng.
- **Mối đe dọa an ninh năng lượng "Bit2Watt":** Các nhà nghiên cứu từ Đại học Chiết Giang (Trung Quốc) đã mô tả một lỗ hổng bảo mật vật lý-không gian mạng mới mang tên Bit2Watt. Kẻ tấn công có thể giả dạng khách hàng thuê đám mây thông thường, sau đó chạy các tác vụ tính toán GPU được thiết kế đặc biệt để tạo ra các đợt dao động công suất lớn (power swings). Nếu tần số dao động này trùng khớp với tần số tới hạn của hệ thống điện, nó có thể gây mất điện diện rộng hoặc phá hủy vật lý các thiết bị lưới điện hỗ trợ [[Radar — Hạ tầng dữ liệu và phần cứng AI|trung tâm dữ liệu]].
- **[[Radar — Tác động Môi trường & Năng lượng của Hạ tầng Dữ liệu|Tác động môi trường]] của AI:** Chương trình [[Radar — Danh sách podcast AI đáng chú ý năm 2026|podcast]] *The Kettle* thảo luận về tác động tiêu cực của các [[Radar — Tình hình tài chính và nguy cơ gián đoạn hạ tầng trung tâm dữ liệu AI|trung tâm dữ liệu AI]] đối với biến đổi [[Radar — Tác động môi trường và năng lượng từ các trung tâm dữ liệu AI|khí hậu]]. Phóng viên Lora Kolodny của CNBC chia sẻ về bộ phim tài liệu của cô liên quan đến trung tâm dữ liệu Colossus của xAI tại Memphis, Tennessee. Để đáp ứng nhu cầu điện năng khổng lồ cho việc huấn luyện AI, các trung tâm này đang phải tự xây dựng các tuabin khí phát điện riêng, trực tiếp làm gia tăng lượng khí thải nhà kính và ảnh hưởng đến chất lượng không khí khu vực.

---

## Nguồn (5)
- [[2026-07-21_radar_Google_is_working_on_a_new_AI_|Google is working on a new AI chip designed to make Gemini more efficient]] · [link](https://techcrunch.com/2026/07/20/google-is-working-on-a-new-ai-chip-designed-to-make-gemini-more-efficient/) · 📅 Mon, 20 Jul 2026 21:21:15 +0000
- [[2026-07-21_radar_Malicious_cloud_customers_can_|Malicious cloud customers can bring down the power grid]] · [link](https://www.theregister.com/ai-and-ml/2026/07/20/malicious-cloud-customers-can-bring-down-the-power-grid/5275193) · 📅 Mon, 20 Jul 2026 21:15:59 +0200
- [[2026-07-21_radar_NVIDIA_NVLink_The_Scale-Up_Net|NVIDIA NVLink: The Scale-Up Network for AI Factories]] · [link](https://developer.nvidia.com/blog/nvidia-nvlink-the-scale-up-network-for-ai-factories/feed/) · 📅 2026-07-20T16:17:44Z
- [[2026-07-21_radar_Inference_startup_Infinity_rai|Inference startup Infinity raises $15M from Touring Capital, OpenAI and Anthropic researchers]] · [link](https://techcrunch.com/2026/07/20/inference-startup-infinity-raises-15m-from-touring-capital-openai-and-athropic-researchers/) · 📅 Mon, 20 Jul 2026 15:15:00 +0000
- [[2026-07-21_radar_Watching_the_world_burn_as_all|Watching the world burn as all the money flows into a multitrillion-dollar Magic 8 Ball]] · [link](https://www.theregister.com/ai-and-ml/2026/07/20/watching-the-world-burn-as-all-the-money-flows-into-a-multitrillion-dollar-magic-8-ball/5274553) · 📅 Mon, 20 Jul 2026 14:44:00 +0200
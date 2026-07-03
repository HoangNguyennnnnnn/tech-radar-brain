---
source_count: 8
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-07-03'
---

# Phần cứng AI, Chip bán dẫn & Hạ tầng Trung tâm dữ liệu — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Phần cứng AI, Chip bán dẫn & Hạ tầng Trung tâm dữ liệu]] · 8 nguồn · 🗓 2026-07-03

## Tổng hợp đầy đủ

Dưới đây là bản cập nhật note tổng hợp tin công nghệ, tích hợp đầy đủ thông tin cũ và mới theo đúng các nguyên tắc yêu cầu:

- **Kiến trúc HBC của Qualcomm**: Tại ngày hội nhà đầu tư 2026, Qualcomm đã công bố công nghệ High-Bandwidth Compute (HBC), xếp chồng nhiều lớp DRAM trực tiếp lên trên các chip XPU của hãng. Công nghệ này hứa hẹn mang lại hiệu năng tương đương SRAM nhưng có dung lượng và mật độ của bộ nhớ HBM. Dự kiến ra mắt vào năm tới trên hệ thống rack AI250-series Dragonfly, mỗi card đồ họa của Qualcomm sẽ đạt dung lượng bộ nhớ 768 GB và băng thông hiệu dụng lên tới 133 TB/s, giải quyết bài toán kinh tế trong xử lý suy luận (inference) AI.
- **Sự trỗi dậy và chiến lược sản xuất của Etched**: Startup đối thủ của Nvidia là Etched (thành lập năm 2022, 4 năm tuổi) thông báo đã nhận được 1 tỷ USD đơn đặt hàng cho hệ thống "frontier inference clusters" (bao gồm chip tự thiết kế, tủ rack tùy chỉnh và phần mềm tối ưu hóa suy luận). 
  - TSMC hiện đã sản xuất thành công chip đầu tiên của hãng. Để giải quyết bài toán cạnh tranh công suất hạn chế tại các nhà máy TSMC ở Đài Loan, Jack Selby (nhà sáng lập Copper Sky Capital, cựu giám đốc Thiel Capital) đã đầu tư vào vòng Series A trị giá 120 triệu USD của Etched với cam kết hỗ trợ startup này chuyển dịch sản xuất sang cơ sở mới của TSMC tại Arizona.
  - Etched cũng tiết lộ đã huy động được tổng cộng 800 triệu USD, bao gồm vòng gọi vốn 500 triệu USD chưa công bố trước đó vào tháng 12 với định giá sau đầu tư đạt 5 tỷ USD, dẫn đầu bởi Stripes cùng sự tham gia của các tên tuổi lớn như Andrej Karpathy, Geoffrey Hinton, Fei-Fei Li.
- **Tiêu chuẩn kết nối quang học OCI MSA**: Các ông lớn công nghệ bao gồm AMD, Broadcom, Meta, Microsoft, Nvidia và OpenAI đã thành lập liên minh OCI MSA để chuẩn hóa công nghệ quang học đồng đóng gói (CPO). Thế hệ đầu tiên (OCI GEN1) thống nhất sử dụng phương thức điều chế NRZ tốc độ chậm nhưng băng thông rộng, hỗ trợ 4 bước sóng ở tốc độ 50 Gbps mỗi kênh, mang lại băng thông 200 Gbps mỗi hướng trên mỗi sợi quang. Lộ trình tiếp theo hướng tới 16 bước sóng để đạt mục tiêu tiết kiệm năng lượng dưới 1 pJ/bit.
- **Siêu kế hoạch "3S+1F" của Hàn Quốc**: Chính phủ Hàn Quốc cùng các tập đoàn công nghệ lớn (Samsung, SK Hynix, LG, Hyundai) công bố kế hoạch đầu tư khổng lồ trị giá hơn 1 triệu tỷ Won (~900 tỷ USD). Kế hoạch tập trung vào việc xây dựng nhanh chóng các nhà máy bán dẫn tại các trung tâm khu vực (Strongholds), dẫn đầu đổi mới chip thế hệ mới (Spearhead), phát triển ngành công nghiệp robot và xây dựng hệ thống trung tâm dữ liệu công suất 18.4GW vào năm 2035 vận hành bằng năng lượng sạch.
- **Mạng lưới trung tâm dữ liệu chịu tải AI**: Lưu lượng tiêu thụ token AI hàng ngày tại Trung Quốc đã tăng vọt từ 100 tỷ token (đầu năm 2024) lên hơn 30 nghìn tỷ token (giữa năm 2025) - tăng gấp 300 lần trong 18 tháng. Đồng thời, các bot và agent hiện chiếm tới 51% lưu lượng Internet. Để giải quyết áp lực này, các doanh nghiệp đang chuyển sang tự động hóa mạng lưới bằng cách cung cấp cho mạng một mô hình tự nhận diện (như giải pháp HPE Networking Apstra Datacenter). Ngoài ra, NVIDIA giới thiệu công cụ GQE (GPU-Accelerated Query Engines) tận dụng phần cứng GB200 NVL4 để tăng tốc độ di chuyển dữ liệu và giải nén mà không tốn tài nguyên CPU.
- **Xu hướng tự phát triển chip của các ông lớn AI**:
  - **Anthropic**: Đang thảo luận với Samsung về việc hợp tác sản xuất chip AI tùy chỉnh, mặc dù chưa quyết định cấu hình cụ thể hay cách tích hợp vào máy chủ. Anthropic khẳng định vẫn duy trì chiến lược sử dụng phần cứng đa dạng từ Google, Amazon và Nvidia.
  - **OpenAI**: Đã bắt tay với Broadcom để công bố chip suy luận tùy chỉnh "Jalapeño" với hiệu suất năng lượng vượt trội.
  - **Google và Amazon**: Hiện cũng đang cung cấp các dòng chip TPU tùy chỉnh trên nền tảng đám mây của họ.

## Nguồn (8)
- [[2026-07-03_radar_Thiel_Capitals_Jack_Selby_nabs|Thiel Capital’s Jack Selby nabs stakes in hot startups like Etched through Arizona connections]] · [link](https://techcrunch.com/2026/07/02/thiel-capitals-jack-selby-nabs-stakes-in-hot-startups-like-etched-through-arizona-connections/) · 📅 Thu, 02 Jul 2026 21:57:10 +0000
- [[2026-07-03_radar_Anthropic_is_discussing_a_new_|Anthropic is discussing a new custom chip with Samsung]] · [link](https://techcrunch.com/2026/07/02/anthropic-is-discussing-a-new-custom-chip-with-samsung/) · 📅 Thu, 02 Jul 2026 18:31:09 +0000
- [[2026-07-01_radar_Qualcomms_proposed_solution_to|Qualcomm's proposed solution to catch up in AI infra: Bury the compute under the DRAM]] · [link](https://www.theregister.com/systems/2026/06/30/qualcomms-proposed-solution-to-catch-up-in-ai-infra-bury-the-compute-under-the-dram/5264071) · 📅 Tue, 30 Jun 2026 22:25:00 +0200
- [[2026-07-01_radar_Nvidia_competitor_Etched_hits_|Nvidia competitor Etched hits $5B valuation, $1B in sales for AI chip]] · [link](https://techcrunch.com/2026/06/30/nvidia-competitor-etched-hits-5b-valuation-1b-in-sales-for-ai-chip/) · 📅 Tue, 30 Jun 2026 18:13:02 +0000
- [[2026-07-01_radar_Designing_GPU-Accelerated_Quer|Designing GPU-Accelerated Query Engines with NVIDIA GQE]] · [link](https://developer.nvidia.com/blog/designing-gpu-accelerated-query-engines-with-nvidia-gqe/feed/) · 📅 2026-06-30T17:36:58Z
- [[2026-07-01_radar_What_the_OCI_MSA_didnt_solve_f|What the OCI MSA didn't solve for AI scaling]] · [link](https://www.theregister.com/hpc/2026/06/30/what-the-oci-msa-didnt-solve-for-ai-scaling/5262624) · 📅 Tue, 30 Jun 2026 17:00:00 +0200
- [[2026-07-01_radar_How_is_AI_changing_datacenter_|How is AI changing datacenter network fabrics?]] · [link](https://www.theregister.com/networks/2026/06/30/how-is-ai-changing-datacenter-network-fabrics/5262667) · 📅 Tue, 30 Jun 2026 10:00:00 +0200
- [[2026-07-01_radar_South_Koreas_hot_new_sensation|South Korea’s hot new sensation is 3S+1F – a quadrillion-Won AI plan, not a band]] · [link](https://www.theregister.com/ai-and-ml/2026/06/30/south-koreas-hot-new-sensation-is-3s1f-a-quadrillion-won-ai-plan-not-a-band/5264175) · 📅 Tue, 30 Jun 2026 07:06:32 +0200

## Liên quan
- [[Radar — Hạ tầng, Phần cứng và Năng lượng]]
- [[Radar — Tác động môi trường của AI]]
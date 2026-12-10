---
source_count: 12
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-07-09
---

# Phần cứng AI, Chip bán dẫn & Hạ tầng Trung tâm dữ liệu — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Phần cứng AI, Chip bán dẫn & Hạ tầng Trung tâm dữ liệu]] · 12 nguồn · 🗓 2026-07-09

## Tổng hợp đầy đủ

Dưới đây là bản cập nhật note tổng hợp tin công nghệ, tích hợp đầy đủ thông tin cũ và mới theo đúng các nguyên tắc yêu cầu:

- **Kiến trúc HBC của Qualcomm**: Tại ngày hội nhà đầu tư 2026, Qualcomm đã công bố công nghệ High-Bandwidth Compute (HBC), xếp chồng nhiều lớp DRAM trực tiếp lên trên các chip XPU của hãng. Công nghệ này hứa hẹn mang lại hiệu năng tương đương SRAM nhưng có dung lượng và mật độ của bộ nhớ HBM. Dự kiến ra mắt vào năm tới trên hệ thống rack AI250-series Dragonfly, mỗi card đồ họa của Qualcomm sẽ đạt dung lượng bộ nhớ 768 GB và băng thông hiệu dụng lên tới 133 TB/s, giải quyết bài toán kinh tế trong xử lý suy luận (inference) AI.
- **Sự trỗi dậy và chiến lược sản xuất của Etched**: Startup đối thủ của [[Radar — NVIDIA thống trị phần cứng và tối ưu hóa hiệu năng AI|Nvidia]] là Etched (thành lập năm 2022, 4 năm tuổi) thông báo đã nhận được 1 tỷ USD đơn đặt hàng cho hệ thống "frontier inference clusters" (bao gồm chip tự thiết kế, tủ rack tùy chỉnh và phần mềm tối ưu hóa suy luận). 
  - TSMC hiện đã sản xuất thành công chip đầu tiên của hãng. Để giải quyết bài toán cạnh tranh công suất hạn chế tại các nhà máy TSMC ở Đài Loan, Jack Selby (nhà sáng lập Copper Sky Capital, cựu giám đốc Thiel Capital) đã đầu tư vào vòng Series A trị giá 120 triệu USD của Etched với cam kết hỗ trợ startup này chuyển dịch sản xuất sang cơ sở mới của TSMC tại Arizona.
  - Etched cũng tiết lộ đã huy động được tổng cộng 800 triệu USD, bao gồm vòng gọi vốn 500 triệu USD chưa công bố trước đó vào tháng 12 với định giá sau đầu tư đạt 5 tỷ USD, dẫn đầu bởi Stripes cùng sự tham gia của các tên tuổi lớn như Andrej Karpathy, Geoffrey Hinton, Fei-Fei Li.
- **Tiêu chuẩn kết nối quang học OCI MSA**: Các ông lớn công nghệ bao gồm AMD, Broadcom, Meta, Microsoft, [[NVIDIA]] và OpenAI đã thành lập liên minh OCI MSA để chuẩn hóa công nghệ quang học đồng đóng gói (CPO). Thế hệ đầu tiên (OCI GEN1) thống nhất sử dụng phương thức điều chế NRZ tốc độ chậm nhưng băng thông rộng, hỗ trợ 4 bước sóng ở tốc độ 50 Gbps mỗi kênh, mang lại băng thông 200 Gbps mỗi hướng trên mỗi sợi quang. Lộ trình tiếp theo hướng tới 16 bước sóng để đạt mục tiêu tiết kiệm năng lượng dưới 1 pJ/bit.
- **Siêu kế hoạch "3S+1F" của Hàn Quốc**: Chính phủ Hàn Quốc cùng các tập đoàn công nghệ lớn (Samsung, SK Hynix, LG, Hyundai) công bố kế hoạch đầu tư khổng lồ trị giá hơn 1 triệu tỷ Won (~900 tỷ USD). Kế hoạch tập trung vào việc xây dựng nhanh chóng các nhà máy bán dẫn tại các trung tâm khu vực (Strongholds), dẫn đầu đổi mới chip thế hệ mới (Spearhead), phát triển ngành công nghiệp robot và xây dựng hệ thống trung tâm dữ liệu công suất 18.4GW vào năm 2035 vận hành bằng năng lượng sạch.
- **Mạng lưới trung tâm dữ liệu chịu tải AI**: Lưu lượng tiêu thụ token AI hàng ngày tại Trung Quốc đã tăng vọt từ 100 tỷ token (đầu năm 2024) lên hơn 30 nghìn tỷ token (giữa năm 2025) - tăng gấp 300 lần trong 18 tháng. Đồng thời, các bot và agent hiện chiếm tới 51% lưu lượng Internet. Để giải quyết áp lực này, các doanh nghiệp đang chuyển sang tự động hóa mạng lưới bằng cách cung cấp cho mạng một mô hình tự nhận diện (như giải pháp HPE Networking Apstra Datacenter). Ngoài ra, [[Radar — NVIDIA thống trị phần cứng và tối ưu hóa hiệu năng AI|NVIDIA]] giới thiệu công cụ GQE (GPU-Accelerated Query Engines) tận dụng phần cứng GB200 NVL4 để tăng tốc độ di chuyển dữ liệu và giải nén mà không tốn tài nguyên CPU.
- **Xu hướng tự phát triển chip của các ông lớn AI**:
  - **Anthropic**: Đang thảo luận với Samsung về việc hợp tác sản xuất chip AI tùy chỉnh, mặc dù chưa quyết định cấu hình cụ thể hay cách tích hợp vào máy chủ. Anthropic khẳng định vẫn duy trì chiến lược sử dụng phần cứng đa dạng từ Google, Amazon và [[Radar — NVIDIA thống trị phần cứng và tối ưu hóa hiệu năng AI|Nvidia]].
  - **OpenAI**: Đã bắt tay với [[Radar — Tăng trưởng và Dự báo Thị trường Bán dẫn AI|Broadcom]] để công bố chip suy luận tùy chỉnh "Jalapeño" với hiệu suất năng lượng vượt trội.
  - **[[Radar — Hạ tầng phần cứng, chip AI và các vấn đề năng lượng, môi trường|Google]] và Amazon**: Hiện cũng đang cung cấp các dòng chip TPU tùy chỉnh trên nền tảng đám mây của họ.
- **Thỏa thuận đầu tư Apple - Broadcom**: Apple cam kết đầu tư 1.5 tỷ USD chi phí vốn để mở rộng nhà máy sản xuất của Broadcom tại Fort Collins, Colorado. Đây là một phần trong cam kết đầu tư 600 tỷ USD vào nền kinh tế Mỹ của Apple trong vòng 4 năm, dưới áp lực thuế quan từ chính quyền Trump. Thỏa thuận này sẽ tạo ra hàng trăm việc làm tại Mỹ.
- **Giải pháp điện toán hỗn hợp SambaNova SN50**: Startup chip AI SambaNova giới thiệu giải pháp điện toán hỗn hợp (heterogeneous inference platform) kết hợp 4 GPU Nvidia H200 cho giai đoạn xử lý tiền tố (prefill) và 16 bộ tăng tốc SN50 (RDU) của SambaNova cho giai đoạn giải mã (decode). Cấu hình này giúp đạt tốc độ 763 tokens/giây với ngữ cảnh ngắn và duy trì hơn 450 tokens/giây với ngữ cảnh dài trong mô hình MiniMax M2.7, vượt qua các nền tảng chỉ dùng GPU thông thường.
- **Công nghệ kiểm thử chip của QuantumDiamonds**: QuantumDiamonds, một spin-out từ Đại học Kỹ thuật Munich (TUM), đã nhận được sự phê duyệt của Ủy ban Châu Âu cho khoản tài trợ 76 triệu Euro từ Bộ Kinh tế Đức và bang Bavaria. Startup này cũng hoàn thành vòng gọi vốn 15 triệu Euro do World Fund dẫn đầu để phát triển công nghệ kiểm thử chip bán dẫn mới bằng kim cương nhân tạo.
- **Khủng hoảng chip nhớ và thị trường PC**: Theo báo cáo của IDC, lượng PC xuất xưởng giảm xuống còn 68.2 triệu chiếc trong Q2 2026, chấm dứt chuỗi 9 quý tăng trưởng liên tiếp. Nhu cầu chip nhớ khổng lồ từ các trung tâm dữ liệu AI đã hút sạch nguồn cung, đẩy giá linh kiện lên cao. Các ông lớn như Lenovo, Apple, Dell, HP nhờ quy mô lớn vẫn đảm bảo được nguồn cung, trong khi các nhà sản xuất nhỏ hơn đối mặt với nguy cơ bị đào thải hoặc sáp nhập.

## Nguồn (12)
- [[2026-07-09_radar_With_EU_backing_QuantumDiamond|With EU backing, QuantumDiamonds aims to speed up chip manufacturing]] · [link](https://techcrunch.com/2026/07/08/with-eu-backing-quantumdiamonds-aims-to-speed-up-chip-manufacturing/) · 📅 Wed, 08 Jul 2026 20:29:50 +0000
- [[2026-07-09_radar_Intel-backed_AI_chip_startup_S|Intel-backed AI chip startup SambaNova breathes new life into aging Nvidia GPUs in latest benchmarks]] · [link](https://www.theregister.com/ai-and-ml/2026/07/08/intel-backed-ai-chip-startup-sambanova-breathes-new-life-into-aging-nvidia-gpus-in-latest-benchmarks/5268721) · 📅 Wed, 08 Jul 2026 22:19:03 +0200
- [[2026-07-09_radar_AI_memory_crunch_takes_a_bite_|AI memory crunch takes a bite out of PC shipments]] · [link](https://www.theregister.com/personal-tech/2026/07/08/ai-memory-crunch-takes-a-bite-out-of-pc-shipments/5268593) · 📅 Wed, 08 Jul 2026 17:57:34 +0200
- [[2026-07-09_radar_Apple_to_produce_Made_in_Ameri|Apple to produce Made in America wireless chips with Broadcom]] · [link](https://techcrunch.com/2026/07/08/apple-to-produce-made-in-america-wireless-chips-with-broadcom/) · 📅 Wed, 08 Jul 2026 14:43:00 +0000
- [[2026-07-03_radar_Thiel_Capitals_Jack_Selby_nabs|Thiel Capital’s Jack Selby nabs stakes in hot startups like Etched through Arizona connections]] · [link](https://techcrunch.com/2026/07/02/thiel-capitals-jack-selby-nabs-stakes-in-hot-startups-like-etched-through-arizona-connections/) · 📅 Thu, 02 Jul 2026 21:57:10 +0000
- [[2026-07-03_radar_Anthropic_is_discussing_a_new_|Anthropic is discussing a new custom chip with Samsung]] · [link](https://techcrunch.com/2026/07/02/anthropic-is-discussing-a-new-custom-chip-with-samsung/) · 📅 Thu, 02 Jul 2026 18:31:09 +0000
- [[2026-07-01_radar_Qualcomms_proposed_solution_to|Qualcomm's proposed solution to catch up in AI infra: Bury the compute under the DRAM]] · [link](https://www.theregister.com/systems/2026/06/30/qualcomms-proposed-solution-to-catch-up-in-ai-infra-bury-the-compute-under-the-dram/5264071) · 📅 Tue, 30 Jun 2026 22:25:00 +0200
- [[2026-07-01_radar_Nvidia_competitor_Etched_hits_|Nvidia competitor Etched hits $5B valuation, $1B in sales for AI chip]] · [link](https://techcrunch.com/2026/06/30/nvidia-competitor-etched-hits-5b-valuation-1b-in-sales-for-ai-chip/) · 📅 Tue, 30 Jun 2026 18:13:02 +0000
- [[2026-07-01_radar_Designing_GPU-Accelerated_Quer|Designing GPU-Accelerated Query Engines with NVIDIA GQE]] · [link](https://developer.nvidia.com/blog/designing-gpu-accelerated-query-engines-with-nvidia-gqe/feed/) · 📅 2026-06-30T17:36:58Z
- [[2026-07-01_radar_What_the_OCI_MSA_didnt_solve_f|What the OCI MSA didn't solve for AI scaling]] · [link](https://www.theregister.com/hpc/2026/06/30/what-the-oci-msa-didnt-solve-for-ai-scaling/5262624) · 📅 Tue, 30 Jun 2026 17:00:00 +0200
- [[2026-07-01_radar_How_is_AI_changing_datacenter_|How is AI changing datacenter network fabrics?]] · [link](https://www.theregister.com/networks/2026/06/30/how-is-ai-changing-datacenter-network-fabrics/5262667) · 📅 Tue, 30 Jun 2026 10:00:00 +0200
- [[2026-07-01_radar_South_Koreas_hot_new_sensation|South Korea’s hot new sensation is 3S+1F – a quadrillion-Won AI plan, not a band]] · [link](https://www.theregister.com/ai-and-ml/2026/06/30/south-koreas-hot-new-sensation-is-3s1f-a-quadrillion-won-ai-plan-not-a-band/5264175) · 📅 Tue, 30 Jun 2026 07:06:32 +0200
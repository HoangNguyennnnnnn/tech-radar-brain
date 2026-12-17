---
source_count: 33
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-07-12'
---

# Kỹ thuật Tối ưu hóa, Huấn luyện và Tinh chỉnh Mô hình AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Kỹ thuật Tối ưu hóa, Huấn luyện và Tinh chỉnh Mô hình AI]] · 33 nguồn · 🗓 2026-07-07

## Tổng hợp đầy đủ

Dưới đây là bản cập nhật tổng hợp tin công nghệ, tích hợp đầy đủ thông tin mới vào bản cũ theo đúng các nguyên tắc yêu cầu:

# BẢN CẬP NHẬT MỚI NHẤT

- **Các nghiên cứu mới tập trung vào việc [[Radar — Nghiên cứu AI- Tối ưu hóa hiệu năng, nén token và phục vụ mô hình (LLM Serving &|tối ưu hóa hiệu năng]] tính toán, bảo vệ tri thức cũ và nâng cao năng lực suy luận của các mô hình ngôn ngữ lớn:**
  - **Xử lý ngữ cảnh dài:** **[[Radar — Tiến bộ Kỹ thuật, Tối ưu hóa và Mã nguồn mở trong AI|HGA]] ([[Radar — Kỹ thuật Huấn luyện, Tinh chỉnh và Tối ưu hóa LLM|Hierarchical Global Attention]])** là giải pháp thay thế trực tiếp cho cơ chế chú ý nhân quả dày đặc (dense causal attention) trong các mô hình Transformer ngữ cảnh dài đã tiền huấn luyện. HGA thực hiện định tuyến hai cấp độ: truy xuất các phân đoạn liên quan bằng các bản tóm tắt nhận biết RoPE, sau đó chỉ chuyển tập hợp làm việc nhỏ đã định tuyến vào bộ nhớ GPU, trong khi toàn bộ lịch sử K/V được lưu trữ trên RAM máy chủ hoặc ổ NVMe. Thử nghiệm thực tế cho thấy mô hình Qwen3-30B-A3B-Instruct chạy mượt mà ở ngữ cảnh 64K trên một card đồ họa RTX 5090 (32GB) duy nhất.
  - **Bảo vệ năng lực khi tinh chỉnh:** Phương pháp **FORA (Function-space Orthogonal Residual Adaptation)** giải quyết hiện tượng suy giảm năng lực cũ khi tinh chỉnh LLM cho tác vụ mới. Thay vì dựa vào khoảng cách tham số vật lý, FORA ước tính các hướng chính của hiệp biến kích hoạt đầu vào để tạo ra bộ chiếu không gian chức năng, đảm bảo nhánh cập nhật dung lượng cao không can thiệp vào các hướng chức năng quan trọng của năng lực cần bảo tồn. Trong khi đó, nghiên cứu về **Process Sidecars** đề xuất một họ chỉnh sửa hai hệ số giúp thu hồi/xóa bỏ các ký ức cụ thể đã học sau giai đoạn huấn luyện an toàn mà không làm ảnh hưởng đến các cập nhật an toàn khác của mô hình.
  - **Tối ưu hóa thuật toán:** **Gradient Smoothing** giới thiệu một mô hình tối ưu hóa mới bằng cách biến đổi tập hợp các cập nhật khối dọc theo chiều sâu của mạng nơ-ron thông qua một toán tử làm mịn cửa sổ cục bộ (Window Smoothing), giúp cải thiện hiệu suất tối ưu hóa mà không làm thay đổi kiến trúc mô hình. Khung **Mixture-of-Control (MoC)** cải tiến phương pháp tinh chỉnh dựa trên trạng thái bằng cách coi các trạng thái điều khiển theo khối như các chuyên gia trong quy trình Mixture-of-Experts thưa, cho phép giao tiếp xuyên khối hiệu quả với chi phí tính toán thấp. Ngoài ra, thuật toán **GoodQ** giải quyết bài toán lượng tử hóa không cần dữ liệu gốc (Zero-Shot Quantization) cho các mô hình phát hiện vật thể bằng cách sử dụng các mô hình tạo ảnh thương mại để tự tổng hợp tập dữ liệu huấn luyện chất lượng cao.
  - **Chưng cất tri thức suy luận:** Một nghiên cứu thực nghiệm đã thực hiện chưng cất tri thức từ mô hình lý luận lớn **DeepSeek-R1** sang mô hình nhỏ **Qwen2.5-7B** sử dụng tập dữ liệu cuộc thi toán John O'Bryan (2011-2025). Bằng cách tinh chỉnh [[Radar — Huấn luyện và Chạy mô hình AI cục bộ (Local LLM Training & Inference)|LoRA]] trên phần cứng [[Radar — Tối ưu hóa và Hiệu suất LLM cục bộ|Apple Silicon]] (khung MLX) giới hạn ở 200 iteration để tránh quá khớp, mô hình học sinh đạt độ chính xác trung bình 69,43% (tăng 4,76% so với mô hình gốc) và tổng quát hóa đạt 73,1% trên benchmark MATH-500. Nghiên cứu cũng chỉ ra độ chính xác giảm mạnh khi độ dài phản hồi CoT bị rút ngắn. Để giải quyết bài toán học liên tục, hệ thống **ISM (Intelligent Schema Memory)** duy trì một ngân hàng lược đồ chiến thuật tự tinh chỉnh kết hợp công cụ ký hiệu để kiểm tra các bước trung gian, giúp LLM bị đóng băng vượt trội hơn các phương pháp phản hồi truyền thống trên MATH-Hard và OlympiadBench.
  - **Tự chạy LLM và tối ưu hóa phần cứng:** Hướng dẫn từ nhà phát triển **jamesob** chia sẻ cách tự xây dựng hệ thống chạy LLM SOTA cục bộ để tránh phụ thuộc vào các nhà cung cấp lớn. Chi phí tự dựng hệ thống chạy LLM cục bộ chất lượng cao dao động từ 2.000 USD (chạy mô hình Qwen) đến 40.000 USD. Với ngân sách khoảng 5.6k USD cho CPU EPYC thế hệ trước và RAM DDR4 cũ từ eBay, kết hợp với 4 card đồ họa RTX PRO 6000 (384GB VRAM) và bộ chuyển mạch PCIe tùy chỉnh của c-payne, người dùng có thể chạy các mô hình cực mạnh với khả năng giao tiếp peer-to-peer giữa các GPU.
  - **Kiến trúc SLM mới - Wiola:** **Wiola** là một kiến trúc SLM nguyên bản được xây dựng từ các nguyên lý cơ bản, phát hành với 4 kích thước (120M, 360M, 700M, 1.5B tham số). Wiola giới thiệu 5 thành phần độc lập: 
    - Spiral Rotary Positional Encoding (SRPE) mã hóa vị trí trên đường xoắn ốc 3D.
    - Gated Cross-Layer Attention (GCLA) nén thông tin các lớp trước.
    - Adaptive Token Merging (ATM) giảm độ phức tạp chú ý.
    - Dual Stream Feed-Forward (DSFF) thay thế MLP truyền thống.
    - WiolaRMSNorm ngăn chặn sụp đổ biểu diễn.
  - **Độ bền vững và phục hồi trong huấn luyện:**
    - **DeadPool** giải quyết bài toán lỗi phần cứng khi huấn luyện LLM quy mô lớn (hàng chục nghìn GPU). Thay vì dừng toàn bộ tiến trình để khôi phục từ ổ cứng, DeadPool sử dụng cơ chế checkpoint trong bộ nhớ (in-memory checkpointing) chạy song song với tính toán và giao thức tái cấu trúc bộ truyền thông để thay thế nóng (hot-swap) các node bị lỗi vĩnh viễn bằng node dự phòng mà không làm gián đoạn công việc.
    - **WARP** giới thiệu khả năng khôi phục tỷ lệ dữ liệu huấn luyện (domain mixture weights) trực tiếp từ trọng số của mô hình đã [[Radar — Hạ tầng huấn luyện — dự đoán thời gian job, nút cổ chai rollout RL|fine-tune]] bằng cách nội suy không gian trọng số để tạo ra các checkpoint giả định.
  - **[[Học tăng cường]] (RL) và Hậu huấn luyện (Post-Training):**
    - **FADE** phân tích các hàm lợi thế (advantage functions) trong RL sau huấn luyện của LLM, tự động điều phối trọng số gradient dựa trên động lực huấn luyện, giúp đạt hiệu suất tối ưu sớm hơn đáng kể so với các phương pháp tĩnh.
    - Nghiên cứu về **SDPO (Self-Distillation Policy Optimization)** cảnh báo rằng việc tự chưng cất on-policy quá dày đặc (dense) có thể gây ra hiện tượng quên kiến thức cũ nghiêm trọng hơn và dễ bị sụp đổ mô hình do khuếch đại các lỗi định dạng (formatting artifacts) trong vòng lặp phản hồi giữa giáo viên và học sinh.
    - **C3RL** đề xuất thuật toán RL hiệu chỉnh độ tự tin của LLM, kết hợp với chiến lược **CAS** để phân bổ tài nguyên tính toán linh hoạt tại thời điểm suy luận dựa trên mức độ tự tin của câu trả lời.
    - **SOLiD** chứng minh xu hướng mở rộng quy mô thuận lợi trong việc phát hiện hành vi lừa dối của LLM khi tăng kích thước mô hình từ 1B lên 405B tham số.
    - **Epistemic Goggles** can thiệp vào gradient huấn luyện (thay vì dữ liệu) để áp đặt khung nhận thức (ví dụ: gắn nhãn tài liệu là hư cấu), giải quyết hiện tượng "Negation Neglect" (bỏ qua phủ định) với tỷ lệ thành công tăng từ 9% lên 91%.

- **Khủng hoảng thiếu chip nhớ ("RAMageddon") và Thị trường bán dẫn:**
  - Nhu cầu xây dựng các "nhà máy AI" và [[Radar — Hạ tầng dữ liệu và phần cứng AI|trung tâm dữ liệu]] của các ông lớn như Amazon, Microsoft, Google và [[Radar — Hạ tầng AI và Cuộc đua chip bán dẫn|Oracle]] đã vượt quá nguồn cung chip nhớ (bao gồm HBM, DRAM và NAND). Sự thiếu hụt này nghiêm trọng đến mức các giám đốc điều hành của Apple xác nhận nó đang buộc họ phải tăng giá bán máy tính Mac và iPad.
  - **[[Radar — Kế hoạch Mở Nhà máy Đóng gói Chip SK Hynix tại Nhật Bản|SK Hynix]] lên kế hoạch IPO tại Mỹ:** Nhà sản xuất chip nhớ [[Radar — Kế hoạch Mở Nhà máy Đóng gói Chip SK Hynix tại Nhật Bản|SK Hynix]] của Hàn Quốc lên kế hoạch bán gần 17,8 triệu cổ phiếu dưới dạng chứng chỉ lưu ký Mỹ (ADR). Dựa trên giá đóng cửa tại Seoul, công ty có thể huy động khoảng 28 tỷ USD. [[Radar — Kế hoạch Mở Nhà máy Đóng gói Chip SK Hynix tại Nhật Bản|SK Hynix]] đang hưởng lợi lớn từ làn sóng AI với doanh thu quý 1 tăng gần 200% so với cùng kỳ năm ngoái và giá cổ phiếu tăng 260% trong năm nay.

- **[[Radar — Thiết bị phần cứng & Ứng dụng AI cho người dùng (Consumer AI Devices & Applicati|Thiết bị phần cứng]] AI và Dự án tự chế:**
  - **AMD Ryzen AI Halo:** AMD ra mắt máy trạm AI mini mang tên Ryzen AI Halo với giá bán lẻ dưới 4.000 USD. Thiết bị sở hữu chip Zen 5 AMD Ryzen AI Max+ 395 (16 nhân, 32 luồng), đồ họa tích hợp Radeon 8060S, NPU XDNA 2, SSD 2 TB và 128 GB bộ nhớ thống nhất LPDDR5x-8000 (băng thông 256 GB/s). Mặc dù sử dụng công nghệ chip của năm ngoái và có giá khá cao do khủng hoảng RAM, thiết bị này vẫn là lựa chọn kinh tế so với hệ thống [[Radar — NVIDIA thống trị phần cứng và tối ưu hóa hiệu năng AI|Nvidia]] [[Radar — Basalt – Engine suy luận LLM cục bộ tối ưu cho kiến trúc NVIDIA Blackwell|DGX Spark]] (giá 4.699 USD) để chạy và tinh chỉnh các mô hình AI cục bộ như OpenClaw hay Cline.
  - **Dự án GPU tự chế từ vi điều khiển:** YouTuber "bitluni" đã dành 6 tháng để chế tạo một cụm GPU từ 8.192 vi điều khiển CH570 RISC-V (giá 0,13 USD/chip, xung nhịp 100 MHz, 12 KB SRAM). Hệ thống sử dụng bo mạch PCB 6 lớp tự thiết kế, được điều khiển bởi 256 nhân lớn hơn có FPU, cho phép hiển thị hình ảnh độ phân giải QVGA (320x200).

- **Phát triển phần mềm, Công cụ lập trình và Tài liệu học tập:**
  - **Thay đổi trong hệ thống quản lý gói của Zig:** Nhà phát triển Andrew Kelley thông báo kể từ ngày 30/6/2026, toàn bộ tính năng quản lý gói của ngôn ngữ lập trình Zig đã được chuyển từ trình biên dịch sang hệ thống build (maker process). Các lệnh như `zig build`, `zig fetch`, `zig init` hiện được xử lý bởi maker process. Thay đổi này giúp loại bỏ lượng lớn mã nguồn liên quan đến mạng, HTTP client, TLS, giải nén (xz, gzip, zip) ra khỏi file thực thi của trình biên dịch, cho phép người dùng dễ dàng vá lỗi hệ thống quản lý gói mà không cần biên dịch lại toàn bộ trình biên dịch.
  - **Công cụ kiểm định mã nguồn Rust Kani:** Nghiên cứu giới thiệu Kani, một công cụ kiểm tra mô hình (model checker) mã nguồn mở dành cho Rust. Kani biên dịch các đoạn mã kiểm thử (proof harnesses) từ định dạng MIR của Rust sang công cụ xác minh CBMC để tự động kiểm tra các thuộc tính an toàn mà không cần người dùng chú thích. Công cụ này giúp đảm bảo tính đúng đắn của các hoạt động không an toàn (unsafe) như giải tham chiếu con trỏ thô, tính chính xác của hàm và ngăn chặn lỗi runtime panic.
  - **Cuộc thi IOCCC lần thứ 29:** Cuộc thi viết mã C khó đọc quốc tế (IOCCC) lần thứ 29 (năm 2025) đã công bố kết quả với 23 tác phẩm đoạt giải. Các lập trình viên Yusuke Endoh, Nick Craig-Wood và Don Yang mỗi người đều có 3 tác phẩm đoạt giải. Cuộc thi tôn vinh những đoạn mã C cực kỳ phức tạp, khó đọc nhưng vẫn biên dịch và hoạt động được.
  - **Tài liệu học tập và hướng dẫn hệ thống:** Giáo sư Douglas Thain (Đại học Notre Dame) cung cấp miễn phí cuốn sách giáo khoa trực tuyến "Introduction to Compilers and Language Design" (tái bản lần 2) hướng dẫn xây dựng trình biên dịch từ đầu. Ngoài ra, một tài liệu hướng dẫn chi tiết về cách đọc các thông số trong công cụ giám sát hệ thống `htop` và `top` trên Linux (như load average, uptime, file `/proc/uptime`) cũng được chia sẻ rộng rãi.

- **An ninh mạng, Quản lý dữ liệu và Sự kiện cộng đồng:**
  - **Giải pháp chống quét dữ liệu Anubis:** Trang web OpenWrt One đã triển khai hệ thống bảo vệ mang tên "Anubis" để ngăn chặn các công ty AI tự ý quét dữ liệu (scraping) gây nghẽn máy chủ. Anubis sử dụng cơ chế Proof-of-Work (tương tự Hashcash) buộc các trình duyệt hoặc bot phải giải quyết một bài toán tính toán trước khi truy cập. Cơ chế này làm tăng đáng kể chi phí vận hành của các bot quét dữ liệu quy mô lớn trong khi không ảnh hưởng nhiều đến người dùng thông thường.
  - **Sự cố tặng đĩa CD của GitHub:** GitHub đã phải rút lại chương trình tặng đĩa CD-ROM chứa mã nguồn kho lưu trữ công khai cho 1.000 người đăng ký đầu tiên sau khi bị cộng đồng mạng chế giễu dữ dội. Nhiều người suy đoán đây là trò đùa của GitHub nhắm vào quyết định ngừng hỗ trợ đĩa vật lý cho máy chơi game PlayStation của Sony vào năm 2028.

## Nguồn (33)
- [[2026-07-07_radar_GitHub_cuts_short_offer_to_bur|GitHub cuts short offer to burn repos on CD after mockery ensues]] · [link](https://www.theregister.com/devops/2026/07/06/github-cuts-short-offer-to-burn-repos-on-cd-after-mockery-ensues/5267113) · 📅 Mon, 06 Jul 2026 20:46:45 +0200
- [[2026-07-07_radar_OpenWrt_One_Open_Hardware_Rout|OpenWrt One – Open Hardware Router]] · [link](https://openwrt.org/toh/openwrt/one) · 📅 Mon, 06 Jul 2026 18:23:12 +0000
- [[2026-07-07_radar_Kani_A_Model_Checker_for_Rust|Kani: A Model Checker for Rust]] · [link](https://arxiv.org/abs/2607.01504) · 📅 Mon, 06 Jul 2026 15:53:24 +0000
- [[2026-07-06_radar_C_programmers_commit_fresh_cri|C programmers commit fresh crimes against readability]] · [link](https://www.theregister.com/offbeat/2026/07/05/c-programmers-commit-fresh-crimes-against-readability/5265981) · 📅 Sun, 05 Jul 2026 14:00:00 +0200
- [[2026-07-06_radar_Introduction_to_Compilers_and_|Introduction to Compilers and Language Design (2021)]] · [link](https://dthain.github.io/books/compiler/) · 📅 Sun, 05 Jul 2026 11:54:16 +0000
- [[2026-07-05_radar_Zig_All_Package_Management_Fun|Zig: All Package Management Functionality Moved from Compiler to Build System]] · [link](https://ziglang.org/devlog/2026/#2026-06-30) · 📅 Sat, 04 Jul 2026 16:30:10 +0000
- [[2026-07-05_radar_Explanation_of_everything_you_|Explanation of everything you can see in htop/top on Linux (2019)]] · [link](https://peteris.rocks/blog/htop/) · 📅 Sat, 04 Jul 2026 12:00:57 +0000
- [[2026-07-07_radar_US_investors_will_soon_get_acc|US investors will soon get access to SK Hynix, another memory maker riding the AI boom]] · [link](https://techcrunch.com/2026/07/06/us-investors-will-soon-get-access-to-sk-hynix-another-memory-maker-riding-the-ai-boom/) · 📅 Mon, 06 Jul 2026 23:21:03 +0000
- [[2026-07-07_radar_Madlad_builds_homebrew_GPU_usi|Madlad builds homebrew GPU using 8,192 RISC-V chips]] · [link](https://www.theregister.com/systems/2026/07/06/madlad-builds-homebrew-gpu-using-8192-risc-v-chips/5267175) · 📅 Mon, 06 Jul 2026 21:39:04 +0200
- [[2026-07-07_radar_AMD_Ryzen_AI_Halo_4k_AI_Dev_Ki|AMD Ryzen AI Halo – $4k AI Dev Kit]] · [link](https://www.lttlabs.com/articles/2026/07/06/amd-ryzen-ai-halo) · 📅 Mon, 06 Jul 2026 15:01:18 +0000
- [[2026-07-07_radar_AMDs_Ryzen_AI_Halo_makes_local|AMD’s Ryzen AI Halo makes local AI look easy, but at $4K, easy doesn't come cheap]] · [link](https://www.theregister.com/ai-and-ml/2026/07/06/amds-ryzen-ai-halo-makes-local-ai-look-easy-but-at-4k-easy-doesnt-come-cheap/5266711) · 📅 Mon, 06 Jul 2026 17:00:00 +0200
- [[2026-07-04_radar_Jamesobs_guide_to_running_SOTA|Jamesob's guide to running SOTA LLMs locally]] · [link](https://github.com/jamesob/local-llm) · 📅 Fri, 03 Jul 2026 15:03:43 +0000
- [[2026-07-04_radar_Procedural_Memory_Distillation|Procedural Memory Distillation: Online Reflection for Self-Improving Language Models]] · [link](https://arxiv.org/abs/2607.01480) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_Scaling_with_Confidence_Calibr|Scaling with Confidence: Calibrating Confidence of LLMs for Adaptive Test Time Scaling]] · [link](https://arxiv.org/abs/2607.01612) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_Black-Box_Inference_of_LLM_Arc|Black-Box Inference of LLM Architectural Properties with Restrictive API Access]] · [link](https://arxiv.org/abs/2607.01313) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_WARP_Weight-Space_Analysis_for|WARP: Weight-Space Analysis for Recovering Training Data Portfolios]] · [link](https://arxiv.org/abs/2607.01686) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_DeadPool_Resilient_LLM_Trainin|DeadPool: Resilient LLM Training with Hot-Swapping via Zero-Overhead Checkpoint]] · [link](https://arxiv.org/abs/2607.01646) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_How_to_Allocate_Your_Tokens_Sc|How to Allocate Your Tokens? Scaling Laws with Training Steps and Batch Size]] · [link](https://arxiv.org/abs/2607.01487) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_Scaling_Trends_for_Lie_Detecto|Scaling Trends for Lie Detector Oversight in Preference Learning]] · [link](https://arxiv.org/abs/2607.01567) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_The_Wiola_Architecture_for_Eff|The Wiola Architecture for Efficient Small Language Models]] · [link](https://arxiv.org/abs/2607.01394) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_Epistemic_Goggles_A_Pretrained|Epistemic Goggles: A Pretrained Module that Induces an Epistemic Frame via Gradient Editing]] · [link](https://arxiv.org/abs/2607.01690) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_Rethinking_Complexity_Metrics_|Rethinking Complexity Metrics for LLM-Integrated Applications: Beyond Source Code]] · [link](https://arxiv.org/abs/2607.01903) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_Revisiting_Chain-of-Thought_Re|Revisiting Chain-of-Thought Reasoning under Limited Supervision: Semi-supervised Chain-of-Thought Learning]] · [link](https://arxiv.org/abs/2607.01511) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_Dont_Let_Gains_FADE_Breaking_D|Don't Let Gains FADE: Breaking Down Policy Gradient Weights in RL]] · [link](https://arxiv.org/abs/2607.01490) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_Denser_neq_Better_Limits_of_On|Denser $\neq$ Better: Limits of On-Policy Self-Distillation for Continual Post-Training]] · [link](https://arxiv.org/abs/2607.01763) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Revocable_Learned_State_via_Pr|Revocable Learned State via Process Sidecars]] · [link](https://arxiv.org/abs/2606.30788) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Hierarchical_Global_Attention_|Hierarchical Global Attention (HGA)]] · [link](https://arxiv.org/abs/2606.30709) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Fora_From_Weight-Space_to_Func|Fora: From Weight-Space to Function-Space Protection in Capability-Preserving Fine-Tuning]] · [link](https://arxiv.org/abs/2606.31092) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Gradient_Smoothing_Coupling_La|Gradient Smoothing: Coupling Layer-wise Updates for Improved Optimization]] · [link](https://arxiv.org/abs/2606.30813) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Zero-Shot_Quantization_for_Obj|Zero-Shot Quantization for Object Detectors using Off-the-Shelf Generative Models]] · [link](https://arxiv.org/abs/2606.31456) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Knowledge_Distillation_from_La|Knowledge Distillation from Large Reasoning Models to Compact Student Models: A Case Study on the John O Bryan Mathematics Competition]] · [link](https://arxiv.org/abs/2606.31048) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Mixture-of-Control_State-Aware|Mixture-of-Control: State-Aware Fine-Tuning for Transformer-based Models]] · [link](https://arxiv.org/abs/2606.31397) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_ISMSelf-Improving_Strategy_Mem|ISM:Self-Improving Strategy Memory for Continual Mathematical Reasoning]] · [link](https://arxiv.org/abs/2606.31191) · 📅 Wed, 01 Jul 2026 00:00:00 -0400

## Liên quan
- [[Radar — Nghiên cứu AI- Học máy Lý thuyết & Thuật toán Tối ưu]]
- [[Radar — Tin tức sự kiện & Thiết kế]]
- [[Radar — Thuế nhập khẩu mới của EU và rào cản đối với linh kiện giá rẻ]]
- [[Radar — Lịch sử máy tính, hệ điều hành cổ điển và tranh chấp bản quyền]]
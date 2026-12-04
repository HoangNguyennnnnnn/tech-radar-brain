---
source_count: 15
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-12-04'
---

# Nghiên cứu Khoa học và Kỹ thuật AI mới — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nghiên cứu Khoa học và Kỹ thuật AI mới]] · 15 nguồn · 🗓 2026-07-13

## Tổng hợp đầy đủ

- **[[Radar — Kỹ thuật Huấn luyện, Chưng cất và Tối ưu hóa Mô hình Lớn|Chưng cất]] [[Radar — Ứng dụng LLM theo ngành — IoT, nhà thông minh, logistics, công nghiệp|mô hình nhỏ]] chạy trên thiết bị (On-Device Distillation)**: Nghiên cứu (arXiv:2607.08268v1) thực hiện chưng cất mô hình suy luận DeepSeek-R1 8B thành mô hình học sinh Qwen3-0.6B phục vụ tác vụ làm giàu văn bản cấu trúc. Kết quả cho thấy mô hình học sinh chỉ mất 0,8 giây để xử lý một bài báo (so với 39 giây của mô hình giáo viên) nhưng khôi phục được tới 58% khoảng cách chất lượng tóm tắt và vượt trội hơn các phương pháp few-shot hay giải mã ràng buộc truyền thống.
- **Đánh giá LLM trong y tế và dinh dưỡng**:
  * *Nghiên cứu "MentalHospital" (arXiv:2607.08257v1)* xây dựng môi trường ảo đánh giá các cuộc hội thoại lâm sàng tâm thần của LLM dựa trên quy trình S.O.A.P và 1.193 ca bệnh thực tế từ bệnh án điện tử (EHR). Đi kèm là bộ đánh giá "MentalEval" đạt độ tương đồng 0,944 QWK với chuyên gia y tế. Thử nghiệm cho thấy các LLM mạnh nhất hiện tại vẫn kém các bác sĩ lâm sàng thực tế tới 37,28 điểm phần trăm về năng lực chuyên môn khách quan.
  * *Nghiên cứu "OmniFood-Bench" (arXiv:2607.08423v1)* đánh giá các mô hình thị giác-ngôn ngữ ([[Radar — Đánh giá, Benchmark và Đo lường Năng lực LLM-MLLM|VLM]]) trong việc nhận diện dinh dưỡng và đưa ra lời khuyên sức khỏe. Kết quả chỉ ra "khoảng cách vật lý - ngữ nghĩa" lớn: dù các mô hình gọi tên món ăn rất tốt nhưng lại thất bại thảm hại trong việc ước tính khối lượng thực phẩm và thường xuyên đưa ra các lời khuyên sai lệch, nguy hiểm cho các bệnh nhân có bệnh lý đặc thù.
- **Đo lường độ tin cậy của mô hình suy luận (Thinking VLMs)**: Nghiên cứu (arXiv:2607.08059v1) phân tích hành vi entropy của các mô hình thị giác-ngôn ngữ có chế độ suy nghĩ (thinking-mode VLMs) như Qwen3-VL-8B-Thinking, GLM-4.1V-9B-Thinking và InternVL3-8B. Kết quả cho thấy entropy của chuỗi suy nghĩ (thinking chain entropy) là một chỉ báo đáng tin cậy hơn nhiều để dự đoán độ chính xác của câu trả lời so với việc chỉ đo entropy của token đáp án cuối cùng.
- **Tối ưu hóa phần cứng và bộ nhớ khi huấn luyện AI**:
  * *Nghiên cứu về Host Offloading trong JAX (bài 24)* giải quyết tình trạng nghẽn bộ nhớ băng thông cao (HBM) trên GPU bằng cách chuyển bớt trọng số mô hình, gradient và trạng thái tối ưu hóa sang bộ nhớ máy chủ (host memory) trước khi năng lực tính toán của GPU được khai thác hết.
  * *Kỹ thuật Kernel Fusion trong [[Radar — NVIDIA thống trị phần cứng và tối ưu hóa hiệu năng AI|NVIDIA]] [[Radar — Tối ưu hóa Mô hình AI, Quantization và Kernel GPU|CUDA]] (bài 29)* giúp gộp nhiều nhân tính toán lại với nhau để giảm lưu lượng truy cập bộ nhớ thiết bị và cắt giảm chi phí khởi chạy nhân (kernel launch overhead).
  * *Nghiên cứu AI Model Co-Design (bài 30)* tập trung vào việc thiết kế các mô hình LLM thân thiện với phần cứng để tối ưu hóa đồng thời cả ba yếu tố: độ chính xác, thông lượng (throughput) và tính tương tác (interactivity).
- **Duy trì tính cách dài hạn cho Agent (AutoPersonas)**: Nghiên cứu "AutoPersonas" (arXiv:2607.08252v1) giải quyết lỗi "tự khóa" (self-locking) - hiện tượng các agent hoạt động dài hạn bị lặp lại các hành vi quen thuộc, né tránh quyết định và làm suy giảm các mối quan hệ xã hội do mô hình bị hội tụ vào các kênh hành vi có xác suất cao. AutoPersonas tách biệt môi trường, quan sát và trạng thái nhân vật thông qua vòng lặp OSO đa mốc thời gian để cho phép nhân vật tiến hóa mở một cách tự nhiên.
- **Các nghiên cứu kỹ thuật nổi bật khác**:
  * *Đánh giá chính sách robot*: Bài viết (bài 7) thảo luận về phương pháp đánh giá nghiêm ngặt các mô hình nền tảng robot trong môi trường thực tế khi chúng thực hiện các lệnh ngôn ngữ tự nhiên để gắp, đặt và phân loại đồ vật.
  * *Dự báo tảo nở hoa (HAB)*: Nghiên cứu (arXiv:2607.07834v1) phát triển khung máy học dự báo sự xuất hiện của tảo độc Pseudo-nitzschia dọc bờ biển Bồ Đào Nha bằng cách sử dụng hoàn toàn các dữ liệu vệ tinh (nhiệt độ bề mặt biển, chỉ số nước trồi, diệp lục-a). Các mô hình rừng ngẫu nhiên (Random Forest) đạt độ chính xác phân biệt từ 0,74 đến 0,77.
  * *MetaNCA (arXiv:2607.07743v1)*: Khung tự tổ chức trọng số của mạng thần kinh nhân tạo thông qua các quy tắc cập nhật cục bộ, cho phép tạo ra các kiến trúc mạng đa dạng (MLP, CNN, ResNet) mà không cần lan truyền ngược (backpropagation).
  * *TMI (arXiv:2607.08201v1)*: Quy trình kết hợp tạo ảnh từ văn bản (T2I) và chỉnh sửa ảnh (I2I) thông qua công cụ VRAIN để tổng hợp dữ liệu huấn luyện chất lượng cao cho tác vụ phân vùng thực thể (instance segmentation) đối với các lớp đối tượng hiếm gặp.
  * *Cognitive-structured Multimodal Agent (arXiv:2607.08497v1)*: Kiến trúc agent đa phương thức sử dụng bộ nhớ thị giác tình huống (Epistemic Visual Memory) để giải quyết tình trạng bùng nổ token thị giác trong các cuộc hội thoại dài, giúp giảm một nửa thời gian suy luận và tăng độ chính xác truy xuất.
  * *ConOrd (arXiv:2607.08109v1)*: Khung học tương phản thứ tự cho các bài toán hồi quy thứ tự (như ước tính tuổi khuôn mặt, đánh giá chất lượng hình ảnh/video).
  * *ASP Energised! ([[Radar — Các nghiên cứu khoa học nổi bật về AI (arXiv)|arXiv]]:2607.08136v1)*: Phương pháp lập luận và học tập [[Radar — Kiểm chứng hình thức và bảo đảm có chứng minh cho hệ AI|neurosymbolic]] tích hợp lập trình tập câu trả lời (ASP) với các mô hình dựa trên năng lượng (Energy Based Models).
  * *Causal-AIM (arXiv:2607.08122v1)*: Phương pháp tạo [[Radar — Dữ liệu huấn luyện — chọn bằng mô hình proxy, prompt tổng hợp, gán nhãn có AI|dữ liệu tổng hợp]] bảo mật vi phân (DP) bảo toàn các mô men nhân quả để phục vụ suy luận nhân quả chính xác mà không làm rò rỉ quyền riêng tư.
  * *VectorizationLLM (arXiv:2607.07846v1)*: Mô hình LLM chuyên biệt dựa trên RAG để hỗ trợ sinh viên học lập trình vector hóa, phân tích Fourier và phương trình vi phân trong MATLAB tại Viện Công nghệ New York.
  * *SHAP-Weighted Cross-Modal Expert Fusion (arXiv:2607.08573v1)*: Phương pháp kết hợp chuyên gia đa phương thức dựa trên TreeSHAP để nhận diện cảm xúc và thái độ.

---

## Nguồn (15)
- [[2026-07-13_radar_How_to_Evaluate_General-Purpos|How to Evaluate General-Purpose Robot Policies for Real-World Deployment]] · [link](https://developer.nvidia.com/blog/how-to-evaluate-general-purpose-robot-policies-for-real-world-deployment/feed/) · 📅 2026-07-12T01:20:49Z
- [[2026-07-11_radar_Reducing_High-Bandwidth_Memory|Reducing High-Bandwidth Memory Bottlenecks in JAX-Based LLM Training with Host Offloading]] · [link](https://developer.nvidia.com/blog/reducing-high-bandwidth-memory-bottlenecks-in-jax-based-llm-training-with-host-offloading/feed/) · 📅 2026-07-10T18:17:58Z
- [[2026-07-11_radar_Kernel_Fusion_in_NVIDIA_CUDA_O|Kernel Fusion in NVIDIA CUDA: Optimizing Memory Traffic and Launch Overhead]] · [link](https://developer.nvidia.com/blog/kernel-fusion-in-nvidia-cuda-optimizing-memory-traffic-and-launch-overhead/feed/) · 📅 2026-07-10T16:41:17Z
- [[2026-07-11_radar_AI_Model_Co-Design_Hardware-Fr|AI Model Co-Design: Hardware-Friendly LLM Design]] · [link](https://developer.nvidia.com/blog/ai-model-co-design-hardware-friendly-llm-design/feed/) · 📅 2026-07-10T16:36:19Z
- [[2026-07-11_radar_MentalHospital_A_Virtual_Envir|MentalHospital: A Virtual Environment for Evaluating Psychiatric Clinical Encounters]] · [link](https://arxiv.org/abs/2607.08257) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_Different_Teachers_Different_C|Different Teachers, Different Capabilities: Sub-1B On-Device Distillation for Structured Text Enrichment]] · [link](https://arxiv.org/abs/2607.08268) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_SHAP-Weighted_Cross-Modal_Expe|SHAP-Weighted Cross-Modal Expert Fusion for Emotion and Sentiment Recognition: Evidence and Limits]] · [link](https://arxiv.org/abs/2607.08573) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_Contrastive_Order_Learning_A_G|Contrastive Order Learning: A General Framework for Ordinal Regression]] · [link](https://arxiv.org/abs/2607.08109) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_AutoPersonas_A_Multi-Timescale|AutoPersonas: A Multi-Timescale Loop Engine for Open-Ended Persona Evolution]] · [link](https://arxiv.org/abs/2607.08252) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_When_Thinking_Hurts_Epistemic_|When Thinking Hurts: Epistemic Signals in the Reasoning Chains of Visual Language Models]] · [link](https://arxiv.org/abs/2607.08059) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_TMI_Text-to-Image_Meets_Image-|TMI: Text-to-Image Meets Image-to-Image for Complementary Data Synthesis to Boost Long-Tailed Instance Segmentation]] · [link](https://arxiv.org/abs/2607.08201) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_Cognitive-structured_Multimoda|Cognitive-structured Multimodal Agent for Multimodal Understanding, Generation, and Editing]] · [link](https://arxiv.org/abs/2607.08497) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_VectorizationLLM_Smart_Vectori|VectorizationLLM: Smart Vectorization Based AI Assistant]] · [link](https://arxiv.org/abs/2607.07846) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_Answer_Set_Programming_Energis|Answer Set Programming Energised! End-to-End Neurosymbolic Reasoning and Learning with ASP and Energy Based Models]] · [link](https://arxiv.org/abs/2607.08136) · 📅 Fri, 10 Jul 2026 00:00:00 -0400
- [[2026-07-11_radar_OmniFood-Bench_Evaluating_VLMs|OmniFood-Bench: Evaluating VLMs for Nutrient Reasoning and Personalized Health Advice]] · [link](https://arxiv.org/abs/2607.08423) · 📅 Fri, 10 Jul 2026 00:00:00 -0400

## Liên quan
- [[Radar — 2. Tối ưu hóa & Hiệu suất mô hình AI]]
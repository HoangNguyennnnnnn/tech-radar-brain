---
source_count: 25
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-07-12'
---

# Hạ tầng, Phần cứng và Năng lượng — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạ tầng, Phần cứng và Năng lượng]] · 25 nguồn · 🗓 2026-07-03

## Tổng hợp đầy đủ

Dưới đây là bản cập nhật tổng hợp tin công nghệ đã được tích hợp toàn bộ thông tin cũ và mới một cách hệ thống, đầy đủ và gọn gàng:

### 1. Hạ tầng, Phần cứng và Năng lượng cho AI
* **Xu hướng tự chủ phần cứng**: Ngành công nghiệp đang chuyển dịch mạnh mẽ sang việc tự chủ phần cứng. OpenAI đã công bố kế hoạch phát triển chip suy luận "[[Radar — Chip AI Jalapeño của OpenAI|Jalapeño]]" hợp tác với Broadcom.
* **Hạ tầng năng lượng**: 
  * Nhu cầu năng lượng khổng lồ cho AI thúc đẩy các dự án lớn, tiêu biểu là việc Microsoft mua điện từ nhà máy hạt nhân Three Mile Island, dẫn đến các vụ bê bối tài chính liên quan đến giao dịch nội gián.
  * ZTE đang tích hợp hạ tầng năng lượng với hạ tầng số để hỗ trợ các [[Radar — Tình hình tài chính và nguy cơ gián đoạn hạ tầng trung tâm dữ liệu AI|trung tâm dữ liệu AI]].
* **[[Radar — Ứng dụng AI và tự động hóa trong công nghiệp, vận tải và tài chính|Vận tải]] thông minh**: Startup Aseon Labs đang giải quyết vấn đề "dặm chết" (deadhead miles) của [[Radar — Xe tự hành và Công nghệ Giao thông thông minh|robotaxi]] bằng các trạm sạc/vệ sinh tự động.

### 2. Kiến trúc Mô hình và Tối ưu hóa Hiệu năng
* **Kiến trúc PRISM**: Giới thiệu kiến trúc mô hình ngôn ngữ tạo ra các dự đoán thông qua một hỗn hợp thưa, không âm của các nguyên mẫu (prototypes) liên kết với các nhóm dữ liệu huấn luyện cụ thể. PRISM đạt độ chính xác tương đương các mô hình dày đặc (dense) truyền thống nhưng cho phép truy vết nguồn gốc dữ liệu huấn luyện nhanh hơn gấp 500 lần và can thiệp loại bỏ hành vi không mong muốn mà không cần tinh chỉnh (fine-tuning).
* **Tối ưu hóa bộ nhớ MosaicKV**: Giải quyết chi phí bộ nhớ khổng lồ của KV cache khi xử lý ngữ cảnh dài bằng cơ chế nén hai chiều (chiều chuỗi và chiều kênh) ở cấp độ phân đoạn dựa trên mức độ quan trọng, kết hợp tận dụng tài nguyên GPU/CPU nhàn rỗi để duy trì tốc độ tính toán attention.
* **Thích ứng đa quy mô với MuSix**: Đối với các tác nhân thể hiện hoạt động trong thế giới thực, MuSix giải quyết thách thức của cơ chế định tuyến Mixture of Experts (MoE) bằng cách định tuyến dựa trên "khoảng cách trải nghiệm" (lấy cảm hứng từ Thuyết mức độ diễn giải). MuSix áp dụng tỷ lệ quên phụ thuộc vào quy mô (cho phép tri thức quy mô thấp cập nhật nhanh trong khi tri thức trừu tượng quy mô cao được bảo tồn) và chuyển giao liên quy mô có cổng để duy trì tính nhất quán.
* **StochasT (Tin 25)**: Phương pháp VIT ngẫu nhiên hóa độ sâu lượt hội thoại nhằm khắc phục hiện tượng suy giảm chú ý thị giác và quá khớp ngữ cảnh.
* **Loss Smoothing (Tin 42)**: Phương pháp nội suy mượt mà giữa mục tiêu nguồn và mục tiêu đích để bảo toàn các đặc trưng hữu ích khi thích ứng mô hình dưới sự dịch chuyển phân phối.
* **Vocabulary Transfer (Tin 44)**: Khung chuyển đổi từ vựng giúp các bộ mã hóa tiên tiến (như ModernBERT) khắc phục khoảng cách từ vựng và cải thiện hiệu suất tìm kiếm thưa (sparse retrieval).
* **Ghost in the Kernel (Tin 58)**: Phân tích lý thuyết về khả năng học trong ngữ cảnh (in-context learning) của các mô hình biến đổi tuyến tính (linear transformers).
* **Manifestation Unit Protocol (Tin 56)**: Giao thức cấu trúc hóa các phân tích thành phần mạng thần kinh để phục vụ kiểm định và can thiệp downstream.
* **Cổng xác suất điều hòa entropy (Tin 57)**: Giải pháp tìm kiếm mô hình thưa trong [[Radar — Backdoor, watermark và truy nguồn nội dung do AI tạo|học liên kết]] (Federated Learning) khi dữ liệu khan hiếm và không đồng nhất.
* **Lý thuyết [[Radar — AI trong Khoa học, Y tế và Đời sống|Active Learning]] (Tin 47)**: Định nghĩa các pha chuyển đổi trong [[Radar — Phương pháp học máy — đồ thị, Gaussian process, học chủ động, tái lập phân tích|học chủ động]] (AL) dựa trên cơ chế tổng quát hóa động.
* **Distributed Online [[Radar — Phương pháp học tăng cường — an toàn khi triển khai, bất định, lý thuyết hội tụ|Bandit]] (Tin 48)**: Khung [[Radar — Nghiên cứu AI- Học máy Lý thuyết & Thuật toán Tối ưu|thuật toán tối ưu]] hóa cận lồi trực tuyến phân tán dưới các ràng buộc matroid phân hoạch.

### 3. Đánh giá, Tư duy và Hành vi của AI
* **Giao thức EPC đo lường sự thiên vị**: Khi các [[AI Agent]] sử dụng phản hồi từ các mô hình đánh giá (evaluator) để tự điều chỉnh hành vi trong một vòng lặp kín, sự thiên vị của bộ đánh giá sẽ lan truyền vào chiến lược của agent. Giao thức EPC (Evaluator Preference Coupling) giúp chuẩn hóa quy trình đo lường hiện tượng này, đi kèm bộ dữ liệu tham chiếu Snapshot v1.0 trên các mô hình GPT-4o, Qwen, DeepSeek.
* **Đánh giá tư duy vật lý của LLM**: Thử nghiệm Claude Opus 4.7, GPT-5.5 và Gemini 3.1 Pro qua quy trình chẩn đoán 4 giai đoạn trong ba thế giới vật lý song song (gồm cơ học Aristoteles và thế giới phản thực tế $F=mv$). Kết quả cho thấy các mô hình hiểu hướng thay đổi (định tính) nhưng thường xuyên tính toán sai tỷ lệ (lỗi định lượng) do xu hướng tự động quay lại áp dụng các công thức vật lý tiêu chuẩn của thế giới thực.
* **Đánh giá khả năng dạy học của AI qua DigitalCoach**: Bộ dữ liệu DigitalCoach gồm 72 phiên hướng dẫn (22.752 lượt hội thoại, 28,1 giờ ghi màn hình) trên 5 ứng dụng phần mềm. Đánh giá cho thấy các mô hình AI hiện tại có xu hướng đưa ra chỉ dẫn trực tiếp thay vì giải thích, chẩn đoán lỗi hay kiểm tra kiến thức như con người, đồng thời gặp khó khăn trong việc liên kết ngôn ngữ với ngữ cảnh hình ảnh trên màn hình.
* **Epistemic AI Literacy (Tin 20)**: Khung đánh giá năng lực nhận thức của học sinh khi lập trình cùng AI, chỉ ra 78,8% tương tác hiện tại thiếu tính chủ động nhận thức sâu.
* **Định danh LLM (Tin 50)**: Nghiên cứu về hiện tượng phụ thuộc chế độ (regime-dependence) trong việc định hình tính cách (persona) của LLM.

### 4. Bảo mật và Độ tin cậy của AI
* **Tấn công Steal the Patch Size**: Phương thức tấn công hộp đen (black-box) lợi dụng kênh kề (side channel) để khôi phục các cấu hình phân tách ảnh riêng tư (kích thước patch và quy trình tiền xử lý) của các mô hình thị giác-ngôn ngữ (VLM) đang hoạt động. Lỗ hổng đã thử nghiệm thành công trên Qwen-VL, GPT và Claude, mở đường cho các cuộc tấn công chuyển đổi có nhận thức tiền xử lý.
* **OpenAgent (Tin 55)**: Đánh giá sự mỏng manh của các tác nhân sử dụng công cụ trong môi trường thế giới mở và đề xuất phương pháp tinh chỉnh tăng cường nhiễu loạn.

### 5. Ứng dụng và Thiết kế Tương tác AI
* **Thiết kế giao diện AI (Tin 18)**: Đề xuất công cụ Task Audit và Input/Output Alignment Matrix để lựa chọn phương thức tương tác phù hợp (nhìn, nghe, chạm, nói, gõ) thay vì lạm dụng khung chat.
* **Mnemosyne (Tin 19)**: Hệ thống xử lý giao dịch tác nhân (ATP) giúp kiểm tra và sửa lỗi các luồng công việc do LLM tạo ra dưới một tập hợp ràng buộc xác định.
* **AdaBoosting Text Prompts (Tin 21)**: Phương pháp TPB cải thiện độ chính xác của mô hình thị giác-ngôn ngữ ([[Radar — Đánh giá, Benchmark và Đo lường Năng lực LLM-MLLM|VLM]]) bằng cách tập trung vào các mẫu bị phân loại sai.
* **Multi-Hypothesis TTA (Tin 22)**: Giảm thiểu hiện tượng thiếu đặc tả (underspecification) trong thích ứng thời gian kiểm thử (TTA) bằng cách khám phá đồng thời nhiều quỹ đạo thích ứng.
* **Tự động hóa phân loại hóa học (Tin 23)**: Hệ thống đa tác nhân LLM tự động viết và xác thực các quy tắc phân loại phản ứng hóa học trên 665.901 bằng sáng chế Mỹ.
* **Bayesian Uncertainty cho RAG (Tin 46)**: Sử dụng mạng Bayes để lan truyền tín hiệu [[Radar — Phương pháp đánh giá AI — LLM-as-judge, mô phỏng người dùng, đánh giá thưa|bất định]] qua các giai đoạn [[Radar — Nghiên cứu AI- Hệ thống Agent, lập kế hoạch và chất lượng mã nguồn|lập kế hoạch]], đánh giá và tạo lập trong hệ thống [[Radar — Hệ thống RAG và Cơ sở dữ liệu đồ thị tri thức cho AI|Agentic RAG]].

### 6. Y tế, Robot và Công nghệ Mô phỏng
* **Kiến trúc AEGIS trong [[Radar — AI đọc ảnh CT, MRI, siêu âm — tổn thương nhỏ, ca cấp cứu, tái tạo ảnh|chẩn đoán hình ảnh]] tuyến vú**: AEGIS là kiến trúc dự đoán nhúng chung (JEPA) sử dụng mô hình Vision Transformer được huấn luyện trên 71.103 nghiên cứu lâm sàng từ 14 cơ sở. Mô hình đạt AUC 0,949 cho việc sàng lọc ung thư vú (độ nhạy 93%, độ đặc hiệu 75%) và AUC 0,953 cho phân loại mật độ vú nhị phân, thể hiện khả năng chuyển đổi quần thể tốt khi thử nghiệm zero-shot trên tập dữ liệu VinDr-Mammo của Việt Nam.
* **Giảm thiểu ảo giác trong MLLM y tế (Tin 37)**: Khung can thiệp không cần huấn luyện sử dụng định vị ROI bằng MedSAM để hiệu chỉnh quỹ đạo nhận thức thị giác, đồng thời ánh xạ tọa độ giải phẫu thành các token ngữ nghĩa để neo giữ quỹ đạo suy luận văn bản.
* **Device Passport (Tin 32)**: Kỹ thuật nhúng kênh mới cho phép các mô hình nền tảng tín hiệu sinh học (như ear-EEG) tổng quát hóa hiệu quả trên các sơ đồ bố trí thiết bị đầu vào mới mà không cần tập dữ liệu lớn cho từng bố cục cụ thể.
* **Robot điều hướng bằng mô phỏng não ruồi (FLYNN)**: Nhóm nghiên cứu xây dựng mạng thần kinh hồi quy FLYNN mô phỏng trực tiếp từ sơ đồ kết nối khớp thần kinh (connectome) của ruồi giấm (Drosophila melanogaster). FLYNN thực hiện thành công nhiệm vụ điều hướng dựa trên thị giác trong môi trường MuJoCo và duy trì khả năng hoạt động ngay cả khi bị mất hoàn toàn tín hiệu camera (mất thị giác), vượt trội so với các mạng thiết kế thủ công vốn bị lỗi hoàn toàn trong điều kiện này.

## Nguồn (25)
- [[2026-07-03_radar_Device_Passport_Enabling_Spati|Device Passport: Enabling Spatio-Temporal Pretrained Models to Generalize Across Input Layouts]] · [link](https://arxiv.org/abs/2607.00249) · 📅 Thu, 02 Jul 2026 00:00:00 -0400
- [[2026-07-03_radar_DigitalCoach_Communication_and|DigitalCoach: Communication and Grounding Gaps in Human and Agentic Computer Use Coaching]] · [link](https://arxiv.org/abs/2606.31980) · 📅 Thu, 02 Jul 2026 00:00:00 -0400
- [[2026-07-03_radar_FLYNN_Robust_Neural_Network_fo|FLYNN: Robust Neural Network for Robot Navigation using Fly Brain Topology]] · [link](https://arxiv.org/abs/2607.00025) · 📅 Thu, 02 Jul 2026 00:00:00 -0400
- [[2026-07-03_radar_Synergistic_Perception-Reasoni|Synergistic Perception-Reasoning Governance: Grounding Medical MLLMs with Verifiable Anatomical Evidence]] · [link](https://arxiv.org/abs/2607.00060) · 📅 Thu, 02 Jul 2026 00:00:00 -0400
- [[2026-07-03_radar_Multi-scale_Mixture_of_World_M|Multi-scale Mixture of World Models for Embodied Agents in Evolving Environments]] · [link](https://arxiv.org/abs/2607.00457) · 📅 Thu, 02 Jul 2026 00:00:00 -0400
- [[2026-07-03_radar_AEGIS_A_Multi-Task_Joint-Embed|AEGIS: A Multi-Task Joint-Embedding Predictive Architecture for Mammography]] · [link](https://arxiv.org/abs/2607.00277) · 📅 Thu, 02 Jul 2026 00:00:00 -0400
- [[2026-07-03_radar_Matching_AI_Modality_To_User_I|Matching AI Modality To User Intent: Designing The Right Interface]] · [link](https://smashingmagazine.com/2026/07/matching-ai-modality-user-intent-designing-right-interface/) · 📅 Thu, 02 Jul 2026 10:00:00 GMT
- [[2026-07-03_radar_Mnemosyne_Agentic_Transaction_|Mnemosyne: Agentic Transaction Processing for Validating and Repairing AI-generated Workflows]] · [link](https://arxiv.org/abs/2607.00269) · 📅 Thu, 02 Jul 2026 00:00:00 -0400
- [[2026-07-03_radar_Constructing_Epistemic_AI_Lite|Constructing Epistemic AI Literacy: Detecting Epistemic Aims and Processes in Student-AI Co-Programming]] · [link](https://arxiv.org/abs/2607.00211) · 📅 Thu, 02 Jul 2026 00:00:00 -0400
- [[2026-07-03_radar_AdaBoosting_Text_Prompts_for_V|AdaBoosting Text Prompts for Vision-Language Models]] · [link](https://arxiv.org/abs/2607.00684) · 📅 Thu, 02 Jul 2026 00:00:00 -0400
- [[2026-07-03_radar_Multi-Hypothesis_Test-Time_Ada|Multi-Hypothesis Test-Time Adaptation to Mitigate Underspecification]] · [link](https://arxiv.org/abs/2607.00259) · 📅 Thu, 02 Jul 2026 00:00:00 -0400
- [[2026-07-03_radar_Agentic_generation_of_verifiab|Agentic generation of verifiable rules for deterministic, self-expanding reaction classification]] · [link](https://arxiv.org/abs/2607.01061) · 📅 Thu, 02 Jul 2026 00:00:00 -0400
- [[2026-07-03_radar_StochasT_Learning_with_Stochas|StochasT: Learning with Stochastic Turn Depth for Visual Instruction Tuning]] · [link](https://arxiv.org/abs/2607.00465) · 📅 Thu, 02 Jul 2026 00:00:00 -0400
- [[2026-07-03_radar_EPC_A_Standardized_Protocol_fo|EPC: A Standardized Protocol for Measuring Evaluator Preference Dynamics in LLM Agent Systems]] · [link](https://arxiv.org/abs/2607.00297) · 📅 Thu, 02 Jul 2026 00:00:00 -0400
- [[2026-07-03_radar_Testing_Frontier_Large_Languag|Testing Frontier Large Language Models' Physics Literacy in Parallel Physical Worlds]] · [link](https://arxiv.org/abs/2607.00276) · 📅 Thu, 02 Jul 2026 00:00:00 -0400
- [[2026-07-03_radar_Information-Regularized_Attent|Information-Regularized Attention for Visual-Centric Reasoning]] · [link](https://arxiv.org/abs/2607.00434) · 📅 Thu, 02 Jul 2026 00:00:00 -0400
- [[2026-07-03_radar_Loss_Smoothing_for_Stable_Adap|Loss Smoothing for Stable Adaptation Under Distribution Shift]] · [link](https://arxiv.org/abs/2607.00634) · 📅 Thu, 02 Jul 2026 00:00:00 -0400
- [[2026-07-03_radar_Steal_the_Patch_Size_Adversari|Steal the Patch Size: Adversarially Manipulate Vision-Language Models]] · [link](https://arxiv.org/abs/2607.00174) · 📅 Thu, 02 Jul 2026 00:00:00 -0400
- [[2026-07-03_radar_Why_Advanced_Encoders_Lag_on_S|Why Advanced Encoders Lag on Sparse Retrieval? The Answer and an Approach to Bridging Vocabulary Gaps]] · [link](https://arxiv.org/abs/2607.00004) · 📅 Thu, 02 Jul 2026 00:00:00 -0400
- [[2026-07-03_radar_Bayesian_Uncertainty_Propagati|Bayesian Uncertainty Propagation for Agentic RAG Pipelines: A Proof-of-Concept Study on Multi-Hop Question Answering]] · [link](https://arxiv.org/abs/2607.00972) · 📅 Thu, 02 Jul 2026 00:00:00 -0400
- [[2026-07-03_radar_A_Mechanism-Driven_Theory_of_P|A Mechanism-Driven Theory of Phase Transitions in Active Learning]] · [link](https://arxiv.org/abs/2607.00144) · 📅 Thu, 02 Jul 2026 00:00:00 -0400
- [[2026-06-27_radar_Why_everyone_from_OpenAI_to_Sp|Why everyone from OpenAI to SpaceX is building their own chips (and turning up the heat on Nvidia)]] · [link](https://techcrunch.com/video/why-everyone-from-openai-to-spacex-is-building-their-own-chips-and-turning-up-the-heat-on-nvidia/) · 📅 Fri, 26 Jun 2026 17:43:22 +0000
- [[2026-06-27_radar_Robotaxis_drive_miles_just_to_|Robotaxis drive miles just to get cleaned and charged; this new startup wants to fix that]] · [link](https://techcrunch.com/2026/06/26/this-silicon-valley-startup-has-raised-10m-to-build-pitstops-to-clean-and-charge-robotaxis/) · 📅 Fri, 26 Jun 2026 13:00:00 +0000
- [[2026-06-27_radar_ZTE_presents_full-stack_intell|ZTE presents full-stack intelligent energy storage solutions at the Smarter E Europe 2026, powering Europe's energy transition]] · [link](https://www.theregister.com/ai-and-ml/2026/06/26/zte-presents-full-stack-intelligent-energy-storage-solutions-at-the-smarter-e-europe-2026-powering-europes-energy-transition/5263063) · 📅 Fri, 26 Jun 2026 13:56:10 +0200
- [[2026-06-27_radar_Engineer_accused_of_insider_tr|Engineer accused of insider trading tied to Microsoft's reboot of Three Mile Island nuclear plant]] · [link](https://www.theregister.com/systems/2026/06/26/engineer-accused-of-insider-trading-tied-to-microsofts-reboot-of-three-mile-island-nuclear-plant/5262452) · 📅 Fri, 26 Jun 2026 12:44:00 +0200

## Liên quan
- [[Radar — OpenAI Thay đổi Chiến lược Sản phẩm Tiêu dùng]]
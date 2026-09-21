---
source_count: 8
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-07-22
---

# AI Đa phương tiện & Thị giác Máy tính — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — AI Đa phương tiện & Thị giác Máy tính]] · 8 nguồn · 🗓 2026-07-22

## Tổng hợp đầy đủ

- **[[Radar — Cuộc chiến mô hình AI nguồn mở Trung Quốc và phản ứng chính sách của Mỹ|Alibaba]] phát hành [[Radar — AI Đa phương tiện & Thị giác Máy tính|Qwen-Image-3.0]]:** Phiên bản mới nâng cấp mạnh mẽ khả năng nhận diện chi tiết hình ảnh chân thực, hiểu ngữ cảnh văn bản phong phú trong ảnh và tích hợp tri thức sâu rộng để giải quyết các tác vụ thị giác phức tạp.
- **[[Radar — AI Đa phương tiện & Thị giác Máy tính|Med-OPD]] tối ưu hóa Med-VLMs:** Các mô hình thị giác-ngôn ngữ y tế thường dễ bị đánh lừa bởi các tiền nghiệm ngôn ngữ hoặc biểu mẫu y tế thay vì thực sự tập trung vào vùng hình ảnh bệnh lý. Med-OPD giới thiệu tín hiệu phản thực tế dựa trên giáo viên mang tên Medical Evidence Advantage (MEA). MEA sử dụng gợi ý nhận biết câu trả lời để tập trung chấm điểm của giáo viên vào bằng chứng hỗ trợ chẩn đoán mục tiêu, đồng thời đo lường mức độ phụ thuộc của từng token vào bằng chứng thị giác bằng cách so sánh khả năng xảy ra của giáo viên dưới các phương thức hình ảnh gốc và hình ảnh bị suy giảm chất lượng.
- **ICEF - Chỉnh sửa biểu cảm khuôn mặt 3D:** Khung ICEF (Identity-Consistent Expression Fields) phân tách rõ ràng thành phần bức xạ tĩnh, đặc trưng cho danh tính (như kết cấu da, cấu trúc hình học mịn) khỏi thành phần biến dạng động phụ thuộc vào biểu cảm. ICEF kết hợp một bộ điều hòa bảo toàn danh tính để giới hạn mạng biến dạng chỉ thay đổi các vùng liên quan đến biểu cảm, đồng thời sử dụng bước biến dạng tính năng có trọng số tin cậy để giảm thiểu các hiện tượng biến dạng giả khi ngoại suy các biểu cảm nằm ngoài tập dữ liệu ít ảnh đầu vào.
- **CoBind - Tạo ảnh từ văn bản không cần huấn luyện:** Các mô hình khuếch tán thường gặp lỗi gán sai thuộc tính hoặc bỏ sót thực thể khi xử lý các câu lệnh phức tạp. CoBind phân tích câu lệnh thành một đồ thị thành phần gồm các thực thể, thuộc tính và mối quan hệ. Đầu tiên, nó thiết lập bố cục toàn cục bằng cách sử dụng các ràng buộc về tính hoàn chỉnh của thực thể và mối quan hệ, sau đó liên kết các thuộc tính với thực thể mục tiêu thông qua tối ưu hóa tương phản chéo thực thể. Hướng dẫn cấu trúc này được nới lỏng dần ở các bước khử nhiễu muộn để bảo toàn kết cấu và chi tiết hình ảnh.
- **CrossInf - Quên thông tin chéo phương thức trong VLM:** Nghiên cứu chỉ ra rằng việc quên thông tin (unlearning) ở một phương thức (ví dụ: văn bản) không đồng nghĩa với việc phương thức còn lại (hình ảnh) cũng quên sạch thông tin đó. Dưới các cuộc tấn công bằng chữ nghệ thuật (typographic attacks - văn bản được hiển thị dưới dạng hình ảnh), thông tin đã quên có thể dễ dàng bị khôi phục lại. Chiến lược CrossInf sử dụng hướng dẫn ảnh hưởng để tập trung quá trình quên vào các khối transformer có ảnh hưởng lớn nhất đến sự tổng quát hóa chéo phương thức, giúp giảm hơn một nửa khoảng cách truyền dẫn quên thông tin và đưa tỷ lệ tấn công typographic thành công về gần bằng 0.
- **ColGraphRAG, CRISP và OmniStyle-INR:**
  - *ColGraphRAG* thay thế toán tử xếp hạng ứng viên trực quan trên các nút hình ảnh liên kết đồ thị bằng chấm điểm đa vectơ kiểu MaxSim tương tác muộn (late-interaction) trong dòng ColBERT/ColPali, giúp cải thiện độ chính xác truy xuất hình ảnh chi tiết trong các hệ thống hỏi đáp đa phương thức.
  - *CRISP* đề xuất khung cắt tỉa token hình ảnh trước khi đưa vào LLM nhưng có sự dẫn dắt của văn bản (text-driven). CRISP hoạt động theo quy trình hai giai đoạn: Giai đoạn 1 xác định các token hình ảnh liên kết với văn bản, Giai đoạn 2 nâng cao tính hoàn chỉnh của ngữ cảnh thông qua sự đa dạng ngữ nghĩa. CRISP giúp giảm hơn 2 lần chi phí suy luận và độ trễ trên LLaVA-1.5 và LLaVA-NeXT mà vẫn giữ tới 99.5% độ chính xác.
  - *OmniStyle-INR* sử dụng Biểu diễn Thần kinh Ẩn (Implicit Neural Representations - INRs) làm miền biểu diễn chung để thực hiện chuyển đổi phong cách chất lượng cao trên tất cả các phương thức trực quan (2D, video, 3D, 4D) thông qua cả câu lệnh văn bản và hình ảnh tham chiếu, khắc phục nhược điểm cấu trúc không tối ưu của phương pháp [[Radar — Nghiên cứu AI- Thị giác máy tính, Gaussian Splatting và định vị không gian|Gaussian Splatting]] trong các miền liên tục dày đặc.

---

## Nguồn (8)
- [[2026-07-21_radar_Qwen-Image-30_Rich_Content_Aut|Qwen-Image-3.0: Rich Content, Authentic Details, Deep Knowledge]] · [link](https://qwen.ai/blog?id=qwen-image-3.0) · 📅 Tue, 21 Jul 2026 08:44:23 +0000
- [[2026-07-21_radar_Med-OPD_Improving_Medical_Visi|Med-OPD: Improving Medical Vision-Language Models via Evidence-Aware On-Policy Distillation]] · [link](https://arxiv.org/abs/2607.16303) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
- [[2026-07-21_radar_Identity-Consistent_Expression|Identity-Consistent Expression Fields: A Disentangled Neural Radiance Field Framework for Few-Shot Facial Expression Synthesis]] · [link](https://arxiv.org/abs/2607.16287) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
- [[2026-07-21_radar_CoBind_Stage-Aware_Composition|CoBind: Stage-Aware Compositional Binding for Training-Free Text-to-Image Generation]] · [link](https://arxiv.org/abs/2607.16307) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
- [[2026-07-21_radar_One_Modality_to_Forget_Them_Al|One Modality to Forget Them All: Enhancing Cross-Modal Unlearning in Vision-Language Models]] · [link](https://arxiv.org/abs/2607.16442) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
- [[2026-07-21_radar_ColGraphRAG_Late-Interaction_E|ColGraphRAG: Late-Interaction Evidence Retrieval for Multimodal GraphRAG]] · [link](https://arxiv.org/abs/2607.16208) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
- [[2026-07-21_radar_OmniStyle-INR_Universal_and_Mu|OmniStyle-INR: Universal and Multimodal Style Transfer for INRs]] · [link](https://arxiv.org/abs/2607.16362) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
- [[2026-07-21_radar_CRISP_Pre-LLM_Yet_Text-Driven_|CRISP: Pre-LLM Yet Text-Driven Visual Token Pruning for Efficient LVLM Inference]] · [link](https://arxiv.org/abs/2607.16326) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
---
source_count: 8
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-06-25'
---

# Công nghệ Tạo sinh và Chỉnh sửa Hình ảnh/Video — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công nghệ Tạo sinh và Chỉnh sửa Hình ảnh-Video]] · 8 nguồn · 🗓 2026-06-25

## Tổng hợp đầy đủ

Các nghiên cứu mới tập trung vào việc nâng cao khả năng kiểm soát, tính đa dạng, độ an toàn và khả năng bảo vệ dữ liệu trong các mô hình tạo sinh hình ảnh và video:

- **Chưng cất mô hình khuếch tán với ARIA (arXiv:2606.23898v1):** Việc chưng cất mô hình khuếch tán có điều kiện từ giáo viên sang học sinh thường gặp khó khăn ngoài phân phối huấn luyện do không gian điều kiện (như prompt văn bản) quá lớn. ARIA giải quyết bằng cách ước tính trực tuyến sự khác biệt giữa giáo viên và học sinh ở cấp độ vùng, từ đó tập trung tài nguyên huấn luyện vào các vùng không gian điều kiện có độ lệch lớn nhất mà vẫn giữ nguyên mục tiêu chưng cất ban đầu.

- **Khả năng kiểm soát phản thực tế trong tạo video (arXiv:2606.24152v1):** Nghiên cứu lập luận rằng việc chỉ mở rộng quy mô dự đoán hình ảnh không tự động tạo ra các tác nhân vật lý. Một mô hình thế giới thực sự cần có khả năng kiểm soát phản thực tế: khả năng tự hỏi điều gì sẽ xảy ra dưới một tác động can thiệp, kiểm tra xem tương lai được tạo ra có sống sót qua các ràng buộc hiện thân hay không, và phản hồi kiến thức đó lại cho quá trình tưởng tượng tiếp theo.

- **Thất bại ngoại suy của mô hình khuếch tán (arXiv:2606.23920v1):** Nghiên cứu chứng minh rằng việc tạo sinh thành phần (kết hợp các điều kiện nguồn để tạo ra phân phối đích nằm ngoài phân phối huấn luyện) thường bất khả thi đối với các mô hình khuếch tán vanilla. Mặc dù các phương pháp như hiệu chỉnh Feynman-Kac giúp giảm sai số xấp xỉ thời gian suy luận, nhưng sai số ước tính điểm số (score estimation error) mới là nguyên nhân chính gây ra sự sụp đổ hiệu suất khi phân phối mục tiêu nằm ngoài phân phối nguồn.

- **Bảo vệ khái niệm đồng xuất hiện với ReCARE (arXiv:2606.24192v1):** Khi thực hiện xóa các khái niệm độc hại (như ảnh khỏa thân) trong mô hình khuếch tán, các phương pháp hiện tại thường vô tình xóa luôn các khái niệm lành tính hay đi kèm (như con người). ReCARE tự động xây dựng một tập hợp từ vựng các token lành tính đồng xuất hiện (CARE-set) từ các hình ảnh mục tiêu và sử dụng tập hợp này trong quá trình huấn luyện để bảo vệ chúng khỏi bị xóa nhầm.

- **Khai thác ký ức siêu bền qua Cyclic Denoising (arXiv:2606.24000v1):** Phương pháp tấn công này thực hiện lặp đi lặp lại quá trình khuếch tán xuôi và ngược ở các biên độ nhiễu được kiểm soát mà không cần prompt, nhãn hay quyền truy cập gradient. Quá trình này đẩy các mẫu về phía các điểm hút (attractors) siêu bền trong phân phối đã học. Nhiều điểm hút trong số này chính là các hình ảnh huấn luyện bị ghi nhớ (như ảnh stock, watermark thương hiệu). Ở biên độ nhiễu lớn, hệ thống trải qua một bước chuyển dịch giống như sự biến dạng dẻo, dẫn đến việc nhảy lưu vực và bị bẫy lâu dài trong các lưu vực ghi nhớ có cấu trúc.

- **Tối ưu hóa đa dạng ảnh với DivRL (arXiv:2606.23950v1):** Để vượt qua nghịch lý giữa việc giữ nguyên danh tính chủ thể và tạo ra các cấu trúc ảnh đa dạng, DivRL sử dụng Phép đo tự tương đồng âm (nSSM) để định lượng sự đa dạng cấu trúc và Khớp ngữ nghĩa thị giác (VSM) để đánh giá tính nhất quán danh tính. VSM được xử lý như một ràng buộc cổng: mô hình tự do khám phá các cấu trúc đa dạng và chỉ bị phạt qua tổn thất bản lề bậc hai khi vi phạm ngưỡng danh tính.

- **Tạo phim ngắn với DramaDirector (arXiv:2606.24107v1):** DramaDirector phân rã mỗi cảnh quay thành các điều kiện thị giác tĩnh và điều kiện tự sự động, huấn luyện bộ lập kế hoạch bằng SFT ràng buộc lược đồ và GRPO dưới phần thưởng căn chỉnh văn bản - thị giác. Hệ thống truy xuất các tham chiếu độ sâu và tư thế từ thư viện cảnh quay thực tế để hướng dẫn tạo khung hình đầu tiên và tổng hợp video. Nghiên cứu cũng công bố DramaBoard, một benchmark gồm 35 phim truyền hình thực tế, 2.800 tập và 81.000 cảnh quay.

- **Ứng dụng chỉnh sửa ảnh EPEdit (arXiv:2606.24057v1):** EPEdit tích hợp một khung backend mạnh mẽ với giao diện người dùng trực quan, hỗ trợ các tác vụ chỉnh sửa ảnh zero-shot dựa trên mô hình Stable Diffusion (như thay thế/xóa đối tượng, đổi nền, đổi tư thế) thông qua mặt nạ (masks) và câu lệnh (prompts) mà không cần huấn luyện lại mô hình.

---

## Nguồn (8)
- [[2026-06-24_radar_ARIA_Adaptive_Region-Based_Imp|ARIA: Adaptive Region-Based Importance Allocation for Conditional Diffusion Distillation]] · [link](https://arxiv.org/abs/2606.23898) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_Autonomous_Video_Generation_wi|Autonomous Video Generation with Counterfactual Controllability for Self-Evolving World Models]] · [link](https://arxiv.org/abs/2606.24152) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_Catastrophic_Compositional_Gen|Catastrophic Compositional Generation: Why Vanilla Diffusion Models Fail to Extrapolate]] · [link](https://arxiv.org/abs/2606.23920) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_Co-occurring_associated_retain|Co-occurring associated retained concepts in Diffusion Unlearning]] · [link](https://arxiv.org/abs/2606.24192) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_Cyclic_Denoising_Reveals_Ultra|Cyclic Denoising Reveals Ultrastable Memories in Diffusion Models]] · [link](https://arxiv.org/abs/2606.24000) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_DivRL_Disentangled_Self-Simila|DivRL: Disentangled Self-Similarity Rewards for Diverse Subject-Driven Generation]] · [link](https://arxiv.org/abs/2606.23950) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_DramaDirector_Geometry-Guided_|DramaDirector: Geometry-Guided Short Drama Generation]] · [link](https://arxiv.org/abs/2606.24107) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_EPEdit_Redefining_Image_Editin|EPEdit: Redefining Image Editing with Generative AI and User-Centric Design]] · [link](https://arxiv.org/abs/2606.24057) · 📅 Wed, 24 Jun 2026 00:00:00 -0400

## Liên quan
- [[Radar — Công nghệ Tạo và Tái dựng Hình ảnh 3D]]
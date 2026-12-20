---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-20
status: draft
source_count: 5
---

# Kỹ thuật nén và xử lý thị giác/video trong học máy — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Kỹ thuật nén và xử lý thị giác-video trong học máy]] · 5 nguồn · 🗓 2026-12-20

## Tổng hợp đầy đủ

Các nghiên cứu chuyên sâu về xử lý hình ảnh, video và thị giác máy tính bao gồm:

- **DetailTune4D trong dựng cảnh 4D:** Các mô hình Gaussian động tái tạo cảnh 4D từ video đơn nhãn thường làm mất chi tiết viền và kết cấu mịn ở các góc nhìn mới. DetailTune4D đóng vai trò plug-in tối ưu hóa đồng thời với backbone, điều phối cập nhật thuộc tính giữa các Gaussian có quỹ đạo chuyển động tương đồng, giúp nâng cao PSNR và giảm LPIPS-VGG trên tập benchmark Obs4D.
- **Nén video camera cố định bằng Generative Prior:** Các video từ webcam hoặc camera an ninh có tính lặp lại theo chu kỳ ngày/mùa. Bằng cách xây dựng mô hình dự báo giao diện theo chu kỳ và chỉ mã hóa phần dư (residual) tại các khung I-frame trong chuẩn H.266/VVC, phương pháp này đạt mức tiết kiệm dung lượng (BD-rate) trung bình 55.7%.
- **Ước tính chuyển động quang lưu (FlyVis):** Nghiên cứu trên mạng FlyVis (mô phỏng hệ thần kinh thị giác ruồi) chứng minh ảnh hưởng của biến đổi độ tương phản lên khả năng ước lượng hướng chuyển động, cung cấp dữ liệu thực nghiệm kiểm chứng các bộ phát hiện tương quan chuyển động trong sinh học và AI.
- **Truy xuất video REEL:** Các MLLM embedder nén video thành một embedding toàn cục thường thất bại trong việc phân biệt thứ tự sự kiện hoặc truy xuất nội dung cục bộ. REEL huấn luyện mô hình kết hợp tương quan thứ tự và tương quan cục bộ, giúp tăng đáng kể chỉ số mIoU định vị thời gian CoM$^2$.
- **Sinh font chữ HF-Font:** Nhằm khắc phục lỗi nét chữ bị mờ hoặc đứt gãy trong sinh font chữ ít mẫu, HF-Font sử dụng bộ lọc thông cao (high-pass filter) để bóc tách các đặc trưng tần số cao (topology và biến thể nét), kết hợp với Style-Content Fusion Module (SCFM) và style contrastive loss để tái tạo font chữ đạt chuẩn thẩm mỹ cao.

---

## Nguồn (5)
- [[2026-12-19_radar_DetailTune4D_A_Plug-in_for_Ref|DetailTune4D: A Plug-in for Refining Local Detail in Dynamic Gaussian Models]] · [link](https://arxiv.org/abs/2612.27945) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Compress_What_You_Cant_Predict|Compress What You Can't Predict: Compressing Long Fixed-Camera Videos with a Learned Scene Prior]] · [link](https://arxiv.org/abs/2612.27955) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Can_Contrast_Modulation_Revers|Can Contrast Modulation Reverse the Estimated Direction of Rightward Motion at Two Speeds? Correlation Detectors and the FlyVis Optic Flow Model]] · [link](https://arxiv.org/abs/2612.27825) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_REEL_Learning_a_Video_Retrieve|REEL: Learning a Video Retriever to Match Event Order and Local Content]] · [link](https://arxiv.org/abs/2612.23739) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_HF-Font_Few-Shot_Font_Generati|HF-Font: Few-Shot Font Generation via High-Frequency Style Enhancement and Fusion]] · [link](https://arxiv.org/abs/2612.23702) · 📅 Wed, 16 Dec 2026 00:00:00 -0500

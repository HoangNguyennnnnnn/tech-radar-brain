---
type: concept
tags:
- type/concept
sources:
- 2026-10-03_arxiv_210514424_Gaze_Estimation_using_Transfor
- 2026-10-03_arxiv_220303339_L2CS-Net_Fine-Grained_Gaze_Est
- 2026-10-03_arxiv_241118064_Lightweight_Gaze_Estimation_Mo
updated: '2026-12-06'
status: draft
source_count: 3
summary: "Tổng hợp các bộ dữ liệu chuẩn (ETH-XGaze, MPIIFaceGaze,...) được dùng để huấn luyện và đánh giá mô hình gaze estimation."
aliases: ["Tập dữ liệu ước lượng hướng nhìn"]
---

# Gaze Estimation Datasets

*Type:* Dataset Overview / Benchmark Reference  
*Summary:* Tập hợp các bộ dữ liệu chuẩn được sử dụng để huấn luyện và đánh giá các mô hình trong bài toán ước lượng hướng nhìn (gaze estimation). Các bộ dữ liệu này đóng vai trò then chốt trong [[Appearance-Based Gaze Estimation]] và các mô hình [[GazeTR]] như ETH-XGaze, MPIIFaceGaze, [[EYEDIAP]], Gaze360, và RT-Gene bằng cách cung cấp đa dạng hình ảnh khuôn mặt, tư thế đầu (head pose) và góc nhìn (gaze angle).

## Tổng quan các bộ dữ liệu
Các bộ dữ liệu trong bài toán ước lượng hướng nhìn cung cấp đa dạng các hình ảnh khuôn mặt và mắt dưới nhiều điều kiện ánh sáng, góc quay và môi trường khác nhau nhằm phục vụ cho quá trình tiền huấn luyện (pre-training), huấn luyện và đánh giá. Hiệu năng của mô hình thường được thể hiện qua [[Gaze Estimation Benchmark Results (MPIIGaze & Gaze360)]]. Các bộ dữ liệu này cung cấp thông tin chi tiết về head pose và gaze angle theo hai trục yaw và pitch:

* **ETH-XGaze**: Bộ dữ liệu quy mô lớn (từ 915K đến 1.1M hình ảnh) của 110 đối tượng. Cụ thể, tập huấn luyện (training set) chứa 765K hình ảnh của 80 đối tượng thường được dùng cho pre-training.
* **MPIIFaceGaze**: Sau khi tiền xử lý, bộ dữ liệu chứa 45K hình ảnh của 15 đối tượng và được đánh giá theo phương pháp leave-one-person-out.
* **[[EYEDIAP]]**: Chứa từ 14K đến 16K hình ảnh của 14 đối tượng và được đánh giá bằng kiểm định chéo bốn phần (four-folder cross validation).
* **Gaze360**: [[GazeCapture]] / Gaze360 chứa khoảng 172K hình ảnh (bao gồm các tập 84K ảnh huấn luyện và 16K ảnh kiểm tra cũ) của 238 đối tượng.
* **RT-Gene**: Chứa 92K hình ảnh của 15 đối tượng và thực hiện kiểm định chéo ba phần (three-folder cross validation).

## So sánh thông số kỹ thuật các Dataset
Dưới đây là bảng tổng hợp chi tiết các thông số kỹ thuật từ các tập dữ liệu phổ biến được sử dụng để xây dựng [[Gaze Estimation Benchmark Results (MPIIGaze & Gaze360)]]:

| Dataset | Số lượng ảnh | Số chủ thể | Head Pose (yaw, pitch) | Gaze Angle (yaw, pitch) |
| :--- | :--- | :--- | :--- | :--- |
| ETH-XGaze | 915K - 1.1M | 110 | $\pm80^\circ, \pm80^\circ$ | $\pm120^\circ, \pm70^\circ$ |
| Gaze360 | 172K | 238 | $\pm90^\circ, N/A$ | $\pm140^\circ, -50^\circ$ |
| MPIIFaceGaze | 45K | 15 | $\pm15^\circ, 30^\circ$ | $\pm20^\circ, \pm20^\circ$ |
| [[EYEDIAP]] | 14K - 16K | 14 | $\pm15^\circ, 30^\circ$ | $\pm25^\circ, 20^\circ$ |
| RT-Gene | 92K | 15 | $\pm40^\circ, \pm40^\circ$ | $\pm40^\circ, -40^\circ$ |

## MPIIGaze / MPIIFaceGaze
Tập dữ liệu MPIIGaze là một trong những nguồn dữ liệu quan trọng nhất để đánh giá khả năng hoạt động của mô hình trong môi trường tự nhiên.
* **Đặc điểm:** Bao gồm 45K ảnh (trong tổng số 213.659 hình ảnh thô) từ 15 đối tượng.
* **Thông số góc:** Head pose đạt $\pm15^\circ, 30^\circ$ và gaze angle đạt $\pm20^\circ, \pm20^\circ$.
* **Bối cảnh thu thập:** Các hình ảnh được chụp trong quá trình sinh hoạt hàng ngày (Daily life), kéo dài liên tục qua nhiều tháng. Điều này giúp mô hình học được sự biến đổi về ánh sáng và tư thế đầu trong thực tế, phục vụ cho việc thiết lập các [[Gaze Estimation Benchmark Results (MPIIGaze & Gaze360)]].

## Gaze360
Gaze360 được thiết kế để mở rộng phạm vi ứng dụng của các hệ thống ước lượng ánh nhìn ra ngoài các kịch bản nhìn trực diện thông thường.
* **Đặc điểm:** Chứa 172K ảnh từ 238 đối tượng đa dạng về tuổi tác, giới tính và sắc tộc.
* **Thông số góc:** Đặc trưng bởi head pose yaw $\pm90^\circ$ (pitch không xác định) và gaze angle rộng $\pm140^\circ, -50^\circ$.
* **Tính ứng dụng:** Cung cấp các chú thích gaze 3D trong phạm vi bao phủ toàn diện 360 độ, cho phép nghiên cứu các góc nhìn cực đoan và giảm thiểu sai số nhân chủng học khi tính toán [[Gaze Estimation Metrics and Loss Functions]].

## ETH-XGaze
Là bộ dữ liệu quy mô lớn nhất hiện nay phục vụ cho việc huấn luyện các kiến trúc mạnh mẽ.
* **Đặc điểm:** 915K đến 1.1M ảnh từ 110 chủ thể.
* **Thông số góc:** Hỗ trợ phạm vi head pose rất rộng $\pm80^\circ, \pm80^\circ$ và gaze angle $\pm120^\circ, \pm70^\circ$.
* **Vai trò:** Thường được sử dụng để pre-training nhằm giúp các kiến trúc như [[L2CS-Net]] đạt được độ bền vững cao hơn trước các biến thể ngoại hình.

## [[EYEDIAP]]
* **Đặc điểm:** Bộ dữ liệu tập trung vào các kịch bản tương tác với màn hình, chứa khoảng 14K-16K ảnh từ 14 chủ thể.
* **Thông số góc:** Head pose $\pm15^\circ, 30^\circ$ và gaze angle $\pm25^\circ, 20^\circ$.

## RT-Gene
* **Đặc điểm:** Cung cấp 92K ảnh từ 15 chủ thể, được thu thập bằng cách sử dụng kính thực tế ảo để tạo ra các nhãn gaze tự nhiên.
* **Thông số góc:** Head pose $\pm40^\circ, \pm40^\circ$ và gaze angle $\pm40^\circ, -40^\circ$.

## Liên quan
- [[ImageNet Benchmark and Datasets]]
- [[Full-Face Gaze Estimation (Spatial Weights CNN)]]
- [[iTracker]]
- [[Appearance-Based Gaze Estimation — Bảng số liệu (nguồn)]]
- [[TabletGaze]]
- [[GazeTR — Bảng số liệu (nguồn)]]
- [[MPIIGaze]]
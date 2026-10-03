---
type: note
tags:
- type/note
sources: []
updated: '2026-10-01'
status: draft
source_count: 0
---

# MPIIGaze

---
tags: [dataset, gaze-estimation, benchmark, computer-vision]
aliases: [MPII Gaze, MPIIGaze Dataset]
---

# MPIIGaze

## Tổng quan

MPIIGaze là một **large-scale benchmark dataset** cho bài toán appearance-based gaze estimation, được phát triển bởi nhóm nghiên cứu tại **Max Planck Institute for Informatics (MPII)**.

## Thông tin chính

| Field | Value |
|---|---|
| **Tác giả** | Xucong Zhang, Yusuke Sugano, Mario Fritz, Andreas Bulling |
| **Năm** | 2015 |
| **Số lượng ảnh** | ~213,000 images |
| **Số người** | 15 participants |
| **Điều kiện** | In-the-wild (tự nhiên, sử dụng laptop hàng ngày) |
| **Ground truth** | 2D gaze position trên màn hình + 3D gaze direction |

## Đặc điểm

- Thu thập trong **điều kiện tự nhiên** khi người dùng sử dụng laptop hàng ngày
- Đa dạng về: ánh sáng, head pose, biểu cảm khuôn mặt, kính mắt
- Cung cấp cả **eye images** và **full face images** đã được normalize
- Evaluation protocol chuẩn: **leave-one-person-out cross-validation**
- Metric: **Mean Angular Error** (độ)

## Ý nghĩa

- Là **benchmark chuẩn** được sử dụng rộng rãi nhất trong nghiên cứu gaze estimation
- Thúc đẩy phát triển các phương pháp person-independent gaze estimation
- Đại diện cho thách thức thực tế của bài toán gaze estimation in-the-wild

## Liên kết

- **Sử dụng trong:** [[It's Written All Over Your Face - Full-Face Appearance-Based Gaze Estimation]]
- **Related:** EYEDIAP, Appearance-Based Gaze Estimation

## Tham khảo

```bibtex
@inproceedings{zhang2015appearance,
  title={Appearance-based gaze estimation in the wild},
  author={Zhang, Xucong and Sugano, Yusuke and Fritz, Mario and Bulling, Andreas},
  booktitle={Proceedings of the IEEE CVPR},
  pages={4511--4520},
  year={2015}
}
```
---
type: "entity"
tags:
- type/note
sources: ["2026-10-03_arxiv_160605814_Eye_Tracking_for_Everyone", "2026-10-03_AlexNet_-_Wikipedia", "2026-10-03_arxiv_161108860_Its_Written_All_Over_Your_Face"]
updated: '2026-10-03'
status: draft
source_count: 3
aliases: ["iTracker model", "GazeCapture iTracker"]
summary: "Mô hình gaze nhiều luồng (2 mắt, mặt, face grid) trên dataset GazeCapture, dự đoán điểm nhìn trên màn hình di động."
---
# iTracker

## Tổng quan

iTracker là mô hình **appearance-based gaze estimation** sử dụng deep learning, nổi bật với việc kết hợp **nhiều nguồn input** (mắt trái, mắt phải, khuôn mặt, face grid) để ước lượng điểm nhìn trên màn hình.

## Thông tin

| Field | Value |
|---|---|
| **Tác giả** | Kyle Krafka, Aditya Khosla, et al. |
| **Năm** | 2016 |
| **Venue** | CVPR 2016 |
| **Dataset đi kèm** | GazeCapture (~2.5M frames từ 1,474 người) |
| **Backbone** | [[AlexNet]]-based |

## Kiến trúc

```
┌─ Left Eye Image  → AlexNet-like CNN ──┐
├─ Right Eye Image → AlexNet-like CNN ──┤
├─ Face Image      → AlexNet-like CNN ──┼→ Concatenate → FC Layers → (x, y) gaze on screen
└─ Face Grid       → FC Layers ────────┘
```

### Multi-stream design
- **4 input streams:** left eye, right eye, face, face grid (binary mask chỉ vị trí mặt trong ảnh)
- Mỗi stream xử lý độc lập bởi CNN riêng
- Features được concatenate rồi đưa qua FC layers
- Output: tọa độ 2D (x, y) trên màn hình

## So sánh với Full-Face method

| Tiêu chí | iTracker | Full-Face (Zhang et al.) |
|---|---|---|
| **Input** | 4 streams (eyes + face + grid) | Single full face |
| **Backbone** | [[AlexNet]] | CNN + Spatial Weights |
| **Complexity** | Nhiều CNN branches | Đơn giản hơn |
| **Performance** | Competitive | Tốt hơn (↓14.3% lỗi trên MPIIGaze, ↓27.7% trên EYEDIAP) |

## Đóng góp

1. **GazeCapture dataset:** Large-scale crowdsourced dataset trên mobile devices
2. **Multi-stream CNN:** Kết hợp nhiều vùng facial cho gaze estimation
3. Chứng minh khả năng gaze estimation trên **thiết bị mobile** bằng front camera

## Liên kết

- **So sánh trong:** [[Full-Face Gaze Estimation (Spatial Weights CNN)]]
- **Related:** [[AlexNet]], [[Appearance-Based Gaze Estimation]], [[MPIIGaze]]

## Citation

```bibtex
@inproceedings{krafka2016eye,
  title={Eye tracking for everyone},
  author={Krafka, Kyle and Khosla, Aditya and Kellnhofer, Petr and Kannan, Harini and Bhandarkar, Suchendra and Matusik, Wojciech and Torralba, Antonio},
  booktitle={Proceedings of the IEEE CVPR},
  pages={2176--2184},
  year={2016}
}
```

## Liên quan
- [[FGI-Net (Lightweight Gaze Estimation Model)]]
- [[EYEDIAP]]
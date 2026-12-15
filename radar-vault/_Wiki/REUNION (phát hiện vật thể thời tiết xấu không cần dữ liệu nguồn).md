---
aliases:
- REUNION
- Contrastive Hypergraph Source-free Domain Adaptive Object Detection
- SFDA object detection adverse weather
- Source-Free Domain Adaptation
source_count: 1
sources:
- 2026-12-14_REUNION_Contrastive_Hypergraph_Source-fr
status: draft
summary: Phương pháp source-free domain adaptation dùng hypergraph để detector thích
  nghi mưa/tuyết/sương/đêm chỉ với ảnh không nhãn (NeurIPS 2026 poster)
tags:
- type/concept
type: concept
updated: '2026-12-14'
---

# REUNION (phát hiện vật thể thời tiết xấu không cần dữ liệu nguồn)

> 📄 *Contrastive Hypergraph Source-free Domain Adaptive Object Detection in Adverse Weathers* · NeurIPS 2026 poster · Jicheng Yuan, Tung Kieu, Duc Manh Nguyen, Manfred Hauswirth, Danh Le-Phuoc · [OpenReview](https://openreview.net/forum?id=TAXQQlBzoz) · [PDF](https://openreview.net/pdf/e7ea5033747a3fb50ae5d3e045fffd5420e2304f.pdf)
> ⚠️ Trang này viết từ bản tóm lược (Lacuna [[Radar — Công cụ và Nền tảng Nghiên cứu & Phân tích|Research]]) — **chưa đọc toàn văn [[Radar — Dịch Thuật Tự Động, OCR & Xử Lý Tài Liệu Bằng AI|PDF]]** (OpenReview chặn trình thu thập tự động).

## Vấn đề

Detector (nhận diện người, xe…) huấn luyện ở **trời quang** thường "mù" khi gặp **mưa, tuyết, sương, đêm, bão cát** — giảm mạnh nhất ở nhóm dễ tổn thương như người đi bộ, xe đạp. Cách sửa thông thường (domain adaptation) cần **dữ liệu huấn luyện gốc** để căn chỉnh với dữ liệu thời tiết xấu, nhưng ngoài thực tế dữ liệu gốc thường không truy cập được (quyền riêng tư, giấy phép, quá lớn). Bài toán vì vậy là **Source-Free Domain Adaptation (SFDA)**: chỉ có mô hình đã train + video thời tiết xấu **không nhãn**.

SFDA thường cho mô hình tự gán nhãn giả (pseudo-label) rồi học contrastive theo **cặp**. Khi thời tiết xấu, hai thất bại xảy ra:

```
① Over-pruning:      người đi bộ trong sương → điểm tin cậy thấp → BỊ LOẠI → mô hình đói đúng loại ví dụ cần học
② Agreement collapse: hai vật khác lớp cùng chìm trong sương xám → trông giống nhau → bị kéo lại gần nhau sai
```

## Ý tưởng: so theo NHÓM thay vì theo CẶP

```
Graph thường:  ●───●          (1 cạnh nối 2 đề xuất)
Hypergraph:   (● ● ● ●)       (1 "siêu cạnh" bọc cả NHÓM đề xuất)
```

Khi ngoại hình đã hỏng, **ngữ cảnh vẫn còn**: xe hay đi cùng xe, cùng ảnh có chung ánh sáng, gần đó có những vật nhận ra chắc chắn.

**Pipeline**
1. Nền **Mean-Teacher** (chuẩn): teacher cập nhật chậm sinh pseudo-label cho student; thêm ảnh thời tiết tổng hợp giữ nguyên bố cục, sinh offline bằng mô hình diffusion **FLUX.1 Kontext** (đóng băng).
2. **Contrastive Hypergraph Module** (mới), hai tầng siêu cạnh:
   - *Mức đề xuất*: gom theo độ giống đặc trưng, theo cùng một ảnh (ngữ cảnh), theo cùng loại thời tiết.
   - *Mức ngữ nghĩa*: prototype mỗi lớp cho từng loại thời tiết; đề xuất **bất định cao** không bị vứt mà được nối với **10 láng giềng tin cậy cao** cùng lớp dự đoán và cùng thời tiết.
3. **HGNN** truyền thông tin trong nhóm → đề xuất mờ "hấp thụ" ngữ nghĩa rõ từ hàng xóm tự tin.
4. **Hyper-InfoNCE loss**: ép đặc trưng nhất quán trên cả nhóm, không chỉ từng cặp.

## Kết quả

| Kịch bản | REUNION | So sánh |
|---|---|---|
| Cityscapes → Cityscapes-Adverse (mưa ngày/đêm, tuyết, sương, đêm, bão cát) | **40,0% mAP** (Deformable-DETR), 39,3% (Faster R-CNN) | SFDA mạnh nhất CGSA 36,7% (hơn tới 3,3 mAP); **vượt cả UDA có dữ liệu nguồn** ALDI 37,7% |
| Sim10k (game GTA V) → Cityscapes-Adverse, lớp xe | **42,6% AP** | IRG 40,8%; ngang ALDI 42,4% |

- Chỉ thêm bước HGNN (chưa bật contrastive loss) đã tăng 34,1% → 38,7% AP → **cấu trúc nhóm tự nó** là bộ điều chuẩn mạnh.
- Lợi nhiều nhất ở mưa ban ngày, bão cát, sương đêm và **vật lớn** (AP^L 34,6 vs 29,4).

## Hạn chế

- **Vật nhỏ trong tối** vẫn khó (AP^S 8,4 vs 7,4 — cải thiện ít) vì tín hiệu hình ảnh gần như mất hẳn.
- Giả định **nhãn thời tiết rời rạc** ("mưa", "sương"); chưa xử lý thời tiết kết hợp (mưa + tối).
- Hypergraph tốn tính toán; tác giả định làm bản nhẹ hơn.
- Benchmark là cảnh đô thị châu Âu (Cityscapes); **chưa có tuyết dày kiểu vùng lạnh** như Hokkaido (kiến thức nền, không từ nguồn).

## Liên quan
- [[PVRF (khôi phục ảnh mọi loại thời tiết xấu bằng rectified flow)]] — cùng nhắm thời tiết xấu nhưng **làm sạch ảnh** thay vì thích nghi detector.
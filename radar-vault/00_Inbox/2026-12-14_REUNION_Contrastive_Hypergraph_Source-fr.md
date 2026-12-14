---
type: text-capture
created: 2026-12-14
tags:
- type/text-capture
status: draft
confidence: low
source: text:585e2a5eda8dfa2f
wiki_status: ingested
ingested_at: '2026-12-14'
ingested_hash: c5725d522b504ef80fab7776ef5b8087f2929544
---

# REUNION — Contrastive Hypergraph Source-free Domain Adaptive Object Detection in Adverse Weathers (NeurIPS 2026)

# Contrastive Hypergraph Source-free Domain Adaptive Object Detection in Adverse Weathers (REUNION)

- Venue: NeurIPS 2026 poster
- Authors: Jicheng Yuan, Tung Kieu, Duc Manh Nguyen, Manfred Hauswirth, Danh Le-Phuoc
- OpenReview: https://openreview.net/forum?id=TAXQQlBzoz
- PDF: https://openreview.net/pdf/e7ea5033747a3fb50ae5d3e045fffd5420e2304f.pdf
- Ghi chú: OpenReview chặn trình thu thập tự động (trang xác minh trình duyệt), nên ghi chú này tóm tắt lại từ bản tóm lược của Lacuna Research (https://lacuna.tiptreesystems.com/work/contrastive-hypergraph-source-free-domain-adaptive-object), chưa đọc toàn văn PDF.

## Ghi chú tóm lược (diễn đạt lại)
- Bài toán: Source-Free Domain Adaptation (SFDA) cho phát hiện vật thể — mô hình huấn luyện ở trời quang phải thích nghi sang mưa/tuyết/sương/đêm/bão cát chỉ với ảnh đích KHÔNG nhãn, không truy cập dữ liệu nguồn (vì quyền riêng tư, giấy phép, dung lượng).
- Hai thất bại của SFDA dựa trên pseudo-label + contrastive cặp đôi khi thời tiết xấu: (1) vật thể thật bị điểm tin cậy thấp nên bị loại (over-pruning); (2) so sánh cặp đôi bị nhiễu thời tiết làm hai lớp khác nhau trông giống nhau (agreement collapse).
- Phương pháp: nền Mean-Teacher (teacher sinh pseudo-label cho student) + tăng cường thời tiết tổng hợp sinh offline bằng mô hình diffusion đóng băng FLUX.1 Kontext. Mới: Contrastive Hypergraph Module — hyperedge nối cả NHÓM đề xuất vật thể.
  - Hyperedge mức đề xuất: theo độ giống đặc trưng, cùng ảnh (ngữ cảnh), cùng loại thời tiết (metadata hoặc bộ phân loại đóng băng).
  - Hyperedge mức ngữ nghĩa: prototype lớp theo từng loại thời tiết; đề xuất bất định cao (entropy cao) được nối với 10 láng giềng tin cậy cao cùng lớp dự đoán và cùng thời tiết thay vì bị loại.
  - HGNN truyền thông điệp trong nhóm; loss Hyper-InfoNCE ép nhất quán theo cả nhóm.
- Dữ liệu: Cityscapes → Cityscapes-Adverse (mưa ngày/đêm, tuyết, sương, đêm quang, bão cát); Sim10k → Cityscapes-Adverse.
- Kết quả: Cityscapes→Adverse 40,0% mAP (Deformable-DETR), 39,3% (Faster R-CNN), hơn baseline SFDA mạnh nhất CGSA (36,7%) tới 3,3 mAP; vượt cả phương pháp UDA có dữ liệu nguồn tốt nhất ALDI (37,7%). Sim10k→Adverse: 42,6% AP lớp xe, hơn IRG (40,8%), ngang ALDI (42,4%). Ablation: chỉ thêm HGNN đã tăng 34,1% → 38,7% AP trước khi bật contrastive loss. Lợi nhiều nhất ở mưa ngày, bão cát, sương đêm và vật lớn (AP^L 34,6 vs 29,4 của IRG).
- Hạn chế: vật nhỏ trong tối vẫn khó (AP^S 8,4 vs 7,4); giả định nhãn thời tiết rời rạc (chưa xử lý thời tiết kết hợp như mưa + tối); chi phí tính toán của hypergraph.
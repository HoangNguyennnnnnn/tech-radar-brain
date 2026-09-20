# A/B Multi-hop — Bandit budget allocation vs FIFO

> `sb eval multihop` · 2026-09-20 · 40 câu có gold · 0 LLM (traverse THUẦN, không sufficiency) · arXiv 2510.18633.

## 1. Recall@budget (gold PAGE gặp trong N bước đầu)
| budget | FIFO | Bandit | Δ |
|---:|---:|---:|---:|
| 1 | 88% | 88% | +0pp |
| 3 | 100% | 100% | +0pp |
| 5 | 100% | 100% | +0pp |
| 8 | 100% | 100% | +0pp |

## 2. Chất lượng traversal (thấp = tốt cho rank/trùng)
| Chỉ số | FIFO | Bandit | Ý nghĩa |
|---|---:|---:|---|
| Hạng gold gặp đầu tiên | 1.1 | 1.1 | tới trang đúng ở bước thứ mấy (thấp hơn = nhanh hơn) |
| Tỷ lệ gặp gold | 100% | 100% | có tới được gold |
| Độ TRÙNG trang đọc | 0.585 | 0.566 | cosine cặp TB (thấp = đọc trang đa dạng, ÍT phí budget cho trùng) |

## 3. Kết luận
- **Recall bằng nhau**: golden set 40 câu chủ yếu single-hop → gold thường là hit search hạng 1, cả 2 arm đọc nó ngay bước 1. Bandit KHÔNG hại recall.
- **Bandit đọc ĐA DẠNG hơn**: độ trùng 0.566 < FIFO 0.585 (-0.020) → phạt-trùng hoạt động, ít phí budget cho trang gần-giống (đúng lợi ích α-nDCG của bài gốc).
- **Nhận định:** lợi ích bandit rõ nhất ở câu ĐA-HOP / khi gold KHÔNG phải hit hạng 1 (tiêu budget đúng chỗ). Set này single-hop nên chênh lệch khiêm tốn — cần golden đa-hop để đo đầy đủ (giới hạn đã ghi ở docs/diem-yeu-va-gioi-han.md §1).

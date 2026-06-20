# Kiểm chứng: thông tin dư thừa làm kém đi?

> `scripts/bench_noise.py` · HotpotQA 100 câu · **0 LLM** (embedding local).

## Thiết kế
- **CLEAN** = pool chỉ gồm 200 doc *tín hiệu* (supporting_facts).
- **NOISY** = pool 991 doc = tín hiệu + **791 doc dư thừa** (distractor).

## Kết quả (top-5)
| Chỉ số | CLEAN | NOISY (+dư thừa) | Thiệt hại |
|---|---|---|---|
| recall@5 | 99.0% | 84.5% | **−14.5 điểm** |
| hit@5 | 100.0% | 99.0% | −1.0 |
| MRR | 100.0% | 95.0% | −5.0 |

## Kết luận
Thêm 791 tài liệu dư thừa làm recall tụt **14.5 điểm** → **giả thuyết ĐÚNG**:
nhiễu chen vào top-5, đẩy tài liệu tín hiệu ra ngoài.

→ **LLM-Wiki là lời giải**: biên dịch nguồn raw MỘT LẦN thành wiki sạch (loại trùng lặp,
gắn cờ mâu thuẫn) rồi truy hồi trên wiki — thay vì nhồi lại toàn bộ raw dư thừa mỗi query.

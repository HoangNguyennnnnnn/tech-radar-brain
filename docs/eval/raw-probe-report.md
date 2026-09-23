# Recall@k — câu hỏi lấy từ CHỮ CỦA NGUỒN (chống thiên vị self-test)

> `sb eval raw` · 2026-09-23 · 40 câu · 0 LLM. Gold = trang có `sources` trỏ note thô đó. Khác `eval qa`: câu hỏi KHÔNG sinh từ trang wiki, nên đo được 'nhớ chữ trong paper → tìm ra trang đã biên dịch'.

| k | 1 | 3 | 5 | 8 |
|---|---|---|---|---|
| hit (trúng ≥1 trang gold) | 70.0% | 90.0% | 90.0% | 90.0% |
| recall (đủ mọi trang cùng nguồn) | 34.2% | 49.5% | 54.0% | 61.0% |

## 4 câu hụt ở k=5

- `Additionally, implement error handling for network errors or if the fetch operation fai...…` → gold ['AI Hermes (Nous Research)', 'Naive RAG'] · top ['Machine Learning', 'Tool — Error Book (tự sửa lỗi)']
- `The tedious part of maintaining a knowledge base is not the reading or the thinking — it's the bookkeeping.…` → gold ['Bases plugin', 'bhagyeshsp (Learning Sprints)'] · top ['Knowledge base', 'Knowledge Base và Hệ Chuyên gia']
- `The tedious part of maintaining a knowledge base is not the reading or the thinking — it's the bookkeeping.…` → gold ['Bases plugin', 'bhagyeshsp (Learning Sprints)'] · top ['Knowledge base', 'Knowledge Base và Hệ Chuyên gia']
- `Its effect on downstream quality is small and benchmark-dependent, with neither variant consistently dominatin…` → gold ['Huấn luyện Indexer trong Sparse Attention', 'KV-outer Sparse Attention'] · top ['LongBench (Benchmark)', 'Đánh giá Thực nghiệm và Điều kiện Chính quy hóa LCC']

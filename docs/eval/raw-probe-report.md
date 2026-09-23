# Recall@k — câu hỏi lấy từ CHỮ CỦA NGUỒN (chống thiên vị self-test)

> `sb eval raw` · 2026-09-23 · 40 câu · 0 LLM. Gold = trang có `sources` trỏ note thô đó. Khác `eval qa`: câu hỏi KHÔNG sinh từ trang wiki, nên đo được 'nhớ chữ trong paper → tìm ra trang đã biên dịch'.

> **Hai chế độ hỏi.** *Nguyên văn* = dán y hệt câu trong nguồn (truy hồi có thưởng trích-nguyên-văn nên gần như luôn trúng — chính vì thế con số này KHÔNG dùng để khoe chất lượng chung). *Nhớ mang máng* = bỏ bớt ~35% số từ, giữ thứ tự → phá thế khớp chuỗi, đây mới là số đo ca khó.

| k | 1 | 3 | 5 | 8 |
|---|---|---|---|---|
| hit — hỏi NGUYÊN VĂN | 100.0% | 100.0% | 100.0% | 100.0% |
| **hit — nhớ MANG MÁNG** | 60.0% | 75.0% | 80.0% | 85.0% |
| recall (đủ mọi trang cùng nguồn) — mang máng | 29.4% | 39.2% | 44.3% | 54.9% |

## 8 câu hụt ở k=5 (chế độ nhớ mang máng)

- `The learning rate selected via hyperparameter by training models completion evaluating on the GPT4All benchmar…` → gold ['Hermes 3 (LLM)'] · top ['Thông số Thực nghiệm và Môi trường Huấn luyện Latent Context Compilation', 'Cấu hình Thực nghiệm và Tối ưu hóa LoRA trong Nén Ngữ cảnh']
- `Its effect on quality is small and benchmark-dependent, with consistently the other.…` → gold ['Huấn luyện Indexer trong Sparse Attention', 'KV-outer Sparse Attention'] · top ['Spacing effect', 'SnapKV']
- `Atomic gives agents that is searchable, scoped, correctable, and inspectable.…` → gold ['atomicstrata-llm-wiki-compiler', 'LLM Wiki Pattern by Andrej Karpathy'] · top ['LLM Agents & Frameworks', 'IDE & Viewers']
- `Additionally, implement error errors the fetch operation fai...…` → gold ['AI Hermes (Nous Research)', 'Naive RAG'] · top ['Tool — Error Book (tự sửa lỗi)', 'Hướng dẫn xây dựng LLM Wiki theo Andrej Karpathy']
- `Optional: configure source folder auto-watch…` → gold ['LLM Wiki API & Local Server', 'LLM Wiki App (nashsu)'] · top ['samflipppy (.brain folder)', 'bhagyeshsp (Learning Sprints)']
- `2 show that 38.2% the KV cache is used to store states in the systems.…` → gold ['PagedAttention', 'vLLM'] · top ['KV Cache', 'Full-context KV cache inference']
- `each tradeoffs you have to live with: huge binaries, missing platform…` → gold ['Deno Desktop'] · top ['Tối ưu hóa Kiến trúc Transformer và Mô hình Hỗn hợp Chuyên gia (MoE)', 'AI Hermes (Nous Research)']
- `This shows how information lost over time is no attempt to retain it.…` → gold ['Forgetting curve'] · top ['Lost in the Middle Problem', 'Full-context KV cache inference']

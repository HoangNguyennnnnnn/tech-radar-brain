---
type: concept
tags:
- type/concept
sources:
- 2026-11-30_arxiv_251224601_Recursive_Language_Models
updated: '2026-12-06'
status: draft
source_count: 1
aliases:
- RLM design choices
- Symbolic recursion
- Context offloading (REPL)
summary: 'Ba lựa chọn thiết kế tách Recursive Language Model khỏi agent dùng tool
  thông thường: prompt là biến trong REPL, output dựng trong biến, gọi lại LLM từ
  code.'
---

# Thiết kế scaffold RLM (prompt là biến, đệ quy biểu tượng)

Cho model nền $\mathcal{M}$ có ngữ cảnh tối đa $K$, một Recursive Language Model là **scaffold lúc suy luận** quanh $\mathcal{M}$, coi prompt người dùng là **một phần của môi trường** mà vẫn giữ khả năng xử lý dày đặc nội dung đó qua nhiều lời gọi $\mathcal{M}$. Với prompt độ dài tuỳ ý $P\in\Sigma^{\star}$, RLM tương tác với một môi trường bền $\mathcal{E}$ và trả chuỗi $Y\in\Sigma^{\star}$. Mục tiêu: **đầu vào gần như không giới hạn** ($|P|\gg K$), **đầu ra không giới hạn**, và **chân trời ngữ nghĩa không giới hạn** — làm được lượng việc ngữ nghĩa $\Omega(|P|)$ hay $\Omega(|P|^{2})$ [RLM, arXiv 2512.24601](https://arxiv.org/abs/2512.24601).

## Thuật toán 1 — vòng lặp RLM

```
state ← InitREPL(prompt=P)
state ← AddFunction(state, sub_RLM_M)
hist  ← [Metadata(state)]
while True:
    code ← LLM_M(hist)
    (state, stdout) ← REPL(state, code)
    hist ← hist ‖ code ‖ Metadata(stdout)
    if state[Final] is set: return state[Final]
```

Lượt đầu, model gốc chỉ thấy **metadata kích thước cố định** về prompt (độ dài, một đoạn đầu ngắn, cách truy cập từng phần). Mỗi vòng chạy code trong REPL, cập nhật biến trung gian, và **chỉ metadata của stdout** (đoạn đầu ngắn + độ dài) được nối vào lịch sử của $\mathcal{M}$ — điểm then chốt, buộc model dùng **biến và lời gọi con** để quản chuỗi dài thay vì làm bẩn cửa sổ ngữ cảnh. Nếu mỗi lượt cắt còn $c$ token thì có tối đa $K/c$ vòng ở gốc, mỗi vòng phát được tuỳ ý lời gọi con.

## Ba lựa chọn thiết kế (so với Thuật toán 2 "na ná nhưng kém")

Thuật toán 2 cũng có hành động `Exec`, `Search`, `sub_LLM` và nén lịch sử khi vượt $K$, nhưng mắc ba lỗi:

1. **Handle biểu tượng tới prompt.** RLM giữ $P$ là một **biến** trong REPL để model thao tác mà không chép chữ vào ngữ cảnh gốc. Thuật toán 2 đưa thẳng $P$ vào `hist` → thừa hưởng giới hạn cửa sổ của $\mathcal{M}$ và phải dựa vào heuristic như nén ngữ cảnh; có `Search` ra dữ liệu ngoài cũng vẫn bị chặn bởi kích thước đầu vào.
2. **Output dựng trong biến.** Thuật toán 2 bắt $\mathcal{M}$ sinh câu trả lời trực tiếp qua `Finish` → đầu ra không dài hơn được cửa sổ ngữ cảnh. RLM ghép đầu ra từ các lời gọi con trong REPL (cần cho [[OOLONG]]-Pairs).
3. **Đệ quy biểu tượng** — quan trọng nhất. Code chạy trong $\mathcal{E}$ phải **gọi được $\mathcal{M}$ trên các biến đổi của $P$ dựng bằng chương trình** (vd trong vòng lặp lớn tuỳ ý) và lưu kết quả trung gian dạng biểu tượng. Thuật toán 2 có `Exec` và `sub_LLM` tách rời nên chỉ uỷ thác được vài việc nói thành lời, không viết được chương trình ngắn lặp qua các lát của prompt để phát $\Omega(|P|)$ hay $\Omega(|P|^{2})$ tiến trình.

Hiện thực: LLM có một **Python REPL**, mọi công cụ (kể cả lời gọi sub-LM/sub-RLM) là module; prompt ban đầu là biến; vòng lặp tới khi có câu trả lời cuối (từ biến trong REPL hoặc từ chính LLM); in từ REPL bị cắt bớt để khỏi tràn ngữ cảnh.

## Bài học vận hành (kết quả âm của paper)

- Dùng **cùng một system prompt** cho mọi model là có vấn đề: prompt viết cho [[GPT-5]] khiến [[Qwen3-Coder]] gọi đệ quy quá nhiều, phải thêm một câu chặn.
- Model **thiếu năng lực code** (vd Qwen3-8B chưa huấn luyện) làm RLM kém.
- Model "thinking" **thiếu token đầu ra** hay chạy cạn giữa chừng (Qwen3-235B-A22B: OOLONG chỉ từ ~30% lên ~38%).
- Lời gọi con **tuần tự/chặn** làm RLM chậm; cần gọi bất đồng bộ.
- Phân biệt "câu trả lời cuối" với "suy nghĩ" bằng thẻ `FINAL()`/`FINAL_VAR()` còn **mong manh** (model có lúc nộp luôn kế hoạch làm đáp án).

## Liên quan
- [[LongCoT-mini]]
- [[Python REPL in RLMs]]
- [[Long-Context Language Model Inference]]
- [[RepLiQA Benchmark và Cấu hình Thực nghiệm Hệ thống]]
- [[LLM Agents & Frameworks]]
- [[Recursive Language Models (RLM)]]
- [[Độ phức tạp xử lý ngữ cảnh dài (S-NIAH, OOLONG, OOLONG-Pairs)]]
- [[Runtime Context Management (agent tìm kiếm dài hơi)]]
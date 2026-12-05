---
type: concept
tags:
- type/concept
sources:
- 2026-11-30_arxiv_260202474_MemSkill_Learning_and_Evolving
updated: '2026-12-06'
status: draft
source_count: 1
aliases:
- Skill designer
- Hard-case buffer
- Designer feedback loop
summary: 'Cơ chế của MemSkill: gom ca thất bại vào buffer, phân cụm chọn ca tiêu biểu,
  LLM phân tích rồi sửa/thêm skill, có snapshot + rollback khi điểm tụt.'
---

# Vòng designer tiến hoá skill từ ca khó

Ngoài việc học **chọn** trong một tập skill cố định, [[MemSkill]] (NeurIPS 2026) **tiến hoá chính skill bank** bằng một **designer** — một LLM (cố định) chạy định kỳ trong lúc huấn luyện [MemSkill, arXiv 2602.02474](https://arxiv.org/abs/2602.02474). Đây là phần biến [[Memory skill (kỹ năng bộ nhớ)|bộ kỹ năng bộ nhớ]] từ thiết kế tay thành thứ tự cải thiện.

## 1. Hard-case buffer

Trong khi huấn luyện controller, hệ giữ một **buffer cửa sổ trượt** chứa các ca khó gần đây. Mỗi ca **xoay quanh một câu hỏi**: câu hỏi, đáp án gold, metadata (bộ nhớ đã truy hồi, dự đoán của model), và thống kê tóm tắt (điểm tác vụ, số lần đã thất bại). Hai luật hết hạn: ca bị bỏ nếu **quá cũ** (vượt khoảng cách bước huấn luyện tối đa) hoặc khi buffer **chạm dung lượng** — theo dõi kiểu lỗi gần đây mà không phình vô hạn.

## 2. Chọn ca tiêu biểu

Để designer tập trung vào lỗi có tác động, các ca được **phân cụm** (vd KMeans) thành nhóm phản ánh các loại câu hỏi/loại lỗi khác nhau. Trong mỗi cụm, ưu tiên ca tiêu biểu theo **điểm độ khó** — tăng khi điểm tác vụ thấp và khi **cùng một ca thất bại lặp lại**. Kết quả là một tập nhỏ ca giá trị cao mà vẫn giữ đa dạng loại lỗi.

## 3. Tiến hoá hai giai đoạn

1. LLM **phân tích** các ca đã chọn để chỉ ra hành vi bộ nhớ nào **còn thiếu hoặc đặc tả sai**.
2. Dùng phân tích đó **đề xuất sửa cụ thể** cho skill hiện có và **thêm skill mới**.

Cài đặt: tiến hoá skill chạy **mỗi 100 bước** huấn luyện, **tối đa 3** lần sửa skill mỗi vòng.

## 4. An toàn: snapshot, rollback, dừng sớm, khuyến khích thử

- Giữ **snapshot** skill bank tốt nhất và **rollback** nếu một lần cập nhật làm điểm tụt.
- **Dừng sớm** khi nhiều lần cập nhật liên tiếp không cải thiện tín hiệu huấn luyện.
- Sau mỗi lần tiến hoá, tạm **tăng khám phá** — thiên chọn về skill mới thêm — để controller thử và học nhanh giá trị của chúng.

## 5. Vòng kín

[[MemSkill]] luân phiên: (i) học chọn và áp skill để dựng [[MemoryBank|memory bank]], tích luỹ ca khó; (ii) designer cập nhật skill bank từ ca tiêu biểu, rollback nếu cần; chu kỳ sau huấn luyện controller tiếp trên skill bank mới kèm khám phá thêm.

## Bằng chứng: designer quan trọng hơn cả controller

Ablation trên [[LoCoMo]] (LLM-judge):

| Biến thể | LLaMA | Qwen |
|---|---|---|
| [[MemSkill]] đầy đủ | 53.82 | 54.14 |
| Bỏ controller (chọn skill ngẫu nhiên) | 48.43 | 42.84 |
| Bỏ designer (chỉ 4 skill nguyên thuỷ) | 46.50 | 36.15 |
| Chỉ tinh chỉnh, không thêm skill mới | 47.45 | 48.88 |

Bỏ designer gây tụt **lớn nhất**, nhất là với Qwen; chỉ tinh chỉnh tốt hơn skill tĩnh nhưng vẫn dưới bản đầy đủ → **thêm skill mới** mang lại lợi ích riêng ngoài việc sửa skill gốc.

> [!note] Đối chiếu với Second Brain (không từ nguồn)
> Có sẵn nguyên liệu cho một vòng tương tự: `sb eval` sinh ca trượt (câu golden/raw không tìm đúng trang), `errorbook` là kho luật, và quy ước "snapshot + rollback" khớp kiểu "giữ luật nếu điểm eval tăng". Điều kiện tiên quyết: golden set đủ lớn để không overfit vài câu (đang là việc mở #1).

## Liên quan
- [[A-MEM (Agentic Memory)]]
- [[Mem0]]
- [[MemSkill]]
- [[Memory skill (kỹ năng bộ nhớ)]]
- [[Các kiểu hỏng của consolidation bộ nhớ]]
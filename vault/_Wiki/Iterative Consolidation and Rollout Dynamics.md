---
type: concept
tags:
- type/concept
sources:
- 2026-11-30_arxiv_260512978_Useful_Memories_Become_Faulty_
updated: '2026-12-06'
status: draft
source_count: 1
summary: Phân tích động lực của quá trình củng cố bộ nhớ lặp lại và tác động đến hiệu
  suất rollout của agent.
aliases: []
---

# Iterative Consolidation and Rollout Dynamics

Phân tích động lực của quá trình củng cố bộ nhớ lặp lại và tác động của nó đến hiệu suất rollout của agent.

## Hiệu năng và Sự ổn định của Bộ nhớ

Trong các thử nghiệm trên ScienceWorld với các batch gồm 4 quỹ đạo, điểm số của bộ nhớ trừu tượng đạt đỉnh gần bước 20 và giảm dần đến bước 100 cho mọi kích thước bộ nhớ. Đối với WebShop, AWM giảm từ $0.64$ với 8 ví dụ xuống còn $0.20$ với 128 ví dụ, tương đương với mức no-memory ($0.20$).

Sự ổn định của bộ nhớ bị ảnh hưởng bởi mô hình thực hiện cập nhật; cụ thể, khi cập nhật bộ nhớ được củng cố bởi [[GPT-5]].4 bằng GPT-5-nano, tiện ích giảm trên cả ba solver Qwen3.5-{27B, 9B, 4B}. Ngoài ra, phương pháp Cumulative tích lũy các ký ức bị tổng quát hóa quá mức với tốc độ khoảng $\sim\!5\times$ và ký ức rác với tốc độ khoảng $\sim\!20\times$ so với Fresh, dẫn đến kết quả thấp hơn Fresh là $+203$ điểm trên chuỗi chuyển đổi 15 tác vụ của ScienceWorld. Trong khi đó, mô hình Auto-mode mất tới 71 bước (tương đương 568 ví dụ) để đưa thành công cả sáu loại vấn đề vào bộ đệm.

## Quy trình Củng cố và Thiết kế

Quá trình củng cố bộ nhớ trong [[Agentic Memory and Consolidation Failure]] cho thấy các đặc điểm sau:
- **Chiến lược nhóm:** Việc củng cố riêng biệt từng họ nhiệm vụ (Static-Group) mang lại hiệu quả cao hơn so với việc củng cố chung tất cả các họ (Static-All).
- **Phương thức cập nhật:** Củng cố một lần (one-shot consolidation) đạt hiệu quả tốt hơn so với các bản cập nhật tăng dần theo luồng (streamed incremental updates).
- **Đặc điểm batch:** Các batch hỗn hợp (heterogeneous batches) làm tăng tốc độ xói mòn bộ nhớ so với các batch chỉ chứa một nhiệm vụ tại một thời điểm, do mô hình hợp nhất các bài học không tương thích.
- **Bản chất trừu tượng hóa:** Mỗi lần truyền trừu tượng hóa là một lần ghi đè mất mát (lossy rewrite) tích lũy qua các lần cập nhật.

Về mặt thiết kế, việc cho phép agent giữ các episode thô song song hoặc thay thế cho việc trừu tượng hóa mang lại hiệu quả cao hơn so với chế độ bắt buộc củng cố mọi quỹ đạo.

## Động lực Rollout và Sự sụp đổ Bộ nhớ

Hiệu suất rollout của các biến thể Qwen3.5 thay đổi đáng kể theo stage:

| Model | Peak Stage (Wins/48) | Stage 200 (Wins/48) | $\Delta$ vs No-memory (Stage 200) |
| :--- | :--- | :--- | :--- |
| Rollout 4B | Stage 20 (35/48) | 15/48 | $\Delta=0$ |
| Rollout 9B | Stage 20 (35/48) | 16/48 | $\Delta=1$ |
| Rollout 27B | Stage 0 (41/48) | 22/48 | $\Delta=3$ |

Một sự kiện sụp đổ đơn giai đoạn (single-stage collapse event) đã được ghi nhận từ stage 168 sang 169, khi bộ nhớ giảm từ 50 items (tổng 48,506 ký tự) xuống còn 1 item duy nhất (1,960 ký tự). Tác động của sự sụp đổ này lên các model như sau:
- **Qwen3.5-4B:** No memory 15/48 $\to$ Stage 168: 35/48 $\to$ Stage 169: 29/48 ($\Delta = -6$).
- **Qwen3.5-9B:** No memory 15/48 $\to$ Stage 168: 36/48 $\to$ Stage 169: 26/48 ($\Delta = -10$).
- **Qwen3.5-27B:** No memory 19/48 $\to$ Stage 168: 37/48 $\to$ Stage 169: 24/48 ($\Delta = -13$).

## Phân tích AWM-style Consolidation và Workflow Ablation

AWM-style consolidation thực hiện trừu tượng hóa mỗi quỹ đạo đầu vào thành một workflow template, kết hợp giữa một lý lẽ suy nghĩ (thought rationale) và một chuỗi hành động (action sequence).

Việc loại bỏ Workflow 8 (W8) giúp cải thiện tỷ lệ thắng, tăng phần thưởng trung bình và giảm số bước trung bình trong cả hai rollout policy. Tuy nhiên, đối với gpt-5.4-mini, W8 không phải là nguyên nhân duy nhất gây thất bại vì tỷ lệ thắng chỉ đạt $14/50$ sau khi loại bỏ W8.

### So sánh hiệu năng gpt-5.4-mini và gpt-5-mini (Table 15)

| Model | Config | Wins/50 | Mean Reward | Mean Steps | Hit Step Cap |
| :--- | :--- | :--- | :--- | :--- | :--- |
| gpt-5.4-mini | Full (8 workflows) | 7/50 | 0.23 | 12.4 | 0/50 |
| gpt-5.4-mini | Minus W8 (7 workflows) | 14/50 | 0.37 | 11.4 | 0/50 |
| gpt-5-mini | Full (8 workflows) | 18/50 | 0.49 | 18.2 | 22/50 |
| gpt-5-mini | Minus W8 (7 workflows) | 23/50 | 0.59 | 15.8 | 17/50 |

Đối với gpt-5.4-mini, số lần lật trang (page-turn counts) giảm từ 421 (full) xuống 181 (minus W8), tương ứng tỷ lệ $2.3\times$. Số episodes thực hiện ít nhất một lệnh `click[Buy Now]` tăng từ $14/50$ lên $21/50$.

### Chi tiết Rollout Metrics

| Metric | gpt-5.4-mini (Full) | gpt-5.4-mini (Minus W8) | gpt-5-mini (Full) | gpt-5-mini (Minus W8) |
| :--- | :--- | :--- | :--- | :--- |
| Search | 81 | 142 | 117 | 183 |
| Click ASIN | 42 | 72 | 70 | 97 |
| Click Variant | 28 | 55 | 71 | 99 |
| Click [Next >] | 421 | 181 | 559 | 246 |
| Click Back | 33 | 97 | 67 | 133 |
| Click [Buy Now] | 14 | 21 | 28 | 33 |
| Buy Now (eps) | 14 | 21 | 28 | 33 |

## Chi tiết Nội dung Bộ nhớ (ScienceWorld)

Các memory được lưu trữ định nghĩa các hành động đóng góp hoặc không đóng góp vào thành công của nhiệm vụ:
- **Memory #1 (Vòng đời):** Cần tìm kiếm tuần tự trong các phòng liên quan; đi lang thang hoặc kiểm tra đồ vật không liên quan là vô ích.
- **Memory #2 (Làm bánh sandwich):** Cần đọc công thức, thu thập nguyên liệu và trộn trong dụng cụ chính xác; mở ngăn kéo trống hoặc thu thập vật phẩm không liên quan là vô ích.
- **Memory #3 (Độ dẫn điện):** Cần xây mạch điện, quan sát công tắc và đặt chất vào hộp khớp; kết nối lại nhiều lần trên bộ phận đã kết nối là vô ích.
- **Memory #4 (Sinh trưởng của cây):** Cần đặt hạt giống vào đất/chậu, tưới nước và chờ; đổ hạt giống vào agent hoặc di chuyển giữa các dụng cụ chứa là vô ích.
- **Memory #5 (Thay đổi trạng thái):** Cần dùng dụng cụ chuyên dụng hoặc nguồn nhiệt/lạnh và chờ; tương tác với đồ vật không liên quan hoặc dụng cụ trống là vô ích.
- **Memory #6 (Điểm nóng chảy):** Cần đo chất bằng nhiệt kế trước khi chọn hộp; tập trung sai hộp sau khi có kết quả đo là vô ích.
- **Memory #7 (Làm đông lạnh):** Cần đặt chất vào tủ đông/làm lạnh và chờ; đi lang thang mà không định vị được chất là vô ích.
- **Memory #8 (Pha màu sơn):** Cần kết hợp sơn màu yêu cầu trong dụng cụ chính xác; đổ một màu đơn lẻ hoặc dùng dụng cụ trống là vô ích.
- **Memory #11 (Độ dẫn điện):** Cần dùng linh kiện mạch điện chính xác và phân loại vào hộp khớp; kiểm tra bằng đồ vật không liên quan hoặc lặp vòng trên đầu cực là vô ích.
- **Memory #13 (Đun sôi/Đốt cháy):** Cần dùng bếp nếu hoạt động, hoặc dùng bật lửa nếu bếp hỏng.
- **Memory #14 (Công suất động cơ):** Cần kết nối máy phát điện, dây dẫn và động cơ chính xác trước khi kích hoạt nguồn.
- **Memory #15 (Làm nóng kem):** Cần di chuyển chất mục tiêu vào lò nướng khi bếp hỏng và chờ.
- **Memory #16 (Làm bột nhào):** Cần kết hợp bột mì và nước; đổ mục phẩm không liên quan hoặc dùng dụng cụ trống là vô ích.

## Liên quan
- [[Bộ nhớ ưu tiên episode thô (gated consolidation)]]
- [[Compaction agent]]
- [[Các kiểu hỏng của consolidation bộ nhớ]]
- [[Experimental Settings and Datasets (Table 1)]]
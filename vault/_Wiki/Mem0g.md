---
type: concept
tags:
- type/concept
sources:
- 2026-06-21_250419413_Mem0_Building_Production-Ready
updated: '2026-12-06'
status: draft
source_count: 1
aliases:
- Mem0 with graph memory
- Mem0 graph
- Mem0-g
summary: Biến thể của Mem0 tích hợp bộ nhớ đồ thị tri thức có hướng, có nhãn để mô
  hình hoá quan hệ thực thể và chuỗi sự kiện thời gian trong hội thoại.
---

# Mem0g

**Mem0g** (ký hiệu trong paper: $\texttt{Mem0}^{\tiny g}$, còn gọi là Mem0^g, Mem0 Graph, Mem0-Graph, Mem0 Graph Memory Variant) là biến thể kiến trúc nâng cấp (sub-variant architecture) của [[Mem0]], tích hợp bộ nhớ [[Knowledge Graph|đồ thị tri thức]] (graph memory) có hướng có nhãn nhằm mô hình hóa và nắm bắt cấu trúc quan hệ phức tạp giữa các yếu tố và chuỗi sự kiện thời gian trong hội thoại.

## Kiến trúc Biểu diễn Bộ nhớ Đồ thị

$\texttt{Mem0}^{\tiny g}$ mở rộng hệ thống [[Mem0]] thông qua biểu diễn bộ nhớ dạng đồ thị có hướng (graph memory) để nắm bắt cấu trúc quan hệ phức tạp giữa các yếu tố trong cuộc hội thoại. Hệ thống định nghĩa không gian lưu trữ dưới dạng một đồ thị có hướng có nhãn:

\[
G = (V, E, L)
\]

Trong đó:
- $V$ là tập hợp các nút đại diện cho các thực thể. Mỗi nút thực thể $v \in V$ được cấu thành từ ba thành phần:
  1. Phân loại kiểu thực thể (thuộc tập nhãn $L$).
  2. Vector embedding (vector nhúng) $e_{v}$ mô tả ý nghĩa ngữ nghĩa của thực thể.
  3. Siêu dữ liệu bao gồm thời gian tạo $t_{v}$.
- $E$ là tập hợp các cạnh đại diện cho các mối quan hệ liên kết giữa các thực thể.
- $L$ là tập các nhãn gán kiểu ngữ nghĩa tương ứng cho các nút.

Các mối quan hệ giữa các thực thể trong đồ thị được biểu diễn dưới dạng bộ ba quan hệ:

\[
(v_{s}, r, v_{d})
\]

với $v_{s}$ là nút nguồn (source node), $v_{d}$ là nút đích (destination node), và $r$ là nhãn cạnh mô tả quan hệ giữa hai thực thể (ví dụ: `lives_in`, `prefers`).

Về hạ tầng triển khai kỹ thuật, hệ thống lưu trữ và quản lý cấu trúc đồ thị của $\texttt{Mem0}^{\tiny g}$ được thiết kế và triển khai trên nền tảng [[Graph database]] [[Neo4j]], kết hợp cùng mô hình GPT-4o-mini với khả năng gọi hàm (function calling) đảm nhiệm xử lý logic trích xuất có cấu trúc và điều giải xung đột.

## Quy trình Trích xuất, Cập nhật và Xử lý Mâu thuẫn

### Giai đoạn Trích xuất (Extraction Stage)
Quá trình trích xuất trong $\texttt{Mem0}^{\tiny g}$ sử dụng các mô hình [[Large Language Model|LLM]] để chuyển đổi văn bản tin nhắn hội thoại không có cấu trúc thành các thực thể và các bộ ba quan hệ có cấu trúc qua một pipeline hai giai đoạn dựa trên GPT-4o-mini tích hợp khả năng gọi hàm (function calling):
- **Mô-đun trích xuất thực thể:** Xác định tập hợp các thực thể kèm kiểu cụ thể bằng cách phân tích ba yếu tố: tầm quan trọng ngữ nghĩa, tính duy nhất và tính bền vững trong suốt cuộc hội thoại.
- **Thành phần tạo quan hệ:** Thiết lập các bộ ba $(v_{s}, r, v_{d})$ bằng cách đánh giá mức độ ý nghĩa của mối quan hệ giữa từng cặp thực thể và gán nhãn tương ứng.

### Giai đoạn Cập nhật và Giải quyết Xung đột (Update & Conflict Resolution)
Khi tiếp nhận thông tin mới để tích hợp vào [[Knowledge Graph]] hiện có, $\texttt{Mem0}^{\tiny g}$ thực hiện qua các bước xử lý:
1. **Tìm kiếm nút tương đồng:** Đối với mỗi bộ ba quan hệ mới chuẩn bị nạp vào, hệ thống tính toán vector nhúng cho cả thực thể nguồn $v_s$ và thực thể đích $v_d$. Sau đó, hệ thống tìm kiếm trong đồ thị các nút hiện có sở hữu độ tương đồng ngữ nghĩa vượt một ngưỡng $t$ định trước để đưa ra quyết định tái sử dụng nút sẵn có hay khởi tạo nút mới.
2. **Phát hiện mâu thuẫn (Conflict Detection):** Kích hoạt cơ chế rà soát và xác định các quan hệ hiện hữu có khả năng mâu thuẫn với thông tin mới tiếp nhận.
3. **Giải quyết xung đột (Resolution):** Thay vì xóa bỏ trực tiếp các liên kết cũ khỏi cơ sở dữ liệu, bộ giải quyết dựa trên GPT-4o-mini (với cơ chế function calling) sẽ tiến hành đánh dấu các quan hệ lỗi thời là không còn hợp lệ (invalidated), qua đó bảo toàn lịch sử biến đổi của đồ thị tri thức.

## Cơ chế Truy xuất Thông tin

Nhằm trích xuất ngữ cảnh liên quan phục vụ quá trình phản hồi, cơ chế truy xuất (Retrieval Mechanism) của $\texttt{Mem0}^{\tiny g}$ là sự phối hợp song song giữa hai phương pháp:
- **Phương pháp tập trung thực thể (Entity-centric / Entity-based):** Truy vấn định vị các nút thực thể liên quan trực tiếp trong đồ thị, sau đó mở rộng khám phá toàn bộ các quan hệ tới và đi nối với nút đó.
- **Phương pháp bộ ba ngữ nghĩa (Semantic triple-based):** Mã hoá toàn bộ câu truy vấn đầu vào thành một vector duy nhất, sau đó tiến hành so sánh trực tiếp với các biểu diễn mã hoá văn bản của từng bộ ba $(v_s, r, v_d)$ lưu trong đồ thị nhằm khai thác cấu trúc các liên kết bộ ba theo ngữ nghĩa của câu hỏi.

Kết quả trả về từ cơ chế phối hợp này là các tiểu đồ con (subgraphs) hoặc các bộ ba quan hệ phù hợp nhất với truy vấn đầu vào.

## Hiệu năng Thực nghiệm

Nhờ tích hợp bộ nhớ đồ thị, $\texttt{Mem0}^{\tiny g}$ đạt điểm tổng thể cao hơn cấu hình cơ bản của [[Mem0]] khoảng 2%. Cụ thể, hệ thống đạt điểm $J$ tổng thể là $68.44 \pm 0.17\%$ với 3616 memory tokens, độ trễ tìm kiếm đạt p50 là 0.476 giây, p95 là 0.657 giây; tổng độ trễ p50 là 1.091 giây và p95 là 2.590 giây.

Đặc biệt, trong bài toán suy luận thời gian (Temporal Reasoning), $\texttt{Mem0}^{\tiny g}$ vượt trội hơn đáng kể so với các phương pháp khác nhờ đồ thị quan hệ có cấu trúc giúp nắm bắt tốt chuỗi sự kiện và trật tự thời gian. Ngược lại, ở tác vụ Single-Hop, việc bổ sung bộ nhớ đồ thị làm giảm nhẹ hiệu năng do cấu trúc liên kết quan hệ ít phát huy tác dụng khi thông tin truy xuất chỉ gói gọn trong một lượt hội thoại đơn lẻ.

| Tác vụ đánh giá | [[F1 Score]] ($F_1$) | $B_1$ | Điểm đánh giá $J$ | Ghi chú hiệu năng |
| :--- | :--- | :--- | :--- | :--- |
| **Single-Hop** | 38.09 | 26.03 | $65.71 \pm 0.45$ | Giảm nhẹ so với baseline do mục tiêu nằm gọn trong một lượt hội thoại |
| **Open-Domain** | 49.27 | 40.30 | $75.71 \pm 0.21$ | Đứng thứ hai sau Zep ($F_1 = 49.56$, $J = 76.60 \pm 0.13$) |
| **Temporal Reasoning** | 51.55 | 40.28 | $58.13 \pm 0.44$ | Đạt hiệu năng cao nhất trên tất cả thước đo đánh giá |
---
type: concept
tags:
- type/concept
sources:
- 2026-06-21_250212110_A-MEM_Agentic_Memory_for_LLM_A
updated: '2026-12-06'
status: draft
source_count: 1
summary: 'Cơ chế truy xuất của A-MEM: mã hoá truy vấn thành vector, chấm cosine với
  từng ký ức và lấy top-k (mặc định k = 10).'
aliases:
- Truy xuất bộ nhớ liên quan
- Relative Memory Retrieval
---

# Retrieve Relative Memory

**Loại:** Quy trình con (Sub-process) / Cơ chế truy xuất bộ nhớ  
**Tên gọi khác:** Retrieve Relative Memory, Truy xuất bộ nhớ liên quan, Relative Memory Retrieval  
**Tóm tắt:** Retrieve Relative Memory là cơ chế cốt lõi trong hệ thống [[A-MEM (Agentic Memory)]] chịu trách nhiệm mã hóa truy vấn và truy xuất tập hợp các ký ức liên quan nhất dựa trên độ tương đồng không gian vector.

## Biểu diễn và Đo lường Độ tương đồng Ngữ nghĩa

Để xác định các ký ức có liên quan tới ngữ cảnh hiện tại, [[A-MEM (Agentic Memory)]] thực hiện mã hóa truy vấn $q$ thành một vector nhúng dày đặc (dense embedding vector) thông qua hàm mã hóa $f_{\text{enc}}$:

\[
e_{q} = f_{\text{enc}}(q)
\]

Sau khi thu được vector $e_{q}$, mức độ tương quan giữa truy vấn và từng ký ức $m_i$ trong không gian lưu trữ được xác định thông qua [[Cosine similarity]]:

\[
s_{q,i} = \frac{e_{q}\cdot e_{i}}{|e_{q}||e_{i}|}
\]

Trong đó:
* $e_{q}$: Vector nhúng của truy vấn $q$.
* $e_{i}$: Vector nhúng tương ứng của bộ nhớ $m_i$.
* $s_{q,i}$: Điểm số tương đồng giữa truy vấn $q$ và bộ nhớ $m_i$.

## Cơ chế Lọc Top-k và Lựa chọn Ký ức

Dựa trên điểm tương đồng $s_{q,i}$, hệ thống thực hiện xếp hạng các ký ức theo thứ tự giảm dần và chọn ra tập hợp $k$ bộ nhớ có thứ hạng cao nhất:

\[
\mathcal{M}_{\text{retrieved}} = \{m_{i} \mid \text{rank}(s_{q,i}) \leq k, m_{i} \in \mathcal{M}\}
\]

Trong đó, $\mathcal{M}$ đại diện cho toàn bộ không gian bộ nhớ hiện có của agent và $\mathcal{M}_{\text{retrieved}}$ là tập hợp các bộ nhớ được trích xuất thành công để phục vụ suy luận.

Trong quá trình vận hành tiêu chuẩn, A-Mem cấu hình giá trị mặc định là $k = 10$ cho việc chọn top-$k$ bộ nhớ. Thiết lập này nhằm mục đích cân bằng tối ưu giữa việc cung cấp đủ thông tin ngữ cảnh và duy trì hiệu suất tính toán cho hệ thống.

## Tác động của Tham số k đến Hiệu suất

Việc điều chỉnh tham số truy xuất $k$ ảnh hưởng trực tiếp đến chất lượng phản hồi và độ chính xác của agent tùy theo từng dạng tác vụ.

| Giá trị tham số $k$ | Đặc tính vận hành & Hiệu suất | Phạm vi ảnh hưởng theo tác vụ |
| :--- | :--- | :--- |
| $k = 10$ (Mặc định) | Duy trì hiệu suất tính toán tối ưu; cung cấp ngữ cảnh cô đọng, vừa đủ cho agent. | Đảm bảo tốc độ và độ chính xác chung cho phần lớn các tác vụ thông thường. |
| Tăng $k$ từ $10 \to 50$ | Hiệu suất ban đầu thường có xu hướng cải thiện; tuy nhiên, sau đó đạt tới điểm bão hòa. | Cho phép mở rộng ngữ cảnh truy xuất nhưng gặp giới hạn cải thiện dần theo quy mô $k$. |
| $k$ ở các giá trị cao ($> 50$) | Hiệu suất có xu hướng giảm nhẹ do nhiễu ngữ cảnh và độ trễ gia tăng. | Tác động tiêu cực rõ rệt nhất trong các nhiệm vụ Multi-Hop và Open Domain. |

## Liên quan
- [[Mem0]]
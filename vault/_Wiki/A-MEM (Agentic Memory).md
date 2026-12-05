---
type: concept
aliases:
- A-MEM
- Agentic Memory
- Bộ nhớ tác tử
- Hệ thống bộ nhớ tác tử A-MEM
source_count: 3
sources:
- 2026-06-21_250212110_A-MEM_Agentic_Memory_for_LLM_A
- 2026-07-23_260609877_OnlineWiCER-Streaming
- 2026-06-21_250419413_Mem0_Building_Production-Ready
status: review
tags:
- type/concept
updated: '2026-12-06'
summary: Hệ thống bộ nhớ tác nhân (AI Agent) tiên tiến giúp LLM tổ chức bộ nhớ linh
  hoạt, đạt hiệu năng vượt trội so với các baseline SOTA hiện có.
---

# A-MEM (Agentic Memory)

**A-MEM (Agentic Memory)** (còn gọi là *A-Mem*, *Agentic Memory*, *Bộ nhớ Agentic A-Mem*) là hệ thống bộ nhớ tác nhân ([[AI Agent]]) dành cho các [[Large Language Model|mô hình ngôn ngữ lớn]], lấy cảm hứng từ phương pháp ghi chú [[Zettelkasten]]. Hệ thống được thiết kế nhằm tối ưu hóa khả năng suy luận đa chặng phức tạp thông qua mạng lưới ghi chú nguyên tử và cơ chế tiến hóa bộ nhớ liên tục, đạt cải tiến vượt trội so với các baseline SOTA hiện có trong việc tổ chức bộ nhớ linh hoạt.

## Tổng quan và Quá trình Phát triển
A-MEM (Agentic Memory) (được biết đến qua bài báo khoa học *A-MEM: Agentic Memory for LLM Agents*, mã định danh `arXiv:2502.12110`) là một hệ thống bộ nhớ tác nhân tiên tiến. Nghiên cứu này được nộp lần đầu vào ngày 17 tháng 2 năm 2025 và trải qua lần sửa đổi cuối cùng vào ngày 8 tháng 10 năm 2025. Về mặt học thuật, công trình đã được chính thức chấp nhận tại hội nghị Neural Information Processing Systems (NeurIPS 2025).

## Kiến trúc Cốt lõi và Cơ chế Vận hành
A-MEM duy trì và phát triển hiệu quả thông qua hai cải tiến kiến trúc cốt lõi:
1. **Mạng lưới bộ nhớ liên kết qua ghi chú nguyên tử (atomic notes):** Các ghi chú mang nội dung nguyên tử được trang bị mô tả ngữ cảnh phong phú, hỗ trợ suy luận đa chặng (multi-hop) hiệu quả hơn. Hệ thống có khả năng thiết lập liên kết động (dynamic links) giữa các đơn vị bộ nhớ dựa trên thuộc tính chung và liên tục cập nhật mô tả bộ nhớ với thông tin ngữ cảnh mới nhận được.
2. **Cơ chế truy xuất có chọn lọc top-$k$ (selective top-$k$ retrieval):** Giúp tổ chức, duy trì và thực hiện [[Tool — Memory Evolution (tổng quan)|Memory Evolution]] một cách linh hoạt theo thời gian thực (công thức + ảnh hưởng của $k$: [[Retrieve Relative Memory]]).

Về mặt biểu diễn không gian ngữ nghĩa, trực quan hóa t-SNE chứng minh A-MEM tạo ra cấu trúc phân cụm embedding mạch lạc hơn đáng kể so với Base Memory (khi không có cơ chế tạo liên kết và tiến hóa bộ nhớ). Trong toàn bộ các thiết lập thực nghiệm, mô hình nhúng văn bản `all-minilm-l6-v2` được áp dụng đồng nhất.

## Hiệu quả Tài nguyên và Chi phí Vận hành
A-MEM đạt hiệu quả tính toán vượt trội nhờ khả năng tối ưu hóa token và độ trễ truy xuất:
- **Tiêu thụ Token:** Mỗi thao tác bộ nhớ chỉ yêu cầu khoảng 1,200 token (dao động từ 1,200–2,500 token tùy cấu hình tác vụ), giúp giảm 85–93% lượng token so với mức 16,900 token ở các phương pháp baseline như [[LoCoMo]] và MemGPT.
- **Chi phí Tài chính:** Chi phí tính toán cho mỗi thao tác bộ nhớ duy trì ở mức dưới $0.0003 khi gọi qua các dịch vụ API thương mại.
- **Thời gian Xử lý:** Đạt trung bình 5.4 giây trên mô hình GPT-4o-mini và giảm xuống còn 1.1 giây khi triển khai với Llama 3.2 1B lưu trữ cục bộ trên một GPU duy nhất.
- **Mức Sử dụng Bộ nhớ và Độ trễ Truy xuất (Bảng 4):**
  - A-MEM: Tiêu tốn 1.46 MB dung lượng bộ nhớ với thời gian truy xuất trung bình là $0.31 \pm 0.30\ \mu\text{s}$.
  - MemoryBank (đối chứng): Sử dụng cùng dung lượng 1.46 MB với thời gian truy xuất đạt $0.24 \pm 0.20\ \mu\text{s}$.

## Thực nghiệm và Hiệu năng
Các thí nghiệm thực nghiệm chuyên sâu được tiến hành trên sáu mô hình nền tảng ([[Frontier LLMs]]) khác nhau đã chứng minh rằng A-MEM đạt được những cải tiến vượt trội về hiệu năng so với các phương pháp và mô hình cơ sở tiên tiến hiện có trong việc quản lý và tổ chức [[Long-Term Memory (AI)]] cho các hệ thống [[Agentic RAG]] và [[LLM Agents & Frameworks]].

### Đánh giá Thực nghiệm trên Benchmark LoCoMo
Hệ thống A-MEM được đánh giá trên tập dữ liệu [[LoCoMo]] qua 5 danh mục tác vụ QA: Multi Hop, Temporal, Open Domain, Single Hop và Adversarial (Adversial), sử dụng các chỉ số chính gồm [[F1 Score]] (cân bằng giữa precision và recall) và [[BLEU]]-1 (đo độ trùng khớp từ vựng với đáp án gốc).

#### Hiệu năng trên các Mô hình Ngôn ngữ Nền tảng
- **So với các baseline:** Trên các mô hình không phải GPT, A-MEM luôn vượt trội hơn 4 phương pháp baseline ([[LoCoMo]], ReadAgent, MemoryBank, MemGPT) trên mọi danh mục tác vụ. Đối với các mô hình nền tảng dựa trên GPT, A-MEM đạt hiệu suất ít nhất gấp đôi so với các baseline trong các nhiệm vụ Multi-Hop đòi hỏi chuỗi suy luận phức tạp.

| Mô hình Nền tảng | [[F1 Score]] Trung bình (%) | [[BLEU]]-1 (%) | Độ dài Token Trung bình |
| :--- | :--- | :--- | :--- |
| GPT-4o | 32.86% | 23.76% | 1,216 |
| GPT-4o-mini | 27.02% | 20.09% | 2,520 |
| Qwen2.5 1.5b | 18.23% | 11.94% | 1,300 |
| 3b | 12.57% | 9.01% | 1,137 |

#### Đánh giá Chi tiết theo Danh mục Tác vụ (F1 Score)
Khi tích hợp với Claude 3.5 Haiku và DeepSeek-R1-32B trên tập dữ liệu [[LoCoMo]], hiệu năng [[F1 Score]] chi tiết theo từng loại tác vụ được ghi nhận:

| Mô hình | Multi Hop | Temporal | Open Domain | Single Hop | Adversarial |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Claude 3.5 Haiku | 29.70 | 31.54 | 11.42 | 42.60 | 13.65 |
| DeepSeek-R1-32B | 15.02 | 14.64 | 14.81 | 15.37 | 27.92 |

#### Hiệu năng Chuyên sâu trong Tác vụ Suy luận Multi-Hop
- **Với Qwen2.5-1.5b:** A-MEM đạt điểm [[ROUGE]]-L là 27.23, vượt trội gấp gần 6 lần so với 4.68 của baseline [[LoCoMo]] và 2.81 của ReadAgent.
- **Với GPT-4o-mini:** A-MEM đạt kết quả vượt bậc so với [[LoCoMo]] trên nhiều thang đo:
  - [[ROUGE]]-L: 44.27 (so với 18.09 của LoCoMo).
  - [[METEOR]]: 23.43 (so với 7.61 của LoCoMo).
  - [[SBERT Similarity]]: 70.49 (so với 52.30 của LoCoMo).

### Hiệu năng trên Benchmark DialSim
Trên tập dữ liệu [[DialSim]], A-MEM đạt điểm [[F1 Score]] là 3.45, ghi nhận mức cải thiện 35% so với [[LoCoMo]] (2.55) và cao hơn 192% so với MemGPT (1.18).

Các chỉ số toàn diện của A-MEM trên [[DialSim]] (theo Bảng 2):

| Chỉ số Đánh giá | Kết quả Đạt được |
| :--- | :--- |
| [[F1 Score]] | 3.45 |
| [[BLEU]]-1 | 3.37 |
| [[ROUGE]]-L | 3.54 |
| [[ROUGE]]-2 | 3.60 |
| [[METEOR]] | 2.05 |
| [[SBERT Similarity]] | 19.51 |

### Nghiên cứu Triệt tiêu (Ablation Study)
Nghiên cứu triệt tiêu cấu trúc đã chứng minh vai trò thiết yếu của hai thành phần: Link Generation (LG - Tạo liên kết) và [[Tool — Memory Evolution (tổng quan)|Memory Evolution]] (ME - Tiến hóa bộ nhớ).

- Khi loại bỏ đồng thời cả hai mô-đun (w/o LG & ME), hiệu suất hệ thống suy giảm nghiêm trọng, rõ rệt nhất ở các nhiệm vụ Multi-Hop và Open Domain:
  - Điểm [[F1 Score]] tổng thể giảm sút từ 27.02 xuống còn 9.65.
  - Riêng trong tác vụ Multi-Hop (theo Bảng 3), cấu hình đầy đủ của A-MEM đạt $\text{F1} = 27.02$ và $\text{BLEU-1} = 20.09$, trong khi phiên bản loại bỏ hoàn toàn (w/o LG & ME) chỉ đạt $\text{F1} = 9.65$ và $\text{BLEU-1} = 7.09$.
- Khi phân tích biến thể chỉ giữ lại mô-đun LG (w/o ME), kết quả trung bình vẫn cao hơn rõ rệt so với phương án loại bỏ cả hai thành phần, khẳng định việc tạo dựng mạng lưới liên kết giữa các bộ nhớ là nền tảng cốt lõi cho khả năng truy xuất chính xác.

## Liên quan
- [[A-MEM (Agentic Memory) — Bảng số liệu (nguồn)]]
- [[ReadAgent]]
- [[Vòng designer tiến hoá skill từ ca khó]]
- [[Bộ nhớ ưu tiên episode thô (gated consolidation)]]
- [[ARC-AGI Stream]]
- [[Memcached]]
- [[Mem0]]
- [[Ứng dụng Thực tế của Biên dịch Ngữ cảnh Tiềm ẩn]]
- [[samflipppy (.brain folder)]]
- [[Kiến trúc — Trí nhớ hội thoại (chọn hướng SOTA)]]

## Cập nhật [2026-12-06]

Cơ chế quản lý bộ nhớ dạng tác tử dựa trên việc tạo lập các ghi chú có cấu trúc do mô hình ngôn ngữ lớn sinh ra, cho phép truy xuất ngữ nghĩa, liên kết thông tin và cập nhật động theo thời gian.

A-Mem tổ chức tri thức bằng cách khởi tạo các ghi chú (notes) chứa những thuộc tính có cấu trúc được tạo sinh bởi [[Large Language Model]] (LLM), bao gồm:
* Từ khóa (keywords)
* Mô tả ngữ cảnh (contextual descriptions)
* Thẻ (tags)

Để quản lý và kết nối tri thức, A-Mem sử dụng các nhúng ngữ nghĩa (semantic embeddings) nhằm:
* Truy xuất các ghi chú có liên quan trong cơ sở dữ liệu.
* Thiết lập các liên kết giữa các ghi chú dựa trên độ tương đồng (similarity) và các thuộc tính chung.

Khi tiếp nhận các ký ức mới có liên quan, A-Mem thực hiện việc cập nhật động (dynamic updating) đối với các ghi chú sẵn có:
* Tinh chỉnh thông tin ngữ cảnh của ghi chú.
* Điều chỉnh và hoàn thiện các thuộc tính tương ứng của chúng.

## Cập nhật [2026-12-06]

Hệ thống bộ nhớ agentic cho [[Large Language Model|LLM]] [[AI Agent|agents]], cho phép tự động sinh mô tả ngữ cảnh, thiết lập liên kết động và tiến hóa trí nhớ dựa trên trải nghiệm mới.

Trong A-Mem, tập hợp bộ nhớ được ký hiệu là $\mathcal{M}=\{m_{1},m_{2},...,m_{N}\}$. Mỗi ghi chú bộ nhớ toàn diện $m_{i}$ bao gồm nhiều thuộc tính cấu trúc, mô tả ngữ cảnh, từ khóa, thẻ và vector embedding dùng cho so sánh tương đồng, được biểu diễn dưới dạng:

\[
m_{i}=\{c_{i},t_{i},K_{i},G_{i},X_{i},e_{i},L_{i}\}
\]

Khi tiếp nhận nội dung và dấu thời gian $(c_{i}, t_{i})$, các thành phần ngữ nghĩa $K_{i}, G_{i}, X_{i}$ được sinh ra bởi LLM theo công thức:

\[
K_{i},G_{i},X_{i}\leftarrow\text{LLM}(c_{i}\;\|t_{i}\;\|P_{s1})
\]

Sau đó, vector nhúng mật độ (*dense embedding*) $e_{i}$ của ghi chú được tính bằng bộ mã hóa văn bản $f_{\text{enc}}$ trên chuỗi ghép nối các thành phần:

\[
e_{i}=f_{\text{enc}}[\;\text{concat}(c_{i},K_{i},G_{i},X_{i})\;]
\]

Khi có ghi chú mới $m_{n}$, độ tương đồng giữa $m_{n}$ và một ghi chú lịch sử $m_{j}$ được tính bằng [[Cosine similarity|độ tương đồng cosine]] giữa hai vector embedding:

\[
s_{n,j}=\frac{e_{n}\cdot e_{j}}{|e_{n}||e_{j}|}
\]

Từ các điểm tương đồng này, hệ thống sử dụng cơ chế truy xuất top-$k$ có chọn lọc để xác định tập hợp $k$ ghi chú gần nhất $\mathcal{M}_{\text{near}}^{n}$ nhằm thúc đẩy tiến hóa bộ nhớ động (*dynamic memory evolution*) và tổ chức bộ nhớ có cấu trúc:

\[
\mathcal{M}_{\text{near}}^{n}=\{m_{j}\;|\;\text{rank}(s_{n,j})\leq k,\;m_{j}\in\mathcal{M}\}
\]

Tập hợp liên kết của ghi chú mới $m_{n}$ được cập nhật thông qua LLM dựa trên ghi chú mới và tập láng giềng gần nhất:

\[
L_{i}\leftarrow\text{LLM}(m_{n}\;\|\mathcal{M}_{\text{near}}^{n}\;\|P_{s2})
\]

Tiếp theo, quá trình tiến hóa bộ nhớ (ME) cập nhật ngữ cảnh, từ khóa và thẻ cho từng ký ức $m_{j}$ thuộc tập láng giềng $\mathcal{M}_{\text{near}}^{n}$ theo công thức:

\[
m_{j}^{*}\leftarrow\text{LLM}(m_{n}\;\|\mathcal{M}_{\text{near}}^{n}\setminus m_{j}\;\|m_{j}\;\|P_{s3})
\]

Ký ức sau khi tiến hóa $m_{j}^{*}$ sẽ thay thế trực tiếp ký ức gốc $m_{j}$ trong tập bộ nhớ $\mathcal{M}$.

Đối với một câu truy vấn $q$, biểu diễn vector dày đặc $e_{q}$ được tính bằng bộ mã hóa văn bản:

\[
e_{q}=f_{\text{enc}}(q)
\]

Điểm tương đồng giữa vector truy vấn $e_{q}$ và mỗi ghi chú ký ức $m_{i} \in \mathcal{M}$ được xác định bằng độ tương đồng cosine:

\[
s_{q,i}=\frac{e_{q}\cdot e_{i}}{|e_{q}||e_{i}|}
\]

\[
\mathcal{M}_{\text{retrieved}}=\{m_{i}|\text{rank}(s_{q,i})\leq k,m_{i}\in\mathcal{M}\}
\]

Trong triển khai thực nghiệm, A-Mem sử dụng mô hình `all-minilm-l6-v2` để tạo nhúng văn bản và lấy mặc định $k=10$ ký ức liên quan nhất.

### Thiết lập đánh giá và phạm vi mô hình

A-Mem được đánh giá thực nghiệm trên bộ dữ liệu hội thoại dài hạn [[LoCoMo]], so sánh với các phương pháp cơ sở tiên tiến (như [[LoCoMo]], [[MemGPT]], [[MemoryBank]] và [[ReadAgent]]) trên 6 mô hình nền tảng và 6 chỉ số đánh giá, bao gồm [[F1 Score|F1]], [[BLEU|BLEU-1]], cùng bốn chỉ số đánh giá toàn diện là ROUGE-2 (RGE-2), ROUGE-L (RGE-L), [[METEOR]] và [[Sentence-BERT|SBERT]]. Các mô hình nền tảng tham gia thử nghiệm gồm:
- Nhóm GPT: **GPT-4o-mini**, **GPT-4o**
- Nhóm Qwen2.5: **Qwen2.5-1.5b**, **Qwen2.5-3b**, **Qwen2.5-15b**
- Nhóm Llama 3.2: **Llama3.2-1b** (Llama 3.2 1B), **Llama3.2-3b**
- Các mô hình khác: **DeepSeek-R1-32B**, **Claude 3.0 Haiku**, **Claude 3.5 Haiku**

Nhìn chung, qua đánh giá trên 6 mô hình nền tảng, A-Mem đạt hiệu năng vượt trội so với các phương pháp cơ sở tiên tiến trong các nhiệm vụ hội thoại dài hạn:
- **Trên các mô hình không phải GPT** (bao gồm **Qwen2.5** và **Llama 3.2**): A-Mem luôn vượt trội nhất quán mọi phương pháp baseline trên tập dữ liệu [[LoCoMo]] ở tất cả các chỉ số đánh giá. Riêng ở hạng mục Multi-Hop với mô hình **Qwen2.5-15b**, A-Mem đạt điểm ROUGE-L là **27.23**, vượt trội gần gấp sáu lần so với **4.68** của [[LoCoMo]] và **2.81** của [[ReadAgent]], đồng thời duy trì ưu thế tương tự trên các chỉ số METEOR và SBERT.
- **Trên các mô hình nền tảng GPT**: Trong khi [[LoCoMo]] và [[MemGPT]] thể hiện tốt ở các tác vụ Open Domain và Adversarial, A-Mem cho thấy sự vượt trội rõ rệt ở các tác vụ suy luận Multi-Hop. Với **GPT-4o-mini** trên tác vụ Multi-Hop (theo phần tổng hợp kết quả), A-Mem đạt điểm ROUGE-L **44.27** (hơn gấp đôi mức **18.09** của LoComo), điểm METEOR **23.43** (so với **7.61** của LoComo) và điểm SBERT **70.49** (so với **52.30** của LoComo).

Bảng dưới đây tổng hợp các giá trị RGE-2, RGE-L, METEOR và SBERT của A-Mem trên **GPT-4o-mini** và **GPT-4o** qua năm hạng mục nhiệm vụ (lưu ý: ở GPT-4o hạng mục Temporal, dữ liệu trích xuất từ nguồn bị ngắt sau chỉ số RGE-2 và METEOR nên RGE-L và SBERT không được ghi nhận):

| Mô hình nền tảng | Nhiệm vụ | RGE-2 | RGE-L | METEOR | SBERT |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **GPT-4o-mini** | Multi Hop | 10.61 | 25.86 | 16.36 | 49.46 |
| **GPT-4o-mini** | Temporal | 21.39 | 44.27 | 23.43 | 70.49 |
| **GPT-4o-mini** | Open Domain | — | — | 8.36 | 38.48 |
| **GPT-4o-mini** | Single Hop | — | — | 42.32 | 59.38 |
| **GPT-4o-mini** | Adversial | — | — | 45.64 | 53.26 |
| **GPT-4o** | Multi Hop | 12.76 | 31.71 | 17.53 | 55.96 |
| **GPT-4o** | Temporal | 9.82 | — | 13.10 | — |

### Bảng kết quả so sánh 10 cột (A-Mem và Claude 3.5 Haiku)

Trong một bảng kết quả so sánh khác từ nguồn (phần đoạn trích không kèm tiêu đề cột), A-Mem và biến thể trên **Claude 3.5 Haiku** ghi nhận các giá trị lần lượt qua 10 cột như sau:

| Biến thể | Cột 1 | Cột 2 | Cột 3 | Cột 4 | Cột 5 | Cột 6 | Cột 7 | Cột 8 | Cột 9 | Cột 10 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **A-Mem** | 19.28 | 14.69 | 16.65 | 12.23 | 11.85 | 9.61 | 34.72 | 30.05 | 35.99 | 34.87 |
| **A-Mem (Claude 3.5 Haiku)** | 29.70 | 23.19 | 31.54 | 27.53 | 11.42 | 9.47 | 42.60 | 37.41 | 13.65 | 12.71 |

| Biến thể | Multi-Hop F1 | Multi-Hop BLEU-1 | Temporal F1 | Temporal BLEU-1 | Open Domain F1 | Open Domain BLEU-1 | Single Hop F1 | Single Hop BLEU-1 | Adversial F1 | Adversial BLEU-1 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **w/o LG & ME** | 9.65 | 7.09 | 24.55 | 19.48 | 7.77 | 6.70 | 13.28 | 10.30 | 15.32 | 18.02 |
| **w/o ME** | 21.35 | 15.13 | 31.24 | 27.31 | 10.13 | 10.85 | 39.17 | 34.70 | 44.16 | 45.33 |
| **A-Mem (đầy đủ)** | 27.02 | 20.09 | 45.85 | 36.67 | 12.14 | 12.00 | 44.65 | 37.06 | 50.03 | 49.47 |

Kết quả cho thấy mô hình đầy đủ **A-Mem** đạt hiệu năng tốt nhất một cách nhất quán trên tất cả các danh mục đánh giá, đặc biệt có kết quả mạnh mẽ trong các nhiệm vụ suy luận phức tạp. Khi có LG (`w/o ME` so với `w/o LG & ME`), hiệu năng tăng mạnh ở mọi hạng mục, khẳng định LG là nền tảng tổ chức bộ nhớ; việc bổ sung ME ở phiên bản đầy đủ tiếp tục nâng cao điểm số toàn diện nhờ khả năng tinh chỉnh cấu trúc bộ nhớ.

## Độ nhạy Siêu tham số k và Trực quan hóa t-SNE

### Lựa chọn siêu tham số truy xuất $k$

Siêu tham số truy xuất bộ nhớ $k$ điều khiển số lượng bộ nhớ liên quan được truy xuất cho mỗi tương tác. Trên mô hình nền tảng **GPT-4o-mini**, việc tăng $k$ từ $10$ đến $50$ nhìn chung giúp cải thiện hiệu năng, nhưng mức cải thiện dần san bằng và giảm nhẹ ở các giá trị cao hơn trong các nhiệm vụ **Multi Hop** và **Open Domain**. Đối với các mô hình đã đạt hiệu năng state-of-the-art (SOTA) ngay tại $k=10$, hệ thống giữ nguyên giá trị $k=10$ mà không tinh chỉnh thêm.

Bảng dưới đây tổng hợp lựa chọn giá trị $k$ cho bộ truy xuất trong **Table 8** trên sáu mô hình:

| Mô hình (Table 8) | Multi Hop | Temporal | Open Domain | Single Hop | Adversial |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **GPT-4o-mini** | $k=40$ | $k=40$ | $k=50$ | $k=50$ | $k=40$ |
| **GPT-4o** | $k=40$ | $k=40$ | $k=50$ | $k=50$ | $k=40$ |
| **Qwen2.5-1.5b** | $k=10$ | $k=10$ | $k=10$ | $k=10$ | $k=10$ |
| **Qwen2.5-3b** | $k=10$ | $k=10$ | $k=50$ | $k=10$ | $k=10$ |
| **Llama3.2-1b** | $k=10$ | $k=10$ | $k=10$ | $k=10$ | $k=10$ |
| **Llama3.2-3b** | $k=10$ | $k=20$ | $k=10$ | $k=10$ | $k=10$ |

## Khả năng Mở rộng, Hiệu quả Tính toán và Mã nguồn

### Khả năng mở rộng theo kích thước bộ nhớ

Cả ba hệ thống **A-Mem**, [[MemoryBank]] và [[ReadAgent]] đều thể hiện mức mở rộng dung lượng bộ nhớ tuyến tính $O(N)$ theo độ phức tạp không gian. Khi mở rộng kích thước bộ nhớ từ 1,000 lên 1,000,000 mục, thời gian truy xuất của A-Mem chỉ tăng từ $0.31\ \mu\text{s}$ lên $3.70\ \mu\text{s}$:

| Kích thước bộ nhớ ($N$) | Dung lượng bộ nhớ sử dụng | Thời gian truy xuất |
| :---: | :---: | :---: |
| **1,000** | 1.46 MB | $0.31 \pm 0.30\ \mu\text{s}$ |
| **10,000** | 14.65 MB | $0.38 \pm 0.25\ \mu\text{s}$ |
| **100,000** | 146.48 MB | $1.40 \pm 0.49\ \mu\text{s}$ |
| **1,000,000** | 1464.84 MB | $3.70 \pm 0.74\ \mu\text{s}$ |

- **Hiệu quả token:** Mỗi thao tác bộ nhớ của A-Mem tiêu tốn khoảng **1,200 token** (dao động trong khoảng **1,200–2,500 token** trong toàn bộ đánh giá), giảm **85–93%** lượng token so với các phương pháp baseline như [[LoCoMo]] và [[MemGPT]] vốn cần tới **16,900 token**.
- **Chi phí vận hành:** Chi phí cho mỗi thao tác bộ nhớ của A-Mem ở mức **dưới $0.0003** khi sử dụng dịch vụ API thương mại.
- **Thời gian xử lý trung bình:** Đạt **5.4 giây** với **GPT-4o-mini** và **1.1 giây** với **Llama 3.2 1B** khi chạy trên một GPU duy nhất.
- **Mã nguồn công khai:**
  - Mã nguồn đánh giá hiệu suất: `https://github.com/WujiangXu/A-mem`
  - Mã nguồn hệ thống: `https://github.com/WujiangXu/A-mem-sys`

## Xem thêm

- [[Zettelkasten]]
- [[Agentic RAG]]
- [[Self-Controlled Memory]]
- [[DialSim]]
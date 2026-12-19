---
aliases:
- AgentOnto
- Ontology-Guided LLM Agents for Enterprise Data Analytics
- arXiv 2610.23317
source_count: 1
sources:
- 2026-12-18_arxiv_261023317_AgentOnto_Ontology-Guided_LLM_
status: draft
summary: 'Agent LLM phân tích dữ liệu doanh nghiệp: dựng ontology, dùng nó kiểm kế
  hoạch trước khi chạy SQL, sửa ontology từ phản hồi có kiểm (arXiv 2610.23317)'
tags:
- type/concept
type: concept
updated: '2026-12-18'
---

# AgentOnto (agent phân tích dữ liệu doanh nghiệp dẫn đường bằng ontology)

> 📄 *AgentOnto: Ontology-Guided LLM Agents for Enterprise Data Analytics* · Dayan Pan, Jingyuan Wang (ĐH Beihang) · Bincheng Zuo, Xiaojian Wang, Daogang Zhang (Omaha AIGC, Thượng Hải) · arXiv [2610.23317](https://arxiv.org/abs/2610.23317) (16/10/2026, "under review"; bản PDF ghi KDD 2027, San Jose) · **không phải bài NeurIPS**
> Khái niệm nền: [[Ontology (bản đồ khái niệm cho máy) và các biến thể]]

## Bối cảnh

Dashboard và quy trình cố định không theo kịp nhu cầu phân tích doanh nghiệp ngày càng rộng. Agent LLM (ví dụ hệ BI SiriusBI, CoeusBI) linh hoạt hơn, nhưng muốn đúng thì phải nhận ra **thực thể, quan hệ nghiệp vụ** liên quan và áp đúng vào dữ liệu.

Hai dòng công trình đi trước:
- **Truy cập dữ liệu dựa trên ontology (OBDA)** — SODA (2012), ATHENA (2016, 2020): dùng mô hình khái niệm + ánh xạ để dịch câu hỏi thành thao tác database.
- **Agent LLM phân tích dữ liệu** — lập kế hoạch, gọi tool, nhận phản hồi khi chạy; một số dùng LLM để dựng ontology.

## Ba thách thức bài báo nêu

```
① NGUỒN KHÔNG ĐỒNG NHẤT     DB (cấu trúc dữ liệu) · tài liệu (khái niệm nghiệp vụ) ·
                            bài mẫu (mẫu phân tích) — cách cũ chỉ lo từng nguồn / từng thành phần
② GẮN ONTOLOGY CHƯA ĐỦ     đưa ontology cho agent ≠ agent làm đúng; độ phủ cao vẫn có thể
                            ra kết quả sai hoặc chạy câu không nên chạy → LỖI NGỮ NGHĨA ÂM THẦM
③ ONTOLOGY TĨNH            tri thức doanh nghiệp đổi theo thời gian; công cụ sửa ontology cũ
                            không kiểm hệ quả lên các phân tích sau
```

Bằng chứng: trên 2 workload công khai (bán lẻ, bảo hiểm), tác vụ kết hợp nhiều phép phân tích, và workload bán lẻ cần **46 khái niệm nghiệp vụ không có trong schema database**.

**Lỗi ngữ nghĩa âm thầm** (silent semantic error): truy vấn chạy thành công nhưng kết quả mang **ý nghĩa nghiệp vụ sai**.

## Ontology: $O_t = (E_t, M_t, G_t)$

| Thành phần | Chứa gì |
|---|---|
| $E_t$ — thực thể & quan hệ | thực thể nghiệp vụ, thuộc tính và giá trị, quan hệ |
| $M_t$ — định nghĩa metric | ý nghĩa nghiệp vụ, cách tính, điều kiện dùng |
| $G_t$ — ánh xạ database | nối thực thể, thuộc tính, quan hệ, metric vào bảng, cột, đường join |

Mỗi mục $x$ ghi nguồn chứng cứ $\mathcal{S}(x)$ (bằng chứng và vị trí) và trạng thái xác nhận $c(x)$.

## Phương pháp (công thức)

**① Dựng:** $O_0=\operatorname{Construct}(\mathsf{DB},\mathsf{Docs},\mathsf{Examples})$ — dựng ba thành phần **cùng lúc**, khớp các mô tả cùng một tri thức giữa các nguồn (khái niệm trong tài liệu ↔ cách dùng trong bài mẫu ↔ bảng/cột trong DB). Một bước model riêng kiểm từng mục theo chứng cứ.

**② Phân tích có dẫn đường:**
$$(\mathsf{action}_i,\mathsf{plan}_i,\mathsf{result}_i)=\operatorname{Analyze}(\mathsf{req}_i,O_t,\mathsf{DB})$$
- $\mathsf{action}_i \in$ {chạy, hỏi lại, báo không hỗ trợ}.
- Kiểm kế hoạch: $\mathsf{valid}_i=\operatorname{Check}(\mathsf{plan}_i;E_t,M_t,G_t)$ — dùng đúng thực thể/quan hệ đã định nghĩa, theo đúng yêu cầu metric, có đủ ánh xạ DB.
- Chỉ kế hoạch hợp lệ mới được $\mathsf{query}_i=\operatorname{Compile}(\mathsf{plan}_i;G_t)$ rồi $\mathsf{result}_i=\operatorname{Execute}(\mathsf{query}_i;\mathsf{DB})$.

**③ Cập nhật:** $O_{t+1}=\operatorname{Update}(O_t,\mathsf{Feedback}_t,\mathsf{Checks}_t,\mathsf{DB})$ với $\mathsf{Checks}_t=\mathsf{Checks}_t^{\mathrm{corr}}\cup\mathsf{Checks}_t^{\mathrm{ret}}$:
- *correction check*: hành vi **phải đổi** sau khi sửa;
- *retention check*: hành vi **phải giữ nguyên**.
- Ontology đề xuất $\widetilde{O}_{t+1}$ chỉ được nhận nếu qua cả hai; ngược lại giữ $O_t$.

**④ Chuẩn bị lặp:** $O_r=\operatorname{Update}(O_{r-1},\mathsf{Feedback}_r,\mathsf{Checks}_r,\mathsf{DB}),\ r=1..R$ — agent tự sinh $B$ bài phân tích mỗi vòng để lộ chỗ thiếu/sai **trước** khi có người dùng thật (bài dùng $R=2$, $B=4$).

```
DB + Docs + Examples ─► ① Construct ─► O₀ ─► ④ Chuẩn bị (R vòng) ─► O_R
                                                                    │
câu hỏi ──► ② Analyze ── Check ── đạt ──► Compile ► Execute ► kết quả
                │          └─ không đạt ──► không chạy
                └─ thiếu tin / không hỗ trợ ──► hỏi lại / báo rõ
phản hồi đã xác nhận ──► ③ Update (corr + ret) ──► O_{t+1} hoặc giữ O_t
```

## Thí nghiệm

**Dữ liệu:** World Development Indicators (WDI, dữ liệu phát triển theo quốc gia/vùng qua các năm) và EPA Air Quality System (AQS, đo ozone, PM2.5 tại trạm quan trắc). Mỗi miền có DB + tài liệu nghiệp vụ + bài mẫu. 606 câu hỏi (282 WDI, 324 AQS), 44 sự kiện phản hồi, 174 câu hỏi sau cập nhật.
**Model:** gpt-5.6-terra cho mọi bước sinh; gpt-5.6-sol riêng cho dựng đáp án chuẩn và kiểm duyệt độc lập. Baseline chạy bản phát hành với model thay bằng model của AgentOnto.

**RQ1 — tổng thể (độ chính xác phân tích: quyết định đúng VÀ kết quả đúng):**

| Phương pháp | WDI | AQS | TB |
|---|---|---|---|
| DIN-SQL | 44,3% (125) | 65,7% (213) | 55,0% |
| ReFoRCE-v8 | 43,3% (122) | 63,3% (205) | 53,3% |
| MAC-SQL | 44,3% (125) | 43,8% (142) | 44,1% |
| Vanna (agent dùng tool DB) | 46,5% (131) | 40,4% (131) | 43,4% |
| **AgentOnto** | **79,1% (223)** | **96,0% (311)** | **87,5%** |

Hơn baseline mạnh nhất mỗi miền 32,6 và 30,3 điểm.

**RQ2 — dựng ontology:** F1 nội dung 93,6% / 76,7%; độ đúng nối database 84,3% / 69,0%. So với LLM 1 prompt: lợi lớn nhất ở F1 nội dung và nối DB; độ chính xác phân tích chỉ hơn 2,1 / 1,9 điểm.

**RQ3 — phân tích với ontology cố định:** chính xác 93,6% / 98,1%, TB 95,9%; **lỗi ngữ nghĩa âm thầm TB 5,5%**, so với **50,9%** khi chỉ dùng ontology làm ngữ cảnh model; độ phủ câu trả lời 75,7% (tác giả lập luận độ phủ thấp hơn là đúng vì có câu không nên chạy).

**RQ4 — cập nhật (22 phản hồi AQS):** 100% ở cập nhật, sửa lỗi, giữ hành vi cũ, tổng quát hoá. Context-Only giữ hành vi cũ 89,3%; Memory/Reflection 86,2%; Static chỉ sửa được 3,4%.

**Triển khai thật** (sản xuất hàng tiêu dùng, 1 tuần): 15 tài khoản khách, 144 phiên, 918 thao tác dữ liệu. Độ phủ kết quả gộp 84% (453/541) khi thử trước → 100% (106/106) với người dùng thật. Độ trễ thường 30–60 s (P90: 46 s). Bộ bài kiểm có kiểm soát: 15/19 → 20/24 (thêm bài xu hướng) → 24/24 sau một lần cập nhật. Thêm dòng sản phẩm thứ hai trong chưa tới 1 ngày. Triển khai ở giáo dục đại học và giao thông được mô tả nhưng không có số.

## Hạn chế
- Không có mục hạn chế riêng.
- Chỉ 2 nguồn dữ liệu công khai; phần cập nhật chỉ 22 phản hồi, đều từ AQS.
- Nối vào database còn yếu (69,0% trên AQS).
- Cùng họ model [[Radar — Kiểm toán độc lập cơ chế truy vấn web trên API của các LLM lớn|GPT-5.6]] vừa sinh, vừa dựng đáp án chuẩn, vừa kiểm duyệt → nguy cơ thiên lệch, bài không bàn.
- Baseline phụ thuộc cách thay model.
- [[OntologyBench (benchmark dựng, dùng và sửa ontology cho dữ liệu doanh nghiệp)]] chỉ ra AgentOnto **giả định đã có ontology chính xác**.

## Liên quan
- [[UniDataAgent (agent câu hỏi ra báo cáo dựa trên ontology, China Unicom)]] — cùng hướng, đi tới báo cáo hoàn chỉnh.
- [[ISTO và SEELE (agent vận hành thiết bị công nghiệp dẫn đường bằng ontology)]] — trích AgentOnto là công trình liên quan.
- [[OntoSkills (biên dịch skill của agent thành ontology OWL 2)]] — ontology cho kỹ năng agent thay vì dữ liệu.
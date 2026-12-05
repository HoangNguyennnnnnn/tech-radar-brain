---
type: concept
tags:
- type/concept
sources:
- 2026-11-30_arxiv_260202007_Beyond_RAG_for_Agent_Memory_Re
updated: '2026-12-05'
status: draft
source_count: 1
aliases:
- Decoupling before aggregation
- Memory components (xMemory)
- Retroactive restructuring
summary: 'Nguyên tắc tổ chức bộ nhớ agent của xMemory: tách fact/cập nhật/chi tiết
  phân biệt khỏi lịch sử giống nhau trước, rồi mới gộp thành nhóm sửa lại được để
  truy hồi.'
---

# Decoupling before aggregation (tách bằng chứng trước, gộp nhóm sau)

Bộ nhớ agent khác một kho tài liệu lớn, không đồng nhất: nó là **một dòng tương tác có giới hạn và mạch lạc**, trong đó nhiều đoạn **tương quan cao hoặc gần trùng**. Vì vậy truy hồi top-$k$ phẳng theo độ tương đồng hay trả ngữ cảnh **dư thừa**, còn phân tầng dựa trên **tóm tắt** lại **làm mờ chi tiết nhỏ** phân biệt ứng viên này với ứng viên khác. [[xMemory]] (NeurIPS 2026) đề xuất nguyên tắc **decoupling before aggregation**: trước hết **tách** fact tái dùng được, cập nhật, và chi tiết phân biệt ra khỏi các đoạn lịch sử giống nhau; **chỉ sau đó** mới tổ chức chúng để truy hồi hiệu quả [xMemory, arXiv 2602.02007](https://arxiv.org/abs/2602.02007).

## Phân tầng bốn mức

1. **Message** — tin nhắn gốc $H=\{m_{1},\dots,m_{T}\}$.
2. **Segment** — đoạn liền mạch, mỗi đoạn là một **sự kiện cục bộ** (bằng chứng quyết định thường trải qua vài lượt kề nhau chứ không nằm trong một tin). Cắt tăng dần theo tính liên tục ngữ nghĩa: cùng chủ đề, liên tục thời gian, chuyển ý tường minh.
3. **Memory component** — **bước tách (decoupling)**: rút từ mỗi segment một hoặc nhiều component, mỗi cái là một **fact, ràng buộc, thuộc tính, quan hệ, hoặc cập nhật trạng thái** tái dùng được; giữ **liên kết ngược về segment nguồn** để khôi phục ngữ cảnh nguyên vẹn khi cần.
4. **Group** — **bước gộp (aggregation)**: gom các component liên quan thành nhóm làm đơn vị truy cập cấp cao. Gộp trên **đơn vị bằng chứng đã xác định**, không trên đoạn thô hay bản tóm tắt.

## Mục tiêu gộp nhóm: thưa × trung thành ngữ nghĩa

Nhóm quá rộng → truy hồi kém phân biệt, dư thừa; quá vụn → bằng chứng liên quan rải rác, câu hỏi nhiều fact bị phủ kém. Với phân hoạch $\mathcal{P}=\{C_{k}\}_{k=1}^{K}$ của $N$ component thành $K$ nhóm, $n_{k}=|C_{k}|$:

$$f(\mathcal{P})=\mathrm{SparsityScore}(\mathcal{P})+\mathrm{SemScore}(\mathcal{P}),\qquad \mathrm{SparsityScore}(\mathcal{P})=\frac{N^{2}}{K\sum_{k=1}^{K}n_{k}^{2}}$$

$$\mathrm{SemScore}(\mathcal{P})=\frac{1}{K}\sum_{k=1}^{K}\left(\frac{1}{n_{k}}\sum_{i\in C_{k}}\cos(\mathbf{x}_{i},\boldsymbol{\mu}_{k})\right)\cdot g(s_{k}),\qquad g(s_{k})=\exp\left(-\frac{(s_{k}-\bar{s})^{2}}{2\sigma^{2}}\right)$$

với $s_{k}=\max_{j\neq k}\cos(\boldsymbol{\mu}_{k},\boldsymbol{\mu}_{j})$, $\bar{s}=\mathrm{median}(\{s_{k}\})$, $\sigma=\mathrm{median}(\{|s_{k}-\bar{s}|\})+\varepsilon$. Thành phần thưa ưu tiên nhóm **cân bằng** (nghịch đảo chi phí quét trong nhóm kỳ vọng). Hàm chuông $g$ tác động lên **hình học giữa các nhóm**: tâm gần trùng nhau (trên trung vị) đưa dư thừa trở lại; tâm cô lập (dưới trung vị) thành "đảo ngữ nghĩa" bị bỏ khỏi bước mở rộng kNN.

**Kích thước nhóm:** dựa trên một cận dưới kiểu Fano (lỗi định tuyến tăng theo số ứng viên khi thông tin phân biệt có hạn), chọn trần **12** component/nhóm — tốt nhất thực nghiệm ([[BLEU]] **34.48**, F1 **43.98**, trung bình **4.48** component/nhóm).

## Duy trì động và tái cấu trúc hồi tố

Component mới gắn vào nhóm gần nhất $k^{\star}=\arg\max_{k}\cos(\mathbf{x},\boldsymbol{\mu}_{k})$ nếu độ tương đồng vượt ngưỡng, không thì tạo nhóm mới. Nhóm quá lớn hay rời rạc được xét **tách**, nhóm nhỏ hay cô lập được xét **gộp** — chọn thao tác tăng $f(\mathcal{P})$ nhiều nhất. Có giữ liên kết kNN giữa các nhóm.

Thao tác tách/gộp về sau **gán lại nhóm cho component cũ**. Đo bằng tỉ lệ gán lại: đóng băng tách/gộp → **0%** gán lại, F1 trung bình **38.59**; hệ đầy đủ gán lại **44.91%** và đạt F1 **43.98** ([[LoCoMo]], Qwen3-8B). Tách giúp **sửa** nhóm quá rộng, gộp giữ chỉ mục cấp cao không vụn — **khả năng sửa lại** là tính chất hữu ích chứ không chỉ chi tiết cài đặt.

> [!note] Đối chiếu với Second Brain (không từ nguồn)
> Wiki của hệ này đã theo tinh thần "tách trước": một nguồn dài phải chẻ thành **nhiều trang khái niệm, mỗi ý ở đúng một trang** (`wiki_save` từ chối trang chép trùng ≥3 câu), giữ `sources:` trỏ ngược nguồn thô; trang MOC/bản đồ đóng vai "group". Khác biệt: nhóm ở đây do người/LLM đặt tay, không tối ưu theo một mục tiêu thưa–ngữ nghĩa và không tự tách/gộp hồi tố.

## Liên quan
- [[MemSkill]]
- [[Thoái hoá bộ nhớ khi LLM gộp liên tục]]
- [[Bộ nhớ ưu tiên episode thô (gated consolidation)]]
- [[xMemory]]
- [[Mở rộng ngữ cảnh theo mức giảm bất định (truy hồi 2 giai đoạn)]]
- [[A-MEM (Agentic Memory)]]
- [[Pattern Separation (Memory)]]
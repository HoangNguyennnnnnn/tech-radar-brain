---
type: concept
tags:
- type/concept
sources:
- 2026-09-19_arxiv_221017323_GPTQ_Accurate_Post-Training_Qu
updated: '2026-12-06'
status: draft
source_count: 1
aliases: ["Layer-wise quantization (en); Lượng tử hoá lớp", "Lượng tử hóa theo lớp (vi)"]
summary: "Khái niệm Layer-wise quantization (lượng tử hoá lớp) tối ưu hoá hàm mục tiêu argmin_{\\mathbf{\\widehat{W}}}||\\mathbf{W}\\mathbf{X}-\\mathbf{\\widehat{W}}\\mathbf{X}||_{2}^{2}."
---

# Layer-wise quantization

- **Type:** concept
- **Role:** sub
- **Aliases:** Layer-wise quantization (en); Lượng tử hoá lớp, Lượng tử hóa theo lớp (vi)
- **Summary:** Khái niệm **Layer-wise quantization** (lượng tử hoá lớp) với mục tiêu tối ưu hoá $\text{argmin}_{\mathbf{\widehat{W}}}\,||\mathbf{W}\mathbf{X}-\mathbf{\widehat{W}}\mathbf{X}||_{2}^{2}$.

## Mục tiêu lượng tử hoá lớp

**Layer-wise quantization** (lượng tử hoá lớp) được xác định thông qua mục tiêu lượng tử hoá lớp nhằm tìm $\mathbf{\widehat{W}}$ sao cho giá trị $||\mathbf{W}\mathbf{X}-\mathbf{\widehat{W}}\mathbf{X}||_{2}^{2}$ đạt cực tiểu. Cụ thể, công thức mục tiêu lượng tử hoá lớp được biểu diễn như sau:

\[\text{argmin}_{\mathbf{\widehat{W}}}\,||\mathbf{W}\mathbf{X}-\mathbf{\widehat{W}}\mathbf{X}||_{2}^{2}\]

Biểu thức $\text{argmin}_{\mathbf{\widehat{W}}}\,||\mathbf{W}\mathbf{X}-\mathbf{\widehat{W}}\mathbf{X}||_{2}^{2}$ là hàm mục tiêu cốt lõi gắn với thực thể **Layer-wise quantization** trên các đối tượng $\mathbf{W}$, $\mathbf{X}$ và $\mathbf{\widehat{W}}$.

## Liên kết cùng chủ đề

- [[GPTQ]]
- [[GPTQ — Bảng số liệu (nguồn)]]
- [[Optimal Brain Quantization (OBQ)|OBQ (Optimal Brain Quantization)]]
- [[Post-Training Quantization|Post-training quantization]]
- [[ZeroQuant]]
- [[RTN (Round-to-Nearest)]]
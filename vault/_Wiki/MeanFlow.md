---
source_count: 1
sources:
- '[[2026-07-24_ImprovedMeanFlow|2026-07-24 ImprovedMeanFlow]]'
status: evergreen
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Định nghĩa vận tốc trung bình trong mô hình dòng chảy, nền tảng cho kỹ thuật lấy mẫu fast-forward (1-NFE) trong Flow Matching."
aliases: []
---

# MeanFlow

> **Tóm tắt:** Định nghĩa và tham số hóa **vận tốc trung bình** $u(z_t,r,t)$ giữa hai mốc thời gian trong mô hình dòng chảy — nền tảng cho lấy mẫu *fast-forward* (1-NFE). Phiên bản gốc có loss không giảm và phương sai cao; cải tiến tại [[Improved MeanFlow (iMF)]].

## Định nghĩa

[[Flow Matching]] học vận tốc tức thời $v_\theta(z_t,t)$ với lịch tuyến $z_t=(1-t)x+te$ và $v$-loss $\mathbb{E}\|v_\theta-(e-x)\|^2$.

**MeanFlow** mở rộng: vận tốc trung bình giữa $r$ và $t$:

\[
u(z_t,r,t)=\frac{1}{t-r}\int_r^t v(z_\tau)\,\mathrm{d}\tau
\]

Đẳng thức MeanFlow:

\[
u(z_t)=v(z_t)-(t-r)\frac{\mathrm{d}}{\mathrm{d}t}u(z_t),\quad
\frac{\mathrm{d}}{\mathrm{d}t}u(z_t)=\mathrm{JVP}(u;v)
\]

Target gốc: $u_{\mathrm{tgt}}=(e-x)-(t-r)\,\mathrm{JVP}(u_\theta;\,e-x)$. Tái tham số hóa $V_\theta=u_\theta+(t-r)\,\mathrm{JVP}_{sg}(u_\theta;\,e-x)$.

## Lấy mẫu một bước

Với $(r,t)=(0,1)$: $z_0=z_1-u_\theta(z_1)$ — **1-NFE**.

## Hạn chế & cải tiến

- Loss gốc **không giảm dần**, **phương sai cao**; phụ thuộc dự đoán mạng qua JVP.
- CFG **cố định** lúc huấn luyện.
- MF-B/2 baseline: FID **6.17** (1-NFE); MF-XL/2: **3.43** (boundary condition → 2.99).
- Ablation MF-B/2: **240 epoch** trên ImageNet 256×256.

→ Xem [[Improved MeanFlow (iMF)]] cho tái tham số hóa $v_\theta$, CFG linh hoạt, in-context conditioning (FID XL **1.72**).

## Liên quan
- [[Cấu hình và Siêu tham số Huấn luyện iMF]]

- [[Improved MeanFlow (iMF)]] · [[Flow Matching và Các Biến Thể Tạo Sinh]] · [[Fastforward Generative Models]]
---
source_count: 1
sources:
- '[[2026-07-23_260609877_OnlineWiCER-Streaming|2026-07-23 260609877 OnlineWiCER-Streaming]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Khung biên dịch tri thức trực tuyến mở rộng từ WiCER, quản lý KV Cache và Latent Context Language Models trong môi trường dòng dữ liệu thời gian thực."
aliases: ["WiCER Streaming Framework"]
---

# Online WiCER framework

Khung biên dịch tri thức trực tuyến mở rộng từ [[WiCER]] (Wiki-memory Compile, Evaluate, Refine) do Juan M. Huerta (2026) đề xuất nhằm quản lý [[KV Cache]] và [[Latent Context Language Models (LCLMs)]] trong môi trường dòng dữ liệu thời gian thực.

## Cơ chế Tín hiệu Mức độ Quan trọng và Giới hạn Hối hận
Online WiCER framework định nghĩa tín hiệu mức độ quan trọng $\phi_t(k, n)$ để đo lường tầm quan trọng thông tin của tài liệu $n$ đối với thực thể $k$ tại thời điểm $t$ nằm trong khoảng $[0, 1]$ (hoặc $\phi_t \in [0, 1]$). Biên độ hối hận tích lũy của hệ thống được chứng minh thỏa mãn ràng buộc $\mathrm{Regret}(T) \le \mathcal{O}(\sqrt{T \log K} + \mathcal{O}(B_{\mathrm{miss}} \cdot T \cdot \varepsilon))$, trong đó thuật ngữ sai số dự đoán $\varepsilon = \mathbb{E}[|\phi_t - \hat{\phi}_t|]$ là lượng duy nhất phụ thuộc vào từng miền dữ liệu cụ thể, và tỷ lệ hối hận theo thời gian thỏa mãn $\mathrm{Regret}(T)/T \le \mathcal{O}(\sqrt{T \log K}/T) + \mathcal{O}(B_{\mathrm{miss}} \cdot \varepsilon)$. Ràng buộc này đảm bảo tính ổn định khi tích hợp các công cụ [[Agent Shield]] hoặc [[Agentic RAG]].

Bộ nhớ wiki $W_t$ được cấp phát tổng ngân sách token $B$, trong đó một phân đoạn $B_{\mathrm{pin}}$ được dành riêng cho các sự kiện/sự thật được ghim động ([[Fact Pinning]]). Một bản ghim (pin) được định nghĩa dưới dạng bộ tứ $(f, k, t, s)$ gồm sự thật $f$, thực thể $k$, mốc thời gian $t$, và điểm số mức độ quan trọng $s$. Tập truy vấn $Q_t$ tại mỗi bước được phân rã thành truy vấn nền (standing queries) $Q^{\mathrm{bg}}_t$ và truy vấn hướng sự kiện (event-driven queries) $Q^{\mathrm{vol}}_t$.

## Chiến lược Chọn lọc Ghim và Tối ưu hóa Thuật toán
Hệ thống áp dụng chính sách chọn lọc ghim dựa trên trọng số nhân (multiplicative-weights pin selection policy) và quy tắc chọn lọc ghim tham lam (greedy pin selection rule), đạt được xấp xỉ tỷ lệ $(1 - 1/e) \ge 0.632$ so với tập ghim tối ưu có kích thước tối đa $\lfloor B_{\mathrm{pin}} / \bar{f} \rfloor$ dưới ngân sách token $B_{\mathrm{pin}}$. Các nguyên lý này kế thừa từ các phân tích tối ưu hóa tập con submodular của George L. Nemhauser, Laurence A. Wolsey, và Marshall L. Fisher (1978) cũng như lý thuyết tối ưu hóa lồi trực tuyến của Elad Hazan (2016). Về mặt độ phức tạp tính toán tại mỗi bước thời gian $t$, [[Online WiCER]] thực hiện việc trích xuất sự thật trong $\mathcal{O}(|N_t|)$ lần gọi LLM và tính toán điểm số biên (marginal scoring) trong $\mathcal{O}(|N_t| \cdot d)$, với $d$ là chiều ẩn (hidden dimension).

## Liên quan
- [[Streaming Knowledge Compilation]]
- [[BatchWiCER and Academic References]]
- [[WiCER (Wiki-memory Compile, Evaluate, Refine)]]
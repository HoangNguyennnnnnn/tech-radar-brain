---
type: concept
tags:
- type/concept
sources:
- 2026-11-30_arxiv_260512978_Useful_Memories_Become_Faulty_
updated: '2026-12-06'
status: draft
source_count: 1
summary: "Tổng hợp cấu hình thực nghiệm, thông số dataset và phân phối task rollout cho ALFWorld, ScienceWorld, WebShop, AppWorld."
aliases: ["Experimental Settings", "Datasets Table 1"]
---

# Experimental Settings and Datasets (Table 1)

> **Type:** Sub / Technical Reference  
> **Summary:** Tổng hợp các cấu hình thực nghiệm, thông số dataset (Table 1, Table 10, Table 11) và phân phối task rollout cho ALFWorld, ScienceWorld, WebShop, và AppWorld trong nghiên cứu [[Agentic Memory and Consolidation Failure]].  
> **Aliases:** Experimental Settings, Datasets Table 1, Task Rollout Distributions.

## Tổng quan Cấu hình Thực nghiệm (Table 1 Settings)

Nghiên cứu áp dụng các setting cốt lõi trên nhiều môi trường tác vụ khác nhau (tham khảo [[Agentic Memory and Consolidation Failure]]):

- **ALFWorld:** Sử dụng ground truth (GT) expert trajectories với $128$ trajectory mỗi loại trên tổng số $6$ loại ($128$ per type, $6$ types), tương ứng với các hình Figs. 3 , 4.
- **ScienceWorld w. GPT5.4-mini:** Chạy offline task stream với batch size $4$, tương ứng với Fig. 1(a); đồng thời hỗ trợ self-solve task-switch sequence theo Fig. 10.
- **WebShop w. [[GPT-5]].4mini:** Áp dụng AWM cùng đánh giá held-out trên $50$ episode ($50$ -episode held-out eval), tương ứng với Fig. 1(b).
- **AppWorld:** Sử dụng AWM kết hợp với các trajectory lấy từ AgentGym.

---

## Phân tích Biến thể Dataset (Table 10 và Table 11)

Các bảng thực nghiệm chi tiết bao gồm các biến thể tạo sinh dữ liệu và chiến lược lọc (filtering):

| Biến thể Dataset | Generator / Source | Số lượng (Per type / Total) | Session IDs | Chiến lược Lọc / Ghi chú (Filtering / Note) |
| :--- | :--- | :--- | :--- | :--- |
| **Table 10 ($n=64$ golden)** | `gpt-4.1` | Per type: $64$<br>Total: $384$ | — | Chỉ giữ lại thành công (`only success-trajectory kept`) |
| **Table 10 ($n=128$ golden)** | `gpt-4.1` | Per type: $128$<br>Total: $768$ | — | Chỉ giữ lại thành công (`only success-trajectory kept`) |
| **Table 10 ($n=64$ with_failures)** | `gpt-5-nano` | Per type: $64$<br>Total: $384$ | — | Không lọc (`none` - trộn lẫn thành công/thất bại) |
| **Table 11 (golden 128)** | Replay từ AgentGym's | — | $72$ – $6772$ (sparse) | Chỉ giữ score $=1.0$ (`only score = 1.0 kept`); toàn bộ là expert demonstrations |
| **Table 11 (non-golden 128)** | `gpt-5.4-mini` self-rollout | — | $1500$ – $1627$ (contiguous) | Không có (`none`); có $20/128$ đạt score $=1.0$ |

---

## Phân phối Rollout Cases trong ScienceWorld Tasks

Các tác vụ ScienceWorld dùng cho [[Bộ nhớ ưu tiên episode thô (gated consolidation)]] phân bổ số lượng rollout cases như sau:

- `boil`: $28$ cases.
- `change-the-state-of-matter-of`: $28$ cases.
- `chemistry-mix`: $30$ cases.
- `chemistry-mix-paint-tertiary-color`: $34$ cases.
- `freeze`: $28$ cases.
- `grow-fruit`: $40$ cases.
- `grow-plant`: $40$ cases.
- `identify-life-stages-1`: $12$ cases.
- `measure-melting-point-known-substance`: $40$ cases.
- `measure-melting-point-unknown-substance`: $40$ cases.
- `melt`: $27$ cases.
- `power-component-renewable-vs-nonrenewable-energy`: $18$ cases.
- `test-conductivity`: $40$ cases.
- `test-conductivity-of-unknown-substances`: $40$ cases.
- `use-thermometer`: $40$ cases.

**Tổng cộng:** Tổng số lượng rollout cases trong ScienceWorld tasks dùng cho memory consolidation đạt **$485$**.

---

## Tập huấn luyện AppWorld (140-trajectory Dataset)

Tập dữ liệu huấn luyện 140-trajectory của AppWorld được chia thành các phân đoạn:

- **Train segment:** $N = 90$, source split thuộc AppWorld train ($90$ tasks), trajectory backend sử dụng `GPT-4o`.
- **Dev segment:** $N = 50$, source split thuộc AppWorld dev ($57$ tasks), trajectory backend sử dụng `Qwen3.5-27B`.
- **Combined:** Tổng số lượng $N = 140$.

## Liên quan
- [[Iterative Consolidation and Rollout Dynamics]]
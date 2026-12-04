---
type: note
tags: [type/radar, domain/tech, radar-kind/xu-hướng, radar-detail]
updated: 2026-12-04
status: draft
source_count: 6
---

# Kinh tế học và Kỹ thuật Sinh Mã nguồn với AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Kinh tế học và Kỹ thuật Sinh Mã nguồn với AI Agent]] · 6 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Sự phát triển của Coding Agent đang định hình lại toàn bộ ngành kỹ thuật phần mềm:

Về mặt kinh tế và xu hướng, khi chi phí triển khai mã nguồn giảm về gần 0, mã nguồn không còn là nút thắt cổ chai. Điều này khiến mã nguồn mở trở thành hạ tầng cốt lõi. Trong bài toán tìm kiếm chương trình driven bởi LLM, nghiên cứu đánh giá 20 tác vụ chỉ ra rằng việc sử dụng một mô hình mạnh hơn (như Claude hay Codex nâng cấp) mang lại cải thiện vượt trội so với việc áp dụng các thuật toán tiến hóa phức tạp, đồng thời ngân sách tính toán lớn dần chịu hiệu suất giảm dần (diminishing returns).

Về mặt ứng dụng và kiến trúc:
- Một kỹ sư phần cứng đã chia sẻ hành trình viết 300.000 dòng code xây dựng engine vật lý solo thông qua LLM agent, rút gọn pipeline từ 89 bước xuống 15 bước nhờ các mô hình mới.
- PreVision giới thiệu cách tiếp cận World Model cấp sản phẩm: thay vì dự đoán quan sát tức thời (như log lỗi), agent dự đoán liệu mã nguồn có vượt qua toàn bộ hệ thống test kiểm thử chính thức hay không, giúp tăng 10,4 điểm phần trăm tỷ lệ thành công trên SWE-MM.
- Paper2Frame giải quyết bài toán tái hiện nghiên cứu bằng cách phân tích bản đồ các điểm mở rộng (extension points) của một framework sẵn có, sau đó viết code thuật toán từ bài báo trực tiếp vào framework đó với tỷ lệ chạy thành công 94-100%.
- Trong mảng tối ưu phần cứng, nghiên cứu về quy luật mở rộng bộ nhớ agent cho việc tạo kernel Trainium (dùng ngôn ngữ Rust có xác thực kiểm chứng) chứng minh rằng chương trình giảng dạy (curriculum) phù hợp trong ngữ cảnh giúp giảm chi phí tìm kiếm token tới 52%.

---

## Nguồn (6)
- [[2026-12-04_radar_Future_of_Software_Is_Open_Sou|Future of Software Is Open Source]] · [link](https://bexx.io/post/future-of-software-is-open-source/) · 📅 Fri, 04 Dec 2026 06:34:56 +0000
- [[2026-12-04_radar_The_Economics_of_LLM-Driven_Pr|The Economics of LLM-Driven Program Search: What Model, Method, and Budget Achieve]] · [link](https://arxiv.org/abs/2612.04951) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_I_quit_big_tech_to_build_with_|I quit big tech to build with AI]] · [link](https://drawsolve.com/blog/building-with-ai) · 📅 Fri, 04 Dec 2026 00:55:48 +0000
- [[2026-12-04_radar_Predict_the_Product_Not_the_Ob|Predict the Product, Not the Observation: Product-Level World Models for Coding Agents]] · [link](https://arxiv.org/abs/2612.04946) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Paper2Frame_Framework-Conditio|Paper2Frame: Framework-Conditioned Paper-to-Code Generation with Coding Agents]] · [link](https://arxiv.org/abs/2612.04688) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Agent_Memory_Scaling_Laws_for_|Agent Memory Scaling Laws for Verified Trainium Kernel Generation]] · [link](https://arxiv.org/abs/2612.04978) · 📅 Fri, 04 Dec 2026 00:00:00 -0500

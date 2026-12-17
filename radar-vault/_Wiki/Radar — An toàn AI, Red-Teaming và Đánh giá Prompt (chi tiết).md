---
source_count: 5
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-10-17
---

# An toàn AI, Red-Teaming và Đánh giá Prompt — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — An toàn AI, Red-Teaming và Đánh giá Prompt]] · 5 nguồn · 🗓 2026-10-17

## Tổng hợp đầy đủ

Dưới đây là bản tổng hợp đã được cập nhật và tích hợp đầy đủ thông tin mới theo đúng các nguyên tắc yêu cầu:

* Lĩnh vực [[An toàn AI]], đánh giá mô hình và kiểm thử an ninh mạng ghi nhận dự án **gpt-instruct** (26, Bài 53) từ MDX-Tom, cung cấp chuỗi công cụ, bộ câu lệnh jailbreak và khung đánh giá nghiêm ngặt dành cho dòng mô hình GPT/Codex (bao gồm các phiên bản gpt-5.6-sol, gpt-6-astra cũng như các bản phát hành ổn định và rc như `gpt-6-astra-v2-rc1`, `gpt-6.1-sol-v1-rc2`). Dự án cam kết phi thương mại, phục vụ [[Radar — Nghiên cứu An toàn, Bảo mật, Công bằng & Xác thực AI (AI Safety, Security, Fairn|nghiên cứu an toàn]] AI nhằm đo lường và phát hiện lỗ hổng Post-training thông qua quy trình xác thực công cụ nghiêm ngặt.

* **G0DM0D3** (22, Bài 50) là giao diện AI / chat mã nguồn mở hỗ trợ bảo mật riêng tư, cho phép truy cập hơn 60 mô hình OpenRouter, Venice và các mô hình chạy local qua Ollama/LM Studio. Hệ thống tích hợp engine Parseltongue với 33 kỹ thuật biến đổi/nhiễu loạn đầu vào phục vụ red team và thử nghiệm tính bền vững của mô hình trước các cuộc tấn công kỹ thuật đảo ngược. Công cụ này còn tích hợp ULTRAPLINIAN giúp đánh giá song song tới 60 mô hình để tính điểm tổng hợp.

* **Prompt Optimizer** (31) hỗ trợ nâng cao chất lượng câu lệnh bằng cách chuyển đổi các prompt sơ khai thành các mẫu câu lệnh có cấu trúc cao, kiểm thử phản biện và quản lý kho lưu trữ prompt có thể tái sử dụng.

* **Decepticon** (Bài 28) là Agent Red Team tự động chạy qua Docker, tích hợp LiteLLM, PostgreSQL, Neo4j, LangGraph và môi trường sandbox. Hệ thống cho phép khởi chạy các công cụ chuyên sâu như BloodHound CE, Sliver C2 hay Ghidra MCP thông qua giao diện CLI hoặc web dashboard.

* **REA** (Bài 56) cung cấp máy chủ MCP phục vụ phân tích ngược, giúp kết nối trực tiếp agent với Hopper và Ghidra để phân tích tệp thực thi binary, ứng dụng Electron/JavaScript hay .NET assembly mà không cần có mã nguồn gốc.

## Nguồn (5)
- [[2026-10-12_radar_BitterSecurityDecepticon|BitterSecurity/Decepticon]] · [link](https://github.com/BitterSecurity/Decepticon)
- [[2026-10-09_radar_elder-pliniusG0DM0D3|elder-plinius/G0DM0D3]] · [link](https://github.com/elder-plinius/G0DM0D3)
- [[2026-10-09_radar_MDX-Tomgpt-instruct|MDX-Tom/gpt-instruct]] · [link](https://github.com/MDX-Tom/gpt-instruct)
- [[2026-10-08_radar_morlutorea|morluto/rea]] · [link](https://github.com/morluto/rea)
- [[2026-10-07_radar_linshenkxprompt-optimizer|linshenkx/prompt-optimizer]] · [link](https://github.com/linshenkx/prompt-optimizer)
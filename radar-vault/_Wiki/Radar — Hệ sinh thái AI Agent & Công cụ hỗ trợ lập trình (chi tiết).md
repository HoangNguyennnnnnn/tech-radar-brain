---
source_count: 15
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: '2026-09-06'
---

# Hệ sinh thái AI Agent & Công cụ hỗ trợ lập trình — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hệ sinh thái AI Agent & Công cụ hỗ trợ lập trình]] · 15 nguồn · 🗓 2026-09-05

## Tổng hợp đầy đủ

- **Quản lý Agent:** Các dự án như *Skills Hub* và *Agent Skills* (của Addy Osmani) tập trung vào việc chuẩn hóa và đồng bộ hóa "kỹ năng" cho các agent trên nhiều nền tảng khác nhau. *DeepSWE* cung cấp benchmark để đo lường khả năng thực tế của các agent trên các tác vụ kỹ thuật dài hạn.
- **Hạ tầng & Môi trường:** *[[Radar — Trình duyệt Agentic và Tự động hóa tương tác giao diện|BrowserOS]]* tạo ra một trình duyệt riêng biệt cho agent để thực hiện các tác vụ web mà không ảnh hưởng đến người dùng. *ArcBox* cung cấp môi trường sandbox cô lập (kernel, filesystem) với tốc độ khởi động cực nhanh (<100ms) bằng Rust. *SIE (Superlinked Inference Engine)* đóng vai trò là server suy luận tập trung cho các agent.
- **Tích hợp:** *Claudian* và *OpenKnowledge* biến các ứng dụng ghi chú (Obsidian, Markdown) thành nơi làm việc trực tiếp cho các agent, cho phép đọc/ghi file và thực thi workflow ngay trong vault của người dùng.

## Nguồn (15)
- [[2026-09-05_radar_awslabsaidlc-workflows|awslabs/aidlc-workflows]] · [link](https://github.com/awslabs/aidlc-workflows)
- [[2026-09-05_radar_qufei1993skills-hub|qufei1993/skills-hub]] · [link](https://github.com/qufei1993/skills-hub)
- [[2026-09-05_radar_datacurve-aideep-swe|datacurve-ai/deep-swe]] · [link](https://github.com/datacurve-ai/deep-swe)
- [[2026-09-05_radar_addyosmaniagent-skills|addyosmani/agent-skills]] · [link](https://github.com/addyosmani/agent-skills)
- [[2026-09-04_radar_vercel-labsportless|vercel-labs/portless]] · [link](https://github.com/vercel-labs/portless)
- [[2026-09-04_radar_vercel-labsagent-browser|vercel-labs/agent-browser]] · [link](https://github.com/vercel-labs/agent-browser)
- [[2026-09-04_radar_teng-linnotebooklm-py|teng-lin/notebooklm-py]] · [link](https://github.com/teng-lin/notebooklm-py)
- [[2026-09-04_radar_earendil-workspi|earendil-works/pi]] · [link](https://github.com/earendil-works/pi)
- [[2026-09-04_radar_browseros-aiBrowserOS|browseros-ai/BrowserOS]] · [link](https://github.com/browseros-ai/BrowserOS)
- [[2026-09-04_radar_superlinkedsie|superlinked/sie]] · [link](https://github.com/superlinked/sie)
- [[2026-09-04_radar_shaxiuXianyuAutoAgent|shaxiu/XianyuAutoAgent]] · [link](https://github.com/shaxiu/XianyuAutoAgent)
- [[2026-09-04_radar_a2ui-projecta2ui|a2ui-project/a2ui]] · [link](https://github.com/a2ui-project/a2ui)
- [[2026-09-04_radar_arcboxlabsarcbox|arcboxlabs/arcbox]] · [link](https://github.com/arcboxlabs/arcbox)
- [[2026-09-04_radar_NousResearchhermes-agent|NousResearch/hermes-agent]] · [link](https://github.com/NousResearch/hermes-agent)
- [[2026-09-03_radar_vitali87code-graph-rag|vitali87/code-graph-rag]] · [link](https://github.com/vitali87/code-graph-rag)

## Liên quan
- [[Radar — AI và Tự động hóa Kỹ thuật Phần mềm]]
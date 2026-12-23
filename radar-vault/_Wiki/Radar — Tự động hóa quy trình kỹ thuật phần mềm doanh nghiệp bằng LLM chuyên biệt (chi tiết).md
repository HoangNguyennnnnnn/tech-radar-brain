---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-23
status: draft
source_count: 5
---

# Tự động hóa quy trình kỹ thuật phần mềm doanh nghiệp bằng LLM chuyên biệt — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tự động hóa quy trình kỹ thuật phần mềm doanh nghiệp bằng LLM chuyên biệt]] · 5 nguồn · 🗓 2026-12-23

## Tổng hợp đầy đủ

Các khung agent và mô hình chuyên biệt hóa đang tối ưu mạnh mẽ các quy trình kỹ thuật phần mềm phức tạp:
- **Ngôn ngữ doanh nghiệp & Chuyên ngành (Bài 9, 19):** SAP kết hợp Continued Pre-training (CPT) và Supervised Fine-tuning (SFT) trên Amazon Nova 2 Lite để xử lý cú pháp ABAP và SAP Ariba, nâng điểm CodeBLEU từ 0,362 lên 0,643. Trong khi đó, EPANET-Coder tận dụng dữ liệu tổng hợp để tạo ra dòng mô hình mã nguồn mở tối ưu cho hệ thống thủy lực đô thị, vượt trội hơn các LLM thương mại lớn.
- **Tái hiện lỗi & Đánh giá mã nguồn (Bài 10, 11):** VeriBRT cải thiện việc tạo các bài test tái hiện lỗi (BRT) bằng cách lập Checklist địa điểm và Intentlist kiểm tra hành vi, kết hợp đo độ bao phủ định vị lỗi trực tiếp trong vòng lặp sinh test. RAVEN giải quyết hạn chế của các công cụ review mã ngắn hạn bằng cách điều hướng cấu trúc kho mã nguồn và tổng hợp tri thức review từ lịch sử dự án.
- **Thiết kế vi mạch EDA (Bài 40):** R2GSkills tự động hóa khâu chuyển đổi RTL sang dạng ảnh và đồ thị cho thiết kế vi mạch. Nhờ cơ sở tri thức sửa lỗi (Repair Knowledge Base - RKB), hệ thống giảm chi phí gọi API từ \$0,178 xuống \$0,045/trường hợp và vượt qua 100% các bài kiểm tra tính chính xác của đồ thị/hình ảnh mạch điện.

---

## Nguồn (5)
- [[2026-12-23_radar_SAP_post-trains_Amazon_Nova_2_|SAP post-trains Amazon Nova 2 Lite for ABAP and enterprise code]] · [link](https://digestai.news/story/sap-post-trains-amazon-nova-2-lite-for-abap-and-enterprise-code?utm_source=rss) · 📅 Tue, 22 Dec 2026 19:42:53 GMT
- [[2026-12-23_radar_VeriBRT_Plan-Guided_Evidence-B|VeriBRT: Plan-Guided, Evidence-Based Automated Bug Reproduction]] · [link](https://arxiv.org/abs/2612.33162) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_RAVEN_Repository-Aware_Code_Re|RAVEN: Repository-Aware Code Review via Context Navigation and Reusable Review Knowledge]] · [link](https://arxiv.org/abs/2612.34761) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Specializing_Language_Models_f|Specializing Language Models for EPANET Coding through Synthetic Data Generation and Fine-Tuning]] · [link](https://arxiv.org/abs/2612.34530) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_R2GSkills_Circuit_Dataset_Cons|R2GSkills: Circuit Dataset Construction Harness with Repair Knowledge]] · [link](https://arxiv.org/abs/2612.32188) · 📅 Tue, 22 Dec 2026 00:00:00 -0500

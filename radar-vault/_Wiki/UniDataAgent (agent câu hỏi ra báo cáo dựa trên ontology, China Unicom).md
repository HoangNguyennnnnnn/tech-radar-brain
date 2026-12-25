---
type: concept
tags:
- type/concept
sources:
- 2026-09-25_radar_UniDataAgent_An_Ontology-Groun
updated: '2026-12-25'
status: draft
source_count: 1
aliases:
- UniDataAgent
- ChinaUnicom DataAgent
- arXiv 2609.27257
- ontology contract
summary: Agent của China Unicom tách dựng ontology offline (có chuyên gia duyệt) khỏi
  chạy online câu hỏi→báo cáo qua 'ontology contract'; 95% vs 72,5% RAG (arXiv 2609.27257)
---

# UniDataAgent (agent câu hỏi ra báo cáo dựa trên ontology, China Unicom)

> 📄 *UniDataAgent: An Ontology-Grounded Agent for Enterprise Question-to-Report Automation* · Yutai Duan và cộng sự, China Unicom Software Research Institute · arXiv [2609.27257](https://arxiv.org/abs/2609.27257)
> Khái niệm nền: [[Ontology (bản đồ khái niệm cho máy) và các biến thể]]

## Vấn đề

Nhà quản lý dùng dữ liệu qua **báo cáo**, không gõ SQL. Một báo cáo đơn giản như "hiệu quả băng rộng theo vùng quý này" có thể mất **nhiều ngày** và lệch ý ban đầu. Theo bài, khó khăn cốt lõi là **giữ nguyên ngữ nghĩa nghiệp vụ từ đầu đến cuối** — *caliber* (cách tính chuẩn) của metric, phạm vi, quy trình — chứ không chỉ sinh SQL. Các hướng hiện có (Text-to-SQL, truy vấn dựa trên ontology, agent LLM) mới phủ từng khâu rời rạc.

## Kiến trúc: 2 giai đoạn ghép bằng "hợp đồng ontology"

```
 ┌───────────── OFFLINE: OAV (dựng & kiểm ontology) ─────────────┐
 │ metadata + tài liệu + "Business Skill" do chuyên gia viết     │
 │   → kế hoạch ngữ nghĩa (miền, loại thực thể/quan hệ,           │
 │     lớp báo cáo, ánh xạ)                                       │
 │   → sinh ứng viên (mỗi mục gắn nguồn)                          │
 │   → AGENT KIỂM: độ phủ, nhất quán, nguồn gốc, ánh xạ,          │
 │     câu hỏi mẫu có trả lời được không                          │
 │   → lỗi: sửa cục bộ / lập kế hoạch lại                         │
 │   → CHUYÊN GIA duyệt quyết định khó, phê duyệt phát hành       │
 └──────────────────────┬─────────────────────────────────────────┘
                        │  ontology có phiên bản
                        ▼
 ┌───────────── ONLINE: QRE (câu hỏi → báo cáo) ──────────────────┐
 │ ① nhận diện: thực thể, metric, phạm vi, thời gian, dạng output  │
 │   (chỉ hỏi lại khi cần)                                         │
 │ ② lấy "ONTOLOGY CONTRACT" gọn, riêng cho câu hỏi                │
 │   (khớp alias + tìm từ vựng + đi theo quan hệ ontology)         │
 │ ③ vòng ReAct: SQL chỉ-đọc, tính toán sandbox; mỗi quan sát      │
 │   được kiểm theo caliber, đơn vị, phạm vi, kỳ, nguồn gốc        │
 │ ④ LLM tổng hợp từ gói chứng cứ: khẳng định thực tế phải gắn     │
 │   quan sát đã chạy; diễn giải / khuyến nghị được dán nhãn riêng │
 └─────────────────────────────────────────────────────────────────┘
```

Hai giai đoạn giao tiếp qua **hợp đồng ontology có kiểu**, không qua một đoạn văn tự do.

## Ontology chứa gì
Khái niệm nghiệp vụ, định nghĩa & caliber metric, quan hệ, chiều (dimension), ánh xạ trường vật lý, luật gộp, ràng buộc truy vấn, điều kiện tiên quyết khi tính, lineage và nguồn gốc. Bản demo: hàng trăm khái niệm và đối tượng dữ liệu, hàng nghìn quan hệ ngữ nghĩa, trên **27 bảng doanh nghiệp**.

## Kết quả (do tác giả báo cáo)

| Chỉ số | UniDataAgent | So sánh |
|---|---|---|
| Thời gian dựng ontology | vài giờ | ≈1 tuần làm tay |
| Thời gian ra báo cáo | vài phút (demo ≈200 s) | vài ngày làm việc |
| Độ chính xác chặt (40 câu thật) | **95,0%** (38/40) | RAG tài liệu 72,5% (29/40) |
| Gắn metric & phạm vi (22 câu) | 90,9% | 81,8% |
| So sánh vùng đầy đủ (11 câu) | 100,0% | 63,6% |
| Chẩn đoán kinh doanh chéo metric (7 câu) | 100,0% | 57,1% |

RAG tài liệu phải tự suy định nghĩa metric, luật gộp và ánh xạ lúc hỏi → bỏ sót tỉnh, caliber không nhất quán, quan hệ chỉ số không có cơ sở. Hệ thống đã triển khai và "tạo ra tiết kiệm chi phí" nhưng không định lượng.

## Hạn chế
- Chỉ 40 câu hỏi, 1 baseline (RAG tài liệu), 1 môi trường doanh nghiệp; tác giả tự gọi là kết quả "riêng cho triển khai".
- Không báo phương sai, chạy lặp hay kiểm định thống kê.
- Không so với Text-to-SQL hay hệ agent khác.
- Vẫn cần chuyên gia duyệt → chưa tự động hoàn toàn; chất lượng phụ thuộc Business Skill do chuyên gia viết.
- Bài ghi "dùng DeepSeek-V4" nhưng không rõ cho thành phần nào.

## So với các hệ cùng hướng
- [[AgentOnto (agent phân tích dữ liệu doanh nghiệp dẫn đường bằng ontology)]]: dừng ở kết quả phân tích; UniDataAgent đi tới **báo cáo hoàn chỉnh** và tách rõ offline/online.
- Việc giữ chuyên gia duyệt khớp với kết luận của [[OntologyBench (benchmark dựng, dùng và sửa ontology cho dữ liệu doanh nghiệp)]] rằng ontology tự dựng hoàn toàn hiện chưa đủ tin cậy.

## Liên quan
- [[Radar — Nền tảng quản trị Unity Ontology và dòng vốn đầu tư của Databricks]]
- [[Radar — Quản trị và Hạ tầng Dữ liệu AI]]
- [[OntoSkills (biên dịch skill của agent thành ontology OWL 2)]]
- [[ISTO và SEELE (agent vận hành thiết bị công nghiệp dẫn đường bằng ontology)]]
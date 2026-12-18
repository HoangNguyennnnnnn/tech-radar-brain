---
type: concept
tags:
- type/concept
sources:
- 2026-12-18_arxiv_261218004_Ontology-Driven_Agents_for_Ind
updated: '2026-12-18'
status: draft
source_count: 1
aliases:
- ISTO
- SEELE
- In-Situ Spatiotemporal Ontology
- Ontology-Driven Agents for Industrial Asset Operations
- arXiv 2612.18004
summary: Ontology không gian–thời gian ISTO + runtime SEELE giữ đúng thiết bị, luồng
  cảm biến, khoảng thời gian qua các bước agent; 93,59% trên IBM AssetOpsBench (arXiv
  2612.18004)
---

# ISTO và SEELE (agent vận hành thiết bị công nghiệp dẫn đường bằng ontology)

> 📄 *Ontology-Driven Agents for Industrial Asset Operations* · Z. Zhang, Y. Liu, H. Chen (PINEFIELD) · arXiv [2612.18004](https://arxiv.org/abs/2612.18004) (11/12/2026)
> Khái niệm nền: [[Ontology (bản đồ khái niệm cho máy) và các biến thể]]

## Vấn đề: agent "nhầm máy, nhầm giờ"

Agent cho nhà máy (chiller trung tâm dữ liệu, hệ năng lượng khu vực, dây chuyền tự động) phải suy luận đồng thời trên **cây thiết bị**, **dữ liệu cảm biến tần số cao**, **bảng FMEA** (lỗi – hậu quả) và **lịch sử bảo trì**. Hai kiểu hỏng:

```
① KHOẢNG CÁCH NGỮ NGHĨA MIỀN   LLM nói thạo thuật ngữ nhưng không biết mã thiết bị,
                                tên điểm cảm biến, mã lỗi FMEA, work order của NHÀ MÁY NÀY
                                nối với nhau thế nào
② TRÔI KHI PHỐI HỢP            kết quả trung gian chuyển giữa tool / agent dưới dạng văn xuôi
                                → bước sau lấy số của cảm biến CÙNG TÊN trên MÁY BÊN CẠNH,
                                  hoặc quên khoảng thời gian được hỏi
```

Ví dụ: "Vì sao hiệu suất chiller này giảm?" cần đúng chiller trong đúng nhà máy, đúng các luồng công suất / tải / lưu lượng / nhiệt độ của nó, đúng khung giờ, tra FMEA, đối chiếu work order. Mỗi tool có thể chạy không lỗi mà câu trả lời tổng hợp vẫn **trộn nhầm thiết bị hoặc thời gian một cách âm thầm**. Thêm nhiều agent **không tự sửa được** chuyện này, còn có thể khuếch đại lỗi bàn giao.

## ISTO — ontology không gian–thời gian tại chỗ

$$\mathcal{G}_{\text{ISTO}}=(\mathcal{V},\mathcal{E},\mathcal{S},\Phi)$$

| Thành phần | Nghĩa |
|---|---|
| $\mathcal{V}$ | thực thể có kiểu: site, thiết bị, metadata cảm biến, tri thức lỗi, sự kiện, work order, dataset |
| $\mathcal{E}$ | quan hệ có hướng có kiểu: site chứa thiết bị, bảo trì gán cho thiết bị, lỗi ↔ cảm biến giám sát |
| $\mathcal{S}(v,k)=((t_i,x_i))_{i=1}^{n_{v,k}}$ | **luồng dữ liệu (Stream) thuộc sở hữu của thực thể** $v$ với khoá $k$ — là thành phần hạng nhất, ngang Entity và Relation |
| $\Phi$ | thuộc tính: mã nghiệp vụ chuẩn, vị trí, đơn vị đo |

Hai nguyên tắc:
- **Stream thuộc về thiết bị** → phân biệt được "Supply Temperature" của Chiller 6 với của Chiller 9.
- **Enclosure** — không gian làm việc cô lập (một nhà máy hoặc một snapshot đánh giá); mã định danh có phạm vi trong enclosure.

**Thực dụng:** liên kết chéo được "vật chất hoá" bằng thực thể ánh xạ có kiểu + mã nghiệp vụ cố định → **không phải sinh SPARQL/Cypher lúc chạy, không cần bộ suy luận ontology**.

## Domain skill: truy vấn có phạm vi thiết bị + thời gian

```
① GIẢI THỰC THỂ    lấy gợi ý thiết bị/biến từ câu hỏi → thực thể chuẩn v trong enclosure,
                   liệt kê các stream k nó sở hữu + bản ghi liên quan
② KHOANH PHẠM VI   chỉ lấy bản ghi của v; cắt S(v,k) theo khoảng nửa mở [t_start, t_end)
③ TRẢ CHỨNG CỨ     dữ liệu (hoặc tham chiếu file) + mã thiết bị + khoá stream + khoảng thời gian
                   + mã bản ghi → bước sau dùng lại ĐÚNG chứng cứ đó
```

## SEELE — runtime điều phối theo tác vụ

4 vai chuyên gia (theo AssetOpsBench): **IoT** (thiết bị & telemetry), **FMSR** (lỗi ↔ cảm biến), **TSFM** (chuỗi thời gian, catalog model), **WO** (work order). Ba chế độ:
- **Trực tiếp** — một chuyên gia xử lý câu hỏi hẹp.
- **Cộng tác động** — agent điều phối chia việc qua gọi agent-to-agent (A2A) rồi tổng hợp.
- **Workflow định sẵn** — DAG các nút chuyên gia, mỗi nút vẫn tự suy luận trong phạm vi.

Bàn giao **bằng tham chiếu** (mã thiết bị, khung thời gian, mã bản ghi) chứ không bằng tóm tắt văn xuôi; có thể thêm nút kiểm tra trước khi tổng hợp. Agent phải **nói rõ khi thiếu dữ liệu** thay vì trình bày giả định như sự thật.

Ví dụ (Scenario 615, thiết kế cách giám sát quá nhiệt Chiller 6): IoT tìm 12 stream của Chiller 6 → FMSR lọc còn 6 stream liên quan quá nhiệt → TSFM đề xuất profiling theo cửa sổ + phát hiện bất thường → tổng hợp: Return Temperature làm biến mục tiêu, 5 stream còn lại làm đặc trưng.

## Thí nghiệm (IBM AssetOpsBench, 78/141 kịch bản chỉ-đọc, model trả lời DeepSeek-V4-Flash)

Snapshot ISTO: 12.368 thực thể (2 site, 6 thiết bị, 46 metadata cảm biến, 322 tri thức lỗi, 7.722 sự kiện, 4.252 work order), 43 stream với 68.686 điểm dữ liệu.

| Cấu hình | Đúng câu trả lời (RV) | Hoàn thành (TC) | Lấy đúng dữ liệu (DR) |
|---|---|---|---|
| A — baseline Agent-As-Tool của AssetOpsBench (CouchDB/MCP) | 78,21% (61) | 82,05% | 84,62% |
| B — SEELE + công cụ CouchDB/MCP gốc | 74,36% (58) | 70,51% | 70,51% |
| **C — SEELE + ISTO** | **93,59% (73)** | **94,87%** | **98,72%** |
| D — **1 agent** + ISTO | 91,03% (71) | — | — |

- C hơn A 15,38 điểm (McNemar $p=0{,}0075$); C hơn B 19,23 điểm, DR +28,21 điểm ($p=0{,}0015$).
- **Một agent có ontology (D) thắng cả hai cấu hình nhiều agent không có ontology (A, B)** → đổi cách truy cập dữ liệu quan trọng hơn thêm agent.
- Theo loại tác vụ: C đúng 100% ở IoT (9/9), FMSR (19/19), End-to-End (13/13; A chỉ 7/13, B 5/13). TSFM: C 19/22, A 20/22. WO: C và A cùng 13/15.
- 5 câu C sai: 4 câu đã lấy đúng dữ liệu nhưng **phân tích sai** (fit toàn bộ 2.000 điểm thay vì 1%; không xác nhận đã xuất CSV; tính sai xác suất chuyển trạng thái work order), 1 câu timeout → khoảng trống giữa "lấy đúng chứng cứ" và "kiểm kết quả phân tích".
- Chạy tham khảo GPT-4.1 với baseline A trên cùng 78 kịch bản: RV 64,10%.

## Hạn chế (tác giả nêu)
- Chỉ 78 kịch bản chỉ-đọc của 1 benchmark; chưa thử ghi bản ghi hay điều khiển vật lý.
- Một số kịch bản gần như diễn đạt lại nhau → p-value có thể lạc quan.
- So C–B đo **ontology + domain skill gộp chung**, chưa tách đóng góp riêng; chỉ dùng một model trả lời.

## Bối cảnh: chuẩn ngữ nghĩa công nghiệp
Brick (toà nhà), RealEstateCore, SSN/SOSA (cảm biến, W3C/OGC), OPC UA, Asset Administration Shell (Industrie 4.0) cho từ vựng chung về thiết bị và điểm đo, nhưng **không thiết kế cho bàn giao giữa agent LLM**. Hướng KG + LLM chung (Think-on-Graph, RoG, GraphRAG) làm việc trên bộ ba tĩnh, **không mô hình hoá luồng số tần số cao và cắt khung thời gian**.

## Liên quan
- [[UniDataAgent (agent câu hỏi ra báo cáo dựa trên ontology, China Unicom)]]
- [[OntologyBench (benchmark dựng, dùng và sửa ontology cho dữ liệu doanh nghiệp)]]
- [[AgentOnto (agent phân tích dữ liệu doanh nghiệp dẫn đường bằng ontology)]] — được bài này trích như công trình cùng hướng cho dữ liệu doanh nghiệp.
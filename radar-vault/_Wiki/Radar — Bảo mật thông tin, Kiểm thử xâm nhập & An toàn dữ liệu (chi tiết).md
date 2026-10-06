---
type: note
tags: [type/radar, domain/tech, radar-kind/vấn-đề, radar-detail]
updated: 2026-10-06
status: draft
source_count: 6
---

# Bảo mật thông tin, Kiểm thử xâm nhập & An toàn dữ liệu — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Bảo mật thông tin, Kiểm thử xâm nhập & An toàn dữ liệu]] · 6 nguồn · 🗓 2026-10-06

## Tổng hợp đầy đủ

- **Tự động hóa tấn công và phòng thủ có kiểm soát**: Nền tảng ARES giải quyết bài toán kiểm thử xâm nhập truyền thống bằng cách giả lập liên tục các tác nhân đe dọa thực tế, sử dụng đồ thị định hướng không chu trình (DAG) để tìm đường tấn công tối ưu nhưng vẫn đảm bảo cô lập an toàn cho hệ thống sản xuất.
- **Bảo vệ quyền riêng tư cục bộ**: Để tuân thủ GDPR, rizzo-pii sử dụng kiến trúc mmBERT/ModernBERT để nhận diện 22 danh mục dữ liệu nhạy cảm (như mã số thuế, thông tin địa chính của Ý). Quy trình hoạt động khép kín: mã hóa ẩn danh cục bộ -> gửi bản ẩn danh lên LLM đám mây -> giải mã phục hồi dữ liệu tại máy khách.
- **Quản lý tri thức an ninh mạng**: OpenCTI đóng vai trò là trung tâm kết nối dữ liệu kỹ thuật (TTPs, observables) và phi kỹ thuật về các mối đe dọa, cho phép các nhà phân tích liên kết thông tin với nguồn gốc ban đầu và trực quan hóa các mối quan hệ phức tạp thông qua giao diện GraphQL.

---

## Nguồn (6)
- [[2026-10-02_radar_ifixai-aiiFixAi|ifixai-ai/iFixAi]] · [link](https://github.com/ifixai-ai/iFixAi)
- [[2026-10-02_radar_MafifriziARES|Mafifrizi/ARES]] · [link](https://github.com/Mafifrizi/ARES)
- [[2026-10-02_radar_HunxBytsGhostTrack|HunxByts/GhostTrack]] · [link](https://github.com/HunxByts/GhostTrack)
- [[2026-10-01_radar_OpenCTI-Platformopencti|OpenCTI-Platform/opencti]] · [link](https://github.com/OpenCTI-Platform/opencti)
- [[2026-09-30_radar_samugit83redamon|samugit83/redamon]] · [link](https://github.com/samugit83/redamon)
- [[2026-09-30_radar_Rizzo-AI-Academyrizzo-pii|Rizzo-AI-Academy/rizzo-pii]] · [link](https://github.com/Rizzo-AI-Academy/rizzo-pii)

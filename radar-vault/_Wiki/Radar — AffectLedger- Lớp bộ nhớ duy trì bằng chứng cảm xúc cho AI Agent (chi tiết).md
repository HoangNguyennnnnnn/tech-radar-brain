---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-29
---

# AffectLedger: Lớp bộ nhớ duy trì bằng chứng cảm xúc cho AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — AffectLedger- Lớp bộ nhớ duy trì bằng chứng cảm xúc cho AI Agent]] · 1 nguồn · 🗓 2026-12-29

## Tổng hợp đầy đủ

Đối với các agent AI có bộ nhớ dài hạn, việc lưu giữ lịch sử tương tác không đồng nghĩa với việc mô hình có thể rút ra đúng các mối quan hệ cảm xúc kéo dài qua nhiều mốc thời gian. Bài báo (arXiv:2612.30089v1) giới thiệu [[Radar — AffectLedger- Lớp bộ nhớ duy trì bằng chứng cảm xúc cho AI Agent|AffectLedger]] – một lớp kiến trúc bộ nhớ chuyên dụng cho các tác vụ theo dõi cảm xúc dài hạn của người dùng.

Ở thời điểm ghi (write time), [[Radar — AffectLedger- Lớp bộ nhớ duy trì bằng chứng cảm xúc cho AI Agent|AffectLedger]] lưu các quan sát cảm xúc cục bộ vào một sổ nhật ký chỉ cho phép ghi thêm (append-only Ledger). Khi truy xuất (memory access), hệ thống tự động tập hợp các quan sát liên quan thành chuỗi bằng chứng lịch sử có ranh giới, sau đó tái tạo thành các phát biểu cô lắng có liên kết mạch lạc về mặt thời gian. Đánh giá trên 5 kiến trúc agent khác nhau chứng minh [[Radar — AffectLedger- Lớp bộ nhớ duy trì bằng chứng cảm xúc cho AI Agent|AffectLedger]] cải thiện vượt trội độ chính xác phản hồi (tăng từ 3,10% đến 13,98%), giúp agent thấu hiểu diễn biến tâm lý người dùng qua các phiên trò chuyện kéo dài mà không làm quá tải bộ nhớ.

---

## Nguồn (1)
- [[2026-12-22_radar_AffectLedger_Preserving_Affect|AffectLedger: Preserving Affective Evidence and Reconstructing Longitudinal Context for LLM Agents]] · [link](https://arxiv.org/abs/2612.30089) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
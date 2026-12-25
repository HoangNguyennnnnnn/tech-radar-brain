"""MCP Server Bridge (pivot LLM-Wiki, Phase 21).

JSON-RPC over stdio. Tools exposed:
- read_brain(query)            → semantic+keyword search toàn vault (0 Neo4j)
- reflect_to_brain(content)    → ghi/cập nhật note (file I/O thuần)
- save_learning(q, a, tags?)   → Q&A → Learning Note + auto-link [[wikilink]]
- list_notes(folder)           → liệt kê note
- wiki_ingest(source, title?)  → nguồn raw → trang wiki (LLM tổng hợp) + index + log
- wiki_query(question)         → index-first hybrid search trên _Wiki
- wiki_read(paths, offset?)    → đọc trang + [[link]] RA → multi-hop (thân dài trả theo lát)
- wiki_grep(pattern, scope?)   → grep chính xác wiki/nguồn thô (Direct Corpus Interaction)
- wiki_lint()                  → health-check wiki (orphan/broken/stale)
- capture_from_url(url)        → fetch web → note 00_Inbox (raw)
"""

from __future__ import annotations

import json
import logging
import os
import re
import sys
import threading
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

logger = logging.getLogger("secondbrain.mcp_server")


@dataclass
class MCPRequest:
    method: str = ""
    jsonrpc: str = "2.0"
    params: dict[str, Any] = field(default_factory=dict)
    id: int | str | None = None         # None = notification (JSON-RPC không trả response)


@dataclass
class MCPResponse:
    jsonrpc: str = "2.0"
    result: Any = None
    error: dict | None = None
    id: int | str | None = None

    def to_json(self) -> str:
        # JSON-RPC 2.0: response có ĐÚNG MỘT trong result|error, KHÔNG cả hai. Trước đây luôn kèm
        # "error": null cạnh result → client MCP bản mới (strict) từ chối response → "timeout".
        msg: dict[str, Any] = {"jsonrpc": self.jsonrpc, "id": self.id}
        if self.error is not None:
            msg["error"] = self.error
        else:
            msg["result"] = self.result
        return json.dumps(msg)


_TOOLS = [
    {
        "name": "read_brain",
        "description": "Search vault (semantic + keyword) — tra bộ não TRƯỚC khi search web.",
        "inputSchema": {
            "type": "object",
            "properties": {"query": {"type": "string", "description": "Search query"}},
            "required": ["query"],
        },
    },
    {
        "name": "reflect_to_brain",
        "description": "Write/update note to Obsidian vault (file I/O, 0 LLM).",
        "inputSchema": {
            "type": "object",
            "properties": {
                "content": {"type": "string", "description": "Markdown with YAML frontmatter"},
                "note_path": {"type": "string", "description": "Path (default: 00_Inbox/)"},
            },
            "required": ["content"],
        },
    },
    {
        "name": "save_learning",
        "description": (
            "Lưu Q&A thành trang note trong _Wiki/ (LLM-owned) + tự gắn [[wikilink]]. "
            "Gọi sau khi trả lời câu hỏi technical để kiến thức không bị mất."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "question": {"type": "string"},
                "answer": {"type": "string"},
                "tags": {"type": "array", "items": {"type": "string"}},
                "title": {"type": "string"},
            },
            "required": ["question", "answer"],
        },
    },
    {
        "name": "list_notes",
        "description": "List notes in folder.",
        "inputSchema": {
            "type": "object",
            "properties": {"folder": {"type": "string"}},
            "required": ["folder"],
        },
    },
    {
        "name": "wiki_ingest",
        "description": (
            "Tích hợp 1 nguồn raw vào lớp wiki (_Wiki/): PHÂN RÃ thành NHIỀU trang concept/entity "
            "liên kết chéo, ground [[link]] tới trang đã có. KHÔNG sửa nguồn raw. Dưới Antigravity "
            "trả về hướng dẫn 4 bước + existing_pages + source_outline để agent tự tổng hợp."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "source": {"type": "string", "description": "Đường dẫn note raw"},
                "title": {"type": "string", "description": "Tên trang wiki đích (tùy chọn)"},
            },
            "required": ["source"],
        },
    },
    {
        "name": "wiki_query",
        "description": "Index-first hybrid search trên _Wiki → trang liên quan để tổng hợp.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "question": {"type": "string"},
                "k": {"type": "integer", "default": 8},
            },
            "required": ["question"],
        },
    },
    {
        "name": "wiki_ask",
        "description": (
            "BÁO CÁO THEO MẪU: trả 'report_template' (mẫu ĐÚNG loại) + 'pages' (nguồn) để bạn "
            "ĐIỀN. DÙNG khi người dùng muốn tổng hợp tin / bản tin / đào sâu / so sánh / khuyến "
            "nghị / báo cáo ngày. mode=auto|qa|news|deepdive|daily|compare|decision (auto=đoán). "
            "Giữ nguyên tiêu đề ## và BẢNG của mẫu, trích [[nguồn]] từng ô, KHÔNG bịa."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "question": {"type": "string"},
                "mode": {"type": "string", "default": "auto"},
                "k": {"type": "integer", "default": 8},
            },
            "required": ["question"],
        },
    },
    {
        "name": "wiki_read",
        "description": (
            "ĐỌC nguyên trang wiki + trả [[link]] RA (đường đi hop tiếp) → COMPOSITIONAL "
            "retrieval cho câu ĐA-HOP: sau wiki_query, gọi wiki_read(paths) để đọc FULL trang "
            "rồi ĐI THEO 'links' sang trang liên quan, lặp read→theo link→read tới khi ĐỦ trả "
            "lời (agent-native, LLM-Wiki SOTA). paths=['Tên trang', ...] hoặc ['index'] xem mục. "
            "Thân dài (nguồn thô, paper) trả theo LÁT: có 'next_offset' → gọi lại "
            "wiki_read([cùng path], offset=next_offset) tới hết."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "paths": {"type": "array", "items": {"type": "string"}},
                "offset": {
                    "type": "integer", "default": 0,
                    "description": "Đọc TIẾP thân dài từ ký tự này (lấy từ 'next_offset')",
                },
            },
            "required": ["paths"],
        },
    },
    {
        "name": "wiki_grep",
        "description": (
            "TÌM CHÍNH XÁC (grep) chuỗi hoặc regex trên trang wiki và/hoặc NGUỒN THÔ → từng DÒNG "
            "khớp + số dòng + 'path' để wiki_read. Dùng khi tìm TÊN RIÊNG, CON SỐ, công thức, "
            "cụm nguyên văn, hoặc ghép nhiều manh mối (grep lần lượt từng manh mối) — chỗ "
            "wiki_query (tìm theo nghĩa) hay trượt. Câu hỏi theo nghĩa/diễn đạt lại → wiki_query. "
            "scope=wiki|raw|all (mặc định all: wiki trước rồi raw); regex=true để dùng regex; "
            "không phân biệt hoa/thường."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "pattern": {"type": "string", "description": "Chuỗi (hoặc regex nếu regex=true)"},
                "scope": {"type": "string", "enum": ["wiki", "raw", "all"], "default": "all"},
                "regex": {"type": "boolean", "default": False},
                "max_hits": {"type": "integer", "default": 30},
            },
            "required": ["pattern"],
        },
    },
    {
        "name": "wiki_save",
        "description": (
            "Lưu/GHI ĐÈ 1 trang wiki (_Wiki/). Trả decision (add/update/noop) + auto_linked "
            "(trang tự nối) + broken_links. Khi UPDATE: hãy wiki_query đọc trang cũ rồi gửi body "
            "ĐÃ TÍCH HỢP. Chỉ bổ sung 1 ý → dùng wiki_update thay vì wiki_save. Trang tổng hợp từ "
            "NGUỒN (ingest): sources=[đường dẫn note thô] + type concept|entity + summary 1 dòng. "
            "SERVER TỪ CHỐI (error) khi: trang > 25.000 ký tự (→ tách nhiều trang), hoặc ≥3 câu "
            "đã có NGUYÊN VĂN ở trang khác (→ mỗi ý ở MỘT trang, chỗ khác [[link]] tới). Nội dung "
            "người dùng DÁN → capture_text trước, đừng ghi thẳng. KHÔNG BAO GIỜ xoá/đổi tên file "
            "trang bằng filesystem — link sẽ gãy âm thầm; trùng thì báo người dùng chạy "
            "`sb wiki merge`."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "title": {
                    "type": "string",
                    "description": "TÊN KHÁI NIỆM ngôn ngữ tự nhiên (vd 'AWQ (Activation-aware "
                                   "Weight Quantization)') — KHÔNG phải nguyên tiêu đề paper viết "
                                   "HOA (bị từ chối); tiêu đề đầy đủ để trong thân + aliases",
                },
                "body": {"type": "string", "description": "Body markdown"},
                "sources": {
                    "type": "array", "items": {"type": "string"},
                    "description": "Note thô đã dùng (vd '00_Inbox/x.md'). URL cũng được: server "
                                   "TỰ capture về 00_Inbox (arXiv = toàn văn) rồi trả next_step "
                                   "để bạn đọc nguồn và viết lại trang THEO nguồn",
                },
                "aliases": {
                    "type": "array", "items": {"type": "string"},
                    "description": "Tên đồng nghĩa/viết tắt (vd 'AI') → [[AI]] tự quy về trang này",
                },
                "type": {
                    "type": "string", "enum": ["concept", "entity", "note"],
                    "description": "concept/entity = tri thức từ nguồn; note = ghi chú/câu trả lời "
                                   "chat. Bỏ trống: có sources thô → concept, không → note",
                },
                "summary": {
                    "type": "string",
                    "description": "1 dòng ≤160 ký tự: trang LÀ GÌ (dòng catalog index.md)",
                },
            },
            "required": ["title", "body"],
        },
    },
    {
        "name": "wiki_update",
        "description": (
            "CẬP NHẬT tri thức vào trang ĐÃ CÓ = SỬA TẠI CHỖ (chuẩn OKF): đưa ý mới vào ĐÚNG mục "
            "của trang, KHÔNG nối mục 'Cập nhật [ngày]'. Server có LLM → tự viết lại qua cổng "
            "0-LLM (giữ số liệu/link cũ, không bịa); IDE agent → trả action=integrate_required "
            "kèm thân trang hiện tại: BẠN viết lại TOÀN BỘ trang đã tích hợp rồi wiki_save. "
            "Info mới TRÁI claim cũ → truyền contradicts (claim cũ được thay, ghi log). "
            "Trả review_neighbors."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "title": {"type": "string"},
                "new_info": {"type": "string", "description": "Tri thức mới cần thêm"},
                "contradicts": {"type": "string", "description": "Claim cũ bị mâu thuẫn (nếu có)"},
                "sources": {"type": "array", "items": {"type": "string"}},
            },
            "required": ["title", "new_info"],
        },
    },
    {
        "name": "wiki_supersede",
        "description": (
            "Thông tin mới ĐÈ thông tin cũ khi claim cũ SAI/lỗi thời: thay trong thân chính, "
            "claim cũ chuyển vào '## Đã thay thế (lịch sử)' (KHÔNG xoá → giữ provenance). "
            "Khác wiki_update (chỉ bổ sung). Trả review_neighbors để cập nhật bộ nhớ lan toả."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "title": {"type": "string"},
                "old_claim": {"type": "string", "description": "Câu/đoạn cũ cần thay"},
                "new_claim": {"type": "string", "description": "Thông tin đúng thay thế"},
                "sources": {"type": "array", "items": {"type": "string"}},
            },
            "required": ["title", "new_claim"],
        },
    },
    {
        "name": "wiki_lint",
        "description": "Health-check wiki: orphan / broken link / stale / thiếu frontmatter.",
        "inputSchema": {"type": "object", "properties": {}},
    },
    {
        "name": "wiki_dream",
        "description": (
            "Nightly Dreaming (0 LLM): tìm weak-tie (trang giống nhau nhưng chưa nối) + nguồn "
            "raw bị quên + trang coverage thấp. Dùng để tự sinh trang Insight: với mỗi weak-tie "
            "đáng giá → viết góc nhìn mới rồi wiki_save, hoặc thêm [[link]] 2 chiều."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {"threshold": {"type": "number", "default": 0.55}},
        },
    },
    {
        "name": "wiki_deep",
        "description": (
            "ĐỌC SÂU nhiều note thô (kiểu RLM-lite) cho câu hỏi phải GOM / ĐẾM từ rất nhiều tin "
            "('3 tháng qua có bao nhiêu tin về X, công ty nào, số liệu gì') — top-k của "
            "wiki_query không đủ. Code lọc theo từ khoá + ngày trên chỉ mục thô (bỏ note nhạy "
            "cảm), model rẻ đọc theo lô (≤ max_calls lần), code gộp + đếm theo tháng / thực thể, "
            "kèm độ phủ + kiểm chéo. llm=false → chỉ lọc + đếm bằng code (0 LLM)."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "question": {"type": "string"},
                "terms": {"type": "array", "items": {"type": "string"},
                          "description": "Từ khoá BẮT BUỘC có đủ (mặc định rút từ câu hỏi)"},
                "since": {"type": "string", "description": "YYYY-MM-DD hoặc '90d'"},
                "until": {"type": "string", "description": "YYYY-MM-DD"},
                "max_calls": {"type": "integer", "default": 8},
                "llm": {"type": "boolean", "default": True},
            },
            "required": ["question"],
        },
    },
    {
        "name": "conjecture_brief",
        "description": (
            "SINH GIẢ THUYẾT Ý TƯỞNG từ vault (0 LLM): ghép VẤN ĐỀ (trang ⚠️ + hạt giống "
            "_meta/problem-seeds.md) × NĂNG LỰC (paper/model/công cụ) mà vault CHƯA nối, trả ứng "
            "viên + bằng chứng + hướng dẫn viết thẻ. Gọi khi người dùng muốn brainstorm ý tưởng / "
            "giả thuyết / cơ hội từ những gì đã thu thập. Sau đó viết thẻ rồi gọi conjecture_save."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "focus": {"type": "string",
                          "description": "Chỉ xét vấn đề chứa MỌI từ này (vd 'gấu Hokkaido')"},
                "n": {"type": "integer", "default": 8},
                "mode": {
                    "type": "string", "enum": ["pairs", "transfer", "typed"], "default": "pairs",
                    "description": (
                        "pairs = vấn đề × năng lực chưa nối · transfer = DỊCH một kết quả đã có "
                        "ở lĩnh vực A sang vấn đề cùng lỗi ở lĩnh vực B (thẻ cần mapping A↔B) · "
                        "typed = như transfer nhưng ghép theo LOẠI LỖI chung + chỉ số đúng chiều "
                        "(lớp quan hệ có kiểu), không theo độ giống câu chữ"),
                },
            },
        },
    },
    {
        "name": "conjecture_save",
        "description": (
            "Lưu THẺ GIẢ THUYẾT (từ conjecture_brief) và/hoặc KẾT QUẢ ĐẤU CẶP: server kiểm thẻ, "
            "chấm điểm (khả thi theo checklist, bằng chứng/độ nóng từ vault), ghi trang "
            "'Giả thuyết — …' + 'Bảng giả thuyết', cập nhật Elo; trả bảng xếp hạng + next_pairs "
            "cho vòng đấu tiếp. matches = [{a, b, winner: a|b|tie}]."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "cards": {"type": "array", "items": {"type": "object"}},
                "matches": {"type": "array", "items": {"type": "object"}},
            },
        },
    },
    {
        "name": "conjecture_plan",
        "description": (
            "CHỌN Ý NÊN THỬ TIẾP từ Bảng giả thuyết (kiểu ACORN, 0 LLM): ước xác suất mỗi ý qua "
            "bài thử nhỏ nhất (tự hiệu chỉnh từ ý đã xác-nhận / bác-bỏ), chọn bộ ý trong ngân sách "
            "tuần sao cho mỗi vấn đề có khả năng thành công cao nhất, ý cùng vấn đề giảm điểm, + 1 "
            "suất ngẫu nhiên. Gọi khi người dùng hỏi 'nên thử ý nào', hoặc báo kết quả thử một "
            "ý (updates) — server ghi nhãn rồi lập lại bộ và cập nhật bảng."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "weeks": {"type": "number", "default": 4,
                          "description": "Ngân sách thời gian (tuần)"},
                "updates": {
                    "type": "array",
                    "items": {"type": "object", "properties": {
                        "page": {"type": "string"},
                        "status": {"type": "string",
                                   "enum": ["đề-xuất", "đang-thử", "xác-nhận", "bác-bỏ"]}}},
                    "description": "Đổi trạng thái trước khi lập bộ (vd thử xong → bác-bỏ)",
                },
                "write": {"type": "boolean", "default": True,
                          "description": "Ghi lại 'Bảng giả thuyết' (mục Nên thử tiếp)"},
            },
        },
    },
    {
        "name": "radar_focus",
        "description": (
            "TIÊU ĐIỂM RADAR THEO MỤC TIÊU (0 LLM, kiểu ACORN): tin thô hôm nay nào ĐÁNG ĐỌC "
            "TRƯỚC vì có thể đổi quyết định về giả thuyết (Bảng giả thuyết), hạt giống vấn đề hay "
            "mối quan tâm người dùng tự viết (_meta/focus-targets.md). Chọn không trùng chuyện + 1 "
            "tin ngẫu nhiên ngoài mục tiêu; kèm P(có tin đổi quyết định) theo mục tiêu. Gọi khi "
            "người dùng hỏi hôm nay có gì đáng đọc / quan trọng VỚI HỌ, hoặc trước báo cáo ngày."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "days": {"type": "integer", "default": 1, "description": "Cửa sổ ngày tin thô"},
                "k": {"type": "integer", "default": 5, "description": "Số tin đọc trước"},
            },
        },
    },
    {
        "name": "radar_today",
        "description": (
            "TIN TRONG KHUNG GIỜ, XẾP THEO ĐIỂM CHẤT LƯỢNG (0 LLM): lọc tin thô 00_Inbox theo giờ "
            "đăng, mặc định từ 00:00 hôm nay (giờ Nhật) tới bây giờ, MỌI nguồn (paper, repo, bản "
            "phát hành, bảo mật, kỹ thuật; kinh doanh/chính sách xếp cuối), gộp tin trùng, điểm "
            "cao trước; trả items (kind, score, signal, also) + bản nháp mẫu Report_TechNews đã "
            "điền sẵn 'Điểm nóng'. Gọi khi người dùng hỏi 'hôm nay có gì', 'tin ngày X'; hỏi 'gần "
            "đây / tuần này có gì hay' → hours=168. KHÔNG dùng 'Bảng tin nổi cộm' cho các câu này. "
            "0 tin → nightly chưa chạy: bảo người dùng git pull hoặc sb radar crawl."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "date": {"type": "string", "description": "Trọn ngày YYYY-MM-DD (tuỳ chọn)"},
                "hours": {"type": "number", "default": 0, "description": "N giờ gần nhất"},
                "tz": {"type": "string", "default": "Asia/Tokyo"},
                "all_sources": {"type": "boolean", "default": True,
                                "description": "false = chỉ tin tức (bỏ arXiv + GitHub)"},
                "limit": {"type": "integer", "default": 60,
                          "description": "Tối đa số tin trả về (điểm cao trước)"},
            },
        },
    },
    {
        "name": "radar_focus_feedback",
        "description": (
            "Ghi phản hồi của NGƯỜI DÙNG cho một tin thô (hữu ích / không) để radar_focus hiệu "
            "chỉnh lần sau. Chỉ gọi khi người dùng tự nói tin nào hữu ích hay không — không đoán."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "note": {"type": "string", "description": "slug note thô trong 00_Inbox"},
                "useful": {"type": "boolean"},
                "target": {"type": "string", "description": "Mục tiêu liên quan (tuỳ chọn)"},
            },
            "required": ["note", "useful"],
        },
    },
    {
        "name": "capture_from_url",
        "description": (
            "THÊM 1 NGUỒN WEB vào bộ não: lưu nguồn THÔ vào 00_Inbox/ RỒI INGEST vào wiki trong "
            "CÙNG lượt (ingest=true mặc định). Người dùng nói 'thêm/add/lưu vào vault|wiki|não' = "
            "cả 2 bước — làm tiếp theo 'ingest' trả về NGAY, KHÔNG dừng ở Inbox, KHÔNG hỏi lại. "
            "ingest=false CHỈ khi người dùng nói rõ 'chỉ lưu / đọc sau'. arXiv (abs/pdf/html, "
            "alphaXiv, HF Papers) + trang paper publisher (ACM/IEEE/Springer/OpenReview/ACL…) + "
            "link PDF: tự lấy TOÀN VĂN (HTML → PDF → bản mở qua Semantic Scholar/arXiv). Trả "
            "`verify_required` khi chỉ có tóm tắt/phần đầu (paywall) → làm theo trước khi viết. "
            "Capture lại URL của note chỉ-tóm-tắt = thử nâng cấp toàn văn tại chỗ."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "url": {"type": "string"},
                "ingest": {"type": "boolean", "default": True,
                           "description": "false = chỉ lưu thô (người dùng nói 'đọc sau')"},
            },
            "required": ["url"],
        },
    },
    {
        "name": "capture_file",
        "description": (
            "THÊM 1 FILE (.docx/.xlsx/.pptx/.pdf) vào bộ não: trích text → note 00_Inbox/ RỒI "
            "INGEST vào wiki trong cùng lượt (ingest=true mặc định, như capture_from_url). "
            ".pdf cần 'uv sync --extra pdf'."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "path": {"type": "string", "description": "Đường dẫn file"},
                "ingest": {"type": "boolean", "default": True},
            },
            "required": ["path"],
        },
    },
    {
        "name": "capture_text",
        "description": (
            "Người dùng DÁN NỘI DUNG (tài liệu, bản thảo, đặc tả, ghi chú dài) và muốn đưa vào "
            "bộ não → GỌI TOOL NÀY TRƯỚC: lưu NGUYÊN VĂN thành nguồn thô 00_Inbox/ rồi INGEST "
            "trong cùng lượt (như capture_from_url). KHÔNG wiki_save thẳng nội dung dán: không có "
            "nguồn thô thì không đo được trang tách đã BỎ SÓT gì, và trang sẽ không truy được "
            "nguồn. Sau đó mỗi trang wiki_save với sources=[saved_path] — TÁCH theo khái niệm, "
            "MỖI Ý CHỈ Ở MỘT TRANG (trang khác [[link]] tới), không dồn cả tài liệu vào 1 trang."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "content": {"type": "string", "description": "Nguyên văn nội dung người dùng dán"},
                "title": {"type": "string", "description": "Tên nguồn (mặc định: dòng đầu)"},
                "ingest": {"type": "boolean", "default": True},
            },
            "required": ["content"],
        },
    },
]


def _vault_focus(vault_path: Path) -> str:
    """TRỌNG TÂM của vault này. 2 server (secondbrain/tech-radar) DÙNG CHUNG code, chỉ khác
    SB_VAULT_PATH → mô tả tool phải TỰ NHẬN DIỆN, nếu không agent thấy 2 tool giống hệt và không
    biết cái nào giữ gì mà chủ động gọi đúng (vd hỏi 'công nghệ mới' → phải chọn tech-radar)."""
    import os

    label = os.getenv("SB_VAULT_LABEL", "").strip()
    if label:
        return label
    if "radar" in vault_path.name.lower():
        return (
            "TIN CÔNG NGHỆ / AI mới nhất (Tech Radar) — dùng cho MỌI câu hỏi về công nghệ, AI, "
            "IT, 'gần đây có gì mới', xu hướng, tin tức"
        )
    return "KIẾN THỨC CÁ NHÂN của chủ nhân (concept, ghi chú, dự án đã tổng hợp)"


def _tools_for(vault_path: Path) -> list[dict]:
    """_TOOLS nhưng mô tả read_brain/wiki_query GẮN trọng tâm vault + trigger rõ → agent chủ động
    gọi đúng server TRƯỚC khi search web (client nào cũng đọc mô tả này, kể cả Antigravity)."""
    focus = _vault_focus(vault_path)
    tools = [dict(t) for t in _TOOLS]
    for t in tools:
        if t["name"] == "read_brain":
            t["description"] = (
                f"TRA CỨU vault này TRƯỚC KHI search web hay tự trả lời. Vault chứa: {focus}. "
                "Gọi NGAY khi người dùng hỏi về chủ đề trong vault (kể cả 'gần đây có công nghệ/"
                "AI gì mới'). Trả trang liên quan + trích nguồn. Câu hỏi dạng BÁO CÁO → kết quả "
                "kèm 'report_template' + 'report_hint' → PHẢI điền theo mẫu đó (giữ bảng, nguồn)."
            )
        elif t["name"] == "wiki_query":
            t["description"] = (
                f"Hybrid search (index-first) trên _Wiki của vault này. Vault chứa: {focus}. "
                "Lấy trang liên quan để tổng hợp — TRA Ở ĐÂY TRƯỚC khi web search. Câu hỏi dạng "
                "BÁO CÁO → kèm 'report_template' → điền theo mẫu (giữ bảng, trích [[nguồn]])."
            )
    return tools


# Client MCP CHẶN kết quả tool quá dài (Claude Code mặc định ~25k token → "exceeds maximum allowed
# tokens", agent không đọc được chữ nào). capture paper arXiv 60–160 KB từng nhét NGUYÊN VĂN vào 1
# phản hồi → ingest qua MCP hỏng chắc với mọi paper dài (2026-11-30, 6/6 paper NeurIPS). Thân dài
# gửi theo LÁT + `next_offset` để agent đọc tiếp — tài liệu dài là MÔI TRƯỜNG để duyệt dần
# (Recursive Language Models, NeurIPS 2026), không phải 1 khối nhồi vào ngữ cảnh.
_READ_BUDGET = 30_000


def _slice_body(body: str, offset: int = 0, budget: int = _READ_BUDGET) -> dict:
    """Lát `body[offset:]` dài ≤ `budget` ký tự, cắt ở cuối dòng nếu được. Còn chữ phía sau →
    kèm `truncated`/`next_offset`/`total_chars` để gọi tiếp."""
    offset = max(0, int(offset or 0))
    end = min(len(body), offset + max(0, budget))
    if end < len(body):
        nl = body.rfind("\n", offset + budget // 2, end)     # không cắt giữa câu nếu tránh được
        if nl > offset:
            end = nl + 1
    out: dict = {"body": body[offset:end]}
    if end < len(body):
        out.update(truncated=True, next_offset=end, total_chars=len(body))
    return out


def _report_scaffold(query: str) -> dict:
    """Câu hỏi dạng BÁO CÁO (news/deepdive/daily/compare/decision) → trả kèm MẪU + hint để agent
    ĐIỀN theo mẫu, KỂ CẢ khi nó gọi read_brain/wiki_query (không riêng wiki_ask) → luôn 'chịu dùng
    template'. Câu hỏi thường (qa) → {} (không nhồi mẫu)."""
    from . import wiki

    mode, template = wiki.report_template("auto", query or "")
    if mode == "qa":
        return {}
    skeleton = template.format(question=query or "", src="(dùng 'context'/'pages' ở trên)")
    return {
        "mode": mode,
        "report_template": skeleton,
        "report_hint": (
            f"Câu hỏi này là dạng BÁO CÁO '{mode}'. HÃY trả lời theo ĐÚNG 'report_template': "
            "giữ tiêu đề ## và BẢNG, điền từ dữ liệu trên, trích [[nguồn]] từng ô, KHÔNG bịa.\n"
            f"IMPORTANT: This is a REPORT question (mode={mode}). You MUST format your answer "
            "EXACTLY following the 'report_template' above: keep ALL ## headings and table "
            "structures, fill in data from the 'pages'/'context' provided, cite [[sources]] in "
            "every cell. Do NOT skip the template or answer in plain text."
        ),
    }


class MCPServer:
    """MCP Server — LLM-Wiki bridge (markdown-first, 0 Neo4j)."""

    def __init__(self, vault_path: Path = None):
        self.vault_path = vault_path or Path(__file__).parent.parent.parent / "vault"
        logger.info(f"MCP Server initialized. Vault: {self.vault_path}")

    def close(self):
        """Không còn tài nguyên dài hạn (Neo4j đã gỡ) — giữ cho tương thích."""

    def handle_request(self, request: MCPRequest) -> MCPResponse:
        try:
            method = request.method
            params = request.params or {}

            if method == "initialize":
                # ECHO phiên bản client yêu cầu (client mới dùng 2025-11-25; nếu ta cứ trả
                # 2024-11-05 cứng thì client bản mới ngắt kết nối ngay sau initialize → "timeout").
                client_ver = (params.get("protocolVersion") or "2024-11-05")
                return MCPResponse(
                    result={
                        "protocolVersion": client_ver,
                        "capabilities": {"tools": {}},
                        "serverInfo": {"name": "secondbrain", "version": "2.0.0"},
                    },
                    id=request.id,
                )
            if method == "initialized":
                return MCPResponse(result={}, id=request.id)
            if method == "tools/list":
                return MCPResponse(result={"tools": _tools_for(self.vault_path)}, id=request.id)

            if method == "tools/call":
                # Đợi warm-up nền (nếu đang chạy) thay vì dựng cache SONG SONG 2 lần trên CPU.
                # Giới hạn chờ < timeout client (~140s) để không treo vô hạn.
                _WARM_DONE.wait(timeout=float(os.environ.get("SB_MCP_WARMUP_WAIT", "100")))
                tool_name = params.get("name")
                args = params.get("arguments", {})
                result = self._dispatch(tool_name, args)
                if result is None:
                    return MCPResponse(
                        error={"code": -32601, "message": f"Tool not found: {tool_name}"},
                        id=request.id,
                    )
                return MCPResponse(
                    result={"content": [
                        {"type": "text", "text": json.dumps(result, ensure_ascii=False)}
                    ]},
                    id=request.id,
                )

            # Legacy direct method dispatch
            result = self._dispatch(method, params)
            if result is None:
                return MCPResponse(
                    error={"code": -32601, "message": f"Method not found: {method}"},
                    id=request.id,
                )
            return MCPResponse(result=result, id=request.id)

        except Exception as e:
            logger.exception(f"Error handling request: {request.method}")
            return MCPResponse(error={"code": -32603, "message": str(e)}, id=request.id)

    def _dispatch(self, name: str, args: dict) -> Any:
        """Route tool → method. Trả None nếu `name` không có trong bảng (⇒ 'tool not found').

        Dispatch TABLE thay 15 nhánh if — mỗi handler nhận `args` (dict) và tự bóc tham số.
        Thêm tool mới = thêm 1 dòng; giữ nguyên semantics None-⇒-not-found ở caller (§tools/call).
        """
        handlers = {
            "read_brain": lambda a: self.read_brain(a.get("query")),
            "reflect_to_brain": lambda a: self.reflect_to_brain(
                a.get("content"), a.get("note_path")),
            "save_learning": lambda a: self.save_learning(
                question=a.get("question", ""), answer=a.get("answer", ""),
                tags=a.get("tags"), title=a.get("title")),
            "list_notes": lambda a: self.list_notes(a.get("folder", "00_Inbox")),
            "wiki_ingest": lambda a: self.wiki_ingest(a.get("source"), a.get("title")),
            "wiki_query": lambda a: self.wiki_query(a.get("question"), a.get("k", 8)),
            "wiki_ask": lambda a: self.wiki_ask(
                a.get("question"), a.get("mode", "auto"), a.get("k", 8)),
            "wiki_read": lambda a: self.wiki_read(a.get("paths") or [], a.get("offset", 0)),
            "wiki_grep": lambda a: self.wiki_grep(
                a.get("pattern", ""), a.get("scope", "all"), bool(a.get("regex", False)),
                a.get("max_hits", 30)),
            "wiki_save": lambda a: self.wiki_save(
                a.get("title"), a.get("body"), a.get("sources"), a.get("aliases"),
                a.get("type"), a.get("summary")),
            "wiki_update": lambda a: self.wiki_update(
                a.get("title"), a.get("new_info"), a.get("sources"), a.get("contradicts")),
            "wiki_supersede": lambda a: self.wiki_supersede(
                a.get("title"), a.get("old_claim"), a.get("new_claim"), a.get("sources")),
            "wiki_lint": lambda a: self.wiki_lint(),
            "wiki_dream": lambda a: self.wiki_dream(a.get("threshold", 0.55)),
            "conjecture_brief": lambda a: self.conjecture_brief(
                a.get("focus", ""), a.get("n", 8), a.get("mode", "pairs")),
            "conjecture_save": lambda a: self.conjecture_save(a.get("cards"), a.get("matches")),
            "wiki_deep": lambda a: self.wiki_deep(
                a.get("question", ""), a.get("terms"), a.get("since", ""), a.get("until", ""),
                a.get("max_calls", 8), a.get("llm", True)),
            "conjecture_plan": lambda a: self.conjecture_plan(
                a.get("weeks", 4), a.get("updates"), a.get("write", True)),
            "radar_focus": lambda a: self.radar_focus(a.get("days", 1), a.get("k", 5)),
            "radar_today": lambda a: self.radar_today(
                a.get("date", ""), a.get("hours", 0), a.get("tz", "Asia/Tokyo"),
                a.get("all_sources", True), a.get("limit", 60)),
            "radar_focus_feedback": lambda a: self.radar_focus_feedback(
                a.get("note", ""), a.get("useful", True), a.get("target", "")),
            "capture_from_url": lambda a: self.capture_from_url(
                a.get("url"), a.get("ingest", True)),
            "capture_file": lambda a: self.capture_file(a.get("path"), a.get("ingest", True)),
            "capture_text": lambda a: self.capture_text(
                a.get("content", ""), a.get("title"), a.get("ingest", True)),
        }
        handler = handlers.get(name)
        return handler(args) if handler else None

    # ── search / write ────────────────────────────────────────────────────────
    def read_brain(self, query: str, depth: int = 1) -> dict:
        """Tra bộ não: query WIKI trước (index-first, hybrid, đã cache). Fallback note raw.

        Tiêm 'Hồ sơ chủ nhân' (_Persona.md) lên đầu → câu trả lời mang chất 'AI của [Tên]'.
        """
        from . import wiki

        context, entities = [], []
        mode, _ = wiki.report_template("auto", query or "")
        is_report = mode != "qa"
        top_k = 8 if is_report else max(depth + 2, 3)   # báo cáo → tra RỘNG hơn để đủ chất liệu
        persona = wiki.load_persona(self.vault_path)
        if persona:
            context.append(f"# Hồ sơ chủ nhân (persona)\n\n{persona}")
        try:
            res = wiki.query_context(self.vault_path, query, k=top_k, full_body=True)
            pages = res.get("pages", [])
            if is_report:                    # cáo phó/sự kiện/tuyển dụng xuống cuối → tech dẫn
                pages = wiki.deprioritize_noise(pages)
            for p in pages:
                if p.get("body_omitted"):        # hết ngân sách → THẺ: nói trang có gì để đi tiếp
                    outline = " · ".join(p.get("outline") or []) or "(không có mục)"
                    context.append(
                        f"# {p['title']} (chỉ THẺ — gọi wiki_read(['{p['title']}']) nếu cần)\n\n"
                        f"{p.get('snippet', '')}\n\nMục: {outline}")
                else:
                    context.append(f"# {p['title']}\n\n{p.get('body') or p.get('snippet', '')}")
                if sib := p.get("same_source"):
                    # Trang ANH EM cùng nguồn thô: 1 paper hay bị chẻ thành nhiều trang khái niệm,
                    # agent phải biết mà `wiki_read` tiếp thay vì tưởng đã đọc hết về nguồn đó.
                    context[-1] += f"\n\n↔ Cùng nguồn thô: {' · '.join(sib)} (wiki_read để đọc)"
                entities.append(p["title"])
            if not entities:                      # wiki chưa có trang liên quan → quét note raw
                ctx, entities = self._raw_keyword_search(query, top_k)
                context.extend(ctx)
        except Exception as e:
            logger.warning(f"read_brain error: {e}")
            context.append(f"Error searching brain: {e}")
        return {
            "context": context,
            "entities": list(dict.fromkeys(entities)),
            "graph_paths": [],
            "found": len(entities) > 0 or bool(persona),
            **_report_scaffold(query),      # câu hỏi dạng báo cáo → kèm mẫu để điền theo
        }

    def _raw_keyword_search(self, query: str, top_k: int) -> tuple[list[str], list[str]]:
        """Fallback 0-embedding: quét nguồn raw (ngoài _Wiki) bằng keyword overlap."""
        from .vault_io import load_note
        from .wiki.rawindex import raw_term_hits

        q_terms = {t for t in query.lower().split() if len(t) > 2}
        # Đếm từ khớp bằng chỉ mục FTS5 — không đọc toàn bộ note thô mỗi lần gọi.
        ranked = sorted(raw_term_hits(self.vault_path, q_terms).items(), key=lambda x: x[0])
        ranked.sort(key=lambda x: x[1], reverse=True)
        top = [(load_note(p), c / max(len(q_terms), 1)) for p, c in ranked[:top_k]]
        return ([f"# {n.title}\n\n{n.body[:600].strip()}" for n, _ in top],
                [n.title for n, _ in top])

    def reflect_to_brain(self, content: str, note_path: str | None = None) -> dict:
        """Write/update note in Obsidian vault. Zero LLM calls."""
        import urllib.parse
        from datetime import datetime

        if note_path is None:
            timestamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
            note_path = self.vault_path / "00_Inbox" / f"auto_{timestamp}.md"
        else:
            note_path = self.vault_path / note_path
        # Guardrail: chặn path-traversal — KHÔNG cho ghi ra ngoài vault (../../etc...).
        base = self.vault_path.resolve()
        if base != note_path.resolve() and base not in note_path.resolve().parents:
            return {"status": "rejected", "reason": "path ngoài vault", "path": str(note_path)}
        note_path.parent.mkdir(parents=True, exist_ok=True)
        status = "created" if not note_path.exists() else "updated"
        note_path.write_text(content, encoding="utf-8")
        rel = str(note_path.relative_to(self.vault_path)).replace("\\", "/")
        obsidian_uri = (
            f"obsidian://open?vault={urllib.parse.quote(self.vault_path.name)}"
            f"&file={urllib.parse.quote(rel)}"
        )
        logger.info(f"Reflected to brain: {rel}")
        return {"path": rel, "status": status, "obsidian_uri": obsidian_uri}

    def save_learning(
        self, question: str, answer: str,
        tags: list[str] | None = None, title: str | None = None,
    ) -> dict:
        """Q&A → trang note trong _Wiki/ (LLM-owned) + auto-link [[wikilink]].

        Trước đây ghi vào 00_Inbox (lớp raw của user) → vi phạm guardrail 'LLM chỉ ghi _Wiki'.
        Nay đi qua wiki.write_page: title được sanitize, index rebuild, log ghi nhận.
        """
        from . import wiki

        if not title:
            first_line = question.strip().splitlines()[0][:80] if question.strip() else ""
            title = first_line or "Learning Note"
        resolved_tags = list(tags) if tags else []
        if "type/learning" not in resolved_tags:
            resolved_tags = ["type/learning", *resolved_tags]
        body = "\n".join([
            f"# {title}", "", "## Câu hỏi", "", question.strip(), "",
            "## Kiến thức", "", answer.strip(),
        ])
        res = wiki.write_page(
            self.vault_path, title, body, page_type="note", tags=resolved_tags
        )
        wiki.log_event(
            self.vault_path, "save", res["title"], f"→ [[{res['title']}]] ({res['action']})"
        )
        res["path"] = str(Path(res["page"]).relative_to(self.vault_path)).replace("\\", "/")
        try:
            res["linked_to"] = self._inject_related_links(Path(res["page"]))
        except Exception as e:
            logger.debug(f"auto-link skipped: {e}")
        return res

    def _inject_related_links(self, note_path: Path, max_links: int = 5) -> list[str]:
        """Thêm mục '## Liên quan' với [[wikilink]] tới note 'strong' (cosine, 0 LLM)."""
        from . import vault_io
        from .linking import find_related

        note = vault_io.load_note(note_path)
        if "## Liên quan" in note.body:
            return []
        related = find_related(note, self.vault_path)
        strong = [r.note.title for r in related if r.strength == "strong"][:max_links]
        if not strong:
            return []
        links_block = "\n## Liên quan\n" + "\n".join(f"- [[{t}]]" for t in strong) + "\n"
        with open(note_path, "a", encoding="utf-8") as f:
            f.write(links_block)
        return strong

    def list_notes(self, folder: str = "00_Inbox") -> dict:
        try:
            from . import vault_io, wiki

            folder_path = self.vault_path / folder
            if not folder_path.is_dir():
                return {"folder": folder, "notes": []}
            notes = [
                {
                    "name": note.title,
                    "path": str(note.path.relative_to(self.vault_path)),
                    "tags": note.tags,
                    "status": note.meta.get("status"),
                    # Đồng bộ với web IngestPanel: frontmatter wiki_status HOẶC ledger.
                    "ingested": wiki.is_source_ingested(self.vault_path, note.path),
                    "wiki_status": note.meta.get("wiki_status"),
                }
                for note in vault_io.iter_notes(folder_path)
            ]
            return {"folder": folder, "notes": notes}
        except Exception as e:
            logger.warning(f"list_notes error: {e}")
            return {"folder": folder, "notes": []}

    # ── wiki ────────────────────────────────────────────────────────────────────
    def wiki_ingest(self, source: str, title: str | None = None) -> dict:
        from . import wiki
        from .agent_host import client_label, should_delegate_to_agent

        if not source:
            return {"error": "source required"}
        # MCP dưới IDE agent (Cursor / Claude Code / Antigravity…): LLM do host lo → delegate.
        if should_delegate_to_agent():
            from .vault_io import load_note

            host = client_label()
            src_path = Path(source) if Path(source).is_absolute() else self.vault_path / source
            content, src_meta = "", {}
            try:
                src_note = load_note(src_path)
                content, src_meta = src_note.body, src_note.meta
            except Exception as e:  # noqa: BLE001
                logger.warning(f"wiki_ingest đọc nguồn lỗi: {e}")
            existing = wiki.page_digest(self.vault_path)
            outline = [
                ln.strip() for ln in content.splitlines() if ln.lstrip().startswith("#")
            ][:40]
            min_pages = wiki.suggested_min_pages(content)   # dùng CHUNG với kiểm độ phủ wiki_save
            # Trích nguồn inline = link URL GỐC (wiki chỉ [[link]] trang wiki — quy ước 2026-09-20).
            src_url = str(src_meta.get("source") or "").strip()
            label = src_path.stem.replace("_", " ")
            cite = f"[{label}]({src_url})" if src_url.startswith(("http://", "https://")) else label
            fulltext_warning = (
                "Nguồn CHỈ có tóm tắt / phần đầu (fulltext: false — trả phí hoặc không tải được). "
                "TRƯỚC khi viết: (1) web search bản MỞ (arXiv/OpenReview/trang tác giả/PMC) → "
                "capture_from_url bản đó rồi ingest từ note mới; (2) không có bản mở → kiểm chứng "
                "từng claim/số liệu bằng ≥1 nguồn độc lập, chỉ ghi điều kiểm được, claim chưa kiểm "
                "được để trong '> [!warning] Chưa kiểm chứng (nguồn trả phí)'. Báo người dùng."
                if src_meta.get("fulltext") is False else "")
            head = _slice_body(content)
            if head.get("truncated"):
                fulltext_warning = (
                    f"{fulltext_warning}\n⚠️ " if fulltext_warning else ""
                ) + (
                    f"Nguồn dài {head['total_chars']:,} ký tự — source_content mới là "
                    f"{len(head['body']):,} ký tự ĐẦU. ĐỌC TIẾP: wiki_read(['{source}'], "
                    f"offset={head['next_offset']}) rồi theo 'next_offset' tới HẾT, TRƯỚC khi "
                    "viết trang (phương pháp/thí nghiệm/bảng số thường nằm ở phần sau)."
                )
            return {
                "action": "delegate_to_agent",
                "client": host,
                "message": (
                    f"{host} quản lý LLM nên wiki_ingest KHÔNG tự gọi API (.env). "
                    "Bạn tự làm theo 4 BƯỚC:\n"
                    f"1) PHÂN RÃ (concept-level, KHÔNG theo section): tách nguồn thành "
                    f"NHIỀU trang — nguồn này nên ≥{min_pages} trang. "
                    "QUY TẮC 7 TIÊU CHÍ cho mỗi concept X tìm thấy:\n"
                    "   a) Reusability: nguồn KHÁC có thể nhắc X? → tách\n"
                    "   b) Đã tồn tại: X có trang rồi → UPDATE (wiki_update), KHÔNG tạo mới\n"
                    "   c) Named: X có tên riêng (method/dataset/tool)? → tách\n"
                    "   d) Kích thước: đủ ≥300 từ cho 1 trang? Nếu <300 → giữ trong anchor\n"
                    "   e) Source count: chỉ 1 nguồn nói về X → GIỮ trong anchor; "
                    "≥2 nguồn → tách riêng (grow on demand)\n"
                    "   f) Scope: tổng quát → tách; cụ thể cho nguồn → giữ\n"
                    "   g) Graph hub: X sẽ là hub (nhiều link) hay leaf?\n"
                    "   Scoring ≥4 'tách' → tách riêng. "
                    "LOẠI TRANG: A=Anchor (luôn có), B=Sub-concept, C=Entity, D=Update, E=NOOP.\n"
                    "   ANTI-PATTERN CẤM: 1 paper=1 trang | tách theo section | "
                    "mỗi claim=1 trang | copy nguyên text.\n"
                    "2) ĐỐI CHIẾU (ADD/UPDATE/NOOP — Mem0): với MỖI khái niệm soi existing_pages. "
                    "CHƯA có → ADD (wiki_save trang mới). ĐÃ có trang → đừng tạo trùng: hoặc "
                    "wiki_query đọc trang cũ rồi wiki_save body ĐÃ TÍCH HỢP, hoặc wiki_update "
                    "(chỉ thêm 1 ý). Trùng hẳn, 0 info mới → NOOP (bỏ qua).\n"
                    "3) MÂU THUẪN/ĐÈ: info mới TRÁI claim cũ → wiki_update(contradicts=claim_cũ) "
                    "(gắn cờ ⚠️ cho người duyệt); claim cũ SAI/lỗi thời → wiki_supersede (đưa cũ "
                    "vào lịch sử). NỐI link 2 chiều (wiki_save tự nối qua auto_linked).\n"
                    "4) LƯU + LAN TOẢ: wiki_save (ADD/ghi đè) / wiki_update (bổ sung) mỗi trang. "
                    "Đọc review_neighbors trả về → rà các trang trỏ tới trang vừa đổi (cập nhật "
                    "bộ nhớ sau update). Diễn giải tiếng Việt, giữ thuật ngữ Anh.\n"
                    "QUY TẮC CHẤT LƯỢNG (bắt buộc):\n"
                    "   • CHỈ viết điều source_content NÓI. Kiến thức nền ngoài nguồn: bỏ, hoặc "
                    "ghi rõ '(kiến thức nền, không từ nguồn)'. KHÔNG bịa số liệu/tác giả/năm.\n"
                    f"   • Trích nguồn inline `{cite}` sau ý quan trọng — KHÔNG [[link]] sang note "
                    "thô (wiki chỉ [[link]] trang wiki); "
                    "wiki_save(sources=[source], type=concept|entity, summary=1 dòng ≤160 ký "
                    "tự, aliases=[bản dịch/viết tắt]).\n"
                    "   • Định lượng giữ NGUYÊN VĂN: số, bảng kết quả, công thức LaTeX $...$.\n"
                    "   • Paper: đủ vấn đề → phương pháp (từng bước) → thí nghiệm/số liệu → "
                    "hạn chế.\n"
                    "   • '## Liên quan' CHỈ trang THẬT SỰ liên quan có trong existing_pages — "
                    "không nối cho có.\n"
                    "   • Xong: báo người dùng danh sách trang + điều CHƯA có trong nguồn."
                    + (f"\n⚠️ {fulltext_warning}" if fulltext_warning else "")
                ),
                "source": source,
                "cite": cite,
                "source_content": head["body"],
                **({"source_next_offset": head["next_offset"],
                    "source_total_chars": head["total_chars"]} if head.get("truncated") else {}),
                "source_outline": outline,
                "suggested_min_pages": min_pages,
                "existing_pages": existing,
            }
        return wiki.ingest(
            self.vault_path, source, page_title=title or None, verify=True,
        )

    def wiki_query(self, question: str, k: int = 8) -> dict:   # khớp default trong inputSchema
        from . import wiki

        res = wiki.query_context(self.vault_path, question or "", k=k)
        res.update(_report_scaffold(question or ""))   # dạng báo cáo → kèm mẫu để điền theo
        return res

    def wiki_ask(self, question: str, mode: str = "auto", k: int = 8) -> dict:
        """Trả MẪU BÁO CÁO đúng loại + nguồn để agent TỰ ĐIỀN (giữ template, trích [[...]] từng ô).

        Không gọi LLM server-side → agent (Claude/Antigravity) tự viết theo mẫu bằng giọng của nó
        → mọi client đều 'chịu dùng template' khi báo cáo, không cần Gemini key.
        """
        from . import wiki

        m, template = wiki.report_template(mode, question or "")
        res = wiki.query_context(self.vault_path, question or "", k=k, full_body=True)
        pages = res.get("pages", [])
        if m != "qa":                        # báo cáo → nội dung kỹ thuật dẫn, meta xuống cuối
            pages = wiki.deprioritize_noise(pages)
        skeleton = template.format(question=question or "", src="(điền từ trường 'pages' bên dưới)")
        return {
            "mode": m,
            "report_template": skeleton,
            "pages": pages,
            "found": res.get("found", False),
            "instruction": (
                f"Viết báo cáo theo ĐÚNG report_template (mode={m}): giữ nguyên tiêu đề ## và "
                "BẢNG, điền từ 'pages', trích [[Tên trang]] từng ô, KHÔNG bịa; thiếu → 'chưa rõ'. "
                "Trang có `body_omitted` hoặc `body_trimmed` chỉ kèm phần liên quan nhất + "
                "`outline` (danh sách mục) → cần thêm thì gọi wiki_read([tên trang]), đừng đoán."
            ),
        }

    def wiki_read(self, paths: list[str], offset: int = 0) -> dict:
        """Compositional retrieval (agent-native): đọc full trang + trả 'links' [[RA]] để agent
        ĐI THEO sang trang liên quan (câu đa-hop). Lặp wiki_query→wiki_read→theo link→wiki_read.

        Tổng thân trả về ≤ `_READ_BUDGET` ký tự (giới hạn client MCP): trang dài trả lát đầu +
        `next_offset`; trang tới sau khi hết ngân sách chỉ còn `body_omitted` → đọc riêng."""
        from . import wiki

        pages = wiki.wiki_read(self.vault_path, paths or [])
        left = _READ_BUDGET
        for p in pages:
            body = p.get("body") or ""
            if left <= 0 and body:
                p.update(body="", body_omitted=True, total_chars=len(body))
                continue
            p.update(_slice_body(body, offset, left))
            left -= len(p["body"])
        return {
            "pages": pages,
            "found": bool(pages),
            "instruction": (
                "Đọc 'body' mỗi trang. Chưa đủ? ĐI THEO 'links' (wiki) HOẶC 'source:00_Inbox/...' "
                "(RAW — Reactive CEGAR / source dig). Gọi lại wiki_read. Trích [[Tên trang]] "
                "từng ý khi trả lời. Trang có 'next_offset' = thân còn tiếp → "
                "wiki_read([path đó], offset=next_offset); 'body_omitted' → wiki_read riêng nó."
            ),
        }

    def wiki_grep(
        self, pattern: str, scope: str = "all", regex: bool = False, max_hits: int = 30,
    ) -> dict:
        """Direct Corpus Interaction: grep chính xác trên wiki/nguồn thô (xem wiki.grep_corpus)."""
        from . import wiki

        res = wiki.grep_corpus(
            self.vault_path, pattern, scope=scope, regex=regex, max_hits=max_hits)
        if "error" not in res:
            res["instruction"] = (
                "Mỗi hit = 1 dòng khớp. Đọc ngữ cảnh: wiki_read([path]) (nguồn thô dài → theo "
                "'next_offset'). 0 khớp → thử từ khoá khác/viết tắt/regex, hoặc wiki_query "
                "(tìm theo nghĩa). Ghép nhiều manh mối: grep từng manh mối rồi giao 'files'."
            )
        return res

    def _capture_url_sources(
        self, sources: list[str] | None,
    ) -> tuple[list[str], list[str], list[str]]:
        """`sources` là URL chưa có bản thô → TỰ capture vào 00_Inbox (arXiv = TOÀN VĂN) rồi thay
        bằng slug note. Vì sao: agent hay ghi trang từ KIẾN THỨC MODEL rồi để URL ở `sources`
        (AWQ 2026-09-19) → không có bản thô để đối chiếu, lint báo 'nguồn không truy được'.
        Trả (sources đã thay, note vừa capture, lỗi capture)."""
        from . import capture

        out: list[str] = []
        captured: list[str] = []
        failed: list[str] = []
        for s in sources or []:
            s = str(s).strip()
            if not s.lower().startswith(("http://", "https://")):
                out.append(s)
                continue
            try:
                res = capture.capture_from_url(s, Path(self.vault_path), save=True)
            except Exception as e:  # noqa: BLE001 — offline/404: giữ URL, báo agent
                failed.append(f"{s} → {e}")
                out.append(s)
                continue
            slug = Path(res.saved_path or "").stem
            out.append(slug or s)
            if slug and not res.duplicate:
                captured.append(slug)
        return list(dict.fromkeys(out)), captured, failed

    def wiki_save(
        self, title: str, body: str, sources: list[str] | None = None,
        aliases: list[str] | None = None, page_type: str | None = None,
        summary: str | None = None,
    ) -> dict:
        from . import vault_io, wiki

        if not title or not body:
            return {"error": "title + body required"}
        sources, captured, cap_failed = self._capture_url_sources(sources)
        if page_type not in (None, "", "concept", "entity", "note"):
            return {"error": f"type không hợp lệ: {page_type!r} (concept|entity|note)"}
        # Mem0: quyết định ADD/UPDATE/NOOP TRƯỚC khi ghi (cảnh báo nếu khái niệm đã có trang).
        decision = wiki.resolve_action(self.vault_path, title, body=body)
        old_page = self.vault_path / "_Wiki" / f"{wiki.safe_title(title)}.md"
        old_body = vault_io.load_note(old_page).body if old_page.exists() else ""
        res = wiki.save_page(self.vault_path, title, body, sources=sources, aliases=aliases,
                             page_type=page_type or None, summary=summary, replace=True)
        if "error" in res:                     # body ghi đè quá ngắn → không ghi, trả hướng dẫn
            return res
        res["decision"] = decision["action"]
        # Ghi đè trang đã có = viết lại tại chỗ → soi cổng 0-LLM (KHÔNG chặn: agent có thể đang
        # sửa claim sai) và báo nếu rơi số liệu / link cũ / còn mục 'Cập nhật [ngày]'.
        if old_body and (warn := wiki.rewrite_guard(old_body, body, new_info=body)):
            res["rewrite_warning"] = (f"{warn} — nếu không cố ý, wiki_query đọc lại bản cũ và "
                                      "wiki_save bản giữ đủ.")
        if decision["action"] == "update":
            res["note"] = (
                f"Concept đã có trang [[{decision['target']}]] — vừa GHI ĐÈ. Nếu chỉ muốn "
                "BỔ SUNG (giữ nội dung cũ) thì dùng wiki_update(title, new_info)."
            )
        # A-MEM: tự nối 2 chiều tới trang giống nhất chưa nối → graph tự dày lên.
        res["auto_linked"] = wiki.evolve_neighbors(self.vault_path, title)
        # Luồng Antigravity: agent wiki_save thay wiki_ingest → đóng dấu raw Inbox (sources=)
        # để MCP list_notes thấy 'đã nạp' (không chỉ khi gọi wiki.ingest litellm).
        res["marked_sources"] = wiki.mark_sources_from_cites(self.vault_path, sources)
        if captured:                        # URL → vừa capture bản thô: trang phải viết TỪ nguồn
            res["captured_sources"] = captured
            res["next_step"] = (
                f"Nguồn vừa được lưu vào 00_Inbox: {', '.join(captured)}. CHƯA XONG: gọi "
                f"wiki_read(['{captured[0]}']) đọc TOÀN VĂN rồi wiki_save lại trang này viết theo "
                "nguồn (số liệu/công thức/hạn chế đúng như nguồn), không theo ký ức model."
            )
        if cap_failed:
            res["capture_failed"] = cap_failed
        # Độ phủ NGUỒN (0 LLM): trang mỏng so với nguồn / chưa tách đủ → BÁO + nói rõ thiếu gì.
        # Trước đây server im lặng nên 1 paper 65 KB gói trong 1 trang 4 KB vẫn "thành công".
        cov = [c for s in sources
               if not (c := wiki.source_coverage(self.vault_path, str(s))).get("error")]
        if cov:
            res["source_coverage"] = cov
        if (thin := [c for c in cov if c["thin"]]) and "next_step" not in res:
            c = thin[0]
            res["next_step"] = (
                f"CHƯA ĐỦ so với nguồn: {len(c['pages'])} trang đang trích "
                f"`{c['source']}` (nguồn {c['raw_words']} từ → nên ≥{c['suggested_min_pages']} "
                f"trang), số liệu phủ {c['numbers'][0]}/{c['numbers'][1]}, công thức "
                f"{c['formulas'][0]}/{c['formulas'][1]}. Đọc tiếp nguồn (wiki_read) rồi wiki_save "
                "bổ sung/TÁCH trang cho các ý trong `missing_facts` — giữ nguyên số và công thức."
            )
        elif (few := [c for c in cov if c.get("under_split")]) and "next_step" not in res:
            # "Nông mà không rỗng": đủ số chốt abstract nên không `thin`, nhưng 1 trang cho paper
            # 50 KB thì phần phương pháp/thí nghiệm mất hết. Đo thật: AWQ 7.434 từ → 1 trang.
            c = few[0]
            res["next_step"] = (
                f"CHƯA TÁCH ĐỦ: nguồn `{c['source']}` dài {c['raw_words']} từ mà chỉ có "
                f"{len(c['pages'])} trang (nên ≥{c['suggested_min_pages']}); số liệu phủ "
                f"{c['numbers'][0]}/{c['numbers'][1]}, công thức {c['formulas'][0]}/"
                f"{c['formulas'][1]}. Đọc tiếp nguồn (wiki_read) rồi TÁCH thêm trang theo khái "
                "niệm (vấn đề → phương pháp → thí nghiệm → hạn chế), giữ nguyên số/công thức."
            )
        # Trang DÀI mà KHÔNG có nguồn thô: thường là nội dung người dùng DÁN vào chat (ca ERCF
        # 2026-10-03 — 13/13 trang Gemini viết hôm đó đều `sources: []`). Không có nguồn thì không
        # đo được độ phủ khi tách → agent hoặc bỏ sót, hoặc dồn hết vào 1 trang cho chắc.
        if not sources and len(body) >= 6_000 and "next_step" not in res:
            res["next_step"] = (
                "Trang dài nhưng KHÔNG có nguồn thô. Nếu nội dung đến từ tài liệu người dùng dán: "
                "capture_text(content=<nguyên văn>) rồi wiki_save lại các trang với "
                "sources=[saved_path] — khi đó source_coverage báo được còn thiếu gì. Nếu đây là "
                "phần tổng hợp của chính bạn thì bỏ qua.")
        # Feedback ground-link: báo [[link]] trỏ trang chưa có + gợi ý tên gần đúng để agent sửa.
        chk = wiki.check_links(self.vault_path, body)
        res["broken_links"] = chk["broken_links"]
        res["link_suggestions"] = chk["suggestions"]
        if chk["broken_links"]:
            res["hint"] = (
                "Có [[link]] trỏ trang CHƯA tồn tại. Khái niệm đã có tên khác → sửa theo "
                "link_suggestions (ground); thật sự mới → wiki_save thêm trang đó."
            )
        return res

    def wiki_update(
        self, title: str, new_info: str, sources: list[str] | None = None,
        contradicts: str | None = None,
    ) -> dict:
        """CẬP NHẬT = SỬA TẠI CHỖ (OKF): đưa `new_info` vào đúng mục của trang, không nối đuôi.

        Server tự gọi LLM được → `merge_page(integrate=True)` (cổng 0-LLM; bị chặn → lùi về nối
        thêm, kèm `integrate_rejected`). Chạy dưới IDE agent (LLM là agent) → KHÔNG nối: trả
        `integrate_required` + thân trang để agent viết lại rồi `wiki_save`.
        `contradicts`: claim cũ mà info mới thay thế (sai/lỗi thời).
        """
        from . import wiki
        from .agent_host import should_delegate_to_agent
        from .vault_io import load_note

        if not title or not new_info:
            return {"error": "title + new_info required"}
        page = self.vault_path / "_Wiki" / f"{wiki.safe_title(title)}.md"
        if should_delegate_to_agent() and page.exists():
            cur = _slice_body(load_note(page).body)
            return {
                "action": "integrate_required", "title": wiki.safe_title(title),
                "current_body": cur["body"], "new_info": new_info,
                **({"truncated": True, "next_offset": cur["next_offset"]}
                   if cur.get("truncated") else {}),
                "contradicts": contradicts or "",
                "instructions": (
                    "SỬA TẠI CHỖ (chuẩn OKF), KHÔNG nối mục 'Cập nhật [ngày]': viết lại TOÀN BỘ "
                    "thân trang, đưa new_info vào ĐÚNG mục (sửa câu cũ / thêm câu, hàng bảng; mục "
                    "## mới chỉ khi chưa có mục hợp). GIỮ mọi fact, số liệu, công thức, bảng, "
                    "[[link]] cũ" + (" — trừ claim trong `contradicts`: THAY bằng info mới" if
                                     contradicts else "") + ". Trang đang có mục 'Cập nhật "
                    "[ngày]' cũ → gộp luôn vào đúng mục. Rồi gọi wiki_save(title, body, sources)"
                    + (". Thân bị cắt (truncated) → wiki_read phần còn lại trước khi viết."
                       if cur.get("truncated") else ".")
                ),
            }
        res = wiki.merge_page(
            self.vault_path, title, new_info, sources=sources, contradicts=contradicts,
            integrate=True,
        )
        res["auto_linked"] = wiki.evolve_neighbors(self.vault_path, title)
        res["marked_sources"] = wiki.mark_sources_from_cites(self.vault_path, sources)
        # Propagation: trang trỏ tới title có thể đang nhắc info cũ → agent rà lại.
        res["review_neighbors"] = wiki.pages_referencing(self.vault_path, title)
        return res

    def wiki_supersede(
        self, title: str, old_claim: str, new_claim: str, sources: list[str] | None = None
    ) -> dict:
        """Thông tin mới ĐÈ thông tin cũ (claim cũ SAI/lỗi thời): thay trong thân chính, claim cũ
        chuyển vào mục lịch sử (không xoá). Trả review_neighbors để cập nhật bộ nhớ lan toả."""
        from . import wiki

        if not title or not new_claim:
            return {"error": "title + new_claim required"}
        res = wiki.supersede_claim(
            self.vault_path, title, old_claim or "", new_claim, sources=sources
        )
        if "error" not in res:
            res["review_neighbors"] = wiki.pages_referencing(self.vault_path, title)
        return res

    def wiki_lint(self) -> dict:
        from . import wiki

        rep = wiki.lint(self.vault_path)
        wiki.log_event(self.vault_path, "lint", f"{rep.total_pages} trang")
        return {
            "total_pages": rep.total_pages,
            "orphans": rep.orphans,
            "broken_links": rep.broken_links,
            "stale": rep.stale,
            "missing_frontmatter": rep.missing_frontmatter,
            "missing_xrefs": rep.missing_xrefs,
            "missing_pages": rep.missing_pages,
            "contradictions": rep.contradictions,
            "unreviewed_writeback": rep.unreviewed_writeback,
            "untraceable_sources": rep.untraceable_sources,
        }

    def wiki_dream(self, threshold: float = 0.55) -> dict:
        from . import wiki

        rep = wiki.dream(self.vault_path, threshold=threshold)
        return {
            "weak_ties": [{"a": a, "b": b, "similarity": s} for a, b, s in rep.weak_ties],
            "forgotten_sources": rep.forgotten,
            "low_coverage": rep.low_coverage,
            "hint": (
                "Weak-tie → viết 1 trang Insight nối 2 góc nhìn rồi wiki_save, hoặc thêm "
                "[[link]] 2 chiều. Forgotten → wiki_ingest. Low-coverage → bổ sung nguồn."
            ),
        }

    def conjecture_brief(self, focus: str = "", n: int = 8, mode: str = "pairs") -> dict:
        from . import conjecture

        return conjecture.brief(self.vault_path, n=int(n or 8), focus=focus or "",
                                mode=mode or "pairs")

    def conjecture_save(self, cards: list | None = None, matches: list | None = None) -> dict:
        from . import conjecture

        return conjecture.save_cards(self.vault_path, cards or [], matches=matches or [])

    def wiki_deep(self, question: str, terms: list | None = None, since: str = "",
                  until: str = "", max_calls: int = 8, llm: bool = True) -> dict:
        from . import deep

        if not str(question or "").strip():
            return {"error": "thiếu 'question'"}
        res = deep.deep_query(
            self.vault_path, question, terms=[str(x) for x in terms or []] or None,
            since=deep.parse_day(since), until=deep.parse_day(until),
            max_calls=int(max_calls or 8), use_llm=bool(llm))
        res["summary"] = deep.summarize(res)
        return res

    def conjecture_plan(self, weeks: float = 4, updates: list | None = None,
                        write: bool = True) -> dict:
        from . import conjecture

        return conjecture.plan_and_write(self.vault_path, weeks=float(weeks or 4),
                                         updates=updates or [], write=bool(write))

    def radar_focus(self, days: int = 1, k: int = 5) -> dict:
        from . import focus

        res = focus.focus(self.vault_path, days=int(days or 1), k=int(k or 5))
        if "error" not in res:
            res["steps"] = [
                "1. Đọc nhanh các tin trong 'picks' (wiki_read với slug 'note'); 'candidates' là "
                "tin kế tiếp nếu muốn thay.",
                "2. Báo cáo: mỗi tin → mục tiêu nào → vì sao có thể đổi quyết định; giữ nội dung "
                "khách quan, mục tiêu chỉ quyết định THỨ TỰ đọc.",
                "3. Nêu tin 'explore' (ngoài mục tiêu) và các mục tiêu 'quiet' (hôm nay yên ắng).",
                "4. Người dùng nói tin nào hữu ích / không → radar_focus_feedback.",
            ]
        return res

    def radar_today(self, date: str = "", hours: float = 0, tz: str = "Asia/Tokyo",
                    all_sources: bool = True, limit: int = 60) -> dict:
        from . import radar

        try:
            res = radar.today_report(self.vault_path, date=date or "", hours=float(hours or 0),
                                     tz=tz or "Asia/Tokyo", all_sources=bool(all_sources))
        except ValueError as e:
            return {"error": f"tham số sai: {e}"}
        items = res["items"][: int(limit or 60)]
        res["items"] = [
            {k: (v.isoformat() if k == "dt" else v) for k, v in it.items()} for it in items]
        res["count"] = len(res["items"])
        res["steps"] = [
            "1. Đọc 'items': đã lọc đúng khung giờ, gộp trùng, ĐIỂM CAO TRƯỚC (kind = loại tin, "
            "signal = 👍/⭐/điểm HN, also = số nguồn khác cùng đưa). Ưu tiên paper/repo/bản phát "
            "hành/bảo mật/kỹ thuật; kinh doanh/chính sách chỉ nhắc khi thật lớn.",
            "2. Cần chi tiết tin nào → wiki_read với 'slug' (note thô trong 00_Inbox).",
            "3. Điền các mục còn trống trong 'markdown' (Điểm nóng / Xu hướng / Đáng theo dõi): "
            "khách quan, chỉ điều nguồn nói; nguồn tổng hợp độ tin cậy thấp thì ghi rõ.",
            "4. count = 0 → nói nightly chưa chạy; gợi ý git pull hoặc `sb radar crawl --days 1`.",
        ]
        return res

    def radar_focus_feedback(self, note: str, useful: bool = True, target: str = "") -> dict:
        from . import focus

        return focus.record_feedback(self.vault_path, note, bool(useful), target or "")

    def capture_from_url(self, url: str, ingest: bool = True) -> dict:
        try:
            from .capture import capture_from_url as _capture

            result = _capture(url, self.vault_path, save=True)
        except Exception as e:
            logger.warning(f"capture_from_url error: {e}")
            return {"status": "failed", "reason": str(e)}
        return self._after_capture(result, ingest)

    def capture_file(self, path: str, ingest: bool = True) -> dict:
        if not path:
            return {"status": "failed", "reason": "path required"}
        try:
            from .capture import capture_from_file

            result = capture_from_file(path, self.vault_path, save=True)
        except Exception as e:
            logger.warning(f"capture_file error: {e}")
            return {"status": "failed", "reason": str(e)}
        return self._after_capture(result, ingest)

    def capture_text(self, content: str, title: str | None = None, ingest: bool = True) -> dict:
        if not (content or "").strip():
            return {"status": "failed", "reason": "content required"}
        try:
            from .capture import capture_from_text

            result = capture_from_text(content, self.vault_path, title=title, save=True)
        except Exception as e:
            logger.warning(f"capture_text error: {e}")
            return {"status": "failed", "reason": str(e)}
        return self._after_capture(result, ingest)

    def _after_capture(self, result, ingest: bool) -> dict:
        """'Thêm vào bộ não' = capture + ingest TRONG 1 LƯỢT. Trước đây capture chỉ trả
        saved_path → agent (Gemini/Antigravity 2026-09-19) dừng ở 00_Inbox, người dùng phải nhắc
        thêm một câu nữa mới ingest."""
        from . import wiki

        out: dict = {"title": result.title, "saved_path": result.saved_path, "status": "captured"}
        head = (result.content or "")[:1500]
        if re.search(r"(?m)^fulltext:\s*false", head):
            # Paper trả phí / bài paywall: capture đã thử arXiv + PDF publisher + bản mở (Semantic
            # Scholar) mà vẫn chỉ có tóm tắt/phần đầu → AGENT có web search thì đi tìm + kiểm chứng.
            out["fulltext"] = False
            out["verify_required"] = (
                "Nguồn CHỈ có tóm tắt / phần đầu (paywall). TRƯỚC khi viết trang: (1) web search "
                f"bản MỞ của «{result.title}» (arXiv, OpenReview, trang tác giả, PMC, repo GitHub) "
                "→ capture_from_url(URL đó) và ingest từ note MỚI; (2) không có bản mở → kiểm "
                "chứng TỪNG claim/số liệu bằng ≥1 nguồn độc lập (web search; capture_from_url "
                "nguồn kiểm chứng để có trong sources), chỉ ghi điều kiểm được; claim chưa kiểm để "
                "trong callout '> [!warning] Chưa kiểm chứng (nguồn trả phí)'. Báo người dùng.")
        if getattr(result, "upgraded", False):
            out["status"] = "upgraded"          # note cũ chỉ tóm tắt → đã nâng cấp toàn văn tại chỗ
            src = self.vault_path / result.saved_path
            if pages := [p.title for p in wiki.iter_wiki_pages(self.vault_path)
                         if src.stem in str(p.meta.get("sources") or "")]:
                out["pages"] = pages
                out["next_step"] = (
                    "Note nguồn vừa được NÂNG CẤP TOÀN VĂN; các trang trong 'pages' viết từ bản "
                    "tóm tắt → wiki_read nguồn (đọc hết theo next_offset) rồi wiki_update TỪNG "
                    "trang bổ sung phương pháp/thí nghiệm/số liệu (sửa tại chỗ), trang khái niệm "
                    "con mới → wiki_save. Kiểm lại claim cũ viết từ abstract có còn đúng không.")
                return out
        if getattr(result, "duplicate", False):
            out["status"] = "exists"            # đã capture trước → dùng lại, không tạo bản trùng
            src = self.vault_path / result.saved_path
            if wiki.is_source_ingested(self.vault_path, src):
                slug = src.stem
                out["pages"] = [p.title for p in wiki.iter_wiki_pages(self.vault_path)
                                if slug in str(p.meta.get("sources") or "")]
                out["next_step"] = ("Nguồn ĐÃ có trong bộ não — báo người dùng các trang trong "
                                    "'pages' (wiki_read để xem), không ingest lại.")
                return out
        if not ingest or not result.saved_path:
            out["next_step"] = "Đã lưu THÔ. Muốn đưa vào wiki: wiki_ingest(source=saved_path)."
            return out
        out["ingest"] = self.wiki_ingest(result.saved_path)
        out["next_step"] = (
            "CHƯA XONG — làm tiếp NGAY theo ingest.message (viết trang bằng wiki_save/"
            "wiki_update), không hỏi lại người dùng; xong mới báo kết quả."
            if out["ingest"].get("action") == "delegate_to_agent"
            else "Đã ingest vào wiki — báo các trang trong 'ingest'."
        )
        return out

    # ── stdio loop ──────────────────────────────────────────────────────────────
    def _process_line(self, line: str) -> str | None:
        """Xử lý 1 dòng JSON-RPC → JSON response, hoặc None nếu là notification (không trả).

        Dựng request PHÒNG THỦ (không `**` unpack): client gửi `notifications/initialized`
        thiếu `id`/`params` — unpack sẽ TypeError làm sập server → client báo EOF ở tools/list.
        """
        try:
            data = json.loads(line)
        except json.JSONDecodeError:
            return MCPResponse(error={"code": -32700, "message": "Parse error"}, id=None).to_json()
        req = MCPRequest(
            jsonrpc=data.get("jsonrpc", "2.0"),
            method=data.get("method", ""),
            params=data.get("params") or {},
            id=data.get("id"),
        )
        if req.id is None:          # notification (vd notifications/initialized) → không trả
            return None
        return self.handle_request(req).to_json()

    def run(self):
        """Run MCP server loop (stdio JSON-RPC, UTF-8).

        Đọc BINARY `readline()` (KHÔNG dùng iterator text `for line in f`) → trả NGAY từng dòng.
        Iterator text read-ahead có thể chặn dòng đầu trên pipe Windows tới khi EOF → client báo
        "connection timed out"; readline binary tránh hẳn.
        """
        stdin = sys.stdin.buffer
        stdout = sys.stdout.buffer
        logger.info("MCP Server started. Listening on stdin (utf-8)...")
        try:
            while True:
                raw = stdin.readline()
                if not raw:                          # EOF → client đóng kết nối
                    break
                line = raw.decode("utf-8", errors="replace").strip()
                if not line:
                    continue
                out = self._process_line(line)
                if out is not None:
                    stdout.write((out + "\n").encode("utf-8"))
                    stdout.flush()
        finally:
            self.close()


def main():
    import os
    import sys

    # Ép UTF-8 cho stdio dù client spawn không đặt PYTHONUTF8 (Windows cp1252 → lỗi ký tự log).
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:  # noqa: BLE001 — stream không hỗ trợ reconfigure → bỏ qua
            pass
    os.environ["SB_MCP_SERVER"] = "1"
    client = os.environ.get("SB_MCP_CLIENT", "")
    logging.basicConfig(
        level=logging.INFO, format="%(asctime)s [%(name)s] %(levelname)s: %(message)s"
    )
    from .config import get_settings

    vault = get_settings().vault_path
    logger.info("Second Brain MCP Server (LLM-Wiki) starting")
    if client:
        logger.info("MCP client: %s (LLM do host agent)", client)
    logger.info(f"Vault: {vault}")
    _start_warmup(vault)
    MCPServer(vault).run()


_WARM_DONE = threading.Event()
_WARM_DONE.set()          # mặc định không chặn; _start_warmup clear() khi thật sự warm


def _start_warmup(vault) -> None:
    """Dựng cache truy hồi ở luồng nền NGAY khi server khởi động (SB_MCP_WARMUP=0 để tắt).

    Trước: lần gọi tool ĐẦU phải tự embed ~2000 trang + đọc ~25k note thô → quá timeout client.
    Giờ việc đó chạy trong lúc Claude Desktop còn đang mở; log ra stderr, KHÔNG đụng stdout."""
    if os.environ.get("SB_MCP_WARMUP", "1").strip().lower() in ("0", "false", "off", "no"):
        return
    _WARM_DONE.clear()

    def _run():
        import time

        t0 = time.time()
        try:
            from . import wiki
            from .wiki import rawindex

            rawindex.refresh(vault).close()
            wiki.query_context(vault, "warm up cache", k=3)
            logger.info("Warm-up xong sau %.1fs", time.time() - t0)
        except Exception as e:  # noqa: BLE001 — warm-up hỏng không được làm sập server
            logger.warning("Warm-up lỗi (bỏ qua): %s", e)
        finally:
            _WARM_DONE.set()

    threading.Thread(target=_run, name="sb-warmup", daemon=True).start()


if __name__ == "__main__":
    main()

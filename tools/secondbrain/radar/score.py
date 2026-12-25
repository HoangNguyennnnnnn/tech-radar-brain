"""Chấm điểm TỪNG TIN (0 LLM) — để crawl chọn theo CHẤT LƯỢNG thay vì theo thứ tự feed.

Vì sao có module này (đo radar-vault 17–23/12/2026, 1.746 tin thô):
  • 60% là arXiv lấy "N tin đầu feed": chỉ 40/1.051 paper (3,8%) được cộng đồng bình chọn ≥3 phiếu
    trên Hugging Face. Thứ tự trong feed không nói gì về chất lượng.
  • Trang tổng hợp (DigestAI, AI Affairs): ~40% là tin gọi vốn / cổ phiếu / kiện tụng / chính sách,
    trong khi người dùng cần công nghệ (paper, repo, công cụ, bản phát hành, bảo mật).
  • Tin trùng nhiều feed được lưu thành nhiều note nhưng không hề được ưu tiên.

Điểm = NGUỒN (blog gốc của lab > người viết chọn lọc > cộng đồng xếp hạng > trang tổng hợp > arXiv
thô) + LOẠI tin (kỹ thuật cộng, kinh doanh/chính sách trừ) + ĐỘ KỸ THUẬT của câu chữ + TÍN HIỆU
cộng đồng (👍 Hugging Face, điểm Hacker News, ⭐ GitHub, ❤ model) + SỐ NGUỒN cùng đưa tin.

Mọi thứ là regex + cộng trừ → chạy được trong CI không cần model, kiểm được bằng test, và giải
thích được: ``explain()`` trả về từng thành phần của điểm.
"""

from __future__ import annotations

import math
import re
from urllib.parse import urlparse

# ── Loại tin ─────────────────────────────────────────────────────────────────────────────────────
KINDS = ("paper", "repo", "release", "security", "technique", "other", "industry", "policy")
# Ngoài kỹ thuật: vẫn nhận nhưng có HẠN MỨC mỗi lượt crawl ("có cũng được nhưng ít thôi").
OFFTECH = frozenset({"industry", "policy"})
KIND_VI = {
    "paper": "Paper", "repo": "Repo", "release": "Bản phát hành", "security": "Bảo mật",
    "technique": "Kỹ thuật", "other": "Khác", "industry": "Kinh doanh", "policy": "Chính sách",
}

_POLICY = re.compile(
    r"\b(lawsuits?|sues?|sued|suing|court|judge|jury|senat\w+|congress\w*|white house|trump|"
    r"regulat\w+|antitrust|ftc|doj|bans?|banned|legislat\w+|export (?:controls?|blacklist|ban|"
    r"rules?)|entity list|blacklist\w*|tariffs?|sanctions?|probe|investigat\w+|testif\w+|"
    r"subpoena\w*|settle(?:ment|s|d)?|election\w*|minister\w*|government\w*|lawmakers?|"
    r"attorney general|bill of rights|policy|policies|treaty|g20|geopolit\w+|military|pentagon|"
    r"parliament|indict\w*|charges?|whistleblower|hunger strike|protest\w*|boycott\w*|"
    r"house (?:passes|sends|votes|panel)|export bill|executive order|veto\w*|"
    r"(?:pass|passes|passed|sends|signs|signed)\b[^.]{0,40}\bbill)\b",
    re.IGNORECASE)
_INDUSTRY = re.compile(
    r"\b(raises?|raised|funding|valuation|valued|ipo|acquires?|acquisition|acquired|buys?|merger|"
    r"revenue|arr|earnings|shares?|stocks?|investors?|invests?|investment|series [a-f]|layoffs?|"
    r"hires?|hiring|appoints?|ceo|cfo|partnership|partners with|marketing|marketers?|seo|"
    r"subscribers?|analysts?|opinion|loans?|debt|market share|market cap|deal|leases?|"
    r"spend(?:ing)?|billion|million|trillion|brands?|advertis\w+|ads|campaign|customers?|sales|"
    r"retail\w*|shoppers?|unicorn|profit\w*|bubble|recession|mous?)\b|[$€£¥₹]\s?\d|\b\d+\s?(?:bn|tn)\b",
    re.IGNORECASE)
_SECURITY = re.compile(
    r"\b(vulnerabilit\w+|cve-\d{4}-\d+|zero-?days?|exploit(?:s|ed|able)?|malware|malicious|"
    r"infostealer|stealer|ransomware|phishing|breach\w*|backdoor\w*|rce|remote code execution|"
    r"supply[- ]chain attack|compromised|hijack\w*|leaked|prompt injection|jailbreak\w*|"
    r"cyberattacks?|attackers?)\b", re.IGNORECASE)
_RELEASE = re.compile(
    r"\b(releases?|released|launch(?:es|ed)?|open-?sourc\w+|open weights?|introduc(?:es|ing|ed)|"
    r"announc(?:es|ed|ing)|ships?|shipped|unveils?|debuts?|rolls? out|now available|show hn|"
    r"rewrit\w+|rewrote|adds?|updates?|opens?|v?\d+\.\d+(?:\.\d+)?)\b", re.IGNORECASE)
_DISCUSSION = re.compile(r"^\s*(?:ask|tell) hn\b", re.IGNORECASE)   # thảo luận, không phải dự án

# Từ vựng KỸ THUẬT mạnh: càng nhiều từ KHÁC NHAU trong tiêu đề + đầu bài → tin càng "kỹ thuật"
# (tách "Mistral ra model 95B chạy 1 GPU" khỏi "Google thêm mục Agents vào Google Chat").
_TECH = re.compile(
    r"\b(open[- ]?sourc\w+|open[- ]weights?|github|repo(?:sitory)?|apis?|sdk|cli|library|"
    r"framework|compiler|runtime|kernels?|rust|python|typescript|javascript|c\+\+|wasm|"
    r"webassembly|webgpu|gpus?|cuda|cpus?|npu|inference|quantiz\w+|distill\w+|fine-?tun\w+|lora|"
    r"benchmarks?|datasets?|tokens?|tokeniz\w+|embeddings?|rag|retrieval|mcp|harness|"
    r"transformers?|diffusion|moe|mixture[- ]of[- ]experts|parameters?|params|latency|throughput|"
    r"tok/s|vram|context window|protocol|firmware|esp32|fpga|linux|docker|kubernetes|database|"
    r"sql|vector|encryption|proofs?|verified|formal verification|lean|coq|lidar|slam|simulation|"
    r"robot arm|humanoids?|on-device|local(?:ly)?|browser|self-hosted|architecture|algorithm\w*|"
    r"weights|checkpoint\w*|pretrain\w*|post-?train\w*|reinforcement learning|x86|arm64|risc-v|"
    r"storage|file ?systems?|licen[cs]e|mit|apache|source code|codebase|plugins?|extensions?|"
    r"llms?|models?|agents?|agentic|multimodal|text-to-speech|speech-to-text|tts|stt|ocr|"
    r"world models?|vla|policy learning|manipulation|gaussian splatting|3d)\b",
    re.IGNORECASE)
_CODE = re.compile(
    r"github\.com/|code (?:is|are|will be) (?:publicly |made )?(?:available|released)|"
    r"open[- ]sourc|we release|publicly available", re.IGNORECASE)

# ── Tầng nguồn ───────────────────────────────────────────────────────────────────────────────────
_PRIMARY = (
    "openai.com", "deepmind.google", "research.google", "blog.google", "developers.googleblog.com",
    "microsoft.com", "anthropic.com", "mistral.ai", "huggingface.co", "developer.nvidia.com",
    "blogs.nvidia.com", "ai.meta.com", "dev.meta.ai", "engineering.fb.com",
    "machinelearning.apple.com",
    "aws.amazon.com", "blog.cloudflare.com", "deepseek.com", "qwen.ai", "x.ai",
)
_CURATED = (
    "simonwillison.net", "interconnects.ai", "latent.space", "importai.substack.com",
    "sebastianraschka.com", "hamel.dev", "fast.ai", "quantamagazine.org", "lilianweng.github.io",
)
_AGGREGATOR = ("digestai.news", "aiaffairs.com", "theneuron.ai", "ai.info")
_TRADE = ("therobotreport.com", "spectrum.ieee.org")

TIER_WEIGHT = {
    "primary": 3.0,       # blog/model của chính lab — nguồn gốc
    "curated": 2.5,       # người viết có chọn lọc, dùng thử thật
    "community": 2.0,     # qua Hacker News (đã lọc theo điểm) / GitHub Trending / trang dự án
    "trade": 1.5,         # báo ngành robot
    "aggregator": 1.0,    # trang tổng hợp tự động
    "arxiv": 0.5,         # paper thô — chỉ nổi lên khi có 👍 hoặc code
}
KIND_WEIGHT = {
    "paper": 0.0, "repo": 1.0, "release": 1.5, "security": 1.5, "technique": 1.0, "other": 0.0,
    "industry": -2.0, "policy": -2.5,
}
GOOD_SCORE = 4.0          # từ mức này coi là "tin tốt" khi đo từng nguồn (xem radar.sources)


def domain(url: str) -> str:
    host = urlparse(url or "").netloc.lower()
    return host[4:] if host.startswith("www.") else host


def _in(dom: str, group: tuple[str, ...]) -> bool:
    return any(dom == g or dom.endswith("." + g) for g in group)


def tier(source: str) -> str:
    """Tầng nguồn suy từ link gốc của tin."""
    dom = domain(source)
    if dom.endswith("arxiv.org"):
        return "arxiv"
    if dom == "huggingface.co" and "/blog" not in source:
        return "community"                    # trang model của bất kỳ ai, không phải bài của lab
    if _in(dom, _PRIMARY):
        return "primary"
    if _in(dom, _CURATED):
        return "curated"
    if _in(dom, _AGGREGATOR):
        return "aggregator"
    if _in(dom, _TRADE):
        return "trade"
    return "community"    # github.com, news.ycombinator.com, trang dự án/blog cá nhân (đến qua HN)


def tech_depth(title: str, summary: str = "") -> int:
    """Số từ kỹ thuật KHÁC NHAU trong tiêu đề + 600 ký tự đầu (0 = không có gì kỹ thuật)."""
    text = f"{title} {(summary or '')[:600]}"
    return len({m.group(0).lower() for m in _TECH.finditer(text)})


def kind_of(title: str, summary: str, source: str) -> str:
    """Loại tin. Nguồn quyết định trước (arXiv = paper, GitHub = repo); còn lại đọc TIÊU ĐỀ.

    Chỉ xếp 'industry'/'policy' khi tiêu đề nói rõ — xếp nhầm tin kỹ thuật vào nhóm bị hạn mức
    tệ hơn nhiều so với để lọt một tin kinh doanh."""
    dom = domain(source)
    if dom.endswith("arxiv.org"):
        return "paper"
    if dom == "github.com":
        return "repo"
    if dom == "huggingface.co" and "/blog" not in source and "/papers" not in source:
        return "release"                      # trang model/dataset/space
    if _DISCUSSION.match(title):
        return "other"
    sec, pol, ind, rel = (
        len(rx.findall(title)) for rx in (_SECURITY, _POLICY, _INDUSTRY, _RELEASE))
    if sec and sec >= pol:
        return "security"
    if pol and pol >= rel and pol >= ind:
        return "policy"
    if ind and ind > rel:
        return "industry"
    if rel:
        return "release"
    return "technique" if tech_depth(title, summary) >= 2 else "other"


_SIG_RE = re.compile(r"^\s*(hf|hn|stars|likes)\s+(\d+)\s*$")
_HF_RE = re.compile(r"👍\s*(\d+)")
_HN_RE = re.compile(r"\bPoints:\s*(\d+)")
_STAR_RE = re.compile(r"⭐\s*([\d,.]+)")
_LIKE_RE = re.compile(r"❤\s*([\d,.]+)")


def _num(s: str) -> int:
    return int(re.sub(r"[^\d]", "", s) or 0)


def parse_signal(signal: str = "", summary: str = "") -> tuple[str, int]:
    """Tín hiệu cộng đồng → (loại, số). Ưu tiên trường ``signal`` trong frontmatter ('hn 135');
    tin cũ chưa có trường này thì đọc từ đầu bài ('👍 90', 'Points: 135', '⭐ 2400', '❤ 300')."""
    if m := _SIG_RE.match(signal or ""):
        return m.group(1), int(m.group(2))
    head = (summary or "")[:400]
    for name, rx in (("hf", _HF_RE), ("stars", _STAR_RE), ("likes", _LIKE_RE)):
        if m := rx.search(head):
            return name, _num(m.group(1))
    if m := _HN_RE.search(summary or ""):
        return "hn", int(m.group(1))
    return "", 0


# Mỗi loại tín hiệu có thang riêng (5 phiếu HF ≠ 5 sao GitHub) → quy về 0..3,5 điểm:
# 👍 5→1,2 · 60→2,7 · 200→3,5 | HN 50→1,8 · 400→3,2 | ⭐ 100→1,0 · 1.700→2,6 | ❤ 300→1,9
_SIGNAL_SCALE = {"hf": 3.0, "hn": 10.0, "stars": 100.0, "likes": 50.0}


def signal_points(sig_type: str, n: int) -> float:
    if not sig_type or n <= 0:
        return 0.0
    return min(3.5, math.log2(1 + n / _SIGNAL_SCALE.get(sig_type, 10.0)) / 2 + 0.5)


def signal_text(sig_type: str, n: int) -> str:
    icon = {"hf": "👍", "hn": "HN", "stars": "⭐", "likes": "❤"}.get(sig_type, "")
    if not icon or n <= 0:
        return ""
    return f"{icon} {n}" if sig_type != "hn" else f"HN {n} điểm"


_SOURCES_LINE = re.compile(r"^Sources?:\s*(.+)$", re.MULTILINE)


def listed_sources(summary: str) -> int:
    """Số nguồn mà trang tổng hợp tự liệt kê ở dòng 'Sources: a, b, c' cuối tin (0 = không có)."""
    m = _SOURCES_LINE.search(summary or "")
    return len([s for s in re.split(r"\s*,\s*", m.group(1)) if s.strip()]) if m else 0


def explain(
    title: str, summary: str, source: str, *, signal: str = "", also: int = 0,
) -> dict:
    """Điểm của một tin kèm TỪNG thành phần (để báo cáo/giải thích, và để test)."""
    kind = kind_of(title, summary, source)
    tr = tier(source)
    sig_type, sig_n = parse_signal(signal, summary)
    # paper đã được cộng đồng bình chọn thì hết là "paper thô": tính điểm nguồn như tin cộng đồng
    voted_paper = tr == "arxiv" and sig_type == "hf" and sig_n > 0
    community = signal_points(sig_type, sig_n)
    if kind in ("other", *OFFTECH):           # bàn tán đông ≠ tin kỹ thuật hay → tính một nửa
        community /= 2
    parts = {
        "nguồn": TIER_WEIGHT["community" if voted_paper else tr],
        "loại": KIND_WEIGHT[kind],
        "kỹ thuật": min(2.0, 0.4 * tech_depth(title, summary)),
        "cộng đồng": round(community, 2),
        # 1 nguồn khác → +1, 3 → +2, 7 trở lên → +3 (tin lớn được nhiều nơi đưa)
        "nhiều nguồn": round(min(3.0, math.log2(1 + max(also, 0))), 2),
        "có code": 0.5 if kind == "paper" and _CODE.search(summary or "") else 0.0,
    }
    return {
        "score": round(sum(parts.values()), 2), "kind": kind, "tier": tr,
        "signal": (sig_type, sig_n), "parts": parts,
    }


def score_item(title: str, summary: str, source: str, *, signal: str = "", also: int = 0) -> float:
    return explain(title, summary, source, signal=signal, also=also)["score"]


# ── Cùng một chuyện? (so TIÊU ĐỀ, 0 LLM) ─────────────────────────────────────────────────────────
_WORD = re.compile(r"[a-z0-9\u00c0-\u024f\u3040-\u30ff\u4e00-\u9fff]+")
_STOP = {"a", "an", "the", "to", "of", "in", "on", "for", "and", "with", "by", "as", "at",
         "is", "are", "its", "from", "new", "today", "says", "report", "reportedly"}


def title_words(title: str) -> frozenset[str]:
    """Tập từ có nghĩa của tiêu đề (bỏ hoa thường, dấu câu, từ đệm) để so tin trùng."""
    return frozenset(w for w in _WORD.findall((title or "").lower())
                     if w not in _STOP and len(w) > 1)


def same_story(a: frozenset[str], b: frozenset[str], thr: float = 0.7, min_shared: int = 1) -> bool:
    """Hai tiêu đề kể cùng chuyện: trùng từ ≥ ``thr`` so với tiêu đề NGẮN hơn (và ≥ ``min_shared``
    từ chung — tiêu đề 1 từ như 'Gemini' không được phép kéo mọi tin Gemini về một mối)."""
    if not a or not b:
        return False
    shared = len(a & b)
    return shared >= min_shared and shared / min(len(a), len(b)) >= thr


def count_also(items: list[dict]) -> None:
    """Gắn ``it['also']`` = số nguồn KHÁC cùng đưa chuyện này (tín hiệu "tin lớn"), tại chỗ.

    Hai cách đếm, lấy số lớn hơn: (1) tên miền khác trong chính lô ``items`` có tiêu đề cùng
    chuyện; (2) số nguồn mà trang tổng hợp tự liệt kê ở dòng 'Sources:' (trừ 1). Paper arXiv
    không so tiêu đề (hàng trăm tin, tiêu đề paper không trùng tiêu đề báo)."""
    pool = [it for it in items if tier(it.get("source", "")) != "arxiv"]
    for it in pool:
        it["_w"] = title_words(it.get("title", ""))
        it["_dom"] = domain(it.get("source", ""))
    for it in items:
        listed = max(listed_sources(it.get("summary", "")) - 1, 0)
        doms: set[str] = set()
        if "_w" in it:
            doms = {o["_dom"] for o in pool
                    if o is not it and o["_dom"] != it["_dom"]
                    and same_story(it["_w"], o["_w"], min_shared=2)}
        it["also"] = max(int(it.get("also") or 0), listed, len(doms))
    for it in pool:
        it.pop("_w", None)
        it.pop("_dom", None)

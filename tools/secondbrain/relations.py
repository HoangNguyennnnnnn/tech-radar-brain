"""Lớp quan hệ có kiểu cho radar-vault (ontology NHỎ, 0 LLM) + ghép giả thuyết theo quan hệ.

Vì sao nhỏ: OntologyBench (arXiv 2612.10226) — ontology ĐÚNG giúp agent +8–13 điểm, ontology AI tự
dựng chưa giúp, sai thì hại; phần có ích là phần GẮN CHẶT vào dữ liệu. Nên ở đây: T-box viết tay,
đọc được trong một màn hình (bảng `FAILURES`, `METRICS` dưới); A-box trích bằng luật; MỖI quan hệ
mang câu nguồn và cờ `verified` = mọi con số của nó có trong ít nhất một note thô mà trang trích
(bắt luôn tóm tắt bịa số).

T-box — 5 loại:   Vấn đề · Phương pháp · Chỉ số · Benchmark · Loại lỗi
        4 quan hệ: Vấn đề —gặp→ Loại lỗi          Vấn đề —đo-bằng→ Chỉ số
                   Phương pháp —khắc-phục→ Loại lỗi
                   Phương pháp —cải-thiện→ Chỉ số (—trên→ Benchmark)

Ghép (chế độ `typed`): câu vấn đề B × câu kết quả A phải CHUNG Loại lỗi (bắt buộc; loại lỗi hiếm
nặng ký hơn), cộng điểm khi cùng Chỉ số đúng chiều, kết quả có số, số kiểm được trong nguồn, và hai
trang khác lĩnh vực. So với ghép theo độ giống câu chữ: hai câu chung từ 'camera', 'token' không còn
đủ để thành cặp — phải chung CÁI HỎNG.
"""

from __future__ import annotations

import datetime as _dt
import math
import re
from collections import Counter
from dataclasses import asdict, dataclass, field
from pathlib import Path

# ── T-box ────────────────────────────────────────────────────────────────────────────────────────
# Loại lỗi = CÁI HỎNG (không phải chủ đề). Mẫu khớp trên câu vấn đề / câu kết quả (không phân biệt
# hoa thường).
FAILURES: list[tuple[str, str, str]] = [
    ("lệch-miền", "đổi môi trường/miền làm mô hình kém",
     r"thời tiết|tuyết|mưa|sương mù|ban đêm|ánh sáng yếu|domain shift|lệch phân phối|"
     r"out-of-distribution|\bOOD\b|sim-to-real|mô phỏng không đủ thực tế|khác miền|miền mới|"
     r"tổng quát hoá|tổng quát hóa|generaliz|chưa từng thấy|unseen|điều kiện thực tế"),
    ("thiếu-dữ-liệu", "thiếu dữ liệu/nhãn",
     r"thiếu dữ liệu|ít dữ liệu|khan hiếm dữ liệu|không có nhãn|chưa gán nhãn|không nhãn|"
     r"gán nhãn|data scarcity|low-resource|ít tài nguyên|dữ liệu tổng hợp|synthetic data|"
     r"không cần dữ liệu"),
    ("ảo-giác", "bịa, không bám bằng chứng",
     r"ảo giác|hallucinat|bịa|không trung thực|phớt lờ|xung đột tri thức|faithful|"
     r"trích dẫn sai|thông tin sai lệch"),
    ("lỗi-âm-thầm", "hỏng mà không ai thấy",
     r"(?:lỗi|hỏng|sai) .{0,20}âm thầm|thầm lặng|silent (?:failure|error|miscompil|semantic)|"
     r"báo (?:là )?(?:xong|hoàn thành)|hoàn thành sớm|tuyên bố (?:đã )?hoàn thành|"
     r"không bị phát hiện|khó phát hiện|vẫn giảm đều|cân bằng tải ảo"),
    ("lách-luật", "lợi dụng kẽ hở của mục tiêu",
     r"reward hacking|lách (?:luật|rào|kiểm tra|phần thưởng)|qua mặt|kẽ hở|specification gaming|"
     r"đường tắt|lối tắt|sửa (?:bài )?test|gian lận (?:khi|để|trong) (?:đánh giá|kiểm tra|thi)"),
    ("đánh-giá-sai", "đo/chấm không đáng tin",
     r"llm[- ]as[- ]a?[- ]?judge|llm judge|giám khảo|bộ thẩm định|chấm điểm|rubric|"
     r"bất đồng .{0,30}con người|độ đồng thuận|nhiễm dữ liệu|contamination|lọc theo lỗi"),
    ("tốn-tài-nguyên", "chi phí tính toán, độ trễ, bộ nhớ cao",
     r"chi phí (?:tính toán|suy luận|huấn luyện|gpu|token|api|llm|ghi cache|vận hành mô hình)|"
     r"tốn token|tiêu tốn (?:hạn ngạch )?token|ngân sách (?:token|input|tính toán)|độ trễ|latency|"
     r"chậm (?:phản hồi|xử lý)|bộ nhớ (?:gpu|vram|đệm)|kv[- ]cache|vram|flops|gpu-giờ|"
     r"prompt cache|tăng tốc|throughput|chi phí .{0,25}(?:llm|mô hình|tìm kiếm)"),
    ("dài-hạn", "nhớ và lập kế hoạch dài",
     r"ngữ cảnh dài|long[- ]context|bộ nhớ (?:của )?(?:agent|ai|trợ lý)|gộp nhầm|quên|"
     r"chu kỳ dài|long[- ]horizon|dài hạn|nhiều bước|lập kế hoạch"),
    ("tấn-công-mô-hình", "tấn công vào chính mô hình/agent",
     r"jailbreak|prompt injection|chèn (?:lệnh|hướng dẫn)|backdoor|cửa hậu|adversarial|"
     r"đầu độc dữ liệu|poisoning|tấn công (?:vào )?(?:mô hình|agent|llm|vlm|vla)|"
     r"action-in-transit|can thiệp dữ liệu"),
    ("an-ninh-hệ-thống", "xâm nhập hệ thống, lỗ hổng phần mềm",
     r"lỗ hổng (?:bảo mật|an ninh|zero-day|thực thi)|cve-|mã độc|ransomware|"
     r"xâm nhập (?:hệ thống|trái phép|mạng)|đánh cắp|rò rỉ .{0,20}(?:sao lưu|cơ sở dữ liệu)|"
     r"thực thi mã từ xa|chuỗi cung ứng phần mềm"),
    ("riêng-tư", "lộ dữ liệu cá nhân",
     r"riêng tư|\bpii\b|rò rỉ (?:dữ liệu|thông tin)|privacy|ẩn danh|unlearning"),
    ("nhận-thức-vật-lý", "hiểu không gian/vật lý kém",
     r"hiểu biết vật lý|vật lý định lượng|không gian 3d|suy luận không gian|che khuất|"
     r"đám mây điểm|point cloud|\bgắp\b|cầm nắm|thao tác (?:vật|robot)|tắc nghẽn"),
    ("không-ổn-định", "không nhất quán, bất ổn khi huấn luyện",
     r"(?:kết quả|đầu ra|phân loại|câu trả lời) .{0,30}không nhất quán|bất ổn (?:khi|trong) "
     r"huấn luyện|huấn luyện .{0,20}bất ổn|mất ổn định|sụp đổ|collapse|phân kỳ|chết chuyên gia|"
     r"không tái lập|bit-identical|non-determinis|độ lệch token"),
    ("thiên-kiến", "thiên lệch, không công bằng",
     r"thiên kiến|thiên lệch|\bbias\b|bất bình đẳng|công bằng|fairness|định kiến"),
    ("vòng-lặp", "lặp vô hạn, suy nghĩ quá mức",
     r"vòng lặp (?:vô hạn|lỗi)|lặp vô (?:hạn|tận)|lặp lại liên tục|overthinking|suy nghĩ quá mức|"
     r"suy luận quá mức|infinite loop|looping"),
]

# Chỉ số: (khóa, nhãn, chiều TỐT, mẫu). Thứ tự = ưu tiên ('tấn công thành công' trước 'thành công').
METRICS: list[tuple[str, str, str, str]] = [
    ("rủi-ro", "tỉ lệ tấn công/rò rỉ/vi phạm", "giảm",
     r"tấn công thành công|attack success|jailbreak|rò rỉ|leak|vi phạm|violation"),
    ("thành-công", "tỉ lệ thành công/hoàn thành", "tăng",
     r"tỷ lệ thành công|tỉ lệ thành công|success|thành công|hoàn thành|pass@\d|pass rate|"
     r"giải được"),
    ("chính-xác", "độ chính xác, F1, mAP, đồng thuận", "tăng",
     r"độ chính xác|chính xác|accuracy|\bf1\b|(?-i:\bmAP\b)|recall|precision|\bauc\b|r@\d|"
     r"hit@\d|"
     r"đồng thuận|agreement|tương quan|correlation|cider|bleu"),
    ("lỗi", "tỉ lệ lỗi, báo nhầm, ảo giác", "giảm",
     r"tỷ lệ lỗi|tỉ lệ lỗi|lỗi|sai sót|báo nhầm|dương tính giả|false positive|ảo giác|"
     r"hallucination|gộp nhầm|thất bại|error rate"),
    ("chi-phí", "chi phí, token", "giảm",
     r"chi phí|\bcost\b|ngân sách|\busd\b|giá thành|tiêu tốn token|tốn token"),
    ("độ-trễ", "độ trễ, thời gian", "giảm",
     r"độ trễ|latency|ttft|thời gian (?:phản hồi|xử lý|chạy|huấn luyện|suy luận)|chậm"),
    ("tốc-độ", "tốc độ, thông lượng", "tăng",
     r"tăng tốc|nhanh hơn|speed-?up|throughput|thông lượng|gấp \d+(?:[.,]\d+)? lần|"
     r"\d+(?:[.,]\d+)?\s?x(?!\w)"),
    ("bộ-nhớ", "bộ nhớ", "giảm",
     r"bộ nhớ (?:gpu|vram|đệm)|vram|kv[- ]cache|memory footprint|tỷ lệ nén|"
     r"nén (?:mô hình|kv|bộ nhớ|trọng số|tensor)"),
]

_UP = r"tăng|nâng cao|nâng|vượt trội|vượt qua|phục hồi|improves?|improved|boosts?|increases?|" \
      r"raises?|outperforms?"
_DOWN = r"giảm thiểu|cắt giảm|giảm|tiết kiệm|rút ngắn|hạ|reduces?|reduced|cuts?|lowers?|saves?"
_FIX = r"cải thiện|khắc phục|tối ưu|giải quyết|loại bỏ|ngăn chặn|ngăn|chống|hạn chế|tránh|" \
       r"phát hiện|bắt được|giúp"
_VERB = re.compile(rf"(?<!\w)(?:(?P<up>{_UP})|(?P<down>{_DOWN})|(?P<fix>{_FIX}))(?!\w)", re.I)
_FROM_TO = re.compile(r"từ\s+(\d+(?:[.,]\d+)?)\s*%?\s*(lên|xuống)\s+(\d+(?:[.,]\d+)?)", re.I)
_NUM = re.compile(r"(?<![\w.])(\d+(?:[.,]\d+)?)(?![\w])")
_YEAR = re.compile(r"^(19|20)\d\d$")
_METHOD = re.compile(r"\b([A-Z][a-z]*[A-Z0-9][A-Za-z0-9]*(?:[-+][A-Za-z0-9]+)*|[A-Z]{2,}[0-9]*)\b")
_BENCH = re.compile(r"\b([A-Z][\w+\-.]*Bench[\w+\-.]*)\b|(?<!\w)(?:trên|on)\s+(?:bộ |tập )?"
                    r"(?:benchmark |dữ liệu |kiểm thử )?([A-Z][A-Za-z0-9+\-.]{2,})")
_NOT_BENCH = {"GitHub", "Hugging", "HuggingFace", "AWS", "Azure", "Linux", "Windows", "Android",
              "Apple", "Google", "Mac", "NVIDIA", "Nvidia", "GPU", "CPU", "Cloud", "Twitter",
              "Reddit"}
_STOP_METHOD = {"AI", "LLM", "LLMs", "GPU", "CPU", "API", "RAG", "USD", "VLA", "VLM", "IT", "ML"}

# Câu 'kết quả' thật ra không phải kết quả: phát hiện âm tính, điều kiện, yêu cầu.
_NOT_OUTCOME = re.compile(r"(?<!\w)(?:chưa (?:phát hiện|thấy|có)|không (?:có|thấy|cải thiện|giúp)|"
                          r"đòi hỏi|yêu cầu phải|nếu dùng)(?!\w)", re.I)
# Vấn đề không phải lỗi kỹ thuật mà một phương pháp sửa được (luật, chính trị, tranh chấp, nhân sự).
_NON_TECH = re.compile(r"(?<!\w)(?:quy định|pháp lý|pháp luật|luật|chính phủ|thượng viện|quốc hội|"
                       r"tranh chấp|kiện|cáo buộc|điều tra|xuất khẩu|lệnh cấm|bản quyền|nhân sự|"
                       r"việc làm|sa thải|chính trị|quân sự|drone|thuế|cổ phiếu|định giá|"
                       r"ipo|nợ|doanh thu|vốn|nhà đầu tư|tỷ usd)(?!\w)",
                       re.I)
_FAIL_RE = [(k, lab, re.compile(rf"(?<!\w)(?:{p})", re.I)) for k, lab, p in FAILURES]
_METRIC_RE = [(k, lab, good, re.compile(rf"(?<!\w)(?:{p})", re.I)) for k, lab, good, p in METRICS]
FAILURE_LABEL = {k: lab for k, lab, _ in FAILURES}
METRIC_LABEL = {k: lab for k, lab, _, _ in METRICS}


@dataclass
class Fact:
    """Một quan hệ trong A-box, luôn kèm câu nguồn."""
    subject: str                    # tiêu đề trang (vấn đề hoặc năng lực)
    relation: str                   # gặp | đo-bằng | khắc-phục | cải-thiện | trên
    obj: str                        # khóa loại lỗi / chỉ số, hoặc tên benchmark
    sentence: str                   # câu nguồn trong trang
    method: str = ""                # cải-thiện/khắc-phục/trên: tên phương pháp nếu đọc được
    direction: str = ""             # đo-bằng: chiều cần (tăng|giảm); cải-thiện: chiều đã đổi
    numbers: list[str] = field(default_factory=list)
    verified: bool | None = None    # None = không có số hoặc không tìm thấy note thô để kiểm


# ── Trích (0 LLM) ────────────────────────────────────────────────────────────────────────────────
def failures(text: str) -> list[str]:
    return [k for k, _, rx in _FAIL_RE if rx.search(text)]


def _metric_hits(text: str) -> list[tuple[str, str, int]]:
    """(khóa, chiều tốt, vị trí) — mỗi chỉ số một lần, vị trí khớp đầu tiên."""
    out = []
    for k, _, good, rx in _METRIC_RE:
        m = rx.search(text)
        if m:
            out.append((k, good, m.start()))
    return out


def _direction(text: str, pos: int) -> str:
    """Động từ gần chỉ số nhất (±70 ký tự) → up | down | fix | '' ('từ X lên/xuống Y' thắng)."""
    ft = _FROM_TO.search(text)
    if ft and abs(ft.start() - pos) < 90:
        return "up" if ft.group(2).lower() == "lên" else "down"
    lo = max(0, pos - 70)
    best: tuple[int, str] | None = None
    for m in _VERB.finditer(text[lo:pos + 50]):
        kind = next(g for g in ("up", "down", "fix") if m.group(g))
        dist = abs(lo + m.start() - pos)
        if best is None or dist < best[0]:
            best = (dist, kind)
    return best[1] if best else ""


_INDEX = re.compile(r"(?:bài|mục|phần|bước|lớp|tầng)\s+(\d+)", re.I)   # số thứ tự ≠ số liệu
_RAW_NUM = re.compile(r"\d+(?:[.,]\d+)?")      # note thô: cả '4.5x', '3.30×' (số dính chữ)


def numbers(text: str) -> list[str]:
    idx = set(_INDEX.findall(text))
    return [n for n in _NUM.findall(text) if not _YEAR.match(n) and n not in idx]


def _method(sentence: str) -> str:
    for m in _METHOD.finditer(sentence.replace("**", "")):
        if m.group(1) not in _STOP_METHOD:
            return m.group(1)
    return ""


def _benchmark(sentence: str) -> str:
    for m in _BENCH.finditer(sentence.replace("**", "")):
        name = m.group(1) or m.group(2) or ""
        if name and name not in _NOT_BENCH:
            return name
    return ""


def problem_facts(title: str, sentence: str) -> list[Fact]:
    """Vấn đề —gặp→ Loại lỗi (theo câu; câu không khớp thì theo tiêu đề) · —đo-bằng→ Chỉ số.
    Câu về luật / tài chính / chính trị không phải lỗi kỹ thuật → không trích."""
    if _NON_TECH.search(sentence):
        return []
    fails = failures(sentence) or failures(title)
    nums = numbers(sentence)
    out = [Fact(title, "gặp", f, sentence) for f in fails]
    out += [Fact(title, "đo-bằng", k, sentence, direction=good, numbers=nums)
            for k, good, _ in _metric_hits(sentence)]
    return out


def result_facts(title: str, sentence: str) -> list[Fact]:
    """Phương pháp —khắc-phục→ Loại lỗi · —cải-thiện→ Chỉ số (chỉ khi động từ ĐÚNG chiều tốt:
    'giảm độ chính xác' hay 'tăng chi phí' là tác dụng phụ, không phải kết quả)
    · —trên→ Benchmark."""
    method = _method(sentence)
    nums = numbers(sentence)
    out = [Fact(title, "khắc-phục", f, sentence, method=method)
           for f in failures(sentence)]          # chỉ theo CÂU: tiêu đề trang năng lực quá rộng
    for k, good, pos in _metric_hits(sentence):
        d = _direction(sentence, pos)
        ok = d == "fix" or (good == "tăng" and d == "up") or (good == "giảm" and d == "down")
        if ok:
            out.append(Fact(title, "cải-thiện", k, sentence, method=method,
                            direction=good if d == "fix" else ("tăng" if d == "up" else "giảm"),
                            numbers=nums))
    bench = _benchmark(sentence)
    if bench:
        out.append(Fact(title, "trên", bench, sentence, method=method))
    return out


# ── Kiểm số với note thô ─────────────────────────────────────────────────────────────────────────
def _num_value(s: str) -> float | None:
    try:
        return round(float(s.replace(",", ".")), 4)
    except ValueError:
        return None


class RawIndex:
    """stem note thô → đường dẫn (mọi .md ngoài _Wiki); đọc lười, nhớ tập số của từng note."""

    def __init__(self, vault: str | Path):
        self.vault = Path(vault)
        self._paths: dict[str, Path] | None = None
        self._nums: dict[str, set[float]] = {}

    def _index(self) -> dict[str, Path]:
        if self._paths is None:
            self._paths = {}
            for p in self.vault.rglob("*.md"):
                if "_Wiki" not in p.parts and not any(x.startswith(".") for x in p.parts):
                    self._paths.setdefault(p.stem, p)
        return self._paths

    def nums(self, slug: str) -> set[float] | None:
        if slug not in self._nums:
            path = self._index().get(slug)
            if path is None:
                return None
            text = path.read_text(encoding="utf-8", errors="ignore")
            self._nums[slug] = {v for v in map(_num_value, _RAW_NUM.findall(text)) if v is not None}
        return self._nums[slug]


def verify(fact: Fact, sources: set[str], raw: RawIndex) -> bool | None:
    """True = mọi số của quan hệ có trong ít nhất một note thô của trang; False = có số không thấy
    (CỜ SOÁT LẠI: thường do note thô viết số bằng chữ hoặc trang gộp nhiều nguồn, chưa chắc tóm
    tắt sai); None = quan hệ không có số, hoặc trang không trỏ note thô nào đọc được."""
    want = [v for v in map(_num_value, fact.numbers) if v is not None]
    if not want:
        return None
    pools = [s for s in (raw.nums(x) for x in sources) if s is not None]
    if not pools:
        return None
    have = set().union(*pools)

    # số nguyên ≥ 10 trong tóm tắt có thể đã làm tròn (98 ↔ 98,11); số nhỏ phải khớp đúng
    def found(v: float) -> bool:
        return v in have or (v == int(v) and v >= 10 and any(abs(h - v) < 0.5 for h in have))

    return all(found(v) for v in want)


# ── A-box cho cả vault ───────────────────────────────────────────────────────────────────────────
def extract(vault: str | Path, pages=None, *, check: bool = True) -> list[Fact]:
    """Mọi quan hệ của trang vấn đề (câu '## Vấn đề') và trang năng lực (câu kết quả)."""
    from . import conjecture as cj

    problems, caps = cj.harvest(vault, pages)
    raw = RawIndex(vault) if check else None
    facts: list[Fact] = []
    for p in problems:
        for s in p.items[:6]:
            for f in problem_facts(p.title, s):
                if raw is not None:
                    f.verified = verify(f, p.sources, raw)
                facts.append(f)
    for c in caps:
        for s in cj.result_sentences(c, limit=6):
            for f in result_facts(c.title, s):
                if raw is not None:
                    f.verified = verify(f, c.sources, raw)
                facts.append(f)
    return facts


def stats(facts: list[Fact]) -> dict:
    by_rel = Counter(f.relation for f in facts)
    checked = [f for f in facts if f.verified is not None]
    return {
        "facts": len(facts),
        "by_relation": dict(by_rel),
        "failure_types": dict(Counter(f.obj for f in facts if f.relation in ("gặp", "khắc-phục"))),
        "metrics": dict(Counter(f.obj for f in facts if f.relation in ("đo-bằng", "cải-thiện"))),
        "numbers_checked": len(checked),
        "numbers_verified": sum(1 for f in checked if f.verified),
        "subjects": len({f.subject for f in facts}),
    }


def to_rows(facts: list[Fact]) -> list[dict]:
    return [asdict(f) for f in facts]


# ── Ghép giả thuyết theo quan hệ ─────────────────────────────────────────────────────────────────
def typed_candidates(
    vault: str | Path, *, n: int = 8, focus: str = "", per_problem: int = 3,
    use_embeddings: bool = True, pages=None, today: _dt.date | None = None,
):
    """Ứng viên 'typed': câu vấn đề B × câu kết quả A CHUNG loại lỗi (bắt buộc).

    Loại lỗi chung là ĐIỀU KIỆN (ontology kiểm), độ giống câu chỉ XẾP HẠNG trong nhóm đó:
    Điểm = 0,35·độ hiếm loại lỗi chung (idf) + 0,15·cùng chỉ số đúng chiều + 0,25·độ giống câu
         + 0,10·kết quả có số + 0,05·số kiểm được trong nguồn + 0,10·(1 − độ giống hai trang)
    Bên vấn đề: câu không khớp loại lỗi thì suy từ TIÊU ĐỀ, tính 0,5; câu về luật/chính trị bị bỏ.
    Bên kết quả: chỉ theo CÂU; câu phát hiện âm tính / điều kiện bị bỏ. Loại trừ như chế độ khác:
    cặp đã nối link, chung nguồn thô, đã thành giả thuyết, hai trang cùng lĩnh vực (giống ≥ 0,85).
    """

    from . import conjecture as cj

    today = today or _dt.date.today()
    problems, caps = cj.harvest(vault, pages)
    if focus.strip():
        want = set(cj._tok(focus))
        problems = [p for p in problems if want <= set(cj._tok(p.title + " " + p.text))]
    if not problems or not caps:
        return []
    raw = RawIndex(vault)
    existing = cj._existing(vault, pages)

    pains = []          # (i, câu, {loại lỗi: trọng số}, {chỉ số})
    for i, p in enumerate(problems):
        for s in p.items[:4]:
            if _NON_TECH.search(s):
                continue
            own = failures(s)
            fw = {f: 1.0 for f in own} or {f: 0.5 for f in failures(p.title)}
            if fw:
                pains.append((i, s[:300], fw, {k for k, _, _ in _metric_hits(s)}))
    results = []        # (j, câu, {loại lỗi: trọng số}, {chỉ số đã cải thiện}, có số, đã kiểm)
    for j, c in enumerate(caps):
        for s in cj.result_sentences(c):
            if _NOT_OUTCOME.search(s):
                continue
            fw = {f: 1.0 for f in failures(s)}     # chỉ theo CÂU: tiêu đề trang năng lực quá rộng
            if not fw:
                continue
            facts = result_facts(c.title, s)
            improved = {f.obj for f in facts if f.relation == "cải-thiện"}
            nums = numbers(s)
            ver = verify(Fact(c.title, "cải-thiện", "", s, numbers=nums), c.sources, raw)
            results.append((j, s[:300], fw, improved, bool(nums), ver))
    if not pains or not results:
        return []

    df = Counter()
    for _, _, fw, *_ in pains + results:
        df.update(fw.keys())
    total = len(pains) + len(results)

    def spec(f: str) -> float:
        return math.log((total + 1) / (df[f] + 1)) / math.log(total + 1)

    # Một lần embed: trang (độ giống lĩnh vực) + câu vấn đề + câu kết quả (xếp hạng TRONG nhóm lỗi).
    # Chuỗi trùng chế độ transfer → dùng chung cache.
    np_, nc = len(problems), len(caps)
    vecs = cj.text_vectors(vault, [p.text for p in problems] + [c.text for c in caps]
                           + [x[1] for x in pains] + [x[1] for x in results],
                           use_embeddings=use_embeddings, cache=".transfer.embcache.json")
    dom = vecs[:np_] @ vecs[np_:np_ + nc].T
    pain_v = vecs[np_ + nc:np_ + nc + len(pains)]
    res_v = vecs[np_ + nc + len(pains):]

    by_fail: dict[str, list[int]] = {}
    for r, (_, _, fw, *_) in enumerate(results):
        for f in fw:
            by_fail.setdefault(f, []).append(r)

    best: dict[tuple[int, int], tuple] = {}
    for pk, (i, ps, pfw, pmet) in enumerate(pains):
        p = problems[i]
        for r in {r for f in pfw for r in by_fail.get(f, [])}:
            j, rs, rfw, improved, quant, ver = results[r]
            c = caps[j]
            d = float(dom[i, j])
            if d >= cj.TRANSFER_MAX_DOMAIN:
                continue
            if (c.title in p.links or p.title in c.links or (p.sources & c.sources)
                    or cj.pair_key(p.title, c.title) in existing):
                continue
            shared = {f: min(pfw[f], rfw[f]) for f in pfw.keys() & rfw.keys()}
            s_fail = max(spec(f) * w for f, w in shared.items())
            metric = 1.0 if pmet & improved else 0.0
            sent = min(max(float(pain_v[pk] @ res_v[r]), 0.0), 1.0)
            score = (0.35 * s_fail + 0.15 * metric + 0.25 * sent + 0.10 * float(quant)
                     + 0.05 * {True: 1.0, None: 0.5, False: 0.0}[ver] + 0.10 * (1 - max(d, 0.0)))
            key = (i, j)
            if key not in best or score > best[key][0]:
                best[key] = (score, ps, rs, sorted(shared), sorted(pmet & improved), quant, ver, d)
    if not best:
        return []

    per_p: dict[int, list] = {}
    for (i, j), v in best.items():
        per_p.setdefault(i, []).append((j, v))
    scored = []
    for i, items in per_p.items():
        p = problems[i]
        for j, (score, ps, rs, shared, mets, quant, ver, d) in sorted(
                items, key=lambda t: -t[1][0])[:per_problem]:
            c = caps[j]
            parts = {"typed": score, "domain": d, "metric_match": 1.0 if mets else 0.0,
                     "quantified": float(quant),
                     "verified": {True: 1.0, None: 0.5, False: 0.0}[ver],
                     "evidence": cj._log_count(c.count), "momentum": cj._recency(c.date, today)}
            pre = cj._CAP_KIND_WEIGHT.get(c.kind, 0.7) * (
                0.8 * score + 0.1 * parts["evidence"] + 0.1 * parts["momentum"])
            bridge = [FAILURE_LABEL[f] for f in shared] + [METRIC_LABEL[m] for m in mets]
            cand = cj.Candidate(cj.pair_id(p.title, c.title), p, c, score, bridge, parts, pre,
                                mode="typed", source_result=rs, target_pain=ps, domain_sim=d)
            scored.append(cand)
    return cj._diversify(scored, n)

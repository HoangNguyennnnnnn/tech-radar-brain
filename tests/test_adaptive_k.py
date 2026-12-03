"""TASTE-lite: chọn số hit thích ứng thay vì top-k cố định (retrieval._adaptive_select)."""
from secondbrain.wiki.retrieval import _adaptive_select


def _sel(evidence, k=5, keep=None, sim=None, **kw):
    order = sorted(range(len(evidence)), key=evidence.__getitem__, reverse=True)
    return _adaptive_select(order, evidence, k, keep=keep or (lambda i: evidence[i] > 0),
                            similar=sim, **kw)


def test_stops_when_evidence_drops():
    # 0.9, 0.8 mạnh; 0.3 < 0.5×0.9 → dừng dù k=5 còn chỗ
    assert _sel([0.9, 0.8, 0.3, 0.2]) == [0, 1]


def test_respects_k_cap():
    assert _sel([0.9, 0.9, 0.9, 0.9], k=2) == [0, 1]


def test_empty_when_no_evidence():
    assert _sel([0.0, 0.0, 0.0]) == []


def test_skips_near_duplicates():
    # trang 1 gần-trùng trang 0 → bỏ, lấy tiếp trang 2
    sim = lambda a, b: 0.99 if {a, b} == {0, 1} else 0.1  # noqa: E731
    assert _sel([0.9, 0.85, 0.8], sim=sim) == [0, 2]


def test_ratio_configurable():
    assert _sel([1.0, 0.4], ratio=0.3) == [0, 1]
    assert _sel([1.0, 0.4], ratio=0.5) == [0]


def test_absolute_cos_floor_returns_empty_offtopic():
    # Số đo thật trên radar: "cách nuôi mèo con" top cos 0.227; "AI agent memory" 0.47–0.436.
    off = [0.227, 0.213, 0.211]
    on = [0.470, 0.466, 0.453, 0.442, 0.436, 0.35]
    floor = 0.40
    assert _sel([1.0, 0.9, 0.8], keep=lambda i: off[i] >= floor) == []
    assert _sel([1.0, 0.95, 0.9, 0.85, 0.8, 0.75], keep=lambda i: on[i] >= floor) == [0, 1, 2, 3, 4]

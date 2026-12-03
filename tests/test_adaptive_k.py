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

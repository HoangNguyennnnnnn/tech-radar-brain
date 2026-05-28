"""Test Phase 7 — Causal extraction."""

from __future__ import annotations

from secondbrain.causal_extractor import (
    CausalTriple,
    CausalChain,
    extract_causal_chains,
    format_causal_edges,
)


def test_causal_triple_structure():
    """Verify CausalTriple has expected fields."""
    triple = CausalTriple(
        cause="Bug in auth",
        cause_type="Problem",
        relation="CAUSED_BY",
        effect="User lockout",
        effect_type="Outcome",
        rationale="Invalid token validation logic",
    )

    assert triple.cause == "Bug in auth"
    assert triple.cause_type == "Problem"
    assert triple.relation == "CAUSED_BY"
    assert triple.effect == "User lockout"
    assert triple.effect_type == "Outcome"
    assert triple.rationale == "Invalid token validation logic"


def test_causal_chain_structure():
    """Verify CausalChain aggregates triples."""
    triple = CausalTriple(
        cause="Slow query",
        cause_type="RootCause",
        relation="DRIVES",
        effect="High latency",
        effect_type="Outcome",
        rationale="Database index missing",
    )
    chain = CausalChain(start="Slow query", chains=[triple], reasoning="Index fix needed")

    assert chain.start == "Slow query"
    assert len(chain.chains) == 1
    assert chain.reasoning == "Index fix needed"


def test_format_causal_edges_empty():
    """format_causal_edges returns empty dicts for empty chains."""
    result = format_causal_edges([])

    assert result["nodes"] == []
    assert result["edges"] == []


def test_format_causal_edges_single_triple():
    """format_causal_edges creates nodes + edges from triple."""
    triple = CausalTriple(
        cause="A",
        cause_type="Problem",
        relation="RESOLVED_BY",
        effect="B",
        effect_type="Solution",
        rationale="Fix applied",
    )
    chain = CausalChain(start="A", chains=[triple], reasoning="")

    result = format_causal_edges([chain])

    # Should have 2 nodes (cause + effect)
    assert len(result["nodes"]) >= 2
    # Should have 1 edge
    assert len(result["edges"]) == 1
    assert result["edges"][0]["source"] == "A"
    assert result["edges"][0]["target"] == "B"
    assert result["edges"][0]["relation"] == "RESOLVED_BY"


def test_format_causal_edges_multiple_chains():
    """format_causal_edges handles multiple chains."""
    chain1 = CausalChain(
        start="Problem A",
        chains=[
            CausalTriple(
                cause="Problem A", cause_type="Problem",
                relation="CAUSED_BY", effect="Root A", effect_type="RootCause", rationale="",
            )
        ],
        reasoning="",
    )
    chain2 = CausalChain(
        start="Problem B",
        chains=[
            CausalTriple(
                cause="Problem B", cause_type="Problem",
                relation="RESOLVED_BY", effect="Solution B", effect_type="Solution", rationale="",
            )
        ],
        reasoning="",
    )

    result = format_causal_edges([chain1, chain2])

    assert len(result["edges"]) == 2
    assert any(e["source"] == "Problem A" for e in result["edges"])
    assert any(e["source"] == "Problem B" for e in result["edges"])

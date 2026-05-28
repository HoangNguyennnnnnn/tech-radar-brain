"""Phase 7 — Causal Extraction for Hyper-RAG.

Upgrade from simple semantic triples (A—[rel]→B) to causal reasoning:
- Problem → Root Cause → Solution
- Decision → Trade-off → Outcome
- Concept → Implementation → Impact

Uses LLM to identify causal chains, not just semantic relations.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from typing import Any

from . import llm


@dataclass
class CausalTriple:
    """Causal triple: cause → effect with rationale."""
    cause: str
    cause_type: str  # Problem, Decision, Concept, RootCause, etc.
    relation: str    # CAUSED_BY, RESOLVED_BY, IMPLEMENTS, etc.
    effect: str
    effect_type: str
    rationale: str


@dataclass
class CausalChain:
    """Chain of causal triples."""
    start: str
    chains: list[CausalTriple]
    reasoning: str


CAUSAL_EXTRACTION_PROMPT = """Analyze the note and identify causal relationships. Extract chains of cause→effect.

Note title: {title}
Note body: {body}

Find:
1. Problems and their root causes
2. Decisions and their trade-offs
3. Concepts and their implementations
4. Key outcomes and their drivers

Return JSON array:
[
  {{
    "cause": "string (source entity)",
    "cause_type": "Problem|Decision|Concept|RootCause|TradeOff",
    "relation": "CAUSED_BY|RESOLVED_BY|IMPLEMENTS|DRIVES|CONFLICTS_WITH",
    "effect": "string (target entity)",
    "effect_type": "RootCause|Solution|Implementation|Outcome|TradeOff",
    "rationale": "Why this causal relationship exists (1-2 sentences)"
  }}
]

Return ONLY valid JSON array, no markdown or extra text."""


def extract_causal_chains(title: str, body: str) -> list[CausalChain]:
    """Extract causal chains from note using LLM.

    Args:
        title: Note title
        body: Note body (markdown)

    Returns:
        List of CausalChain objects
    """
    try:
        prompt = CAUSAL_EXTRACTION_PROMPT.format(title=title, body=body[:2000])
        response = llm.complete(prompt)

        # Parse JSON response
        chains = []
        try:
            data = json.loads(response)
            if not isinstance(data, list):
                return []

            for item in data:
                triple = CausalTriple(
                    cause=item.get("cause", ""),
                    cause_type=item.get("cause_type", ""),
                    relation=item.get("relation", ""),
                    effect=item.get("effect", ""),
                    effect_type=item.get("effect_type", ""),
                    rationale=item.get("rationale", ""),
                )
                if triple.cause and triple.effect:
                    chain = CausalChain(
                        start=triple.cause,
                        chains=[triple],
                        reasoning=triple.rationale,
                    )
                    chains.append(chain)

        except json.JSONDecodeError:
            # Try to extract JSON from response if it's wrapped
            match = re.search(r"\[.*\]", response, re.DOTALL)
            if match:
                try:
                    data = json.loads(match.group())
                    return extract_causal_chains(title, body)  # Retry with cleaned response
                except json.JSONDecodeError:
                    pass

        return chains

    except Exception as e:
        return []


def format_causal_edges(chains: list[CausalChain]) -> dict:
    """Format causal chains for Neo4j ingestion.

    Args:
        chains: List of causal chains

    Returns:
        Dict with nodes and edges ready for graph upsert
    """
    nodes = []
    edges = []

    for chain in chains:
        for triple in chain.chains:
            # Add cause node
            nodes.append({
                "name": triple.cause,
                "type": triple.cause_type,
                "label": f"{triple.cause_type}:{triple.cause}",
            })

            # Add effect node
            nodes.append({
                "name": triple.effect,
                "type": triple.effect_type,
                "label": f"{triple.effect_type}:{triple.effect}",
            })

            # Add causal edge
            edges.append({
                "source": triple.cause,
                "target": triple.effect,
                "relation": triple.relation,
                "rationale": triple.rationale,
            })

    return {
        "nodes": nodes,
        "edges": edges,
    }

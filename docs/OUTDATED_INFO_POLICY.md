# 🔄 Outdated Information Management Policy

**Last Updated:** 2026-05-28  
**Status:** Active  
**Purpose:** Identify, flag, and remediate stale knowledge

---

## 1. What is "Outdated"?

### Types of Outdated Information

#### 🔴 Critically Outdated (Action Required)
- **Technology:** Framework version 3.x, now 5.x (breaking changes)
- **Data:** "Q1 2024 metrics" (now mid-2026)
- **API:** Endpoints removed or deprecated
- **Legal:** Law changed, old policy no longer valid
- **Best Practice:** Industry standard evolved

**Action:** Update or archive IMMEDIATELY

---

#### 🟡 Moderately Outdated (Review Needed)
- **Learning:** Concept still valid, but examples outdated
- **Decision:** Still relevant, but context changed
- **Architecture:** Still works, but newer alternatives exist
- **Reference:** Source still available, but newer versions published

**Action:** Review within 30 days, flag if contradicts newer knowledge

---

#### 🟢 Evergreen (No Action)
- **Concepts:** Fundamental principles (still valid)
- **Learnings:** Core ideas (timeless)
- **Decisions:** Trade-offs still apply
- **References:** Historical context (intentionally archived)

**Action:** None

---

## 2. Identifying Outdated Information

### Manual Detection

**Questions to ask about each note:**

```
1. Date check
   - When was this created? <% tp.date.now("YYYY") %> - created_year > 2 ?
   - When was it last reviewed? (check last_reviewed field)

2. Context check
   - Has context changed? (new library version, new best practice, new law)
   - Does it contradict newer notes? (check CONTRADICTS edges in graph)
   - Is there a newer version of this concept?

3. Relevance check
   - Would I use this decision again today?
   - Would future-me find this useful?
   - Is this still true?
```

---

### Automatic Detection (via Script)

```bash
# Find notes not reviewed in 180+ days
uv run sb review | grep "days_overdue > 180"

# Find notes created 2+ years ago without recent review
grep -r "created: 202[34]-" vault/ | while read f; do
  last_reviewed=$(grep "last_reviewed:" "$f" | cut -d: -f2)
  if [ -z "$last_reviewed" ]; then
    echo "OUTDATED (never reviewed): $f"
  fi
done

# Find contradictions (potential staleness)
uv run sb contradictions
# Review rationale — is one side obsolete?
```

---

## 3. Tagging Outdated Information

### Status Field

```yaml
---
status: draft         # New, unreviewed
status: review        # Under review
status: evergreen     # Valid, maintain
status: deprecated    # Outdated, keep for history
status: archived      # Moved to 04_Archives/
---
```

---

### Tags for Staleness

```yaml
---
tags: [
  status/needs-update,      # Factually outdated
  status/under-review,      # Contradicted by newer note
  status/deprecated,        # Old pattern, prefer new one
  timeline/2024,            # Date-specific (for historical context)
]
---
```

---

## 4. Handling Outdated Information

### Option A: Update in Place

```markdown
# GraphRAG (Updated 2026-05)

## Previous Approach (2026-02)
- BM25 + Vector + Graph search
- Latency: ~500ms

## Current Approach (2026-05)
- **Hybrid search with causal extraction**
- Latency: ~200ms (2.5x improvement)
- New feature: Causal chains (Problem→Solution)

## Migration Path
- Old code: `query.ask()` (deprecated)
- New code: `query.hybrid_search()` (recommended)
```

---

### Option B: Deprecate & Create New

```yaml
# Old note (updated metadata)
---
status: deprecated
tags: [status/deprecated, timeline/2026-02]
related: ["[[GraphRAG_v2]]"]  # Point to newer version
---

# New note
---
status: evergreen
tags: [status/current]
related: ["[[GraphRAG_v1]]"]  # Reference old for history
---
```

---

### Option C: Archive (Keep for History)

```bash
# Move to 04_Archives/ if no longer relevant but important for context
mv vault/_Atomic/Old_Pattern.md vault/04_Archives/

# Update metadata
---
status: archived
tags: [timeline/2025, type/historical]
why_archived: "Superseded by new_pattern.md; kept for reference"
---
```

---

## 5. Spaced Repetition Schedule

### Confidence-Based Review Intervals

```
Confidence: Low    → Review every 7 days   (high uncertainty)
Confidence: Medium → Review every 21 days  (moderate confidence)
Confidence: High   → Review every 60 days  (well-established)
```

**Formula:**
```
next_review_date = last_reviewed + interval(confidence)
```

**Example:**

```yaml
---
created: 2026-05-01
last_reviewed: 2026-05-15
confidence: low      # Uncertain
---

# Next review: 2026-05-15 + 7 days = 2026-05-22
# If today > 2026-05-22 → Note is OVERDUE
```

**Usage:**
```bash
uv run sb review                    # List overdue
uv run sb review --apply           # Update last_reviewed
```

---

## 6. Contradiction Detection

### Identifying Conflicts

Contradictions flag potential staleness:

```
Note A (2026-05): "Use Redis for caching"
    ↔ CONTRADICTS ↔
Note B (2026-04): "Use local memory only"

Question: Which is newer/correct?
→ Review both, update rationale, resolve conflict
```

**Resolution options:**

```yaml
# Option 1: Both valid (context-dependent)
---
# Note A (Redis)
related: ["[[Local_Caching]]"]
note: "Use Redis for distributed systems"

# Note B (Local)
related: ["[[Redis_Caching]]"]
note: "Use local memory for single-server"
---

# Option 2: One superseded (update status)
---
# Old Note (deprecated)
status: deprecated
tags: [status/deprecated]
superseded_by: "[[New_Better_Approach]]"
---
```

---

## 7. Maintenance Tasks

### Daily (Automatic)
```bash
# Antigravity runs nightly (via MCP)
uv run sb graph communities     # Detect new clusters (emerging concepts)
```

### Weekly
```bash
# Review spaced repetition queue
uv run sb review                # See what's overdue
uv run sb review --apply        # Mark as reviewed

# Detect contradictions
uv run sb contradictions --detect
```

### Monthly
```bash
# Full quality check
uv run sb measure --semantic    # Evaluate tag quality + GraphRAG end-to-end
uv run sb contradictions        # List all conflicts

# Archive old items
# Move 04_Archives/ items not accessed in 1 year
```

### Quarterly
```bash
# Deep audit
# 1. Search for "TODO\|FIXME\|DEPRECATED" in vault
# 2. Review all status/deprecated notes (still relevant?)
# 3. Update outdated timestamps
# 4. Regenerate measurement report
```

---

## 8. Red Flags for Staleness

### Technical Knowledge

```
🚩 Framework version "3.x" but current is "6.x"
🚩 "Best practice is X" but industry now does Y
🚩 "Library A is slow" but v2 fixed it
🚩 "This API endpoint" but endpoint removed in v5
```

**Remediation:**
```bash
# Search vault for version numbers
grep -r "v3\|v4\|3\.x\|4\.x" vault/
grep -r "deprecated\|no longer\|old way" vault/
```

---

### Business Knowledge

```
🚩 "Q1 2024 metrics" but it's Q2 2026 now
🚩 "Current policy is X" but policy changed in law/company
🚩 "Team structure: A,B,C" but org chart changed
🚩 "Budget is $X" but fiscal year changed
```

**Remediation:**
```bash
# Find date-specific notes
grep -r "202[34]-\|Q[1-4] 202[34]" vault/
# Review if still valid
```

---

### Decision Knowledge

```
🚩 "Decision: Use tech A" but chose tech B last month
🚩 "Architecture v1" but "Architecture v2" exists
🚩 Note contradicts newer note (no resolution recorded)
```

**Remediation:**
```bash
uv run sb contradictions
# Review each pair, update rationale or deprecate
```

---

## 9. Handling Special Cases

### Legacy Notes (Intentionally Historical)

```yaml
---
status: archived
tags: [type/historical, timeline/2025, classification/reference]
why: "Kept for context; see [[Current_Approach]] for current practice"
---

# Old Implementation of X (2025 approach)

## Historical Context
This was our approach in 2025. No longer used.

## Why We Changed
[explain evolution]

## See Also
- [[Current_Approach_2026]] — Current best practice
```

---

### Living Documents (Continuously Updated)

```yaml
---
status: evergreen
tags: [type/living-document]
last_reviewed: 2026-05-28
---

# Architecture Overview

## Current Status (2026-05-28)
- Latest changes: [...]
- Next planned changes: [...]

## Version History
- 2026-05: Added causal extraction
- 2026-04: Integrated MCP server
- 2026-03: Released Phase 5
```

---

## 10. Metrics & Dashboard

### Staleness Metrics

```
Total notes: 42
├── Evergreen: 28 (67%)       ✅ Good
├── Needs review: 8 (19%)     🟡 Action needed
├── Deprecated: 5 (12%)       ⚠️  Consider archiving
└── Archived: 1 (2%)          

Avg days since review: 22      ✅ Good (target < 30)
Notes overdue for review: 3    🟡 Action needed

Contradictions: 2
├── Resolved: 1
└── Unresolved: 1             🟡 Review rationale
```

---

### Review Dashboard (Obsidian Dataview)

```markdown
# Maintenance Dashboard

## Overdue for Review (Next 7 days)
```dataview
LIST created, last_reviewed
FROM "" 
WHERE confidence = "low" AND (date(today) - date(last_reviewed)).days > 7
SORT last_reviewed ASC
```

## Deprecated Notes (Consider Archiving)
```dataview
LIST
FROM ""
WHERE status = "deprecated"
SORT created DESC
```

## Living Documents (Recently Updated)
```dataview
LIST last_reviewed, confidence
FROM ""
WHERE status = "evergreen" AND confidence = "high"
SORT last_reviewed DESC
```
---

## 11. Summary: Action Items

- [ ] **Tag current notes:** Review all, mark with status + confidence
- [ ] **Set up spaced rep:** Run `uv run sb review` weekly
- [ ] **Create audit query:** Monthly grep for outdated patterns
- [ ] **Resolve contradictions:** Use `sb contradictions --detect`
- [ ] **Archive old items:** Move to `04_Archives/` quarterly
- [ ] **Update dashboard:** Add Dataview queries above

---

## 12. References

- **Spaced Repetition:** Ebbinghaus forgetting curve
- **Information Architecture:** PARA method (Projects/Areas/Resources/Archives)
- **Knowledge Decay:** Half-life of knowledge
- **Contradiction Resolution:** Semantic web, ontology management

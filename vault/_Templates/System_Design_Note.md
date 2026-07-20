---
type: architecture
created: <% tp.date.now("YYYY-MM-DD") %>
tags: [domain/system-design, type/architecture]
status: draft
confidence: medium
---

# System Design — [System Name]

## 🎯 Requirements
### Functional
- User can X
- System stores Y
- Supports Z

### Non-Functional
- Latency: <Xms
- Throughput: X req/s
- Availability: X%
- Scale: X users

## 🏗️ Architecture

### Components
1. **Frontend** — (tech stack)
2. **API** — (tech stack)
3. **Database** — (tech stack)
4. **Cache** — (tech stack)

### Data Flow
```
Request → [Component A] → [Component B] → Response
```

## 🔀 Design Decisions
### Decision 1: [Choice]
- **Option A:** (pros/cons)
- **Option B:** (pros/cons)
- **Chosen:** A
- **Rationale:** Performance > Simplicity

### Decision 2
- **Option A:** 
- **Option B:**
- **Chosen:**
- **Rationale:**

## ⚠️ Trade-offs
- Consistency vs Availability (CAP theorem)
- Latency vs Correctness
- Cost vs Performance

## 📊 Metrics
- P99 latency: Xms
- QPS: X
- Error rate: X%

## 🚨 Failure Scenarios
- Database down → Fallback to cache
- API overload → Rate limiting
- Network partition → Retry logic

## 🔗 Related Designs
- [[Previous_Version]]
- [[Similar_System]]

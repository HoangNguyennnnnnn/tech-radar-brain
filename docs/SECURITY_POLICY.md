# 🔒 Security & Privacy Policy — Second Brain

**Last Updated:** 2026-05-28  
**Status:** Active  
**Audience:** All users

---

## 1. Information Classification

### 🟢 Public (No restrictions)
- Generic learning notes
- General concepts
- Public references (blogs, docs)
- Shared architecture diagrams

**Storage:** ✅ Vault (local) + ✅ Cloud sync (if enabled)

---

### 🟡 Internal (Team/Project level)
- Project details
- Internal team decisions
- Business metrics (non-sensitive)
- Client names + project names

**Storage:** ✅ Vault (local) ONLY  
**Sync:** ❌ NO cloud sync  
**Sharing:** ✅ OK within team  

**How to mark:**
```yaml
---
tags: [classification/internal]
---
```

---

### 🔴 Confidential (Sensitive)
- **API Keys / Credentials** (NEVER!)
- **Passwords / Tokens**
- **Financial data** (salaries, budgets, customer revenue)
- **PII** (personal names, emails, phone, IDs)
- **Trade secrets** (algorithms, proprietary code)
- **Contracts / Legal**

**Storage:** ❌ NEVER in vault  
**How to handle:**
```
Option A: Use separate encrypted vault (Obsidian native encryption)
Option B: Create standalone encrypted file (.gpg)
Option C: Use password manager (1Password, Bitwarden)
Option D: Don't capture at all — reference externally
```

**How to mark (if absolutely must be local):**
```yaml
---
tags: [classification/confidential]
---
```

---

## 2. API Key Management

### ❌ NEVER Do This

```yaml
---
# BAD!
SB_GEMINI_KEY: AIzaSyBT-0Ukrw1iNzRTbL7Zu-le2AyJyrmDSGY
LLM_API_KEY: sk-proj-abc123...
---
```

```python
# BAD!
logger.info(f"Using API key: {api_key}")
print(f"Auth token: {token}")
```

---

### ✅ CORRECT Approach

```bash
# Use .env file (already in .gitignore)
echo "GEMINI_API_KEY=your_real_key" >> .env
# Never commit .env
```

```python
# Safe logging
logger.info(f"Using API provider: {provider}")  # ✓
logger.info(f"Using API key: {api_key[:10]}...") # ✓ masked
```

---

## 3. Vault Sync & Cloud Safety

### When Using Obsidian Sync

**Configure:**
1. Settings → Sync → Excluded files
2. Add:
   ```
   **/.env
   **/secrets/
   **/confidential/
   **/pii/
   ```

3. Add folder in vault:
   ```
   vault/
   ├── _Sensitive/           ← Excluded from sync
   │   ├── API_Keys.md
   │   ├── Credentials.md
   │   └── Financial.md
   └── ...
   ```

**Verify sync:**
- Check Obsidian Sync status → should skip `_Sensitive/`
- Test: Create note in `_Sensitive/` → should NOT sync

---

### When Using Git + GitHub

**Already protected:**
```
.gitignore:
  .env                      ← never committed
  .env.local
  **/*.local.md
  vault/_Sensitive/
```

**Double-check before push:**
```bash
git diff --cached | grep -i "api\|key\|password\|secret"
# Should find NOTHING

git status
# Should NOT show .env
```

---

## 4. Data Minimization

### Principle: Capture Only What's Needed

**Before adding to vault, ask:**
- ❓ Is this needed for decision-making?
- ❓ Will I reference this in 6 months?
- ❓ Can I reference it externally instead?

**Examples:**

```yaml
# ❌ OVER-CAPTURE
---
# Competitor's financial report (2026 Q1)
# Revenue: $2.3B
# Profit margin: 18%
# Employee count: 5,400
# CEO name: John Smith
# Phone: +1-555-0123
---

# ✅ CAPTURE SMART
---
tags: [domain/competitive-analysis]
# Competitor Market Position (2026 Q1)
# - Revenue growth: +12% YoY
# - Market share: ~8% in US
# - Key strength: Supply chain optimization
# Source: https://investor.company.com/q1-report.pdf
---
```

---

## 5. Access Control

### Who Can Access What?

| Vault | Your Device | Obsidian Sync | GitHub | Antigravity |
|-------|-------------|---------------|--------|-------------|
| Public notes | ✅ Full | ✅ Full | ✅ Public | ✅ Full |
| Internal notes | ✅ Full | ❌ Excluded | ❌ Private repo | ✅ Full |
| Confidential | ⚠️ Encrypted | ❌ Never | ❌ Never | ❌ Never |

---

## 6. Regular Audits

### Monthly Security Checklist

- [ ] Search vault for "password\|api\|secret\|key" (should find NOTHING)
- [ ] Check `.gitignore` includes all sensitive patterns
- [ ] Verify Obsidian Sync excludes `_Sensitive/`
- [ ] Review recent commits (no secrets exposed?)
- [ ] Confirm `.env` is in .gitignore

**Run audit:**
```bash
# Find potential secrets
grep -r "password\|api_key\|secret" vault/ --include="*.md" --exclude-dir=_Sensitive

# Should return: 0 matches (outside _Sensitive/)
```

---

## 7. Incident Response

### If You Accidentally Expose a Secret

**IMMEDIATELY:**
1. ⏹️ Stop — don't panic
2. 🔄 Rotate the credential (new API key, new password, etc.)
3. 🗑️ Remove from vault/git
4. 📋 Document what happened (for learning)
5. 🚀 Reforce process (update .gitignore, add check, etc.)

**Git accident recovery:**
```bash
# If committed secret
git rm --cached .env
git commit --amend -m "Remove .env (secret exposure)"

# If already pushed to GitHub:
# 1. Go to GitHub Settings → Security
# 2. Alert GitHub team (secret scanning will flag it)
# 3. Rotate the exposed credential ASAP
# 4. Consider branch protection rules
```

---

## 8. Rules for Second Brain MCP

### Antigravity Integration Safety

**✅ SAFE to expose via MCP:**
- Public learning notes
- Architecture diagrams
- General concepts
- Metrics (non-sensitive)

**❌ NEVER expose via MCP:**
- API keys / credentials
- User PII
- Financial data
- Passwords

**How to prevent:**
```python
# In mcp_server.py, read_brain() should FILTER out confidential tags

@app.read_notes()
def read_brain(query):
    notes = search_vault(query)
    
    # Filter out confidential
    filtered = [n for n in notes 
                if "classification/confidential" not in n.tags]
    
    return filtered
```

---

## 9. Summary: Security Checklist

| Rule | Status | How to Verify |
|------|--------|---------------|
| No API keys in vault | ✅ | `grep -r "key\|password"` = 0 |
| .env in .gitignore | ✅ | `cat .gitignore \| grep .env` |
| Sensitive folder excluded from sync | ✅ | Obsidian Sync settings |
| No PII in vault | ✅ | Manual review monthly |
| Credentials rotated regularly | ✅ | Audit log |
| MCP filters confidential notes | ✅ | Test read_brain() |

---

## 10. References

- **OWASP:** https://owasp.org/www-project-top-ten/
- **Git Secret:** https://git-secret.io/ (optional automation)
- **Obsidian Sync Security:** https://obsidian.md/sync
- **API Key Best Practices:** https://cloud.google.com/docs/authentication

---

**Questions?** Open discussion in team channel.  
**Violation?** Report immediately to security contact.

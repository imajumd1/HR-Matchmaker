# HR Matchmaker report — 13 Aug 2026

Ran locally with `python3 scripts/match_engine.py`. Same five resumes screened against two executive roles. **Shortlist = top 3 per role.**

**Keyword score** = % of JD requirement vocabulary found in the resume. **AI assessment** is a fit narrative after reading the JD and resume.

---

## Top 3 matches

### Chief Data Officer

| Rank | Candidate | Current title | Keyword score | Recommendation |
|------|-----------|---------------|---------------|----------------|
| 1 | Priya Sharma | VP of Data | 93.3 | Advance |
| 2 | Marcus Chen | Director of Analytics | 46.7 | Stretch — not CDO |
| 3 | Elena Vasquez | VP of AI | 40.0 | Wrong seat (better as CAIO) |

Priya is the hire. Marcus is a BI director, not a CDO. Elena belongs on the CAIO slate.

### Chief AI Officer

| Rank | Candidate | Current title | Keyword score | Recommendation |
|------|-----------|---------------|---------------|----------------|
| 1 | Elena Vasquez | VP of AI | 90.0 | Advance |
| 2 | James Okonkwo | Head of ML Engineering | 66.7 | Strong #2 — not CAIO |
| 3 | Priya Sharma | VP of Data | 43.3 | Wrong seat (better as CDO) |

Elena is the hire. James is VP/Head of ML Eng reporting to her, not the CAIO. Priya belongs on the CDO slate.

---

## Chief Data Officer — full slate

| Rank | Candidate | Current title | Keyword score | Recommendation |
|------|-----------|---------------|---------------|----------------|
| 1 | Priya Sharma | VP of Data | 93.3 | Advance |
| 2 | Marcus Chen | Director of Analytics | 46.7 | Stretch — not CDO |
| 3 | Elena Vasquez | VP of AI | 40.0 | Wrong seat (better as CAIO) |
| 4 | James Okonkwo | Head of ML Engineering | 36.7 | Pass for this role |
| 5 | Sarah Kim | CMO | 23.3 | Do not advance |

### AI assessments

**Priya Sharma — Advance.** Fifteen years in data, most recently VP of Data owning Snowflake, dbt, AWS, governance/GDPR, and a 40-person analytics org. Matches the CDO mandate (strategy, platform, BI, stakeholders, budget). Token gaps are cosmetic (`cloud` while she lists AWS; `communication` as a word). Recommend CEO interview.

**Marcus Chen — Stretch, not CDO.** Solid Director of Analytics: Tableau, PowerBI, SQL, forecasting. Does not own the warehouse, dbt/Airflow, compliance, or an executive data strategy. Strong skip-level IC/director hire; too narrow for CDO.

**Elena Vasquez — Wrong seat.** Outstanding AI executive (LLMs, PyTorch, responsible AI) but almost no warehouse, BI, or data-governance evidence. Screen her for CAIO instead.

**James Okonkwo — Pass.** Production ML platform leader. Missing BI stack, governance, Snowflake/dbt, and C-level data-org leadership.

**Sarah Kim — Do not advance.** Marketing executive. Overlap is generic leadership/comms, not data.

---

## Chief AI Officer — full slate

| Rank | Candidate | Current title | Keyword score | Recommendation |
|------|-----------|---------------|---------------|----------------|
| 1 | Elena Vasquez | VP of AI | 90.0 | Advance |
| 2 | James Okonkwo | Head of ML Engineering | 66.7 | Strong #2 — not CAIO |
| 3 | Priya Sharma | VP of Data | 43.3 | Wrong seat (better as CDO) |
| 4 | Marcus Chen | Director of Analytics | 16.7 | Pass for this role |
| 5 | Sarah Kim | CMO | 10.0 | Do not advance |

### AI assessments

**Elena Vasquez — Advance.** VP of AI who owned generative AI/LLM productization, responsible AI, and a 55-person ML org on AWS/K8s/PyTorch/TensorFlow. Research + patent in NLP. Closest CAIO in the pool. Missing tokens: literal `caio` title, `monitoring` (she has Prometheus/Grafana), `data`. Recommend CEO interview.

**James Okonkwo — Strong technical #2, not CAIO.** Hands-on MLOps, PyTorch, Kubernetes, NLP in production. Explicitly has not owned board-level AI strategy, responsible AI, or LLM product. Consider VP/Head of ML Engineering reporting to the CAIO.

**Priya Sharma — Wrong seat.** Data-platform executive with light ML operating-model exposure. Missing PyTorch/TensorFlow, NLP, LLMs, Kubernetes, MLOps. Screen her for CDO.

**Marcus Chen — Pass.** Analytics/BI only. No ML or AI platform.

**Sarah Kim — Do not advance.** Marketing executive. No AI/ML experience.

---

## What this run shows

The same candidate pool ranks in opposite order for the two jobs:

- Priya is #1 for CDO (93.3) and #3 for CAIO (43.3).
- Elena is #1 for CAIO (90.0) and #3 for CDO (40.0).
- James is a plausible CAIO #2 (66.7) and a CDO miss (36.7).
- Sarah is last for both.

Matchmaking is ranking by role, not by generic “seniority.”

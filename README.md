# HR Matchmaker

Ranks resumes against job descriptions. Drop a JD and a set of resumes in a role folder, run the matcher, and get a scored shortlist.

This repo includes a worked example: the same five candidates screened for **Chief Data Officer** and **Chief AI Officer**.

## Quick start

```bash
python3 scripts/match_engine.py "/path/to/HR matchmaker"
```

Prints JSON to stdout: each role, JD keywords, and resumes sorted by keyword score (highest first).

The sample run is already saved in `reports/`:

- [reports/2026-08-13-match-report.md](reports/2026-08-13-match-report.md) — ranked slate, top 3, and fit notes
- [reports/2026-08-13-match-report.csv](reports/2026-08-13-match-report.csv) — same data, spreadsheet-friendly

## Folder layout

```
roles/
  Chief Data Officer/
    JD.txt
    resumes/
      priya_sharma.txt
      ...
  Chief AI Officer/
    JD.txt
    resumes/
      ...
reports/
scripts/match_engine.py
```

Add another role the same way: `roles/<Role Name>/JD.txt` (or `.pdf` / `.docx` / `.md`) and `roles/<Role Name>/resumes/`.

Supported resume formats: `.txt`, `.md`, `.pdf`, `.docx`. PDF needs `pdfplumber`; DOCX needs `python-docx`.

## How scoring works

Two layers:

1. **Keyword score (0–100)** — the engine pulls requirement vocabulary from the JD and measures overlap in each resume. Fast and deterministic. That is `match_engine.py`.
2. **Fit notes** — after reading the JD and resume, a narrative call: Advance, Stretch, Wrong seat, or Pass. Score says how much of the JD language is present; fit notes say whether that overlap is the actual job.

Shortlist is the **top 3** per role. Only #1 is an Advance in the sample run.

## Sample results (13 Aug 2026)

Same five resumes, two different rankings:

**CDO top 3**

| Rank | Candidate | Score | Call |
|------|-----------|-------|------|
| 1 | Priya Sharma, VP of Data | 93.3 | Advance |
| 2 | Marcus Chen, Director of Analytics | 46.7 | Stretch — not CDO |
| 3 | Elena Vasquez, VP of AI | 40.0 | Wrong seat |

**CAIO top 3**

| Rank | Candidate | Score | Call |
|------|-----------|-------|------|
| 1 | Elena Vasquez, VP of AI | 90.0 | Advance |
| 2 | James Okonkwo, Head of ML Engineering | 66.7 | Strong #2 — not CAIO |
| 3 | Priya Sharma, VP of Data | 43.3 | Wrong seat |

Priya is #1 for CDO and #3 for CAIO. Elena is the reverse. Matching is by seat, not by generic seniority.

## Python

Python 3.9+. No extra packages required for the `.txt` sample files.

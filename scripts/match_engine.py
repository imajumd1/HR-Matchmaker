#!/usr/bin/env python3
"""
match_engine.py — keyword-overlap scoring engine for HR Matchmaker.

Scans roles/<Role Name>/JD.* and roles/<Role Name>/resumes/*.* , extracts
text, pulls candidate "requirement" keywords out of the JD, and scores each
resume by how much of that vocabulary it contains.

This produces the *objective* half of the match (keyword score). The AI
narrative half is written separately by Claude after reading the actual
JD/resume text — this script's job is just fast, deterministic scoring plus
handing back clean extracted text so Claude doesn't have to re-parse PDFs.

Usage:
    python3 match_engine.py <hr_matchmaker_root> [--role "Role Name"]

Prints JSON to stdout:
{
  "roles": [
    {
      "role": "Senior Backend Engineer",
      "jd_file": "...",
      "jd_text": "...",
      "jd_keywords": ["python", "aws", ...],
      "resumes": [
        {
          "file": "jane_doe.pdf",
          "text": "...",
          "keyword_score": 72.5,
          "matched_keywords": [...],
          "missing_keywords": [...]
        },
        ...
      ]  # sorted by keyword_score desc
    }
  ]
}
"""
import sys
import os
import re
import json
import argparse

STOPWORDS = set("""
a about above after again against all am an and any are aren't as at be
because been before being below between both but by can't cannot could
couldn't did didn't do does doesn't doing don't down during each few for from
further had hadn't has hasn't have haven't having he he'd he'll he's her here
here's hers herself him himself his how how's i i'd i'll i'm i've if in into
is isn't it it's its itself let's me more most mustn't my myself no nor not
of off on once only or other ought our ours ourselves out over own same
shan't she she'd she'll she's should shouldn't so some such than that that's
the their theirs them themselves then there there's these they they'd
they'll they're they've this those through to too under until up very was
wasn't we we'd we'll we're we've were weren't what what's when when's where
where's which while who who's whom why why's with won't would wouldn't you
you'd you'll you're you've your yours yourself yourselves will able etc
including include using use used within across per year years experience
role team work working strong excellent knowledge ability skills required
requirements preferred plus responsibilities job description company
looking join platform building production familiarity actions bachelor
degree equivalent comfortable
""".split())

# Common skill/tool vocabulary — if these appear in the JD they're treated
# as high-value keywords even if they're low-frequency single mentions.
SKILL_LEXICON = set("""
python java javascript typescript go golang rust c++ c# ruby php scala kotlin
swift sql nosql r matlab bash shell html css react angular vue node nodejs
django flask fastapi spring rails laravel express nextjs graphql rest api
microservices docker kubernetes k8s terraform ansible jenkins ci cd cicd
git github gitlab aws azure gcp cloud lambda ec2 s3 dynamodb postgres
postgresql mysql mongodb redis kafka spark hadoop airflow snowflake
tableau powerbi excel looker dbt etl elt machine learning ml deep learning
nlp tensorflow pytorch scikit sklearn pandas numpy data science analytics
statistics agile scrum kanban jira confluence figma sketch adobe photoshop
illustrator ux ui design product management stakeholder leadership
communication negotiation budgeting forecasting accounting finance sales
marketing seo sem crm salesforce hubspot recruiting hr payroll compliance
legal contract security cybersecurity penetration testing networking linux
windows macos ios android mobile ar vr blockchain solidity devops sre
observability monitoring datadog grafana prometheus mvp saas b2b b2c
""".split())

WORD_RE = re.compile(r"[a-zA-Z][a-zA-Z0-9+#\.]*")


def _clean_token(t):
    return t.strip(".").lower()


def extract_text(path):
    ext = os.path.splitext(path)[1].lower()
    try:
        if ext == ".pdf":
            import pdfplumber
            text = []
            with pdfplumber.open(path) as pdf:
                for page in pdf.pages:
                    t = page.extract_text()
                    if t:
                        text.append(t)
            return "\n".join(text)
        elif ext == ".docx":
            import docx
            d = docx.Document(path)
            return "\n".join(p.text for p in d.paragraphs)
        elif ext in (".txt", ".md"):
            with open(path, "r", errors="ignore") as f:
                return f.read()
        else:
            return ""
    except Exception as e:
        return f"[ERROR extracting {path}: {e}]"


def tokenize(text):
    return [_clean_token(w) for w in WORD_RE.findall(text)]


def extract_jd_keywords(jd_text, max_keywords=30):
    tokens = tokenize(jd_text)
    freq = {}
    for t in tokens:
        if t in STOPWORDS:
            continue
        if len(t) < 3 and t not in SKILL_LEXICON:
            continue
        freq[t] = freq.get(t, 0) + 1

    lexicon_hits = {t for t in freq if t in SKILL_LEXICON}
    # Rank remaining by frequency, take top N minus lexicon hits already included
    ranked = sorted(freq.items(), key=lambda kv: -kv[1])
    keywords = list(lexicon_hits)
    for word, _count in ranked:
        if len(keywords) >= max_keywords:
            break
        if word not in keywords:
            keywords.append(word)
    return keywords[:max_keywords]


def score_resume(resume_text, jd_keywords):
    resume_tokens = set(tokenize(resume_text))
    matched = [k for k in jd_keywords if k in resume_tokens]
    missing = [k for k in jd_keywords if k not in resume_tokens]
    score = round(100 * len(matched) / len(jd_keywords), 1) if jd_keywords else 0.0
    return score, matched, missing


def find_jd_file(role_dir):
    for fn in os.listdir(role_dir):
        if os.path.splitext(fn)[0].lower() == "jd" and fn.lower().endswith((".pdf", ".docx", ".txt", ".md")):
            return os.path.join(role_dir, fn)
    return None


def process_role(role_dir, role_name):
    jd_path = find_jd_file(role_dir)
    if not jd_path:
        return {"role": role_name, "error": "No JD.pdf/.docx/.txt found in this folder"}

    jd_text = extract_text(jd_path)
    jd_keywords = extract_jd_keywords(jd_text)

    resumes_dir = os.path.join(role_dir, "resumes")
    resumes_out = []
    if os.path.isdir(resumes_dir):
        for fn in sorted(os.listdir(resumes_dir)):
            fpath = os.path.join(resumes_dir, fn)
            if not os.path.isfile(fpath) or fn.startswith("."):
                continue
            if os.path.splitext(fn)[1].lower() not in (".pdf", ".docx", ".txt", ".md"):
                continue
            text = extract_text(fpath)
            score, matched, missing = score_resume(text, jd_keywords)
            resumes_out.append({
                "file": fn,
                "text": text,
                "keyword_score": score,
                "matched_keywords": matched,
                "missing_keywords": missing,
            })

    resumes_out.sort(key=lambda r: -r["keyword_score"])

    return {
        "role": role_name,
        "jd_file": os.path.basename(jd_path),
        "jd_text": jd_text,
        "jd_keywords": jd_keywords,
        "resumes": resumes_out,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", help="Path to the HR matchmaker folder")
    parser.add_argument("--role", help="Only process this one role subfolder", default=None)
    args = parser.parse_args()

    roles_dir = os.path.join(args.root, "roles")
    if not os.path.isdir(roles_dir):
        print(json.dumps({"error": f"No roles/ folder found under {args.root}"}))
        sys.exit(1)

    results = []
    for name in sorted(os.listdir(roles_dir)):
        role_path = os.path.join(roles_dir, name)
        if not os.path.isdir(role_path) or name.startswith("."):
            continue
        if args.role and name != args.role:
            continue
        results.append(process_role(role_path, name))

    print(json.dumps({"roles": results}, indent=2))


if __name__ == "__main__":
    main()

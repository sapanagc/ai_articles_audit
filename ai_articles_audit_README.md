# 📊 AI Articles Data Licensing Audit

A full data quality audit on a 150-row dataset of AI research articles, built to simulate real data licensing workflows at AI companies.

---

## 📋 Project Summary

| Metric | Result |
|---|---|
| Total articles audited | 150 |
| Articles passed ✅ | 90 (60%) |
| Articles failed ❌ | 60 (40%) |
| Missing license types | 30 |
| Missing authors | 17 |
| Duplicate article IDs | 5 |
| Low word count articles | ~12 |

---

## 🔍 What The Audit Checks

| Check | Why It Matters |
|---|---|
| Missing `license_type` | Legal risk — unknown usage rights |
| Missing `author` | Provenance — cannot verify content ownership |
| Duplicate `article_id` | Financial risk — paying for same content twice |
| Low word count (<500) | Quality risk — content too short for AI training |

---

## 📊 Key Findings

**License type breakdown:**
- CC-BY: most common (permissive, ideal for AI training)
- CC-BY-NC: non-commercial restriction
- Proprietary: cannot be used without explicit agreement
- 30 articles: no license information at all ⚠️

**Top topics by average word count:**
- Robotics, Safety, RL — longest articles
- Environment, Deep Learning — shortest articles

---

## 🛠️ Tech Stack

- Python 3
- pandas

---

## 🚀 How to Run

**1. Clone the repository**
```bash
git clone https://github.com/sapanagc/ai-articles-audit.git
cd ai-articles-audit
```

**2. Install dependencies**
```bash
pip install pandas
```

**3. Run the audit**
```bash
python audit.py
```

**4. Check results**

The script generates `audit_report_large.csv` with:
- `audit_issues` — specific problems per row
- `audit_status` — PASS or FAIL

---

## 📁 Files

| File | Description |
|---|---|
| `audit.py` | Main audit script |
| `ai_articles_large.csv` | Source dataset (150 rows) |
| `audit_report_large.csv` | Generated audit report |
| `README.md` | This file |

---

## 🗺️ What I Learned

- How to audit real datasets using Python and pandas
- Why license type completeness is critical in AI data licensing
- How to flag, tag and export data quality issues programmatically
- How missing data impacts AI training dataset quality

---

## 👤 Author

**sapanagc** — Aspiring Data Licensing Analyst  
Learning Python · Pandas · SQL for AI data licensing roles  
github.com/sapanagc

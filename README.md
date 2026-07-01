# Zero Trust Maturity Assessment Tool — Square 1 AI starter

**Part of [Square 1 AI](https://square1-tutor.vercel.app) · Advanced Cybersecurity · Project 3.**

✅ **Data included.** The dataset is committed in [`dataset/`](dataset/) and is the **same standardized dataset every learner uses** — so results are comparable. It is 100% synthetic and Square 1-owned (no third-party or personal data). You can also download it as a single file from the project page on Square 1.

🛡️ **Defensive & self-contained.** The core task runs offline on the included synthetic data (or a bundled local app on `127.0.0.1`) — no live targets, cloud, or network needed, and **no answer key ships**. All techniques are for **authorized testing on the provided material only**. The named heavy tool is a **stretch goal**.

MIT licensed — fork it, build on it, put it in your portfolio.

---

# Zero Trust Maturity Assessment Tool -- Starter

**Square 1 AI -- Advanced Cybersecurity -- Project 3**

## Setup

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Task

Build a Zero Trust maturity assessment tool that scores organisations against the CISA Zero Trust Maturity Model, benchmarks them against industry peers, and generates an actionable remediation report.

See the project brief for full requirements.

## Quick start

```bash
# Run the assessment pipeline
python assess.py

# Run the tests
pytest tests/
```

## Three tests define the contract

The starter includes three failing tests in `tests/test_ztassess.py`. They specify the interface your code must satisfy:

1. `test_load_assessments_returns_dataframe` -- loader must return a pandas DataFrame with rows.
2. `test_score_pillars_returns_overall` -- scorer must add an `overall_maturity` column.
3. `test_benchmark_returns_comparison` -- benchmark must return a dict containing a `percentile` key.

Make them pass first, then build outward.

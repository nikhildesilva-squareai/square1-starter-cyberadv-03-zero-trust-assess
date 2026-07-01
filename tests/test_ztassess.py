"""Contract tests for the ztassess package."""

import pandas as pd
import pytest


# ── Test 1: loader ──────────────────────────────────────────────────────────


def test_load_assessments_returns_dataframe(tmp_path):
    """load_assessments must return a non-empty DataFrame from a CSV."""
    from ztassess.loader import load_assessments

    csv_path = tmp_path / "test_assess.csv"
    csv_path.write_text(
        "org_id,org_name,industry,org_size,identity_score,devices_score,"
        "networks_score,applications_score,data_score,visibility_score,"
        "automation_score,governance_score,budget_pct_security,"
        "breach_count_3yr,compliance_frameworks\n"
        "ORG-0001,Test Corp,tech,small,2,3,2,3,2,3,2,3,5.0,1,NIST\n"
        "ORG-0002,Demo Inc,finance,large,4,4,3,4,4,3,3,4,9.5,0,PCI-DSS,SOC2\n"
    )

    result = load_assessments(str(csv_path))

    assert isinstance(result, pd.DataFrame)
    assert len(result) > 0


# ── Test 2: scorer ──────────────────────────────────────────────────────────


def test_score_pillars_returns_overall():
    """score_pillars must add an 'overall_maturity' column."""
    from ztassess.scorer import score_pillars

    df = pd.DataFrame(
        {
            "org_id": ["ORG-0001", "ORG-0002"],
            "identity_score": [3, 4],
            "devices_score": [2, 5],
            "networks_score": [3, 3],
            "applications_score": [4, 4],
            "data_score": [2, 3],
        }
    )

    result = score_pillars(df)

    assert isinstance(result, pd.DataFrame)
    assert "overall_maturity" in result.columns
    assert len(result) == 2


# ── Test 3: benchmark ──────────────────────────────────────────────────────


def test_benchmark_returns_comparison():
    """benchmark must return a dict with a 'percentile' key."""
    from ztassess.benchmark import benchmark

    scores = pd.DataFrame(
        {
            "org_id": ["ORG-0001", "ORG-0002", "ORG-0003"],
            "industry": ["tech", "tech", "finance"],
            "overall_maturity": [2.8, 3.6, 4.0],
        }
    )

    result = benchmark(scores, industry="tech")

    assert isinstance(result, dict)
    assert "percentile" in result

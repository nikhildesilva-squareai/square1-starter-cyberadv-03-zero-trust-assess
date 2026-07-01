#!/usr/bin/env python3
"""Zero Trust Maturity Assessment -- entry point.

Usage:
    python assess.py [--data PATH] [--org ORG_ID] [--output DIR]
"""

import argparse
import sys

from ztassess import load_assessments, score_pillars, benchmark, generate_report


def main():
    parser = argparse.ArgumentParser(
        description="Zero Trust Maturity Assessment Tool",
    )
    parser.add_argument(
        "--data",
        default="data/zt_assessments.csv",
        help="Path to assessment CSV (default: data/zt_assessments.csv)",
    )
    parser.add_argument(
        "--org",
        default=None,
        help="Target organisation ID for focused assessment",
    )
    parser.add_argument(
        "--output",
        default="outputs",
        help="Output directory for reports (default: outputs)",
    )
    args = parser.parse_args()

    # 1. Load data
    df = load_assessments(args.data)
    print(f"Loaded {len(df)} organisations.")

    # 2. Score pillars
    scored = score_pillars(df)
    print("Pillar scoring complete.")

    # 3. Benchmark
    industry = None
    if args.org:
        org_row = scored[scored["org_id"] == args.org]
        if org_row.empty:
            print(f"Organisation {args.org} not found.", file=sys.stderr)
            sys.exit(1)
        industry = org_row.iloc[0]["industry"]

    benchmarks = benchmark(scored, industry=industry)
    print("Benchmarking complete.")

    # 4. Generate report
    report_path = generate_report(scored, benchmarks, args.output)
    print(f"Report written to {report_path}")


if __name__ == "__main__":
    main()

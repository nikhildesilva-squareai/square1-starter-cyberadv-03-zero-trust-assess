"""Generate rich terminal and markdown assessment reports."""

import pandas as pd


def generate_report(
    scores: pd.DataFrame,
    benchmarks: dict,
    output_path: str,
) -> str:
    """Produce a rich-formatted terminal report and a markdown summary file.

    Parameters
    ----------
    scores : pd.DataFrame
        Scored assessment data (output of ``score_pillars``).
    benchmarks : dict
        Benchmarking results (output of ``benchmark``).
    output_path : str
        Directory to write the markdown report file.

    Returns
    -------
    str
        Path to the generated markdown report file.
    """
    raise NotImplementedError("Implement generate_report")

"""Load and validate Zero Trust assessment data."""

import pandas as pd


def load_assessments(path: str) -> pd.DataFrame:
    """Load assessment CSV and return a validated DataFrame.

    Parameters
    ----------
    path : str
        Path to the zt_assessments.csv file.

    Returns
    -------
    pd.DataFrame
        Validated assessment data with one row per organisation.
    """
    raise NotImplementedError("Implement load_assessments")

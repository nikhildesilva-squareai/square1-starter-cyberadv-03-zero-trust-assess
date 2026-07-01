"""Score organisations against the CISA Zero Trust Maturity Model."""

import pandas as pd


def score_pillars(df: pd.DataFrame) -> pd.DataFrame:
    """Compute per-organisation pillar maturity and overall ZT maturity level.

    Parameters
    ----------
    df : pd.DataFrame
        Assessment data with pillar score columns (identity_score, devices_score,
        networks_score, applications_score, data_score).

    Returns
    -------
    pd.DataFrame
        Input frame with an added ``overall_maturity`` column (float or int)
        representing the organisation's aggregate zero trust maturity.
    """
    raise NotImplementedError("Implement score_pillars")

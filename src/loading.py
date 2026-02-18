"""Data loading functions for calcium imaging analysis."""

from pathlib import Path
from typing import Dict, List

import numpy as np
import polars as pl


# ROI grouping: manually confirmed from visual inspection of ROI reference images
ROI_GROUPS: Dict[str, List[str]] = {
    "left": ["Y1", "Y2"],       # Blue outline, smaller aggregate
    "right": ["Y3", "Y4", "Y5"],  # Yellow outline, larger aggregate
}

# Intensity ROI is on the non-active edge of the left aggregate
# Likely placed for background/normalization reference
BACKGROUND_ROI = "Intensity"


def load_traces(csv_path: Path) -> pl.DataFrame:
    """Load fluorescence traces from CSV file.

    Args:
        csv_path: Path to CSV file with Time_(sec), Intensity, Y1-Y5 columns.

    Returns:
        Polars DataFrame with time and fluorescence columns.
    """
    df = pl.read_csv(csv_path)

    # Validate expected columns
    expected = {"Time_(sec)", "Intensity", "Y1", "Y2", "Y3", "Y4", "Y5"}
    missing = expected - set(df.columns)
    if missing:
        raise ValueError(f"Missing columns: {missing}")

    return df


def load_original_traces(txt_path: Path) -> pl.DataFrame:
    """Load original ROI values from NIS-Elements export (semicolon-delimited TXT).

    The original file has 27 ROIs with UTF-16 encoding and semicolon separators.

    Args:
        txt_path: Path to original TXT file.

    Returns:
        Polars DataFrame with time and 27 ROI columns.
    """
    df = pl.read_csv(txt_path, separator=";", encoding="utf-16")

    # Clean column names (remove extra whitespace)
    clean_names = {col: col.strip() for col in df.columns}
    df = df.rename(clean_names)

    return df


def get_roi_columns(group: str | None = None) -> List[str]:
    """Get ROI column names, optionally filtered by aggregate group.

    Args:
        group: 'left', 'right', 'all', or None (returns all active ROIs).

    Returns:
        List of ROI column names.
    """
    if group == "left":
        return ROI_GROUPS["left"]
    elif group == "right":
        return ROI_GROUPS["right"]
    else:
        return ROI_GROUPS["left"] + ROI_GROUPS["right"]


def get_time_and_traces(
    df: pl.DataFrame,
    group: str | None = None,
    include_background: bool = False,
) -> tuple[np.ndarray, np.ndarray]:
    """Extract time vector and fluorescence traces as numpy arrays.

    Args:
        df: DataFrame from load_traces().
        group: 'left', 'right', or None for all active ROIs.
        include_background: Whether to include the Intensity (background) ROI.

    Returns:
        Tuple of (time_array, traces_array) where traces_array has shape
        (n_timepoints, n_rois).
    """
    time = df["Time_(sec)"].to_numpy()

    cols = get_roi_columns(group)
    if include_background:
        cols = [BACKGROUND_ROI] + cols

    traces = df.select(cols).to_numpy()

    return time, traces

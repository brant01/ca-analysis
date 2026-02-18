# ca-analysis

## Overview
Calcium imaging analysis pipeline for cortical neuron clusters. Analyzes fluorescence time series data from two-photon imaging to extract calcium transient dynamics, compare cell populations, and quantify neuronal activity patterns.

## Tech Stack
- **Language:** Python 3.13+
- **Package Manager:** uv
- **Key Dependencies:**
  - `polars` - High-performance dataframes (preferred over pandas)
  - `marimo` - Reactive notebooks (preferred over Jupyter)
  - `scipy` - Signal processing and curve fitting
  - `matplotlib/seaborn` - Visualization
  - `numpy` - Numerical computing

## Project Structure
```
ca-analysis/
├── data/                    # Raw data (gitignored)
│   └── sgn_cortical_well1/  # Experiment folders
├── src/
│   ├── loading.py           # Data ingestion and cleaning
│   ├── preprocessing.py     # Baseline correction, ΔF/F₀
│   ├── transient_analysis.py # Peak detection, kinetics
│   └── visualization.py     # Plotting utilities
├── notebooks/               # Marimo notebooks for analysis
├── tests/                   # Unit tests
└── main.py                  # CLI entry point
```

## Data Format
- **Input:** CSV/TXT files from NIS-Elements (Nikon)
- **Columns:** Time (sec) + ROI fluorescence intensities
- **Sampling rate:** ~20 Hz (0.05s intervals)
- **ROIs:** Multiple regions of interest per recording

## Quick Commands
```bash
# Install dependencies
uv sync

# Run main analysis
uv run python main.py

# Launch interactive notebook
uv run marimo edit notebooks/explore.py

# Run tests
uv run pytest

# Format code
uv run black src/ && uv run ruff check src/
```

## Analysis Pipeline
1. **Load & QC** - Import data, visualize raw traces
2. **Preprocess** - Baseline correction, ΔF/F₀ normalization
3. **Detect transients** - Peak finding, kinetics measurement
4. **Compare clusters** - Statistical analysis between cell groups
5. **Visualize** - Generate publication-ready figures

## ROI Grouping
- **LEFT aggregate (blue outline, smaller):** Y1, Y2
- **RIGHT aggregate (yellow outline, larger):** Y3, Y4, Y5
- **Intensity:** Non-active area on edge of left aggregate (likely normalization/background reference)

## Current Status
- **Active Task:** Cross-correlation analysis between aggregates
- **Last Updated:** 2026-02-17

## Session Log

### 2026-02-17 - Data Exploration & ROI Grouping
- Viewed raw .nd2 recording (25GB, 2430 frames, ~120s)
- Identified two cell aggregates with blue/yellow outlines
- Confirmed ROI grouping: Y1,Y2 (left) vs Y3,Y4,Y5 (right)
- Intensity ROI = non-active edge region, likely for normalization
- All ROIs appear visually correlated during calcium transients

### 2026-02-15 - Initial Setup
- Project created with `pm init`
- Configured dependencies (polars, marimo, scipy)
- Updated .gitignore to protect data files
- Planned analysis pipeline for calcium imaging

---
<!-- pm:domain=medical-research -->

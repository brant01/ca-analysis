# Calcium Imaging Analysis

Analysis pipeline for two-photon calcium imaging data from cortical neuron clusters (aggregates).

## Quick Start

```bash
# Install dependencies
uv sync

# View raw recording (opens matplotlib window)
uv run python view_recording.py

# Run tests
uv run pytest
```

## Experiment

Two cortical cell aggregates imaged with calcium indicator (FITC channel):
- **Left aggregate** (smaller, blue outline): ROIs Y1, Y2
- **Right aggregate** (larger, yellow outline): ROIs Y3, Y4, Y5
- **Background reference**: Intensity ROI (non-active edge of left aggregate)

**Goal:** Correlate calcium activity between the two aggregates.

## Data

- **Source:** NIS-Elements (Nikon) export from `.nd2` recordings
- **Format:** CSV with Time_(sec), Intensity, Y1-Y5 columns
- **Sampling:** ~20 Hz, ~120s duration, 2430 frames
- **Location:** `data/` (gitignored)

## Pipeline

1. **Load & QC** - Import traces, validate data quality
2. **Preprocess** - Baseline correction, ΔF/F₀ normalization
3. **Detect transients** - Peak finding, kinetics measurement
4. **Cross-correlation** - Compare activity between left and right aggregates
5. **Visualize** - Publication-ready figures

## Tech Stack

- Python 3.13+ / uv
- Polars (dataframes), NumPy, SciPy (signal processing)
- Matplotlib / Seaborn (visualization)
- nd2 (microscopy file reading)

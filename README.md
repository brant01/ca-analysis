# Calcium Imaging Analysis

Analysis pipeline for two-photon calcium imaging data from cortical neuron clusters.

## Quick Start

```bash
# Install dependencies
uv sync

# Launch interactive analysis
uv run marimo edit notebooks/01_explore_data.py

# Or run analysis script
uv run python main.py --input data/sgn_cortical_well1.csv
```

## Features

- **Fast data processing** with Polars (10-100× faster than pandas)
- **Interactive notebooks** with Marimo (reactive, git-friendly)
- **Signal processing** for calcium transient detection
- **Statistical comparison** between cell clusters
- **Publication-ready visualizations**

## Data Format

The pipeline expects CSV/TXT files with:
- First column: Time in seconds
- Remaining columns: ROI fluorescence intensities

Example:
```
Time_(sec),ROI_1,ROI_2,ROI_3,...
0.000,2070.364,1483.031,1673.256,...
0.049,2067.523,1477.376,1672.731,...
```

## Analysis Steps

1. **Load & QC** - Import data, check quality
2. **Preprocess** - Baseline correction, ΔF/F₀ normalization
3. **Detect transients** - Find calcium spikes, measure kinetics
4. **Compare clusters** - Statistical tests between cell groups
5. **Visualize** - Generate figures

## Documentation

See [CLAUDE.md](CLAUDE.md) for detailed architecture and [TODO.md](TODO.md) for development roadmap.

## Tech Stack

- Python 3.13+
- Polars (dataframes)
- Marimo (notebooks)
- SciPy (signal processing)
- Matplotlib/Seaborn (visualization)

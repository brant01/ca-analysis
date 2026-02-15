# TODO - Calcium Imaging Analysis

## Phase 0: Infrastructure ✓
- [x] Update .gitignore to exclude data files
- [x] Configure pyproject.toml with polars, marimo, scipy
- [x] Update CLAUDE.md documentation
- [x] Create TODO.md
- [ ] Initial commit and push

## Phase 1: Data Loading & QC
- [ ] Create `src/loading.py`
  - [ ] Function to load CSV files with polars
  - [ ] Handle different file formats (original TXT vs new CSV)
  - [ ] Parse time and ROI columns
  - [ ] Data validation (check for NaN, negative values)
- [ ] Create `notebooks/01_explore_data.py` (marimo)
  - [ ] Visualize raw fluorescence traces
  - [ ] Check for photobleaching trends
  - [ ] Identify outlier ROIs
- [ ] Write unit tests for loading functions

## Phase 2: Preprocessing
- [ ] Create `src/preprocessing.py`
  - [ ] Baseline estimation (F₀)
    - [ ] Method 1: Mean of first N frames
    - [ ] Method 2: 5th percentile (robust to spikes)
    - [ ] Method 3: Sliding window minimum
  - [ ] ΔF/F₀ calculation: (F - F₀) / F₀
  - [ ] Optional smoothing (Savitzky-Golay filter)
  - [ ] Photobleaching correction (exponential detrending)
- [ ] Add preprocessing to notebook
- [ ] Unit tests for normalization

## Phase 3: Transient Analysis
- [ ] Create `src/transient_analysis.py`
  - [ ] Peak detection (scipy.signal.find_peaks)
    - [ ] Set thresholds (e.g., 3× std above baseline)
    - [ ] Filter spurious peaks
  - [ ] Peak characterization
    - [ ] Amplitude (peak - baseline)
    - [ ] Rise time (10-90% of peak)
    - [ ] Decay tau (exponential fit)
    - [ ] FWHM (full width at half maximum)
    - [ ] Area under curve (AUC)
  - [ ] Export transient parameters to DataFrame
- [ ] Create `notebooks/02_transient_detection.py`
- [ ] Unit tests with synthetic calcium traces

## Phase 4: Cluster Comparison
- [ ] Identify two cell clusters
  - [ ] K-means clustering on baseline fluorescence
  - [ ] Manual cluster assignment if known
- [ ] Statistical comparison
  - [ ] T-tests / Mann-Whitney U for amplitude, kinetics
  - [ ] Correlation analysis between ROIs
  - [ ] PCA/UMAP for dimensionality reduction
- [ ] Create `notebooks/03_cluster_analysis.py`

## Phase 5: Visualization
- [ ] Create `src/visualization.py`
  - [ ] Multi-panel trace plots
  - [ ] Heatmap of all ROI responses
  - [ ] Bar plots with statistics
  - [ ] Scatter plots (amplitude vs kinetics)
- [ ] Generate publication-ready figures
  - [ ] Save as vector graphics (PDF/SVG)
  - [ ] Consistent styling (seaborn theme)
- [ ] Create `notebooks/04_figures.py`

## Phase 6: Testing & Documentation
- [ ] Achieve >80% test coverage
- [ ] Add docstrings to all public functions
- [ ] Create example usage in README
- [ ] Document assumptions (sampling rate, units, etc.)

## Future Enhancements
- [ ] Batch processing for multiple experiments
- [ ] Interactive dashboard (marimo app)
- [ ] Cross-correlation analysis between ROIs
- [ ] Frequency analysis (FFT for oscillations)
- [ ] Machine learning for automated clustering

## Notes
- Using polars for speed (especially with larger datasets)
- Marimo notebooks are reactive and git-friendly
- All data files gitignored for PHI protection
- Statistical tests should account for multiple comparisons

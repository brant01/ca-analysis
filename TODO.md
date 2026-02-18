# TODO - Calcium Imaging Analysis

## Phase 0: Infrastructure
- [x] Configure pyproject.toml with polars, scipy, matplotlib, nd2
- [x] Update .gitignore to exclude data files and generated outputs
- [x] Create project documentation (CLAUDE.md, README.md)
- [x] View raw .nd2 recording and confirm ROI positions
- [x] Identify ROI grouping: Y1,Y2 (left) vs Y3,Y4,Y5 (right)
- [x] Identify Intensity ROI as background/normalization reference
- [ ] Commit and push clean project state

## Phase 1: Data Loading & QC
- [x] Create `src/loading.py` with polars-based loading
- [ ] Handle original TXT format (27 ROIs, UTF-16, semicolon-delimited)
- [ ] Data validation (check for NaN, negative values, gaps)
- [ ] Visualize raw fluorescence traces for all ROIs
- [ ] Check for photobleaching trends
- [ ] Unit tests for loading functions

## Phase 2: Preprocessing
- [ ] Create `src/preprocessing.py`
  - [ ] Baseline estimation (F₀) using percentile method
  - [ ] ΔF/F₀ normalization
  - [ ] Background subtraction using Intensity ROI
  - [ ] Optional smoothing (Savitzky-Golay filter)
  - [ ] Photobleaching correction if needed
- [ ] Unit tests for normalization

## Phase 3: Transient Detection
- [ ] Create `src/transient_analysis.py`
  - [ ] Peak detection (scipy.signal.find_peaks)
  - [ ] Peak characterization (amplitude, rise time, decay tau, FWHM, AUC)
  - [ ] Export transient parameters to DataFrame
- [ ] Unit tests with synthetic calcium traces

## Phase 4: Cross-Correlation Analysis
- [ ] Correlate left aggregate (Y1, Y2) with right aggregate (Y3, Y4, Y5)
  - [ ] Pairwise cross-correlation between all ROI pairs
  - [ ] Time-lagged cross-correlation to detect propagation delays
  - [ ] Average correlation within vs between aggregates
- [ ] Statistical comparison of transient parameters between aggregates
  - [ ] Amplitude, kinetics, frequency comparisons
  - [ ] Mann-Whitney U / permutation tests

## Phase 5: Visualization
- [ ] Create `src/visualization.py`
  - [ ] Normalized trace overlay (left vs right aggregate)
  - [ ] Correlation heatmap
  - [ ] Cross-correlogram
  - [ ] Bar plots with statistics
- [ ] Publication-ready figures (PDF/SVG)

## Phase 6: Testing & Documentation
- [ ] Achieve >80% test coverage
- [ ] Docstrings on all public functions
- [ ] Document analysis assumptions

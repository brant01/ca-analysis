#!/usr/bin/env python3
"""Simple viewer for calcium imaging recordings with matplotlib slider."""

from pathlib import Path
import nd2
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider
import polars as pl
from PIL import Image

# File paths
DATA_DIR = Path(__file__).parent / "data"
ND2_FILE = DATA_DIR / "sgn_cortical_well1.nd2"
CSV_FILE = DATA_DIR / "sgn_cortical_well1.nd2 - new ROI Values.csv"

print("Loading data...")
# Load traces
traces_df = pl.read_csv(CSV_FILE)

# Open nd2 file and keep it open
print("Opening nd2 file (25GB, may take a moment)...")
nd2_file = nd2.ND2File(ND2_FILE)
total_frames = nd2_file.sizes.get('T', 1)

print(f"Recording: {total_frames:,} frames, {traces_df['Time_(sec)'][-1]:.2f}s duration")
print("Loading first frame...")

# Helper to extract frame
def get_frame(idx):
    """Get a single frame efficiently using lazy dask array."""
    # Use dask array for lazy loading - only loads the specific frame
    frame_data = np.array(nd2_file.to_dask()[idx].compute())
    if frame_data.ndim == 3:
        # Take first channel if multi-channel
        frame_data = frame_data[0] if frame_data.shape[0] < frame_data.shape[2] else frame_data[:, :, 0]
    return frame_data

# Get first frame and calculate fixed intensity scale
frame_data = get_frame(0)
# Fix intensity scale based on first frame so we can see actual brightness changes
vmin_fixed = np.percentile(frame_data, 1)
vmax_fixed = np.percentile(frame_data, 99)
print(f"Fixed intensity range: {vmin_fixed:.0f} - {vmax_fixed:.0f}")

# Create figure with 3 panels: frame, ROI reference, traces
fig = plt.figure(figsize=(18, 7))
gs = fig.add_gridspec(2, 3, height_ratios=[4, 1], width_ratios=[1, 0.7, 1])

ax_frame = fig.add_subplot(gs[0, 0])
ax_roi_ref = fig.add_subplot(gs[0, 1])
ax_traces = fig.add_subplot(gs[0, 2])
ax_slider = fig.add_subplot(gs[1, :])

# Display first frame with FIXED intensity scale (grayscale only)
im = ax_frame.imshow(frame_data, cmap='gray', vmin=vmin_fixed, vmax=vmax_fixed)
ax_frame.set_title(f"Frame 0 | Time: 0.000s", fontsize=14)
ax_frame.axis('off')
plt.colorbar(im, ax=ax_frame, label='Intensity (fixed scale)', fraction=0.046)

# Show ROI reference image separately
roi_image_path = DATA_DIR / "sgn_cortical_well1.nd2 - new ROIs.png"
if roi_image_path.exists():
    roi_img = Image.open(roi_image_path)
    ax_roi_ref.imshow(roi_img)
    ax_roi_ref.set_title("ROI Reference\n(Intensity=ROI1, Y1-Y5=ROI2-6)", fontsize=11)
    ax_roi_ref.axis('off')
    print("Loaded ROI reference image")
else:
    ax_roi_ref.text(0.5, 0.5, 'ROI reference\nnot available',
                    ha='center', va='center', transform=ax_roi_ref.transAxes)
    ax_roi_ref.axis('off')

# Plot traces
roi_cols = [col for col in traces_df.columns if col.startswith('Y') or col == 'Intensity']
for col in roi_cols:
    ax_traces.plot(traces_df["Time_(sec)"], traces_df[col], label=col, alpha=0.7)

# Current time marker
time_line = ax_traces.axvline(0, color='red', linestyle='--', linewidth=2, alpha=0.8)
ax_traces.set_xlabel('Time (seconds)', fontsize=12)
ax_traces.set_ylabel('Fluorescence Intensity', fontsize=12)
ax_traces.set_title('ROI Fluorescence Traces', fontsize=14)
ax_traces.legend(loc='best', fontsize=9)
ax_traces.grid(True, alpha=0.3)

# Create slider
slider = Slider(
    ax=ax_slider,
    label='Frame',
    valmin=0,
    valmax=total_frames - 1,
    valinit=0,
    valstep=1
)

def update(frame_idx):
    """Update display when slider moves."""
    frame_idx = int(frame_idx)

    # Get time first (fast)
    if frame_idx < len(traces_df):
        current_time = traces_df["Time_(sec)"][frame_idx]
    else:
        current_time = frame_idx * 0.05

    # Update time marker immediately
    time_line.set_xdata([current_time, current_time])
    ax_frame.set_title(f"Frame {frame_idx} | Time: {current_time:.3f}s (loading...)", fontsize=14)
    fig.canvas.draw_idle()
    fig.canvas.flush_events()

    # Load frame (slower)
    frame_data = get_frame(frame_idx)

    # Update image with FIXED intensity scale
    im.set_data(frame_data)
    im.set_clim(vmin=vmin_fixed, vmax=vmax_fixed)  # Keep scale constant
    ax_frame.set_title(f"Frame {frame_idx} | Time: {current_time:.3f}s", fontsize=14)

    fig.canvas.draw_idle()

slider.on_changed(update)

plt.tight_layout()
print("\nViewer ready! Use the slider to scrub through frames.")
print("Note: Frame loading may take a moment due to file size.")
print("Close the window when done.")

try:
    plt.show()
finally:
    # Cleanup
    nd2_file.close()
    print("Closed nd2 file.")

print("Done.")

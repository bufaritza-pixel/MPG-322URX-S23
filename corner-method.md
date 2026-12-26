# Corner Uniformity on the MPG 322URX

I filmed a uniform gray test screen on my own 322URX while developing the feature. Both tests used this display with earlier FW.024 builds. The figure shows relative luma from the phone recording. Camera processing, exposure and lens shading can affect these values. I did not use a calibrated luminance meter or test long-term panel wear.

## How to read the comparison

The S9 video was recorded at 3840 × 2160 and 30 fps. For the side-by-side maps I used the default mode immediately before Enhanced, with the OSD visible in both intervals. I aligned the samples to the monitor bezel, excluded the menu area and used the same color scale for both maps.

| S9 mode | Video time | Mean of four corners | Center | Gap |
|---|---|---:|---:|---:|
| MSI Default (00) | 24.5–29.2 s | 86.8 | 98.5 | 11.7 |
| Enhanced (02) | 33.7–35.2 s | 93.9 | 97.0 | 3.1 |

Values use the phone camera’s Y′ signal. The change in the gap reflects both brighter corners and a small decrease at the center.

- **corner-grid.csv** contains the side-by-side maps, sampled on a 48 × 27 grid. Each cell is the median of 25 evenly spaced frames from its interval. The origin is at the upper left. Empty cells cover the menu. The difference column uses Enhanced minus MSI Default, rounded separately.
- **corner-metrics.csv** uses all frames in each interval. For every frame, I took four corner samples and a center sample. Corner windows were centered at 7.5% and 92.5% across the screen, 13% and 87% down. Each covered 6% of the width and 7% of the height. The center window covered 9% of the width and 4% of the height. I calculated the corner mean and the center-minus-corner gap within each frame, then took each metric’s median over the interval. This avoids deriving the gap from rounded table entries.

## Reversibility

An earlier S8 recording used a Default → Enhanced → Default sequence. I compared the last stable Enhanced interval (26.0–27.8 s) with the return to Default (29.2–31.0 s), using 54 frames per interval. Enhanced was 7.21–8.07 Y′ higher at the four corners, while the center differed by −0.15 Y′. The separate 01 condition in the S9 development chart was a test setting. S23 offers MSI Default and Enhanced.

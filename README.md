# S23 for the MSI MPG 322URX QD-OLED

[**S23 release**](https://github.com/bufaritza-pixel/MPG-322URX-S23/releases/tag/S23) · [Installation and file verification](INSTALL.md) · [Using the new controls](USAGE.md) · [Test data](#what-i-tested)

I wanted to keep Adaptive-Sync on without seeing dark scenes pulse. I was disappointed that my 322URX lacked adjustable OLED Anti-Flicker PRO, so I took inspiration from the 322UR X24 and started working on S23 with help from ChatGPT and Codex.

## What S23 adds

| Feature | What you can change |
|---|---|
| **OLED Anti-Flicker PRO** | Off and three levels over DisplayPort. At 4K 240 Hz the VRR range starts at 48, 60, 100 or 120 Hz respectively. |
| **SDR Brightness** | Uniform, Dynamic (True Black 400 panel setting) and experimental Dynamic High (Peak 1000 panel setting). All three keep the signal in SDR. |
| **Corner Uniformity** | Compare MSI Default with experimental Enhanced while using Uniform in SDR. |
| **Colour and gamma** | Saturation, Hue, Six-Axis Color and Six-Axis Hue, with separate values for three profiles. Gamma offers Native, 2.0, 2.2 and 2.4. |
| **Navi Key** | 20 shortcuts per joystick direction, up from 12. All eight added controls are available, including both hue editors. |
| **OSD and language** | Move the menu with OSD Position, select Romanian and check the DisplayPort VRR range and DSC status on a second Service Info page. |
| **Autosave and Reset** | Confirm changes with OK, including from shortcuts. Factory Reset clears saved custom settings across all profiles. |

**What was already there?** Most of the image processing behind these options was already in the 322URX's stock MSI FW.024. That includes the colour routines, gamma tables and panel brightness commands. Much of the work was making those controls accessible from the monitor's menu. I added the menu logic, adjustable DisplayPort profiles, shortcuts, Romanian translation and the code that saves and resets settings. I have no evidence that MSI tested or approved S23 or these particular combinations.

> [!WARNING]
> **Unofficial firmware for the MPG 322URX QD-OLED only. Tested on one unit over DisplayPort.** This is an independent project with no MSI endorsement. A failed flash can leave your monitor unusable. I haven't verified rollback or USB recovery. Custom firmware may affect warranty or service. The long-term effects of the experimental panel modes on wear and burn-in are unknown. Use at your own risk. Do not install on the 321URX, 322UR X24 or any other model.

## Start here

Read [INSTALL.md](INSTALL.md) before updating. Download **MPG322URX-S23.zip** under [Release assets](https://github.com/bufaritza-pixel/MPG-322URX-S23/releases/tag/S23), extract it and verify the **.bin**. The two automatic GitHub source archives are for development. Use only the verified scaler image in MSI Gaming Intelligence.

| S23 scaler image | Value |
|---|---|
| Filename | `MPG322URX_FW024_S23_02bff46f_F4CF.bin` |
| Size | 3,670,016 bytes |
| SHA-256 of the extracted .bin | `02bff46fad8a2abff81feafbe9ad08b9297b0f1868941131982e3e0112d00458` |

**After a reset**, the active Eco preset can hide all five extra Image controls. With one SDR input and PIP/PBP off, choose either **Professional → Pro Mode → User** or **Gaming → Game Mode → User**.

## OLED Anti-Flicker PRO

Enable Adaptive-Sync and VRR in your driver, then open **Gaming → OLED Anti-Flicker PRO** below DSC. I could see less flicker with the option enabled on my monitor. I haven't quantified the reduction with instruments. Try the same dark scene with Off and Level 1 before moving up.

| 4K at 240 Hz over DisplayPort | Off | Level 1 | Level 2 | Level 3 |
|---|---:|---:|---:|---:|
| VRR range advertised to the GPU | 48–240 Hz | 60–240 Hz | 100–240 Hz | 120–240 Hz |

Each level raises the lower limit in the DisplayPort EDID. At 80 fps, for example, you're inside the Level 1 range and below the Level 2 range. The GPU may repeat frames to stay in range. The game still renders at 80 fps. A higher level isn't always better. **Settings → Service Info. → OK → Right** shows the advertised range and DSC status. HDMI and USB-C behaviour remain unverified.

## What I tested

**Settings and profiles.** On my monitor, changes confirmed with OK survived profile switches, unplugging the monitor and a firmware update. **Settings → Reset → Yes** cleared the saved values. OSD Position and Corner Uniformity last only for the current session. [Which settings are saved?](USAGE.md#what-survives-a-restart)

**Picture quality.** I took the following phone measurements on the same monitor during development. They show how the settings behaved on my unit.

### Corner Uniformity

I filmed a grey screen with my phone while switching from MSI Default to Enhanced. Enhanced brightened the four corners and the centre dimmed slightly. On the same camera scale, the gap fell from **11.7 to 3.1**. The maps use the same scale and exclude the menu. Exposure and lens shading can affect the result.

![Two heat maps made from the phone recording. Corner mean increased from 86.8 to 93.9 while the centre went from 98.5 to 97.0.](corner-uniformity.png)

[Recording method and reversibility](corner-method.md) · [Grid data](corner-grid.csv) · [Summary data](corner-metrics.csv)

The AORUS FO32U2 firmware provided a clue here. Its firmware and the 322URX firmware reference the same panel identifier, QMC315AA01-D01. Corner dimming can be part of OLED protection. I can't assess the long-term cost of changing it.

### Three SDR brightness modes

| Mode | How it works in SDR |
|---|---|
| **Uniform** | Uses the standard SDR panel setting. Brightness stays nearly constant as the amount of white on screen changes. |
| **Dynamic** | Reuses the **DisplayHDR True Black 400** panel brightness command. Small highlights get brighter as the rest of the picture gets darker. |
| **Dynamic High** | Reuses the **HDR Peak 1000** panel brightness command. This experimental option gave the strongest boost to very small highlights on my unit. |

The MSI 322UR X24 inspired Dynamic. Seeing how [APL Stabilize High on the Gigabyte AORUS FO32U2P](https://tftcentral.co.uk/reviews/gigabyte-aorus-fo32u2p) handled small highlights gave me the idea for Dynamic High. All three modes keep the input and colour processing in SDR. The HDR names identify which panel command is reused. Neither name guarantees a particular brightness in nits.

With OSD brightness at 100, I varied the white area on a black screen. Uniform stayed nearly flat. At 5% white, the phone sensor read **603 / 1,088 / 1,833 lux** for Uniform / Dynamic / Dynamic High. At 100% the readings converged to **606 / 604 / 590 lux**. These readings depend on the sensor and its position. They cannot establish display luminance in nits. I flagged the 1% and 2% readings as unreliable and excluded them from the plot.

![Phone sensor readings for three SDR modes from 5 to 100 percent white area. Dynamic High has the largest increase at 5 percent.](sdr-brightness.png)

[SDR readings and repeat check](sdr-brightness.csv)

S23 does not include the X24's 14-point Custom HDR Graph.

### How close is Dynamic to the 2027 preview?

I compared the relative gain of Dynamic over Uniform on each monitor, using **100 × (Dynamic / Uniform − 1)**. The reference points are approximate readings from [TFTCentral's preview of a pre-production MPG OLED 322URDX36 at 5:27](https://www.youtube.com/watch?v=_T6nUZiPV7Q&t=327s). The reference model is different from the X24.

![The relative Dynamic gains approach zero at full white. At 10 percent the 322URX shows a larger gain than the preview monitor.](sdr-comparison.png)

At the four sampled windows from 25% through 100%, the curves were within about **4 percentage points**. At 10%, the gap was larger, **80.3% versus about 67.9%**. The comparison shows a similar shape. Different instruments and test setups leave absolute brightness and implementation open. [Comparison data and source](sdr-comparison.csv)

## Reproduce the release locally

Keep [build_s23.py](build_s23.py) and [FW024-S23.delta](FW024-S23.delta) together. With Python 3.9 or later and your own extracted, original 322URX FW.024 scaler image, run the following in a fresh directory. Replace the sample path with your file.

```powershell
python build_s23.py "C:\firmware\FW.024.bin" --check
python build_s23.py "C:\firmware\FW.024.bin"
```

The expected stock SHA-256 is `d02b5abb341079d3e726a13e8b8ccf6cb2c39be46e1443c1d0e0a436ee9c1345`. The first run verifies both images in memory. The second writes the verified S23 file without overwriting an existing file. The script works offline and never accesses the monitor.

[S23 source and tests](S23-source-and-tests.zip) contains the development scripts, reference hashes and original offline report. The historical build chain needs additional reference images. The delta above reproduces the released bytes without those intermediate builds. The [61 offline test suites](S23_checks.json) ran before the physical flash, so their report correctly records no hardware testing in that run. The later one-monitor observations are documented above.

If you report an issue, include the exact model and previous firmware, input, resolution, refresh rate, GPU, VRR and DSC status, active preset and steps to reproduce it. Please remove serial numbers and personal information from screenshots and logs.

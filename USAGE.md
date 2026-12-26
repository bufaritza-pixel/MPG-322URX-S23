# Using S23 on the MPG 322URX QD-OLED

Press the monitor's joystick to open the on-screen display (OSD). This guide uses the English menu labels. Configure the new features on the monitor itself. Gaming Intelligence is the updater and may not list the extra controls.

**Missing Image controls after a reset?** Use one active input, turn off HDR and PIP/PBP, then choose **Professional → Pro Mode → User** or **Gaming → Game Mode → User**. Either choice is enough. After a reset, Game Mode can still show Premium Color while Pro Mode → Eco is the active preset. Eco hides the extra controls.

## Reduce VRR flicker

1. Connect over DisplayPort, enable **Gaming → Adaptive-Sync** and enable variable refresh rate (VRR) in your graphics driver.
2. Open **Gaming → OLED Anti-Flicker PRO**. Scroll past DSC if necessary. Pick a level and confirm with **OK**. The display may briefly lose signal as the GPU reads the new range.
3. Open **Settings → Service Info.**, press **OK** and move **Right** to check the DisplayPort profile. The page shows the advertised VRR range, the Anti-Flicker level and DSC status. It does not measure live frame rate or flicker.

| Selection | Advertised DisplayPort VRR range at 4K 240 Hz |
|---|---|
| Off | 48–240 Hz |
| Level 1 | 60–240 Hz |
| Level 2 | 100–240 Hz |
| Level 3 | 120–240 Hz |

Start with Off and replay the same dark scene at Level 1. Try a higher level only if it helps in your game. At 80 fps, for example, you're inside Level 1's range and below Level 2's lower limit. The driver may repeat frames below that threshold. The setting does not impose an FPS cap.

I saw less flicker with the option enabled on my own monitor. I haven't measured the reduction with instruments. Results can vary with frame pacing, driver and game. My tests used DisplayPort. I haven't verified equivalent behaviour over HDMI or USB-C.

## Adjust SDR brightness and corner uniformity

With HDR off, open **Gaming → SDR Brightness**. This changes how the panel responds to the image. Use **Image → Brightness** for the separate numeric brightness slider.

| Mode | How it works in SDR |
|---|---|
| **Uniform** | Uses the standard SDR panel setting. Brightness stays nearly constant as the amount of white on screen changes. |
| **Dynamic** | Reuses the **DisplayHDR True Black 400** panel brightness command. Small highlights get brighter as the rest of the picture gets darker. |
| **Dynamic High** | Reuses the **HDR Peak 1000** panel brightness command. This experimental option gave the strongest boost to very small highlights on my unit. |

The MSI 322UR X24 inspired Dynamic. Seeing how [APL Stabilize High on the Gigabyte AORUS FO32U2P](https://tftcentral.co.uk/reviews/gigabyte-aorus-fo32u2p) handled small highlights gave me the idea for Dynamic High. All three modes keep the input and colour processing in SDR. The HDR names identify which panel command is reused. Neither name guarantees a particular brightness in nits.

For **Gaming → Corner Uniformity**, start with **SDR Brightness → Uniform**. Compare **MSI Default** and **Enhanced** on the same plain background at the same brightness. Press **OK** to confirm. If the menu asks for Uniform, check the SDR mode before trying again. To revert, select **MSI Default**, confirm and reopen the menu to check.

I used a phone camera to compare the corners. The pictures show a visual difference on my unit. They aren't calibrated luminance measurements. Enhanced may affect protective corner dimming. I haven't established the long-term effects of Enhanced or Dynamic High on panel wear. For the original behaviour, leave brightness at Uniform and corner uniformity at MSI Default.

## Adjust colour

Under **Image**, scroll through both pages. If the monitor skips an option, check the active preset and signal. Some MSI processing settings can also restrict the available controls.

| Control | Function |
|---|---|
| Saturation | Adjusts overall colour intensity. |
| Six-Axis Color | Adjusts saturation for red, green, blue, cyan, magenta and yellow separately. |
| Hue | Shifts the overall hue. |
| Six-Axis Hue | Shifts the hue of each of the same six colours separately. |
| Gamma | Offers Native, 2.0, 2.2 and 2.4. The labels identify presets. I haven't measured the resulting curves. |

Use **Left/Right** to change a colour value. **50** is neutral on the 0–100 scale. In either six-axis editor, use **Up/Down** to select a channel. **OK** confirms the current group, even when it also advances to another channel. Confirm before leaving the editor. A live preview alone does not guarantee a saved change.

Premium Color, Game User and Pro User each have 14 colour values. The two User presets share the native numeric brightness setting. Gamma and the SDR brightness mode are shared across presets.

## Set up the joystick and move the menu

- **Navi Key** — Choose Up, Down, Left or Right and select a shortcut. Each direction has 20 choices across three pages. The eight additions are Anti-Flicker PRO, SDR Brightness, Corner Uniformity, Saturation, Six-Axis Color, Gamma, Hue and Six-Axis Hue. With the menu closed, push the joystick in that direction to open the relevant control. The physical G button retains its original function.
- **Settings → OSD Position → Adjust** — Press **OK**, move the joystick in any of the four directions to reposition the menu, then press **OK** again. **Position Reset** restores only the menu location. The position is held for the current session and returns to the default after a full power cycle.
- **Settings → Language** — Select Romanian in the regular language list. Selecting a different language switches back to the native menu.

## What survives a restart?

**Press OK to save a change**, including from a Navi Key shortcut. On my monitor, saved values survived profile changes, unplugging the monitor and a firmware update. Future updates may handle these settings differently.

| Saved automatically | Current session only |
|---|---|
| Colour settings for Premium Color, Game User and Pro User, Gamma, SDR Brightness, DisplayPort Anti-Flicker level, four Navi Key assignments and the Romanian language selection | Corner Uniformity and OSD Position |

Original MSI settings use the monitor's usual storage. **Settings → Reset → Yes** clears saved custom values for all profiles, including inactive ones. The added features remain available. If you were using Romanian, the menu returns to English.

If you're preparing to update, read the [installation guide and risks](INSTALL.md) first.

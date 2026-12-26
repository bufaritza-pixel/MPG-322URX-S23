# Installing S23 on the MSI MPG 322URX QD-OLED

> **Unofficial firmware. Tested on one monitor.** I installed S23 over S22 on my own MPG 322URX QD-OLED using DisplayPort and MSI Gaming Intelligence on Windows. The base firmware is MSI FW.024. I haven't tested every hardware revision, a direct upgrade from every stock version, a rollback, or USB recovery after a failed flash.

An incompatible image, failed update or power cut can leave the monitor without an image or a working USB updater. Repair may require a service centre. Custom firmware may also affect support or warranty coverage. If you cannot accept that risk, use [MSI's official firmware for this model](https://www.msi.com/Monitor/MPG-322URX-QD-OLED/support#firmware).

## 1. Check the monitor and file

Read the label on the monitor itself. The model must be **MPG 322URX QD-OLED**. Stop if it says **321URX**, **322UR QD-OLED X24**, or anything else. A similar name, panel or resolution is insufficient.

These steps begin with the finished S23 scaler image on your PC. Keep the official MSI package and photos of your current settings. The reset at the end of the procedure will clear your custom settings.

| S23 image | Expected value |
|---|---|
| File | `MPG322URX_FW024_S23_02bff46f_F4CF.bin` |
| Size | 3,670,016 bytes |
| SHA-256 | `02bff46fad8a2abff81feafbe9ad08b9297b0f1868941131982e3e0112d00458` |

Open PowerShell in the folder containing the image and run this check.

```powershell
$file = Get-Item -LiteralPath '.\MPG322URX_FW024_S23_02bff46f_F4CF.bin' -ErrorAction Stop
$expected = '02bff46fad8a2abff81feafbe9ad08b9297b0f1868941131982e3e0112d00458'
$actual = (Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256 -ErrorAction Stop).Hash
if ($file.Length -ne 3670016 -or $actual -ne $expected) {
    throw 'S23 image mismatch. Stop here.'
}
Write-Output 'S23 size and SHA-256 match.'
```

Proceed only if both checks pass. These checks identify the image. They cannot establish compatibility with your individual unit.

## 2. Prepare Windows and the cables

1. Install **Gaming Intelligence** from the [322URX support page](https://www.msi.com/Monitor/MPG-322URX-QD-OLED/support#utility) under **Utility**. Read the firmware installation guide on that page.
2. Connect the PC directly to the monitor using **DisplayPort for video** and **USB-A to USB-B for data**. The square Type-B end goes into the monitor's upstream port. On a desktop, use a rear motherboard USB port. Leave only these two cables and power attached to the monitor. Disconnect other inputs, including HDMI and USB-C, before starting.
3. Use stable mains power. In Windows power settings, temporarily set both the display timeout and sleep to **Never** while plugged in. Close other programs and avoid scheduled restarts. Let any OLED maintenance finish before proceeding.
4. Open Gaming Intelligence and confirm that it detects the correct monitor. If it does not, stop and check the cabling and the application version before continuing.

## 3. Update the scaler

1. In Gaming Intelligence, open **Firmware Update**. Some versions put it under the gear icon in **System Setting → Firmware Update → Update**.
2. Select **Scaler** if a firmware type is requested. Choose **Get Started** if shown. Select the verified S23 `.bin` in the firmware file picker. S23 has no separate EDID update. Leave any EDID field empty.
3. Double-check the target model and filename. Start the update once. If the application rejects the image or requires a different component, stop. Do not force the update.
4. Leave the PC and monitor alone while the update runs. Keep all cables connected and both devices powered. Do not switch inputs, use the joystick, close the updater or reboot. Wait for Gaming Intelligence to explicitly report **Firmware update succeeded**. A progress bar reaching 100% is insufficient.

**If something goes wrong**, keep power and cables connected while the updater may still be writing. Record the exact message and preserve the log if available. Avoid repeated flashes or power cycling to force recovery. If completion is uncertain, seek qualified help and disclose the custom firmware.

## 4. Finish the update

After the success message, follow the application's completion prompts. MSI's [MPG firmware update procedure](https://au.msi.com/blog/what-is-firmware-how-to-update-the-firmware-on-msi-qd-oled-gaming-monitors) calls for an OSD reset and an AC power cycle.

1. When the menu is available, choose **Settings → Reset → Yes** on the monitor. This deliberately resets the extra S23 settings too.
2. Wait for the reset and any panel maintenance to finish. Disconnect the monitor's AC power cord, then reconnect it and turn the monitor back on.
3. Check **FW024S23** in the on-screen menu and **Build S23** in **Settings → Service Info.** The base version remains **FW.024**. Restore your Windows sleep and display timeouts.
4. For the extra Image controls, start in SDR and select **Professional → Pro Mode → User** or **Gaming → Game Mode → User**. The default Eco preset hides them.

See the [S23 controls and settings guide](USAGE.md) for the VRR ranges, brightness modes, colour controls and reset behaviour.

MSI documents the update process for its own releases. S23 is an independent modification and has no MSI endorsement.

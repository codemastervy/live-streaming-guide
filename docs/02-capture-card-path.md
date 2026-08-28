# 2. Wired streaming — StarTech USB3HDCAP

Single-camera path. Simplest setup, no switching.

**You need:** StarTech USB3HDCAP + its drivers, one HDMI cable, OBS Studio.

## Steps

1. **Connect the capture card to the laptop** (USB 3.0 port — a USB 2.0 port will either fail or
   silently drop to an unusable frame rate). Drivers must already be installed.
2. **Open OBS.** On first run, create a **Scene**, then add a source of type
   **Video Capture Device**.
3. **Before clicking OK**, press **Configure Video**. The card defaults to a component/VGA-style
   input. Cycle through the other inputs (VGA, DVI) and then select **HDMI**. Close the window.
4. **Connect the camera to the card by HDMI.**

You now have video. **You will have no audio** — that is expected and correct on this path.
Continue to [04-audio-lavalier.md](04-audio-lavalier.md) or
[05-audio-camera-mic.md](05-audio-camera-mic.md).

## Known issues

| Symptom | Cause | Fix |
|---|---|---|
| Black preview, device listed | Input still set to VGA/DVI | Re-open *Configure Video*, select HDMI |
| Device missing from the list | Drivers not installed, or USB 2.0 port | Install vendor drivers, move to a USB 3.0 port |
| Stutter / dropped frames | USB bandwidth shared with another device | Give the card its own USB controller/port |
| Camera shows overlays and menus | Camera HDMI output is not set to clean | Disable display info on the camera's HDMI out |

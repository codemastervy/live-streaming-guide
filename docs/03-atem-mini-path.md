# 3. Wired streaming — Blackmagic ATEM Mini

Multi-camera path. Use this whenever there is more than one camera or a confidence monitor.

**You need:** ATEM Mini + external power, ATEM Switchers software, one HDMI cable per camera,
OBS Studio.

## Steps

1. **Connect the ATEM Mini to the laptop by USB, and to external power.** External power is not
   optional — an under-powered ATEM drops its USB webcam output mid-event.
2. **Open OBS**, create a **Scene**, add a **Video Capture Device** source, click OK. The ATEM
   presents itself as a single webcam-style device; no per-input configuration is needed in OBS.
3. **Connect cameras by HDMI.** HDMI input 1 corresponds to button **1**, input 2 to button **2**.
   The unit has four inputs; this workflow was only verified with two — treat 3 and 4 as untested.

## Switching between cameras

The ATEM has two states, and this is where operators get confused:

| Button colour | Meaning |
|---|---|
| **Red** | **Program** — this is what OBS receives and what the audience sees |
| **Green** | **Preview** — this goes to the HDMI *out* port (confidence monitor) only |

To swap them, press **CUT**. The green source becomes red (live in OBS) and vice versa.

**Only the red source ever reaches the stream.** If a camera looks correct on the monitor but
wrong in OBS, you are looking at preview, not program — press CUT.

There is no audio on this path either. Continue to
[04-audio-lavalier.md](04-audio-lavalier.md) or [05-audio-camera-mic.md](05-audio-camera-mic.md).

## Known issues

| Symptom | Cause | Fix |
|---|---|---|
| USB output drops mid-event | Running without external power | Always use the mains adapter |
| Wrong camera on stream | Confusing preview (green) with program (red) | Press CUT |
| Input 3 or 4 not appearing | Untested in this workflow / firmware dependent | Update firmware via ATEM Setup, or stick to inputs 1–2 |

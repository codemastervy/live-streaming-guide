# 5. Audio — camera-mounted mic (Sony PXW-X70)

**Use for:** concerts, sports, assemblies — general events where nobody is speaking into a
dedicated stage mic. Can be combined with a lavalier on the H5's second input.

**Chain:** camera-mounted mic → XLR (unplugged from the camera) → Zoom H5 → USB → OBS

## Steps

1. **Unplug the mic cable from the camera body.** There is a small latch on the connector —
   press it down, then pull. Do not yank it.
2. **Patch that XLR into the Zoom H5.**
3. **Connect the Zoom H5 to the laptop** by micro-USB. Power the H5 off and on until the USB menu
   appears → **Audio Interface** → **Stereo**.
4. **Check the panel:** channel buttons **1 and 2 lit red**, **L/R unlit**.
5. **In OBS**, add an **Audio Input Capture** source for the H5 and mute everything else in the
   mixer.
6. **Single mic?** *Advanced Audio Properties* → tick **Mono**.

> The reason audio is routed through the H5 rather than taken over HDMI is that this camera and
> capture-card combination does not deliver usable embedded audio. Pulling audio out to a separate
> interface also means the mic can be re-patched, level-checked and monitored independently of the
> video path — which is what you want when something breaks five minutes before an event.

## Known issues

| Symptom | Cause | Fix |
|---|---|---|
| Mic missing from OBS' device list | H5 not in Audio Interface mode | Power-cycle the H5, re-select the mode |
| Very quiet audio | H5 input gain too low | Raise gain on the H5 itself, not in OBS |
| Audio present but only one channel | Stereo source, one mic | Advanced Audio Properties → Mono |
| Cable damaged the camera connector | Cable pulled without releasing the latch | Always release the latch first |

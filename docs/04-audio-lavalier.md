# 4. Audio — wireless lavalier

**Use for:** prize-givings, speeches, presentations — any event where one person is speaking
into a mic on stage. Can be combined with the camera mic on a second Zoom H5 input for room tone.

**Chain:** lavalier transmitter → receiver pack → XLR → Zoom H5 input 1 → USB → OBS

## Steps

1. **Power the receiver pack** from the wall or a power bank and position it where it needs to be.
   The transmitter is battery-only — fit fresh batteries and clip it to the speaker.
2. **Patch the receiver's XLR output into Zoom H5 input 1.**
   Use **input 1 only** on this chain. If you are not also using input 2, make sure input 2's
   channel button is **unlit** — patching into an unarmed input risks damaging it.
3. **Connect the Zoom H5 to the laptop** with its micro-USB cable. Power the H5 off and on until
   the USB menu appears, choose **Audio Interface**, then **Stereo**.
4. **Check the panel:** channel buttons **1 and 2 lit red**, **L/R unlit**. This is the step people
   skip, and it is the reason OBS sees the device but records silence.
5. **In OBS**, add an **Audio Input Capture** source for the H5, and **mute every other audio
   source** in the mixer (desktop audio especially — it will echo the stream back into itself).
6. **Single mic?** *Advanced Audio Properties* → tick **Mono** on that source, otherwise the
   speaker only appears in one ear of the stream.
7. **Set levels** with the presenter actually talking at presenting volume. Aim for peaks around
   −12 dB to −6 dB with headroom to spare.

## Known issues

| Symptom | Cause | Fix |
|---|---|---|
| Device present, no audio at all | Track buttons 1/2 unlit, or L/R lit | Light 1 and 2, unlight L/R |
| Audio only in one ear | Single mic on a stereo source | Advanced Audio Properties → Mono |
| Echo / feedback on stream | Desktop audio unmuted in OBS | Mute all sources except the H5 |
| H5 not listed in OBS at all | H5 not in Audio Interface mode | Power-cycle the H5, re-select Audio Interface → Stereo |
| Crackle / dropouts | Transmitter batteries low, or RF interference | Fresh batteries; change channel; shorten the RF path |

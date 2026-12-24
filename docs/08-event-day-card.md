# 8. Event day card

One page to print and leave next to the laptop. The reasons are in the other pages.

## An hour before

- [ ] Capture device plugged in and powered **before** OBS opens. ATEM on mains power
- [ ] Laptop on mains power and a network cable. Sleep, updates and notifications off
- [ ] Picture in OBS is the right camera, with no menus on it
- [ ] H5 plugged in, **Audio Interface → Stereo**, buttons **1 and 2 red**, **L/R off**
- [ ] Every other sound source in the OBS mixer muted
- [ ] Someone talks into the real mic: peaks between −12 and −6 dB
- [ ] Record two minutes and run `python3 tools/check_recording.py <file>`
- [ ] Fresh batteries in the lavalier transmitter. Spares in a pocket
- [ ] Upload speed is at least twice the OBS bitrate (12 Mbps for 6000 kbps)

## Going live

1. **Start Recording**, then **Start Streaming**
2. Open the stream on a phone, on mobile data. Look **and listen**
3. ATEM: **red is live**, green is next, **CUT** swaps them

## If something breaks

| What you see | First thing to try |
|---|---|
| No sound | H5: buttons 1 and 2 red, L/R off |
| Sound in one ear | Advanced Audio Properties → Mono |
| Echo | Mute everything except the H5 |
| Wrong camera | ATEM: press CUT |
| Black picture | StarTech: Configure Video → HDMI. ATEM: check its power |
| Stream keeps stopping | Leave the **recording** running. Lower the bitrate, start the stream again |

Everything else: [07-troubleshooting.md](07-troubleshooting.md).

## Afterwards

- [ ] **Stop Streaming**, then **Stop Recording**. Play the last few seconds of the file
- [ ] Copy the recording somewhere else before packing up
- [ ] Batteries out of the transmitter. Write down anything that went wrong

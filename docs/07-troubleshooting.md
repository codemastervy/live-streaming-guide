# 7. Troubleshooting

Ordered roughly by how often each one actually happened.

## Video

| Symptom | Cause | Fix |
|---|---|---|
| Black picture, device listed in OBS | StarTech input still on VGA/DVI | *Configure Video* → select **HDMI** |
| Capture device absent from OBS | Drivers missing, or plugged into USB 2.0 | Install vendor drivers; move to USB 3.0 |
| Wrong camera live | Preview (green) mistaken for program (red) on the ATEM | Press **CUT** |
| Camera menus/overlays visible on stream | Camera HDMI out not set to clean feed | Disable display info on the camera |
| ATEM drops out mid-event | No external power | Use the mains adapter, always |
| Stutter / dropped frames | USB bandwidth contention or CPU-bound encoding | Dedicated USB port; switch to a hardware encoder |

## Audio

| Symptom | Cause | Fix |
|---|---|---|
| No audio at all, H5 visible in OBS | Track buttons 1/2 unlit, or L/R lit | Light **1** and **2**, unlight **L/R** |
| H5 not visible in OBS at all | H5 not in Audio Interface mode | Power-cycle the H5 → **Audio Interface** → **Stereo** |
| Audio in one ear only | Single mic feeding a stereo source | *Advanced Audio Properties* → **Mono** |
| Echo, howling feedback | Desktop audio unmuted in the OBS mixer | Mute every source except the H5 |
| Very quiet | H5 input gain too low | Raise the gain on the H5 itself, not in OBS |
| Intermittent crackle on the lavalier | Low transmitter batteries or RF interference | Fresh batteries; change channel; shorten RF path |

## Wireless / network camera path

Streaming a camera over the network into OBS via VLC was attempted and **not** made to work
reliably with this gear. It is documented here as a dead end so the next person doesn't burn an
afternoon on it. If you need a second angle, use the ATEM Mini and a cable.

## The general method

When something breaks, work the chain in one direction and confirm each link before moving on:

**mic → cable → H5 input → H5 mode/track buttons → USB → OS sound device → OBS source → mixer → encoder → stream**

Almost every failure above is one link in that chain being in the wrong state, not a broken
device. Check state before you swap hardware.

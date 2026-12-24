# 6. OBS configuration, end to end

## Sources

| What you're capturing | OBS source type |
|---|---|
| Capture card or ATEM Mini | **Video Capture Device** |
| Zoom H5 (any mic) | **Audio Input Capture** |
| Slides / scoreboard from a laptop | **Window Capture** or a second capture input |

## Build order

1. **Create the Scene first.** One scene per event layout — resist the urge to reshuffle a single
   scene live.
2. **Add the video source.** StarTech → configure the input to HDMI
   ([02](02-capture-card-path.md)). ATEM → no configuration
   ([03](03-atem-mini-path.md)).
3. **Add the audio source.** H5 in Audio Interface → Stereo mode, channel buttons 1/2 lit red,
   L/R unlit.
4. **Mute everything you are not deliberately using** in the audio mixer. Desktop audio is the
   usual culprit for feedback loops.
5. **Single mic → Advanced Audio Properties → Mono.**
6. **Set levels with real input,** aiming for peaks around −12 dB to −6 dB.
7. **Output settings:** hardware encoder (NVENC / Quick Sync / AMF) if the laptop has one, so the
   CPU stays free. 1080p30 at 4500–6000 kbps is a safe venue default; drop the bitrate before you
   drop the resolution if the upstream link is weak.
8. **Record locally as well as streaming.** Local recording is your only insurance against a
   network failure, and it costs nothing.

## Dry run

Do a full rehearsal with the real gear in the real room, at least a day out. Stream to a private
or unlisted destination, watch it back on a second device, and check:

- picture is the correct camera
- audio is present, in both ears, at sane levels
- no echo
- no dropped frames in the OBS status bar over a sustained 10 minutes
- the upload speed at the venue is at least twice the bitrate you set

Then run the local recording through the checker, which catches the audio faults that are easy to
miss on laptop speakers:

```sh
python3 tools/check_recording.py rehearsal.mkv
```

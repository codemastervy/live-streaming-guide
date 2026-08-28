# 1. Hardware and software

## Hardware

| Item | Role | Notes |
|---|---|---|
| Sony PXW-X70 | Camera | Clean HDMI out; built-in mic used via XLR breakout, not over HDMI |
| StarTech USB3HDCAP | Capture card | Single camera path. Needs vendor drivers on Windows |
| Blackmagic ATEM Mini | Switcher + capture | Multi-camera path. Requires external power |
| Zoom H5 | Audio interface | Used as a USB audio interface, not as a recorder |
| Wireless lavalier kit | Mic | Transmitter (battery) + receiver pack (wall/power bank) |
| HDMI cables | Video | One per camera |
| XLR cables | Audio | Mic/receiver → Zoom H5 |
| Laptop running OBS | Encoder | Wired network strongly preferred over Wi-Fi |

You need **either** the StarTech card **or** the ATEM Mini — not both. The ATEM is the better
choice any time there is more than one camera, or a second screen to feed.

## Software

| Software | Purpose | Link |
|---|---|---|
| OBS Studio | Capture, mix, encode, stream | https://obsproject.com |
| StarTech USB3HDCAP drivers | Windows only, required for the capture card | https://www.startech.com/en-nz/audio-video-products/usb3hdcap |
| Blackmagic ATEM Switchers software | ATEM firmware + control panel | https://www.blackmagicdesign.com/support/family/atem-live-production-switchers |
| VLC media player | Wireless / network source playback | https://www.videolan.org/vlc/ |

## Pre-event checklist

- [ ] Capture device drivers/firmware installed and the device shows up in OBS
- [ ] ATEM Mini connected to external power (it will not run reliably on USB alone)
- [ ] Zoom H5 has fresh batteries **and** the USB cable, in case USB power negotiation fails
- [ ] Lavalier transmitter has fresh batteries; receiver has wall power or a charged power bank
- [ ] Spare HDMI and XLR cable in the bag
- [ ] OBS scene collection loaded and levels checked with the actual mic, in the actual room

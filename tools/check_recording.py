#!/usr/bin/env python3
"""Check a dry-run recording for the faults in docs/07-troubleshooting.md.

    python3 tools/check_recording.py rehearsal.mkv

Looks for: no sound, sound in one ear only, levels too low or clipping, long
silences, a black picture, a frozen picture. Needs FFmpeg (https://ffmpeg.org),
and changes nothing. Exit code: 0 fine, 1 something to fix, 2 could not check.
"""
import argparse
import json
import math
import re
import shutil
import subprocess
import sys

QUIET_DB = -20.0     # peaks below this: turn the H5 up
LOUD_DB = -1.0       # peaks above this: clipping, or about to
SILENT_DB = -60.0    # nothing there
ONE_EAR_DB = 20.0    # left and right this far apart: one side is empty
SILENCE_SECONDS = 15
STILL_SECONDS = 10


def clock(seconds):
    seconds = int(seconds)
    return f"{seconds // 3600}:{seconds // 60 % 60:02}:{seconds % 60:02}"


def probe(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,width,height,avg_frame_rate,channels",
         "-of", "json", "-i", path],
        capture_output=True, text=True)
    if out.returncode:
        raise ValueError(out.stderr.strip().splitlines()[-1] if out.stderr.strip() else "not a recording")
    return json.loads(out.stdout)


def number(text):
    try:
        return float(text)
    except ValueError:
        return -math.inf


def measure(path, info):
    """Decode the file once, with FFmpeg's own detectors."""
    kinds = {s["codec_type"] for s in info["streams"]}
    command = ["ffmpeg", "-hide_banner", "-nostats", "-i", path]
    if "video" in kinds:
        # Detection doesn't need full size, and a two hour event is a lot of 1080p.
        command += ["-map", "0:v:0", "-vf", "fps=5,scale=320:-2,blackdetect=d=2:pix_th=0.10,"
                    f"freezedetect=n=-60dB:d={STILL_SECONDS}", "-f", "null", "-"]
    if "audio" in kinds:
        command += ["-map", "0:a:0", "-af", f"astats=measure_overall=none,silencedetect=n=-50dB:d={SILENCE_SECONDS}",
                    "-f", "null", "-"]
    out = subprocess.run(command, capture_output=True, text=True)
    if out.returncode:
        raise ValueError(out.stderr.strip().splitlines()[-1])
    return out.stderr


def spans(log, start, end, total):
    """Pairs of times. A span still going at the end of the file has no end."""
    starts = [float(x) for x in re.findall(start + r"[:=]\s*(-?[\d.]+)", log)]
    ends = [float(x) for x in re.findall(end + r"[:=]\s*([\d.]+)", log)]
    ends += [total] * (len(starts) - len(ends))
    return [(max(0.0, a), b) for a, b in zip(starts, ends)]


def judge(info, log):
    """Returns (facts, problems). A problem is (what, how to fix it)."""
    facts, problems = [], []
    total = float(info["format"].get("duration", 0))
    video = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    audio = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
    facts.append(f"Length {clock(total)}")

    if video is None:
        problems.append(("There is no picture in this file", "Add a Video Capture Device source to the scene"))
    else:
        top, bottom = map(int, video["avg_frame_rate"].split("/"))
        facts.append(f"Picture {video['width']}x{video['height']}, {top / bottom if bottom else 0:.0f} frames a second")
        for start, end in spans(log, "black_start", "black_end", total):
            problems.append((f"Black picture from {clock(start)} to {clock(end)}",
                             "StarTech: Configure Video, choose HDMI. ATEM: check which button is red"))
        black = spans(log, "black_start", "black_end", total)
        for start, end in spans(log, "freeze_start", "freeze_end", total):
            if not any(b < end and start < e for b, e in black):
                problems.append((f"Picture did not move from {clock(start)} to {clock(end)}",
                                 "Fine for slides. For a camera, check its cable and the USB port"))

    if audio is None:
        problems.append(("There is no sound track in this file", "Add an Audio Input Capture source for the Zoom H5"))
        return facts, problems

    peaks = [number(x) for x in re.findall(r"Peak level dB:\s*(\S+)", log)]
    loudest = max(peaks, default=-math.inf)
    if loudest < SILENT_DB:
        problems.append(("The sound track is silent",
                         "On the H5, light buttons 1 and 2 and unlight L/R. Then check the OBS mixer isn't muted"))
        return facts, problems
    facts.append(f"Loudest peak {loudest:.1f} dB (aim for -12 to -6)")
    if loudest > LOUD_DB:
        problems.append((f"Sound peaks at {loudest:.1f} dB, so it is clipping or about to", "Turn the gain down on the H5"))
    elif loudest < QUIET_DB:
        problems.append((f"Sound is very quiet: it never gets above {loudest:.1f} dB", "Turn the gain up on the H5, not in OBS"))
    if len(peaks) >= 2 and abs(peaks[0] - peaks[1]) > ONE_EAR_DB:
        side = "left" if peaks[0] > peaks[1] else "right"
        problems.append((f"Sound is only in the {side} ear", "Advanced Audio Properties, tick Mono on the H5"))
    for start, end in spans(log, "silence_start", "silence_end", total):
        problems.append((f"No sound from {clock(start)} to {clock(end)}",
                         "Fine if nobody was talking. If they were, check the transmitter batteries"))
    return facts, problems


def main(argv=None):
    parser = argparse.ArgumentParser(description="Check a dry-run recording before the event.")
    parser.add_argument("recording")
    path = parser.parse_args(argv).recording
    for tool in ("ffmpeg", "ffprobe"):
        if not shutil.which(tool):
            print(f"{tool} is not installed. Get FFmpeg from https://ffmpeg.org", file=sys.stderr)
            return 2
    # FFmpeg reads "-" and "http:" and friends specially; this is always a file.
    path = f"file:{path}"
    try:
        info = probe(path)
        facts, problems = judge(info, measure(path, info))
    except (ValueError, KeyError) as error:
        print(f"Could not check it: {error}", file=sys.stderr)
        return 2
    print("\n".join(facts))
    if not problems:
        print("\nNothing wrong found. Still watch a minute of it, with sound, on a second device.")
        return 0
    print(f"\n{len(problems)} thing{'s' * (len(problems) != 1)} to look at:")
    for what, fix in problems:
        print(f"- {what}.\n  {fix}.")
    return 1


if __name__ == "__main__":
    sys.exit(main())

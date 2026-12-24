"""Makes short recordings with one fault each: python3 -m unittest discover tests"""
import contextlib
import io
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import check_recording  # noqa: E402

MOVING = "testsrc2=s=320x180:r=10:d={d}"
BLACK = "color=black:s=320x180:r=10:d={d}"


def tone(volume, right=None):
    right = volume if right is None else right
    return f"aevalsrc={volume}*sin(440*2*PI*t)|{right}*sin(440*2*PI*t):s=48000:d={{d}}"


class CheckRecording(unittest.TestCase):
    def check(self, video=MOVING, audio=tone(0.4), d=4):
        with tempfile.TemporaryDirectory() as tmp:
            path = f"{tmp}/dry run.mkv"
            command = ["ffmpeg", "-v", "error"]
            for source in filter(None, (video, audio)):
                command += ["-f", "lavfi", "-i", source.format(d=d)]
            subprocess.run([*command, "-c:v", "mpeg4", "-c:a", "pcm_s16le", path], check=True)
            return self.run_on(path)

    def run_on(self, path):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            code = check_recording.main([path])
        return code, out.getvalue()

    def test_good(self):
        code, out = self.check()
        self.assertEqual(code, 0, out)
        self.assertIn("Loudest peak -8.0 dB", out)

    def test_silent(self):
        code, out = self.check(audio=tone(0))
        self.assertEqual(code, 1)
        self.assertIn("silent", out)

    def test_one_ear(self):
        self.assertIn("only in the left ear", self.check(audio=tone(0.4, 0))[1])
        self.assertIn("only in the right ear", self.check(audio=tone(0, 0.4))[1])

    def test_levels(self):
        self.assertIn("very quiet", self.check(audio=tone(0.05))[1])
        self.assertIn("clipping", self.check(audio=tone(1))[1])

    def test_black(self):
        out = self.check(video=BLACK)[1]
        self.assertIn("Black picture from 0:00:00", out)
        self.assertNotIn("did not move", out)

    def test_frozen(self):
        self.assertIn("did not move", self.check(video="color=red:s=320x180:r=10:d={d}", d=14)[1])

    def test_long_silence(self):
        quiet_end = "aevalsrc=0.4*sin(2764*t)*lt(t\\,2)|0.4*sin(2764*t)*lt(t\\,2):s=48000:d={d}"
        self.assertIn("No sound from 0:00:02 to 0:00:20", self.check(audio=quiet_end, d=20)[1])

    def test_missing_track(self):
        self.assertIn("no sound track", self.check(audio=None)[1])
        self.assertIn("no picture", self.check(video=None)[1])

    def test_not_a_recording(self):
        self.assertEqual(self.run_on(__file__)[0], 2)
        self.assertEqual(self.run_on("missing.mkv")[0], 2)


class Docs(unittest.TestCase):
    def test_links_between_pages_work(self):
        import re
        for page in [ROOT / "README.md", *(ROOT / "docs").glob("*.md")]:
            for link in re.findall(r"\]\((?!https?:|#)([^)#]+)", page.read_text(encoding="utf-8")):
                self.assertTrue((page.parent / link).exists(), f"{page.name}: {link}")


if __name__ == "__main__":
    unittest.main()

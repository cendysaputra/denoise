"""End-to-end check with the real FFmpeg from imageio-ffmpeg.

Runs only when DENOISE_SMOKE=1, because it needs the FFmpeg binary and takes
a few seconds. GitHub Actions sets it.
"""

import os
import subprocess
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from denoise_cli.core import probe_media, process_media, resolve_ffmpeg


@unittest.skipUnless(os.environ.get("DENOISE_SMOKE") == "1", "set DENOISE_SMOKE=1")
class SmokeTests(unittest.TestCase):
    def setUp(self):
        self.ffmpeg = resolve_ffmpeg()
        self.directory = TemporaryDirectory()
        self.folder = Path(self.directory.name)

    def tearDown(self):
        self.directory.cleanup()

    def _ffmpeg(self, *args):
        subprocess.run([self.ffmpeg, "-hide_banner", "-loglevel", "error", *args], check=True)

    def test_spectral_cleans_a_noisy_wav(self):
        source = self.folder / "suara.wav"
        self._ffmpeg(
            "-f", "lavfi", "-i", "sine=frequency=440:duration=2",
            "-f", "lavfi", "-i", "anoisesrc=d=2:a=0.05",
            "-filter_complex", "amix=inputs=2", str(source),
        )

        output = self.folder / "suara.denoised.wav"
        process_media(source, output, engine="spectral")

        info = probe_media(self.ffmpeg, output)
        self.assertEqual(len(info.audio_tracks), 1)
        self.assertAlmostEqual(info.duration or 0, 2.0, delta=0.1)
        self.assertEqual(sorted(p.name for p in self.folder.iterdir()), ["suara.denoised.wav", "suara.wav"])

    def test_spectral_keeps_both_tracks_of_a_video(self):
        source = self.folder / "klip.mp4"
        self._ffmpeg(
            "-f", "lavfi", "-i", "testsrc=d=2:s=160x120",
            "-f", "lavfi", "-i", "sine=frequency=440:duration=2",
            "-f", "lavfi", "-i", "sine=frequency=220:duration=2",
            "-map", "0:v", "-map", "1:a", "-map", "2:a",
            "-c:v", "mpeg4", "-c:a", "aac", "-shortest", str(source),
        )

        output = self.folder / "klip.denoised.mp4"
        process_media(source, output, engine="spectral", tracks=[2])

        self.assertEqual(len(probe_media(self.ffmpeg, output).audio_tracks), 2)


if __name__ == "__main__":
    unittest.main()

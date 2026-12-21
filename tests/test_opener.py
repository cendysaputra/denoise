import sys
import threading
import unittest
from pathlib import Path
from unittest.mock import patch

from denoise_cli import opener


class OpenFolderTests(unittest.TestCase):
    def _run_with_fake_popen(self, platform):
        waited = threading.Event()
        calls = []

        class FakePopen:
            def __init__(self, command, **kwargs):
                calls.append((command, kwargs))

            def wait(self):
                waited.set()
                return 0

        with patch.object(opener.sys, "platform", platform), patch(
            "denoise_cli.opener.subprocess.Popen", FakePopen
        ):
            opener.open_folder(Path("hasil"))

        self.assertTrue(waited.wait(2), "proses pembuka harus ditunggu")
        return calls

    def test_linux_uses_xdg_open_and_reaps_it(self):
        calls = self._run_with_fake_popen("linux")
        self.assertEqual(calls[0][0], ["xdg-open", "hasil"])
        self.assertTrue(calls[0][1]["start_new_session"])

    def test_macos_uses_open_and_reaps_it(self):
        calls = self._run_with_fake_popen("darwin")
        self.assertEqual(calls[0][0], ["open", "hasil"])

    @unittest.skipUnless(sys.platform == "win32", "hanya Windows")
    def test_windows_uses_startfile(self):
        with patch("denoise_cli.opener.os.startfile") as startfile:
            opener.open_folder(Path("hasil"))
        startfile.assert_called_once_with(Path("hasil"))


if __name__ == "__main__":
    unittest.main()

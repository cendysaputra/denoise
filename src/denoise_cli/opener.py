"""Buka folder di pengelola file bawaan sistem."""

from __future__ import annotations

import os
import subprocess
import sys
import threading
from pathlib import Path


def open_folder(folder: Path) -> None:
    """Buka `folder` di Explorer, Finder, atau pengelola file Linux.

    Di macOS dan Linux, proses `open`/`xdg-open` ditunggu di thread terpisah
    agar tidak tertinggal sebagai proses zombie selama aplikasi masih terbuka.
    Melempar OSError bila pembuka tidak dapat dijalankan.
    """
    if sys.platform == "win32":
        os.startfile(folder)  # type: ignore[attr-defined]
        return

    command = ["open" if sys.platform == "darwin" else "xdg-open", str(folder)]
    process = subprocess.Popen(
        command,
        stdin=subprocess.DEVNULL,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        start_new_session=True,
    )
    threading.Thread(target=process.wait, daemon=True).start()

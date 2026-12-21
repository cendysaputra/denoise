# Changelog

## 1.0.1 (21 Desember 2026)

### Diperbaiki
- Tombol Batal menghentikan FFmpeg yang macet tanpa output.
- Buka folder hasil di macOS dan Linux tidak lagi meninggalkan proses zombie.
- Engine `deepfilter` berhenti sejak awal dengan pesan jelas bila WAV sementara akan melewati 4 GiB.
- Pipe FFmpeg dan DeepFilterNet ditutup setelah setiap proses.

### Diubah
- imageio-ffmpeg 0.8.2 dengan FFmpeg 9.0.2 (sebelumnya dibatasi di bawah 0.7, FFmpeg 7.1).
- GitHub Actions juga menguji di macOS dan menjalankan uji FFmpeg asli.

### Ditambah
- `SECURITY.md`.

## 1.0.0

- Rilis pertama.

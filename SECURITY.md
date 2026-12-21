# Keamanan

## Versi yang didukung

Hanya versi terbaru di branch `main` dan executable yang dibuat darinya.

## Melaporkan celah keamanan

Jangan buka issue publik untuk celah keamanan. Laporkan lewat tab **Security > Report a vulnerability** di repo ini. Kalau tombol itu tidak muncul, buka issue tanpa detail teknis dan minta kontak pribadi.

Sertakan:

- versi Local Denoise (`denoise --version`) dan sistem operasi,
- perintah atau langkah di tampilan desktop yang dijalankan,
- file contoh kalau aman dibagikan,
- apa yang terjadi dan apa yang seharusnya terjadi.

## Yang termasuk

- Binary DeepFilterNet yang dipakai tanpa cocok dengan checksum SHA-256 yang tercatat.
- Path input, output, atau model yang membuat FFmpeg menulis atau membaca file di luar yang dipilih pengguna.
- File sementara yang tertinggal berisi audio pengguna setelah proses selesai, gagal, atau dibatalkan.
- Media atau data apa pun yang terkirim ke luar komputer pengguna.

## Yang tidak termasuk

Celah di FFmpeg, DeepFilterNet, atau Python itu sendiri. Laporkan ke proyek masing-masing; versi yang dipakai tercatat di `THIRD_PARTY_NOTICES.md`.

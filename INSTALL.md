KITTY BOWLING ??

Installation & Troubleshooting Guide

Selamat datang di Kitty Bowling!

Game bowling terminal sederhana yang menampilkan kucing sebagai pin bowling.

Created by: LEMONTEABASII
Language: Python
Supported platforms: Termux, Windows, Linux
License: MIT

(tai kucing wangi)

"Kenapa harus bowling? Karena kucing ku suka gelundung dulu."

---

1. REQUIREMENTS

Sebelum menjalankan Kitty Bowling, pastikan perangkat memiliki:

- Python 3.
- Terminal yang mendukung input keyboard.
- Terminal dengan ukuran yang cukup.
- Seluruh file Kitty Bowling.

Kitty Bowling menggunakan Python Standard Library sehingga tidak membutuhkan instalasi library tambahan melalui pip.

---

2. WINDOWS INSTALLATION

Langkah 1: Install Python

Download Python dari situs resmi:

https://www.python.org/downloads/

Saat instalasi, pastikan mencentang:

Add Python to PATH

Setelah selesai, buka PowerShell atau Windows Terminal.

Langkah 2: Periksa Python

Ketik:

python --version

Jika tidak berhasil, coba:

py --version

Langkah 3: Download Kitty Bowling

1. Download repository Kitty Bowling dalam format ZIP.
2. Ekstrak ZIP.
3. Buka folder KittyBowling.

Langkah 4: Jalankan Game

Buka terminal di dalam folder KittyBowling.

Jalankan:

python main.py

Jika perintah python tidak tersedia:

py main.py

---

3. LINUX INSTALLATION

Langkah 1: Periksa Python

Buka terminal dan ketik:

python3 --version

Jika Python belum tersedia, pengguna Ubuntu/Debian dapat memasangnya menggunakan:

sudo apt update
sudo apt install python3

Langkah 2: Download Kitty Bowling

Download dan ekstrak folder KittyBowling.

Masuk ke folder proyek:

cd KittyBowling

Langkah 3: Jalankan Game

python3 main.py

---

4. TERMUX INSTALLATION (ANDROID)

Langkah 1: Install Python

Buka Termux.

Ketik:

pkg update
pkg install python

Langkah 2: Download Kitty Bowling

Download repository Kitty Bowling dalam format ZIP.

Ekstrak foldernya menggunakan File Manager.

Langkah 3: Masuk ke Folder

Contoh jika folder berada di Download:

termux-setup-storage
cd ~/storage/shared/Download/KittyBowling

Langkah 4: Jalankan Game

python main.py

---

5. PROJECT STRUCTURE

Pastikan semua file berada dalam satu folder.

KittyBowling/
©¦
©À©¤©¤ main.py
©À©¤©¤ menu.py
©À©¤©¤ bowling.py
©À©¤©¤ characters.py
©¦
©À©¤©¤ README.md
©À©¤©¤ INSTALL.md
©¸©¤©¤ LICENSE

Jangan menghapus file Python yang digunakan oleh program.

Nama file harus tetap sama agar import Python tidak mengalami masalah.

---

6. CONTROLS

Kontrol permainan:

- LEFT ARROW  : Bergerak ke kiri.
- RIGHT ARROW : Bergerak ke kanan.
- ENTER       : Melempar bola.
- Q           : Keluar dari permainan.

Kontrol dapat bergantung pada terminal yang digunakan.

---

7. TROUBLESHOOTING

Mengalami masalah? Coba periksa bagian berikut.

Problem 1: Python is not recognized

Penyebab:
Python belum terpasang atau belum masuk PATH.

Solusi Windows:

py --version

Jika berhasil, jalankan:

py main.py

Jika belum berhasil, periksa instalasi Python dan PATH.

Problem 2: No module named 'menu'

Penyebab:
Python tidak menemukan file menu.py.

Solusi:

Pastikan file berikut berada dalam folder yang sama:

main.py
menu.py
bowling.py
characters.py

Periksa juga ejaan nama file.

Problem 3: No module named 'bowling'

Penyebab:
File bowling.py tidak ditemukan.

Solusi:
Pastikan bowling.py berada di folder KittyBowling bersama main.py.

Problem 4: No module named 'characters'

Penyebab:
File characters.py tidak ditemukan.

Solusi:
Pastikan characters.py tersedia dan tidak berganti nama.

Problem 5: Arrow keys are not working

Penyebab:
Terminal mungkin tidak meneruskan tombol panah seperti yang diharapkan program.

Solusi:

- Coba gunakan terminal lain.
- Pastikan terminal mendukung input keyboard.
- Pastikan terminal tidak sedang berada dalam mode pemilihan teks.

Jika masalah tetap terjadi, kontrol keyboard mungkin memerlukan penyesuaian kode untuk terminal tersebut.

Problem 6: Animation looks broken

Penyebab:
Terminal mungkin tidak mendukung ANSI escape sequences dengan baik.

Solusi:

- Gunakan terminal yang lebih modern.
- Periksa pengaturan dukungan ANSI.
- Coba jalankan ulang program.

Problem 7: Screen looks messy

Penyebab:
Ukuran terminal terlalu kecil atau terminal tidak menangani penghapusan layar dengan benar.

Solusi:

- Perbesar ukuran jendela terminal.
- Jalankan ulang permainan.
- Gunakan terminal yang mendukung ANSI.

Problem 8: Permission denied

Penyebab:
Sistem operasi menolak akses tertentu.

Solusi:
Pastikan kamu memiliki izin untuk membaca file proyek.

Untuk game ini, kamu tidak perlu menjalankan program menggunakan administrator atau root.

Problem 9: Game suddenly stops

Solusi:

1. Tutup program.
2. Periksa apakah seluruh file proyek masih tersedia.
3. Masuk kembali ke folder KittyBowling.
4. Jalankan:

python main.py

Untuk Linux:

python3 main.py

Untuk Windows:

py main.py

Jika masalah masih terjadi, catat pesan error yang muncul di terminal.

---

8. REPORTING BUGS

Jika menemukan bug atau masalah yang belum tercantum:

1. Catat sistem operasi yang digunakan.
2. Catat versi Python.
3. Catat terminal yang digunakan.
4. Salin pesan error.
5. Laporkan masalah melalui GitHub Issues jika tersedia.

Jangan hanya melaporkan bahwa game rusak.

Sertakan pesan error agar masalah lebih mudah diperbaiki.

---

9. NOTES

- Kitty Bowling dibuat menggunakan Python.
- Tidak membutuhkan library eksternal.
- Jangan memisahkan file Python dari folder proyek.
- Kompatibilitas dapat berbeda tergantung terminal dan sistem operasi.
- Proyek ini masih dapat dikembangkan dan dimodifikasi.

---

HAVE FUN!

Terima kasih sudah mencoba Kitty Bowling.

Selamat bermain dan semoga kucing-kucingnya tidak kabur dari arena bowling!

MIAWWWW! ??

(tai kucing wangi)

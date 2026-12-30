---
confidence: low
created: 2026-12-30
published: '2026-12-28T04:40:20Z'
signal: stars 168
source: https://github.com/thumanggors/cancut
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# thumanggors/cancut

> Nguồn: https://github.com/thumanggors/cancut · 📅 2026-12-28T04:40:20Z

Branches Tags 

Open more actions menu 

Latest commit 

History 
7 Commits 
7 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .github/ workflows | .github/ workflows | .github/ workflows | | |
| alat | alat | alat | | |
| android | android | android | | |
| assets | assets | assets | | |
| docs | docs | docs | | |
| examples | examples | examples | | |
| installer | installer | installer | | |
| src | src | src | | |
| tests | tests | tests | | |
| .gitignore | .gitignore | .gitignore | | |
| CONTRIBUTING.md | CONTRIBUTING.md | CONTRIBUTING.md | | |
| Cargo.lock | Cargo.lock | Cargo.lock | | |
| Cargo.toml | Cargo.toml | Cargo.toml | | |
| Kirim ke GitHub.cmd | Kirim ke GitHub.cmd | Kirim ke GitHub.cmd | | |
| LICENSE | LICENSE | LICENSE | | |
| LISENSI.md | LISENSI.md | LISENSI.md | | |
| README.en.md | README.en.md | README.en.md | | |
| README.md | README.md | README.md | | |
| build.rs | build.rs | build.rs | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

CanCut 

Editor video gratis dan open source untuk Windows dan Android, berbahasa Indonesia. Ekspor tanpa watermark, tanpa wajib punya akun. 

Unduh untuk Windows dan Android · English 

Ya, namanya memang cancut. Logonya juga. 
Kenapa CanCut 

File Anda tetap di perangkat. Subtitle otomatis, hapus latar, dan bingkai otomatis diproses di komputer atau HP Anda sendiri. 
Tidak ada watermark dan tidak wajib masuk. Semua fitur edit bisa dipakai tanpa akun. 
AI pilihan Anda sendiri. Agent AI bisa memakai Claude, OpenAI, Gemini, OpenRouter, atau server lokal. Anda menentukan data apa yang boleh dikirim. 
Kodenya terbuka. Ditulis dengan Rust, dan satu basis kode dipakai untuk Windows dan Android. 
Isinya 

| Pustaka | 120 efek, 118 filter, 106 transisi, 52 gaya caption |
|---|---|
| Suara | 72 musik dan 71 efek suara yang dibuat dari kode, rekam suara, teks jadi suara |
| Subtitle | Otomatis dari ucapan, impor dan simpan SRT, edit video lewat teks |
| Gambar | Hapus latar, retouch wajah, lacak objek, kurva kecepatan, keyframe |
| Ekspor | 480p sampai 8K, MP4 atau MOV, H.264 atau HEVC | 

Mulai dalam 60 detik 

Unduh dari halaman rilis : file .exe untuk Windows, atau .apk untuk HP Android 10 ke atas (arm64). 
Pasang, buka, lalu tekan Buat proyek (di HP: Video baru ). 
Masukkan video, potong di timeline, lalu tekan Ekspor . 
Installer Windows belum memakai sertifikat penerbit, jadi SmartScreen bisa menampilkan peringatan. Android akan meminta izin memasang aplikasi dari luar Play Store. Subtitle otomatis mengunduh model suara saat pertama kali dipakai. 
Yang belum ada 

Versi macOS, Linux, dan iOS. 
Tampilan dalam bahasa selain Indonesia. 
Login Google dan sinkronisasi cloud belum aktif di rilis resmi. 
Kerja tim dalam satu proyek, pustaka templat online, dan pembuatan gambar atau video dengan AI. 
Cara kerjanya 

Antarmukanya memakai egui . Efek, filter, dan transisi digambar GPU lewat wgpu, dengan compositor yang sama untuk pratinjau dan ekspor. FFmpeg membaca dan menulis video sebagai program terpisah, dan whisper.cpp mengubah ucapan menjadi teks. 
Rincian kode, tes, dan cara membuat rilis ada di catatan pengembangan . 
Ikut membantu 

Laporan bug, ide, dan pull request diterima. Mulai dari CONTRIBUTING.md . 
Lisensi 

Kode CanCut berlisensi GPL-3.0 , © 2026 Vexana Digital. Anda boleh memakai, mengubah, dan membagikannya; versi ubahan yang dibagikan harus tetap open source dengan lisensi yang sama. Versi 0.5.2 dan sebelumnya dirilis dengan lisensi MIT. Komponen lain memakai lisensinya masing-masing, termasuk FFmpeg (GPL); daftarnya ada di LISENSI.md . 
CanCut adalah proyek independen dan tidak terkait dengan CapCut atau ByteDance. 

About 
Editor video open source untuk Windows dan Android, tanpa watermark | Free video editor in Rust 
Topics 
android bahasa-indonesia egui ffmpeg indonesia open-source rust subtitles video-editor wgpu whisper windows 
Resources 
Readme 
GPL-3.0 license 
Contributing 
Contributing 
Activity 

Stars 
168 stars 
Watchers 
1 watching 
Forks 
26 forks 

Report repository 

Releases 

Packages 

Contributors 

Languages
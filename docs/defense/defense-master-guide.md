# Panduan Utama Sidang Skripsi

Deck: [`presentation/skripsi/main.pdf`](../../presentation/skripsi/main.pdf), 16 slide utama dan 8 slide cadangan.
Naskah: [`script.md`](../../presentation/skripsi/contents/script.md) · Tanya jawab: [`qa.md`](qa.md) · Letak bukti: [`source-map.md`](source-map.md) · Navigasi kode: [`thesis-and-code-walkthrough.md`](thesis-and-code-walkthrough.md)

## Inti skripsi dalam tiga kalimat

1. PORV membentuk graf kausal dari telemetri OpenTelemetry dan mencari sedikitnya satu urutan topologis yang diterima DFA alur kerja.
2. Sisi kausal lintas layanan mencegah 26,2% observasi tidak kompatibel lolos (118/450). Pencarian alternatif mencegah 48,3% observasi kompatibel tertolak (145/300), khusus pada model campuran.
3. Keputusannya tidak berubah karena pergeseran jam, tetapi S7 lolos: pengiriman mendahului pembayaran tanpa sisi kausal yang terekam.

## Tiga istilah yang tidak boleh tertukar

| Istilah | Arti | Label acuan |
| --- | --- | --- |
| Kompatibel dengan model | Ada satu urutan kausal yang diterima DFA | Enumerasi urutan topologis atau program dinamis |
| Aplikasi benar | Aturan bisnis dipenuhi | Catatan aksi pada E4 |
| Prasyarat didukung | Ada lintasan kausal dari pembayaran ke pengiriman | Pemeriksaan keterjangkauan |

## Panduan per slide

| Slide | Durasi | Yang harus tersampaikan | Cadangan | Rujukan skripsi dan berkas |
| --- | --- | --- | --- | --- |
| S1 Judul | 0:20 | Salam, nama, judul | – | `content/skripsi/main.tex` |
| S2 Masalah | 0:55 | Jam pengiriman tertinggal 400 ms, sehingga urutan benar tampak salah | B6 | Bagian 1.1 dan 2.3; Gambar 2.1; Tabel 3.2 |
| S3 Rumusan masalah | 0:50 | Satu masalah dengan tiga aspek; kompatibel tidak sama dengan benar | – | Bagian 1.2 dan 1.3 |
| S4 Celah | 0:50 | Weil-Kennedy memakai rantai lokal; skripsi menambahkan sisi lintas layanan | B6, B8 | Bagian 2.5, 2.7, 2.8; Tabel 2.1 dan 2.2 |
| S5 Kontrak | 1:05 | Empat sumber sisi, *timestamp* bukan sisi, kelengkapan lewat catatan aksi | B5 | Bagian 3.2.2; Gambar 3.1; `docs/OTEL-OBSERVATION-CONTRACT.md` |
| S6 Algoritma | 1:05 | ∃π, memoisasi (S,q), batas \|Q\|(n+1)^w, tiga keputusan | B6 | Persamaan 2.2 dan 3.1; Tabel 3.1 dan 3.3; Bagian 3.2.3 |
| S7 Evaluasi | 0:55 | Tiap pembanding menghilangkan satu faktor | B7 | Bagian 3.2.4 dan 3.4; Tabel 3.5; `docs/EVALUATION-PROTOCOL.md` |
| S8 E1 | 0:40 | 1.400 graf, 0 ketidaksesuaian; membuktikan implementasi, bukan manfaat | B7 | Tabel 4.1; `synthetic/suite.csv` |
| S9 E2 | 1:10 | 118/450 karena sisi; 145/300 karena pencarian; hanya kelas campuran | B1 | Tabel 4.2 sampai 4.4; `synthetic/confusion.csv`, `paired.csv` |
| S10 E3 | 0:50 | P95 1,21 ms, 5.692 konfigurasi; pemeriksaan lokal tidak lebih cepat | B2 | Tabel 4.5; Gambar 4.1; `synthetic/scaling.csv` |
| S11 E4 jam | 1:00 | 100 ms: *timestamp* menolak 90/90; interval k=1 cakupan 0% | B4 | Tabel 4.7 dan 4.9; `e4/report.md` |
| S12 E4 S7 | 1:10 | Akui batas S7 sebelum ditanya; 60:0, 0:30, 30:30 | B3 | Tabel 4.6 dan 4.8; `e4/e4_mcnemar.csv` |
| S13 E5 | 0:55 | 30 pesanan, 270 observasi; klaimnya hanya integrasi | B5 | Tabel 3.4 dan 4.10; Lampiran A; `e5/e5.csv` |
| S14 Panduan | 0:45 | Pilih menurut bukti; harga utamanya instrumentasi | B4 | Bagian 4.8 |
| S15 Batas | 0:30 | Setiap batas mempersempit satu klaim | B4, B5 | Bagian 3.4.4 dan 4.9 |
| S16 Penutup | 0:40 | Jawab ketiga aspek, lalu saran | – | Bagian 5.1 dan 5.2 |

Total 13:40. Berkas hasil pada tabel berada di bawah `results/laptop-1/`.

## Angka yang harus hafal

| Angka | Arti |
| --- | --- |
| 1.400 / 0 | Graf E1 / ketidaksesuaian |
| 118 dari 450 = 26,2% | Tidak kompatibel tetapi lolos tanpa sisi lintas layanan |
| 145 dari 300 = 48,3% | Kompatibel tetapi ditolak satu urutan topologis pada kelas campuran |
| 1,21 ms dan 5.692 | P95 tertinggi dan konfigurasi terbanyak (n=20, w=4) |
| 300 = 180 + 90 + 30 | Eksekusi E4: salah, benar dengan bukti lengkap, dan S8 (benar tetapi telemetrinya hilang) |
| 90 dari 90 | Eksekusi benar yang ditolak *timestamp* setelah geser 100 ms |
| 150 dari 180 | Kesalahan aplikasi yang terdeteksi; 30 sisanya S7 |
| 30, 270, 1.350 | Pesanan, observasi, dan keputusan E5 |
| `8f50a8b`, 2026122206 | *Commit* PORV dan *seed* resmi |

## Angka yang mudah tertukar

- **270 muncul dua kali.** Pada E4: 300 eksekusi dikurangi 30 S8, yaitu observasi dasar yang lengkap. Pada E5: 30 pesanan × 9 varian.
- **0,193 dan 0,483.** Keduanya dari 145 graf. Penyebut 0,193 adalah 750 graf kompatibel; penyebut 0,483 adalah 300 graf campuran.
- **1.290 observasi E4.** 300 dasar + 900 varian geser jam + 90 varian S9.
- **FN pada E2 dan E4 berbeda label.** E2 memakai label kompatibilitas, E4 memakai label kesalahan aplikasi.

## Hal yang perlu disiapkan sebelum sidang

Butir berikut ditemukan saat mencocokkan skripsi dengan kode dan hasil. Jawaban lengkapnya ada di `qa.md`.

1. **Jeda S7.** Kode menambahkan jeda tetap 150 ms pada pembayaran di S7 (`internal/shop/scenario.go:106`). Bagian 4.1 sudah menyebutnya, di samping jeda acak 5–20 ms. Sampaikan apa adanya. (Q17)
2. **Arah geser E4.** Payment dan notification maju, shipping mundur, dan hanya satu pola arah itu yang diuji. Pada label 100 ms, jarak relatif payment dan shipping berubah 200 ms. (Q15)
3. **Isi `porv-commit.txt`.** Berkas memuat `d6c6d9f`, sedangkan Bab IV menyebut `8f50a8b`. Isi kodenya identik; hanya pesan *commit* yang ditulis ulang. (Q30)
4. **Berkas mentah.** `e4/e4.csv`, `synthetic/decisions.csv`, dan `synthetic/timing.csv` tidak ada di repositori ini, padahal Bab III menyebut data waktu mentah disertakan. `make skripsi-tables RESULTS=results/laptop-1` akan berhenti pada tabel E4. Salin folder mentah ke laptop sidang bila masih ada. (Q31)
5. **Ukuran DFA.** Bab III menyebut profil 2–16 keadaan. Korpus resmi memakai 8 keadaan pada E2 dan E3, serta 4 keadaan pada E1. (Q11)

6. **Kehilangan telemetri di E5.** Bab IV menulis bahwa rekonsiliasi gagal pada varian kehilangan. Di skrip, penanda kelengkapan dicabut langsung saat varian dibentuk. (Q24)

## Daftar periksa

**Sehari sebelumnya**
- [ ] Latihan penuh dua kali dengan pencatat waktu, termasuk satu kali tanpa naskah.
- [ ] Buka `main.pdf` di laptop dan proyektor. Periksa S9, S10, dan S12 dari jarak belakang ruangan.
- [ ] Simpan `main.pdf` dan skripsi di laptop, USB, dan penyimpanan daring.
- [ ] Bangun ulang PORV pada `8f50a8b` dan jalankan demo di `thesis-and-code-walkthrough.md`. Biner lama di `bin/` bisa jadi belum memiliki `conform`.
- [ ] Hafalkan jawaban S7, NP-*complete*, dan alasan E5 hanya integrasi.
- [ ] Isi tanggal ujian di skripsi bila masih tertulis "(menyusul)".

**Satu jam sebelumnya**
- [ ] Buka tab: deck, PDF skripsi, `source-map.md`, terminal di repositori PORV, dan `results/laptop-1/`.
- [ ] Besarkan huruf terminal dan matikan notifikasi.
- [ ] Hafalkan nomor halaman cadangan: B1 = 17 sampai B8 = 24.

**Saat tanya jawab**
- [ ] Jawab satu kalimat dulu, lalu sebut angka, baru buka slide.
- [ ] Untuk hal yang tidak diuji, katakan "tidak diuji dalam penelitian ini", lalu sebut saran terkait di Bagian 5.2.
- [ ] Jangan memperluas klaim E5 menjadi deteksi kesalahan, atau klaim E2 ke semua alur kerja.

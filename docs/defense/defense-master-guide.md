# Panduan Utama Sidang Skripsi

Berkas ini adalah pegangan utama Anda sebelum dan saat sidang skripsi. Di sini ada ringkasan inti skripsi, istilah penting, panduan per slide, angka yang perlu dihafal, serta daftar hal yang harus dicek. Buka berkas ini saat latihan presentasi atau ketika ingin menyegarkan ingatan menjelang tanya jawab.

Deck: [`presentation/skripsi/main.pdf`](../../presentation/skripsi/main.pdf), 14 slide utama dan 4 slide cadangan, untuk paparan paling lama 10 menit.
Naskah: [`script.md`](../../presentation/skripsi/contents/script.md) · Tanya jawab: [`qa.md`](qa.md) · Letak bukti: [`source-map.md`](source-map.md) · Navigasi kode: [`thesis-and-code-walkthrough.md`](thesis-and-code-walkthrough.md)

## Inti skripsi dalam tiga kalimat

**Sederhananya:** PORV membaca catatan kejadian dari beberapa layanan aplikasi, misalnya pesan, bayar, dan kirim barang, lalu mengikuti petunjuk sebab-akibat yang direkam sistem pencatatan, bukan jam komputer. Alat ini menerima satu eksekusi asalkan ada paling sedikit satu urutan yang sesuai dengan alur kerja yang diizinkan, jadi hasil yang sesuai belum tentu berarti aplikasinya tanpa kesalahan. Cara ini tetap stabil walau jam antarlayanan berbeda, tetapi melewatkan kasus saat barang dikirim sebelum pembayaran tanpa ada petunjuk sebab-akibat yang terekam.

1. PORV membentuk graf kausal (peta sebab-akibat) dari telemetri OpenTelemetry (catatan kejadian aplikasi) dan mencari sedikitnya satu urutan topologis (urutan yang mematuhi sebab-akibat) yang diterima DFA alur kerja (model aturan alur kerja).
2. Sisi kausal lintas layanan (hubungan sebab-akibat antarlayanan) mencegah 26,2% observasi tidak kompatibel lolos (118/450). Pencarian alternatif mencegah 48,3% observasi kompatibel tertolak (145/300), khusus pada model campuran (model yang hanya menerima sebagian urutan kejadian).
3. Keputusannya tidak berubah karena pergeseran jam, tetapi S7 lolos: pengiriman mendahului pembayaran tanpa sisi kausal yang terekam.

## Tiga istilah yang tidak boleh tertukar

**Sederhananya:** Bayangkan sebuah toko daring yang mewajibkan pembayaran sebelum pengiriman. Kompatibel dengan model berarti dari catatan yang ada masih mungkin disusun satu urutan bayar lalu kirim yang diizinkan aturan, bukan jaminan bahwa toko benar-benar tidak salah. Aplikasi benar berarti kejadian nyatanya memang mematuhi aturan bisnis toko, sedangkan prasyarat didukung berarti memang ada jejak sebab-akibat dari pembayaran menuju pengiriman.

| Istilah | Arti | Label acuan |
| --- | --- | --- |
| Kompatibel dengan model | Ada satu urutan kausal yang diterima DFA | Enumerasi urutan topologis atau program dinamis |
| Aplikasi benar | Aturan bisnis dipenuhi | Catatan aksi pada E4 |
| Prasyarat didukung | Ada lintasan kausal dari pembayaran ke pengiriman | Pemeriksaan keterjangkauan |

## Padanan istilah

Slide memakai bahasa sehari-hari. Saat tanya jawab, pakai istilah skripsi.

| Di slide | Di skripsi |
| --- | --- |
| Hubungan sebab-akibat | Sisi kausal |
| Hubungan antarlayanan | Sisi lintas layanan |
| Aturan atau alur kerja | Model alur kerja (DFA) |
| Sesuai | Kompatibel dengan model |
| Tanpa hubungan | *Multitrace* |
| Satu urutan | Satu urutan topologis |
| Urutan jam | *Timestamp* langsung |
| Jam dengan batas galat | Interval *timestamp* |
| Aturan tambahan | Analisis prasyarat kausal |
| Jawaban acuan | *Oracle* atau catatan aksi |
| Aturan yang menerima sebagian urutan saja | Kelas *mixed* |
| $w$, kejadian yang tidak saling berurutan | Lebar graf (*antichain* terbesar) |

## Panduan per slide

| Slide | Durasi | Yang harus tersampaikan | Cadangan | Rujukan skripsi dan berkas |
| --- | --- | --- | --- | --- |
| 1 Judul | 0:15 | Salam, nama, inti dalam satu kalimat | – | `content/skripsi/main.tex` |
| 2 Konteks | 0:45 | Empat layanan, satu pesanan; ada aturan urutan | – | Bagian 1.1, 2.3, 2.4; Gambar 2.1 |
| 3 Masalah dan gagasan | 0:50 | Jam tertinggal 400 ms; ikuti sebab-akibat, bukan jam | – | Bagian 1.1; Tabel 3.2 |
| 4 Rumusan masalah | 0:35 | Tiga aspek; sesuai tidak sama dengan benar | – | Bagian 1.2 |
| 5 Cara kerja | 0:50 | Cukup satu urutan yang diterima; tiga kemungkinan jawaban | B4 | Bagian 2.5, 2.6, 3.2; Tabel 3.1 |
| 6 Desain eksperimen | 0:45 | Tiga tempat uji; jawaban acuan terpisah dari PORV | – | Bagian 3.2.4, 3.4.2, 4.2; Tabel 3.5 |
| 7 Hasil 1 (E1, E3) | 0:50 | 1.400 graf cocok; P95 1,21 ms; rekaman hilang tidak diputuskan | – | Tabel 4.1, 4.5, 4.6; Gambar 4.1 |
| 8 Hasil 2 (E2) | 0:55 | 118/450 karena hubungan; 145/300 karena pencarian, hanya kelas campuran | B1 | Tabel 4.2 sampai 4.4 |
| 9 Hasil 3 (E4 jam, E5) | 0:55 | 100 ms: urutan jam menolak 90/90; E5 hanya bukti integrasi | B3 | Tabel 4.9, 4.10; Lampiran A |
| 10 Hasil 4 (E4) | 0:45 | 150 dari 180; urutan jam unggul karena satu jam bersama | B2 | Tabel 4.6 sampai 4.8 |
| 11 Studi kasus (S7) | 0:45 | Akui batasnya sebelum ditanya | B2 | Bagian 4.6 |
| 12 Kesimpulan | 0:30 | Jawab ketiga aspek | – | Bagian 5.1 |
| 13 Keterbatasan dan lanjutan | 0:20 | Data buatan, satu mesin, pesanan normal, beban belum diukur | – | Bagian 4.9 dan 5.2 |
| 14 Penutup | 0:05 | – | – | – |

Waktu bicara 9:05; sisanya sampai 10 menit untuk jeda dan menunjuk slide. Berkas hasil berada di bawah `results/laptop-1/`.

## Angka yang harus hafal

**Sederhananya:** Tabel ini merangkum angka yang paling sering ditanyakan penguji agar Anda bisa langsung menjawab tanpa membuka laporan.

Istilah singkat: P95 berarti 95 persen percobaan selesai paling lama dalam waktu itu, konfigurasi adalah jumlah posisi gabungan yang diperiksa program, dan *seed* adalah angka awal agar percobaan acak menghasilkan data yang sama saat diulang.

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
- **FN pada E2 dan E4 berbeda label.** FN adalah kasus yang seharusnya tertangkap tetapi lolos. Di E2, yang dinilai adalah apakah observasi cocok dengan model; di E4, yang dinilai adalah apakah kesalahan aplikasi berhasil terdeteksi.

## Hal yang perlu disiapkan sebelum sidang

Butir berikut ditemukan saat mencocokkan skripsi dengan kode dan hasil. Jawaban lengkapnya ada di `qa.md`.

1. **Jeda S7.** Kode menambahkan jeda tetap 150 ms pada pembayaran di S7 (`internal/shop/scenario.go:106`). Bagian 4.1 sudah menyebutnya, di samping jeda acak 5–20 ms. Sampaikan apa adanya. (Q17)
2. **Arah geser E4.** Jam layanan payment dan notification dimajukan, sedangkan shipping dimundurkan, dan hanya satu pola arah itu yang diuji. Pada label 100 ms, jarak relatif payment dan shipping berubah 200 ms. (Q15)
3. **Isi `porv-commit.txt`.** Berkas memuat `d6c6d9f`, sedangkan Bab IV menyebut `8f50a8b`. Isi kodenya identik; hanya pesan *commit* (catatan versi kode) yang ditulis ulang. (Q30)
4. **Berkas mentah.** `e4/e4.csv`, `synthetic/decisions.csv`, dan `synthetic/timing.csv` tidak ada di repositori ini, padahal Bab III menyebut data waktu mentah disertakan. `make skripsi-tables RESULTS=results/laptop-1` akan berhenti pada tabel E4. Salin folder mentah ke laptop sidang bila masih ada. (Q31)
5. **Ukuran DFA.** Bab III menyebut profil 2–16 keadaan. Korpus (kumpulan data) resmi memakai 8 keadaan pada E2 dan E3, serta 4 keadaan pada E1. (Q11)

## Daftar periksa

**Sehari sebelumnya**
- [ ] Latihan penuh dua kali dengan pencatat waktu, termasuk satu kali tanpa naskah.
- [ ] Buka `main.pdf` di laptop dan proyektor. Periksa slide 7, 8, 10, dan 11 dari jarak belakang ruangan.
- [ ] Simpan `main.pdf` dan skripsi di laptop, USB, dan penyimpanan daring.
- [ ] Bangun ulang PORV pada `8f50a8b` dan jalankan demo di `thesis-and-code-walkthrough.md`. Biner lama di `bin/` bisa jadi belum memiliki `conform`.
- [ ] Hafalkan jawaban S7, NP-*complete* (kelas masalah yang bisa menjadi sangat lambat saat data membesar), dan alasan E5 hanya integrasi.
- [ ] Isi tanggal ujian di skripsi bila masih tertulis "(menyusul)".

**Satu jam sebelumnya**
- [ ] Buka tab: deck, PDF skripsi, `source-map.md`, terminal di repositori PORV, dan `results/laptop-1/`.
- [ ] Besarkan huruf terminal dan matikan notifikasi.
- [ ] Hafalkan nomor halaman cadangan: B1 = 15 sampai B4 = 18.

**Saat tanya jawab**
- [ ] Jawab satu kalimat dulu, lalu sebut angka, baru buka slide.
- [ ] Untuk hal yang tidak diuji, katakan "tidak diuji dalam penelitian ini", lalu sebut saran terkait di Bagian 5.2.
- [ ] Jangan memperluas klaim E5 menjadi deteksi kesalahan, atau klaim E2 ke semua alur kerja.

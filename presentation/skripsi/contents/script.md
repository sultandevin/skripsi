# Naskah Presentasi Sidang Skripsi (16 slide utama, sekitar 13 menit 40 detik)

> **Target durasi:** 13:40. Slide B1–B8 hanya dibuka saat tanya jawab.
> **Sumber angka:** `content/skripsi/tables/` dan `results/laptop-1/`.
> Baris *Cadangan* tidak dibacakan. Baris itu menunjukkan slide yang dibuka bila penguji bertanya.

| Slide | Durasi | Waktu berjalan | | Slide | Durasi | Waktu berjalan |
| --- | --- | --- | --- | --- | --- | --- |
| S1 | 0:20 | 0:20 | | S9 | 1:10 | 7:50 |
| S2 | 0:55 | 1:15 | | S10 | 0:50 | 8:40 |
| S3 | 0:50 | 2:05 | | S11 | 1:00 | 9:40 |
| S4 | 0:50 | 2:55 | | S12 | 1:10 | 10:50 |
| S5 | 1:05 | 4:00 | | S13 | 0:55 | 11:45 |
| S6 | 1:05 | 5:05 | | S14 | 0:45 | 12:30 |
| S7 | 0:55 | 6:00 | | S15 | 0:30 | 13:00 |
| S8 | 0:40 | 6:40 | | S16 | 0:40 | 13:40 |

**Bila waktu menipis:** lewati tabel pembanding di S7, persingkat S10 menjadi angka 1,21 milidetik, dan gabungkan S14 dengan S15. Jangan lewati S12, karena batas S7 hampir pasti ditanyakan.

---

## Slide 1: Judul (0:20)

Selamat pagi/siang Bapak/Ibu dosen pembimbing dan penguji. Saya Sultan Devino Suyudi. Hari ini saya mempresentasikan skripsi berjudul *Verifikasi Runtime Berbasis Partial Order pada Interaksi Layanan Asinkron Menggunakan OpenTelemetry*.

## Slide 2: Urutan jam bukan urutan sebab-akibat (0:55)

Bayangkan satu pesanan yang ditangani empat layanan. Pesanan dibuat, pembayaran berhasil, lalu pengiriman dan notifikasi berjalan bersamaan. Itu yang sebenarnya terjadi, dan bentuknya urutan parsial: pengiriman dan notifikasi sama-sama bergantung pada pembayaran, tetapi tidak saling bergantung. Relasi seperti ini sudah dijelaskan Lamport sejak 1978.

Sekarang jam layanan pengiriman tertinggal 400 milidetik. Kalau catatan diurutkan menurut jam, pengiriman tampak terjadi sebelum pembayaran. Aplikasinya benar, tetapi pemeriksa yang percaya pada jam akan melaporkan pelanggaran.

Jadi masalahnya adalah bagaimana memeriksa alur kerja asinkron terhadap model yang ditulis pengembang, tanpa bergantung pada jam yang tersinkronisasi.

## Slide 3: Satu masalah, tiga aspek, dan batas klaimnya (0:50)

Masalah saya satu: memeriksa kesesuaian alur kerja dari data OpenTelemetry tanpa bergantung pada jam yang tersinkronisasi. Masalah ini punya tiga aspek. Pertama, observasi OpenTelemetry perlu dibentuk menjadi urutan parsial berdasarkan kontrak observasi. Kedua, kompatibilitasnya perlu diperiksa ketika bukti tidak selalu lengkap, misalnya ketika sebagian telemetri hilang. Ketiga, pengaruh informasi kausal dan pencarian urutan alternatif terhadap ketepatan, cakupan, dan biaya perlu dievaluasi, berikut batas deteksi kesalahan aplikasi.

Verifikasi dilakukan secara *offline*, setelah telemetri dikumpulkan. Satu batas perlu saya tegaskan dari awal: kompatibel dengan model tidak berarti aplikasinya benar. Karena itu keduanya saya beri label dan saya nilai secara terpisah.

## Slide 4: Celah penelitian (0:50)

Landasan utama saya adalah Weil-Kennedy dan kawan-kawan tahun 2025. Mereka menerima kumpulan *trace* lokal bila ada satu penggabungan yang diterima automaton. Prosedur itu tidak membutuhkan jam global, tetapi juga tidak memakai bukti hubungan antarlokasi.

Karya lain menyelesaikan bagian yang berbeda. Fidge dan Mattern memakai jam vektor, yang tidak disediakan OpenTelemetry. Adriansyah dan kawan-kawan mencocokkan log dengan Petri net, tetapi lognya berurutan total.

Padahal OpenTelemetry dapat merekam hubungan tersebut melalui propagasi konteks. Kontribusi saya adalah memperumum prosedur terpusat mereka dari kumpulan rantai ke graf kausal, menyusun kontrak observasinya, dan mengukur seberapa besar pengaruh sisi lintas layanan.

## Slide 5: Kontrak observasi dan alur PORV (1:05)

Prototipenya bernama PORV. Masukannya ekspor OTLP JSON. Peristiwa bisnis dikelompokkan menurut `order.id`, lalu melewati gerbang bukti sebelum diperiksa terhadap DFA.

Sisi kausal hanya diterima dari empat sumber: urutan lokal yang dijamin instrumentasi, awal *span* induk ke awal *span* anak, pengiriman ke pemrosesan pesan, dan rujukan pendahulu yang eksplisit. *Timestamp* tetap disimpan untuk pembanding, tetapi tidak pernah membentuk sisi. Peristiwa bisnis juga dicatat setelah aksinya tersimpan, bukan saat permintaan dimulai, supaya arti peristiwanya jelas.

Kelengkapan juga tidak diasumsikan. Setiap layanan menulis catatan aksi di jalur yang terpisah dari telemetri. Kalau ada aksi yang tercatat tetapi tidak muncul di ekspor, keputusannya tidak dapat disimpulkan, bukan pelanggaran.

*Cadangan: B5 untuk gerbang kelengkapan pada aplikasi eksternal.*

## Slide 6: Kesesuaian eksistensial (1:05)

Definisinya satu baris. Observasi kompatibel bila ada sedikitnya satu urutan topologis yang diterima model.

Pencarian menyimpan pasangan himpunan peristiwa yang sudah diproses dan keadaan DFA. Pada contoh ini, setelah pembayaran, pencarian mengambil pengiriman lalu notifikasi dan sampai di keadaan penerima. Cabang satunya tidak perlu dijelajahi.

Karena setiap pasangan dikunjungi sekali, jumlah konfigurasi dibatasi ukuran Q dikali n tambah satu pangkat w, dengan w lebar urutan parsial. Batas itu polinomial selama w tetap. Secara umum persoalan ini NP-*complete*, jadi biayanya tetap saya ukur di E3.

Penolakan hanya diberikan setelah pencarian tuntas. Kalau pencarian terhenti oleh batas waktu atau konfigurasi, hasilnya tidak dapat disimpulkan.

*Cadangan: B6 untuk definisi dan sketsa kompleksitas.*

## Slide 7: Rancangan evaluasi (0:55)

Ada lima eksperimen. E1 menguji kebenaran implementasi, E2 pengaruh sisi kausal dan pencarian, E3 biaya, E4 deteksi kesalahan pada aplikasi terkontrol, dan E5 integrasi dengan OpenTelemetry Demo.

Pembandingnya dipilih agar tiap faktor terpisah. *Multitrace* mencari alternatif tetapi tanpa sisi lintas layanan. Satu urutan topologis memakai sisi kausal tetapi tidak mencari alternatif. Dua pembanding lain memakai jam. Analisis prasyarat hanya memeriksa keterjangkauan.

Label acuannya juga tidak berasal dari verifier. Untuk graf kecil labelnya dari enumerasi, untuk graf sintetis yang lebih besar dari program dinamis, dan untuk kesalahan aplikasi dari catatan aksi.

Semuanya menerima masukan yang sama, dan manifest dibekukan sebelum korpus resmi dibangkitkan.

## Slide 8: Hasil E1 (0:40)

E1 membandingkan pencarian dengan enumerasi seluruh urutan topologis. Pada 1.400 graf kecil tidak ada satu pun ketidaksesuaian dan tidak ada keputusan yang ditahan. Pada 1.290 observasi aplikasi hasilnya juga sama dengan enumerasi.

Graf terbesarnya memiliki 1.260 urutan. Berkas keputusan E1 dan E2 identik per *byte* pada dua mesin. Ini bukti bahwa implementasinya benar, belum bukti bahwa pendekatannya bermanfaat. Manfaatnya diuji di E2 dan E4.

*Cadangan: B7 untuk manifest dan cara mengulang E1.*

## Slide 9: Hasil E2 (1:10)

E2 memakai 1.200 graf sintetis. Grafik kiri menunjukkan observasi yang tidak kompatibel tetapi lolos. Tanpa sisi lintas layanan, *multitrace* meloloskan 118 dari 450, atau 26,2 persen. Selain sisi itu, semua yang lain dibuat sama, jadi selisihnya adalah kontribusi informasi kausal.

Grafik kanan menunjukkan observasi kompatibel yang ditolak pada model campuran, yaitu model yang hanya menerima sebagian urutan. Satu urutan topologis menolak 145 dari 300, atau 48,3 persen. Graf dan modelnya sama, hanya pencariannya yang dihilangkan, jadi selisih ini adalah kontribusi pencarian. *Timestamp* langsung juga menolak hampir setengahnya, dan pembanding interval hanya memutuskan 37,7 persen masukan.

Manfaat ini bersyarat. Pada model yang menerima semua pertukaran, satu urutan topologis tidak pernah salah, jadi pencarian tidak memberi keuntungan. Besaran ini juga berlaku untuk generator saya, bukan untuk semua alur kerja.

*Cadangan: B1 untuk matriks lengkap dan interval kepercayaan.*

## Slide 10: Hasil E3 (0:50)

Biaya tumbuh terutama menurut lebar. Pada 20 peristiwa dan lebar 4, persentil ke-95 waktu intinya 1,21 milidetik. Konfigurasi terbanyak 5.692 dari batas satu juta, dan tidak ada pencarian yang terhenti.

Pada lebar 1, pertumbuhannya linear karena hanya ada satu urutan. Pada lebar 4 pertumbuhannya jauh lebih cepat, sesuai batas teoretis tadi.

Ada satu temuan yang berlawanan dengan harapan. Pemeriksaan lokal per layanan tidak menghemat waktu. Pada sel terbesar mediannya 24,4 mikrodetik, sedangkan tanpa pemeriksaan lokal 9,3 mikrodetik. Manfaatnya adalah penjelasan yang menyebut layanan penyebab.

*Cadangan: B2 untuk seluruh sel n dan w.*

## Slide 11: Hasil E4, pergeseran jam (1:00)

E4 menjalankan empat layanan dalam sepuluh skenario, masing-masing 30 eksekusi baru, sehingga ada 300 eksekusi. Labelnya berasal dari catatan aksi. Tabel ini memuat 90 eksekusi benar yang buktinya lengkap, yaitu dari S1, S2, dan percobaan ulang yang berhasil.

Saat jam selaras, tidak ada strategi yang memberi alarm palsu. Begitu jam digeser 100 milidetik, *timestamp* langsung menolak seluruh 90 eksekusi benar. Keputusan verifier eksistensial tidak berubah, bahkan pada pergeseran lima menit.

Pembanding interval memang tidak salah, tetapi pada k sama dengan satu cakupannya turun dari 86 persen menjadi nol. Ia aman karena tidak memutuskan apa pun. Karena itu galat selalu saya laporkan bersama cakupan.

*Cadangan: B4 untuk seluruh pergeseran dan nilai k.*

## Slide 12: Hasil E4, batas S7 (1:10)

Sekarang bagian yang tidak menguntungkan verifier saya. Kolom S7 bernilai nol.

Pada S7, pengiriman benar-benar terjadi sebelum pembayaran berhasil, dan itu dibuktikan catatan aksi. Tetapi tidak ada sisi kausal di antara keduanya. Graf masih mengizinkan urutan pembayaran lebih dulu, sehingga verifier menerima. Ini konsekuensi definisi eksistensial, bukan kesalahan implementasi.

*Timestamp* menangkap S7 karena semua layanan memakai satu jam yang andal. Analisis prasyarat juga menangkapnya karena tidak ada lintasan, tetapi melewatkan S11b. Angka 18 pada satu urutan topologis bukan kemampuan deteksi. Urutannya kebetulan ditentukan oleh identitas *span* yang acak.

Jadi pada kesalahan aplikasi, verifier eksistensial unggul atas *multitrace* 60 banding 0, kalah dari *timestamp* 0 banding 30, dan imbang dengan prasyarat 30 banding 30.

*Cadangan: B3 untuk seluruh skenario dan nilai p.*

## Slide 13: Hasil E5 (0:55)

E5 menerapkan kontrak yang sama pada aplikasi pihak lain, yaitu jalur checkout, Kafka, dan accounting di OpenTelemetry Demo 2.0.2. Ada tiga titik yang dicatat: publikasi dimulai, klien melaporkan sukses, dan accounting selesai memproses. Seluruh 30 pesanan normal terkumpul lengkap dan diterima.

Pada 180 varian pergeseran jam, *timestamp* menolak 31, hampir semuanya ketika jam accounting mundur lima menit, sedangkan verifier eksistensial tidak berubah. Pada 60 varian kehilangan telemetri, semua strategi menahan keputusan.

Klaim E5 hanya integrasi. Kedua urutan normal diterima model, sehingga E5 tidak menunjukkan manfaat pencarian. Kesalahan bisnis juga tidak diuji di sini.

*Cadangan: B5 untuk titik pencatatan dan penutupan pengumpulan.*

## Slide 14: Panduan memilih strategi (0:45)

Dari hasil tersebut, tidak ada satu strategi yang selalu terbaik. Kalau jam tidak terjamin tetapi sisi kausal terekam, pakai verifier eksistensial. Kalau jam selaras dan batas galatnya diketahui, interval *timestamp* dapat menangkap S7. Kalau ada aturan bahwa A wajib menjadi pendahulu B, tambahkan analisis prasyarat.

Kalau model menerima semua pertukaran, satu urutan topologis sudah cukup. Dan kalau telemetrinya tidak lengkap, keputusan sebaiknya ditahan.

Harga PORV bukan waktu komputasi, melainkan instrumentasi yang harus ditulis pengembang: titik bisnis, identitas alur, rujukan pendahulu, dan rekonsiliasi kelengkapan.

## Slide 15: Batas penelitian (0:30)

Batas utamanya ada di tabel ini. Verifikasi masih *offline*, kontraknya diinstrumentasi manual, dan S7 tetap tidak terdeteksi. Model sintetisnya acak, layanan E4 berjalan pada satu mesin, dan E5 hanya mencakup jalur normal. Setiap batas itu mempersempit klaim yang saya buat.

## Slide 16: Kesimpulan dan saran (0:40)

Untuk ketiga aspek tadi: observasi OpenTelemetry dapat dibentuk menjadi graf kausal bila kontraknya terpenuhi. Kompatibilitasnya dapat diperiksa dengan benar dan murah pada profil yang diuji. Sisi kausal dan pencarian bermanfaat pada kondisi yang berbeda, dan S7 menandai batas deteksinya.

Langkah berikutnya adalah model alur kerja nyata, kesalahan bisnis eksternal, jam yang benar-benar terpisah, dan pemeriksaan *streaming*. Terima kasih. Saya siap menerima pertanyaan Bapak/Ibu.

---

## Petunjuk membuka slide cadangan

| Bila ditanya tentang | Buka | Halaman PDF |
| --- | --- | --- |
| Matriks E2, interval kepercayaan, FPR 0,193 dan 0,483 | B1 | 17 |
| Waktu dan konfigurasi per n dan w | B2 | 18 |
| Keputusan per skenario, McNemar, Holm | B3 | 19 |
| Pergeseran jam, nilai k, risiko dan cakupan | B4 | 20 |
| Kafka, kelengkapan, arti a, c, dan p | B5 | 21 |
| Definisi formal, NP-*complete*, bukti batas | B6 | 22 |
| *Commit*, *seed*, *hash*, cara mengulang | B7 | 23 |
| Referensi | B8 | 24 |

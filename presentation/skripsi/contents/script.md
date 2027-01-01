# Naskah Presentasi Sidang Skripsi (14 slide utama, sekitar 9:05 menit)

> **Target:** paling lama 10 menit, sudah termasuk ruang untuk jeda dan menunjuk slide. Waktu bicara di bawah ini dihitung dari jumlah kata dengan tempo sekitar 102 kata per menit. Slide B1–B4 hanya dibuka saat tanya jawab.
> **Gaya:** bahasa sehari-hari. Istilah formal disimpan untuk tanya jawab; padanannya ada di [`defense-master-guide.md`](../../../docs/defense/defense-master-guide.md).
> **Sumber angka:** `content/skripsi/tables/` dan `results/laptop-1/`.
> Nomor slide sama dengan nomor halaman PDF. Baris *Cadangan* tidak dibacakan.

| Slide | Durasi | Waktu berjalan |
| --- | --- | --- |
| 1 Judul | 0:15 | 0:15 |
| 2 Konteks | 0:45 | 1:00 |
| 3 Masalah dan gagasan | 0:50 | 1:50 |
| 4 Rumusan masalah | 0:35 | 2:25 |
| 5 Cara kerja PORV | 0:50 | 3:15 |
| 6 Desain eksperimen | 0:45 | 4:00 |
| 7 Hasil 1 | 0:50 | 4:50 |
| 8 Hasil 2 | 0:55 | 5:45 |
| 9 Hasil 3 | 0:55 | 6:40 |
| 10 Hasil 4 | 0:45 | 7:25 |
| 11 Studi kasus | 0:45 | 8:10 |
| 12 Kesimpulan | 0:30 | 8:40 |
| 13 Keterbatasan dan penelitian lanjutan | 0:20 | 9:00 |
| 14 Penutup | 0:05 | 9:05 |

**Bila waktu menipis:** persingkat slide 6 dan 13. Jangan lewati slide 11, karena batas itu hampir pasti ditanyakan.

---

## Slide 1: Judul (0:15)

Selamat pagi/siang Bapak/Ibu. Saya Sultan Devino Suyudi. Skripsi saya tentang cara memeriksa apakah beberapa layanan bekerja sesuai alur, tanpa harus memercayai jam masing-masing layanan.

## Slide 2: Konteks (0:45)

Bayangkan kita memesan barang. Di belakang layar, satu pesanan ditangani empat layanan: pemesanan, pembayaran, pengiriman, dan notifikasi. Pengiriman dan notifikasi sama-sama menunggu pembayaran, tetapi keduanya tidak saling menunggu. Jadi mana yang lebih dulu tidak masalah.

Layanan-layanan ini saling berkirim pesan tanpa harus saling menunggu, dan masing-masing punya jamnya sendiri. Pengembang punya aturan, misalnya bayar dulu, baru kirim. Kejadian di tiap layanan direkam dengan OpenTelemetry, sebuah standar yang umum dipakai.

Pertanyaannya sederhana: dari rekaman itu, apakah pesanan ini mengikuti aturan?

## Slide 3: Masalah dan gagasan (0:50)

Cara paling mudah adalah mengurutkan rekaman menurut jam. Masalahnya, jam bisa menipu. Di contoh ini, jam layanan pengiriman tertinggal 400 milidetik. Pengiriman tampak terjadi sebelum pembayaran, padahal tidak. Aplikasi yang benar jadi dianggap salah. Jam di komputer yang berbeda memang tidak dijamin sama.

Gagasan saya adalah mengikuti sebab-akibat. Layanan pengiriman ikut mencatat pembayaran mana yang memicunya. Alat yang saya buat, namanya PORV, memakai catatan hubungan ini dan mengabaikan jam. Ibaratnya, kita tidak bertanya jam berapa barang dikirim, tetapi pengiriman ini karena pembayaran yang mana.

## Slide 4: Rumusan masalah (0:35)

Ada tiga hal yang saya teliti. Pertama, apakah rekaman bisa disusun menjadi hubungan sebab-akibat. Kedua, apakah kesesuaiannya bisa diperiksa, juga ketika rekamannya tidak lengkap. Ketiga, seberapa besar manfaatnya dan kesalahan apa yang masih lolos.

Satu hal penting: sesuai dengan alur kerja tidak sama dengan aplikasinya benar. Keduanya saya nilai terpisah. Alasannya akan terlihat di studi kasus nanti.

## Slide 5: Cara kerja PORV (0:50)

PORV bekerja dalam empat langkah: mengumpulkan rekaman satu pesanan, menghubungkan kejadian menurut sebab-akibat, mencari urutan yang mungkin, lalu memutuskan.

Kalau ada satu saja urutan yang masuk akal dan diterima aturan, hasilnya sesuai. Pada pesanan tadi, urutannya bisa kirim dulu baru notifikasi, atau sebaliknya. Keduanya diterima, jadi pesanan itu sesuai. Kalau tidak ada satu pun, hasilnya tidak sesuai. Kalau rekamannya tidak lengkap, PORV tidak menebak. Ia menjawab tidak dapat disimpulkan.

Dasarnya adalah teori Weil-Kennedy dan kawan-kawan. Yang saya tambahkan adalah hubungan antarlayanan dari OpenTelemetry.

*Cadangan: B4 untuk definisi formal dan batas pencarian.*

## Slide 6: Desain eksperimen (0:45)

Saya mengujinya di tiga tempat. Data buatan untuk menguji kebenaran, manfaat, dan waktu. Graf di sini berarti kumpulan kejadian beserta hubungannya. Aplikasi pemesanan dengan 300 eksekusi, yang enam dari sepuluh skenarionya sengaja dibuat salah. Lalu OpenTelemetry Demo, aplikasi buatan pihak lain, untuk melihat apakah PORV bisa dipasang di sana.

Pembandingnya masing-masing menghilangkan satu hal atau memakai jam. Yang pertama membuang hubungan antarlayanan. Yang kedua hanya mencoba satu urutan. Yang ketiga percaya pada jam. Jawaban acuannya dihitung terpisah, bukan dari PORV.

## Slide 7: Hasil 1 (0:50)

Hasil pertama, PORV benar dan cepat. Pada 1.400 graf kecil, keputusannya selalu sama dengan mencoba semua urutan satu per satu. Cara coba semua itu pasti benar, tetapi hanya sanggup untuk graf kecil, jadi saya pakai sebagai kunci jawaban.

Waktunya naik ketika kejadian bertambah, dan lebih cepat lagi naiknya ketika banyak kejadian berjalan bersamaan. Pada ukuran terbesar yang diuji, 95 persen pemeriksaan selesai dalam 1,21 milidetik atau kurang. Angka ini berlaku untuk alur kerja kecil, sampai 20 kejadian. Ketika rekamannya sengaja dihilangkan, PORV tidak memutuskan, pada 30 dari 30 eksekusi.

## Slide 8: Hasil 2 (0:55)

Hasil kedua menunjukkan apa yang membuat PORV tepat. Batang merah adalah akibat kalau satu bagian PORV dihilangkan. Makin pendek makin baik. Di kiri, kalau hubungan antarlayanan dibuang, 118 dari 450 pelanggaran lolos, atau 26,2 persen.

Di kanan, kalau hanya satu urutan yang dicoba, 145 dari 300 graf yang sebenarnya sesuai malah ditolak, atau 48,3 persen.

Namun manfaat pencarian ini bersyarat. Ia hanya muncul kalau aturannya menerima sebagian urutan saja. Kalau semua urutan boleh, mencoba satu saja sudah cukup. Jadi angka ini berlaku untuk data buatan saya, bukan untuk semua sistem.

*Cadangan: B1 untuk tabel lengkap dan interval kepercayaan.*

## Slide 9: Hasil 3 (0:55)

Hasil ketiga, apa yang terjadi kalau jam bergeser. Ini 90 eksekusi yang benar. Jadi angka yang diharapkan di tabel ini adalah nol. Begitu jam digeser 100 milidetik, cara yang memakai urutan jam menolak semuanya. PORV tidak menolak satu pun, bahkan pada pergeseran lima menit. Versi jam dengan batas galat memang tidak salah, tetapi setelah jam bergeser ia tidak memutuskan apa pun.

Pada OpenTelemetry Demo, 30 pesanan berhasil diperiksa. Dari 180 varian geser jam, urutan jam menolak 31 dan PORV nol. Di sini yang diuji hanya pesanan normal, jadi ini bukti integrasi, bukan bukti deteksi kesalahan.

*Cadangan: B3 untuk semua pergeseran dan batas galat.*

## Slide 10: Hasil 4 (0:45)

Sekarang kesalahan yang benar-benar terjadi di aplikasi. Dari 180 eksekusi yang salah, PORV menangkap 150. Tanpa hubungan antarlayanan, yang tertangkap hanya 90. Selisih 60 itu adalah pengiriman yang mendahului pembayaran dan hubungannya terekam.

Urutan jam menangkap semuanya. Itu wajar, karena di percobaan ini semua layanan memakai satu jam yang sama. Di slide sebelumnya kita lihat akibatnya kalau jam itu bergeser.

Yang perlu dibahas adalah baris terakhir. Di situ PORV mendapat nol. Kesalahannya ada, tetapi lolos. Saya jelaskan di slide berikutnya.

*Cadangan: B2 untuk semua skenario, semua pembanding, dan uji statistik.*

## Slide 11: Studi kasus (0:45)

Di kasus ini, barang memang dikirim sebelum dibayar. Itu gambar di kiri. Tetapi tidak ada rekaman yang menghubungkan pengiriman dengan pembayaran. Di kanan, keduanya hanya terhubung ke pesanan. Dari rekamannya, urutan bayar lalu kirim masih mungkin, sehingga PORV menerima. Inilah alasan saya membedakan sesuai dengan benar.

Ini batas dari pendekatannya, bukan kesalahan program. Kasus ini bisa ditangkap dengan jam yang andal, atau dengan aturan tambahan, yaitu pengiriman wajib dipicu pembayaran. Jadi, PORV hanya bisa menilai hubungan yang terekam.

*Cadangan: B2 untuk baris S7.*

## Slide 12: Kesimpulan (0:30)

Kesimpulannya, rekaman OpenTelemetry bisa disusun menjadi hubungan sebab-akibat, asalkan pengembang menambahkan pencatatannya. Ini berhasil di dua aplikasi. Kesesuaiannya bisa diperiksa dengan benar dan cepat pada ukuran yang diuji. Hubungan antarlayanan mencegah pelanggaran lolos, dan pencarian mencegah penolakan keliru pada aturan tertentu.

Batasnya juga jelas: pelanggaran urutan yang hubungannya tidak terekam tetap lolos.

## Slide 13: Keterbatasan dan penelitian lanjutan (0:20)

Manfaat pencarian baru terbukti pada data buatan. Aplikasi pemesanan berjalan di satu mesin, dan beban pencatatan belum saya ukur. Langkah berikutnya adalah mencoba alur kerja nyata, layanan di beberapa mesin, dan pemeriksaan langsung saat aplikasi berjalan.

## Slide 14: Penutup (0:05)

Terima kasih. Saya siap menerima pertanyaan Bapak/Ibu.

---

## Petunjuk membuka slide cadangan

| Bila ditanya tentang | Buka | Halaman PDF |
| --- | --- | --- |
| Matriks E2, interval kepercayaan, FPR 0,193 dan 0,483 | B1 | 15 |
| Keputusan per skenario, McNemar, Holm | B2 | 16 |
| Pergeseran jam, nilai k, cakupan | B3 | 17 |
| Definisi formal, NP-*complete*, bukti batas | B4 | 18 |

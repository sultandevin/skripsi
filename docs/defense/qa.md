# Bank Pertanyaan Sidang

Berkas ini berisi daftar pertanyaan yang mungkin diajukan penguji saat sidang, lengkap dengan contoh jawaban dan rujukan buktinya. Saat berlatih, baca dulu baris **Sederhananya** agar paham maksudnya, lalu latih **Jawaban** dengan suara keras selama 30–60 detik (sekitar 50–100 kata). Kalimat pertama selalu langsung menjawab pertanyaan, dan sisanya bukti. Semua angka berasal dari `content/skripsi/tables/` dan `results/laptop-1/`.

**Jika diminta merangkum dalam satu kalimat:** "PORV memeriksa apakah ada minimal satu urutan kejadian yang sesuai sebab-akibat (sisi kausal) dan diterima model alur kerja, sehingga hasilnya tidak bergantung pada jam, tetapi kesalahan yang tidak meninggalkan sisi kausal tetap bisa lolos."

**Istilah singkat, untuk dipahami dan dijelaskan hanya bila ditanya:**

- **Graf kausal:** bagan peristiwa beserta hubungan sebab-akibatnya. Satu hubungan disebut sisi.
- **Ideal urutan:** kumpulan peristiwa yang sudah diproses tanpa melompati pendahulunya.
- **Lebar (w):** jumlah terbanyak peristiwa yang tidak saling berurutan.
- **DFA:** aturan alur kerja yang ditulis sebagai status dan perpindahannya.
- **NP-*hard*:** golongan masalah yang waktunya bisa membengkak cepat saat datanya membesar.
- ***Oracle*:** jawaban acuan yang dibuat terpisah dari PORV.
- **Kelas *mixed* (campuran):** kasus yang sebagian urutannya diterima aturan dan sebagian lagi ditolak.
- ***Multitrace*:** pembanding yang hanya melihat urutan di dalam tiap layanan.
- **FPR dan FNR:** bagian kasus yang seharusnya diterima tetapi ditolak, dan bagian yang seharusnya ditolak tetapi lolos. FN adalah jumlah yang lolos itu.
- **P95:** batas waktu yang dipenuhi 95 persen pengukuran.
- **McNemar dan koreksi Holm:** uji untuk membandingkan dua metode pada data yang sama, dan pengetatan batasnya karena ada banyak uji.
- ***Span* dan *trace*:** satu langkah yang terekam, dan kumpulan langkahnya.
- ***Offset*:** nomor urut pesan di Kafka.
- ***Seed*:** angka awal pengacakan, supaya data acak bisa dibuat ulang.
- **SHA-256:** sidik jari berkas untuk memastikan isinya sama.
- ***Preprint*:** naskah ilmiah yang belum ditelaah sejawat (*peer review*).

---

## A. Metodologi dan formalisme

### Q1. Apa kebaruan penelitian ini dibanding Weil-Kennedy dkk.?
**Sederhananya:** Peneliti sebelumnya hanya melihat urutan kerja di dalam masing-masing layanan, seperti melihat catatan kasir dan dapur secara terpisah tanpa tahu apakah pembayaran selesai sebelum dapur mulai memasak. Penelitian ini ikut menyambungkan hubungan sebab-akibat antarlayanan, menuliskannya dengan aturan pencatatan OpenTelemetry, lalu mengukur seberapa besar sambungan itu membantu.
**Jawaban:** "Prosedur dasarnya memang milik mereka; yang saya tambahkan adalah graf kausal, kontrak OpenTelemetry, dan pengukuran manfaatnya. Observasi mereka berupa satu rantai per lokasi. Saya memperumumnya menjadi graf yang juga memuat sisi lintas layanan. Tanpa sisi itu, 118 dari 450 observasi yang tidak kompatibel lolos. Pencarian atas ideal urutan sendiri sudah dikenal, jadi tidak saya klaim sebagai algoritma baru."
**Bukti:** Bagian 2.5 dan 2.8, Tabel 2.1, Tabel 4.2. **Buka:** B4, lalu B1.

### Q2. Mengapa eksistensial? Mengapa tidak mewajibkan semua urutan diterima?
**Sederhananya:** Catatan sistem hanya memberi tahu urutan mana yang masih mungkin terjadi, bukan selalu urutan persisnya. Kalau pengiriman dan pembayaran tidak punya catatan sebab-akibat, menuntut semua kemungkinan urutan menjadi benar akan menolak pesanan yang sebenarnya normal. Jadi PORV cukup mencari apakah ada satu penjelasan urutan yang masih diizinkan aturan.
**Jawaban:** "Karena observasi hanya memberi tahu urutan mana yang mungkin, dan saya menanyakan apakah ada penjelasan yang diizinkan model. Bila semua urutan harus diterima, pengiriman yang tidak terurut terhadap pembayaran akan ditolak walaupun kenyataannya benar. Semantik universal menjawab pertanyaan yang lebih kuat. Harga pilihan ini adalah S7, yaitu pengiriman sebelum pembayaran tanpa sisi kausal, dan itu saya laporkan sebagai batas, bukan saya sembunyikan."
**Bukti:** Bagian 2.6, `docs/adr/0001-existential-workflow-conformance.md`. **Buka:** B4.

### Q3. Masalahnya NP-*complete*. Mengapa Anda mengklaim polinomial?
**Sederhananya:** Kalau ada banyak kejadian yang berjalan bersamaan tanpa saling menunggu, kombinasi urutan yang harus diperiksa bisa membengkak sangat cepat. Namun di penelitian ini, jumlah jalur yang berjalan paralel itu kecil dan dibatasi. Selama jumlah jalurnya tetap kecil, lama pemeriksaannya masih tumbuh wajar.
**Jawaban:** "Polinomialnya hanya berlaku untuk lebar tetap, yakni saat jumlah peristiwa yang tidak saling berurutan dibatasi. Secara umum persoalan ini NP-*hard*, bahkan untuk bahasa tetap (ab)\* menurut Amarilli dan Paperman. Himpunan peristiwa yang sudah diproses selalu berupa ideal urutan. Menurut teorema Dilworth, graf berlebar w terbagi menjadi w rantai, sehingga jumlah ideal paling banyak (n+1)^w. Pangkatnya tetap bergantung pada w, jadi lebar besar tetap mahal."
**Bukti:** Persamaan 3.1, Bagian 3.2.3. **Buka:** B4.

### Q4. Apa hubungan batas Anda dengan batas Weil-Kennedy?
**Sederhananya:** Rumus batas langkah kerja saya sama persis dengan rumus peneliti sebelumnya kalau tiap layanan berjalan sendiri tanpa saling terhubung. Begitu kita menambahkan sambungan antarlayanan, banyak urutan menjadi mustahil, sehingga pilihan yang perlu diperiksa hanya bisa berkurang, tidak bertambah.
**Jawaban:** "Keduanya sama bila grafnya hanya berisi rantai lokal per layanan. Batas Weil-Kennedy adalah hasil kali panjang *trace* tambah satu, dikalikan jumlah keadaan. Batas saya memakai rantai Dilworth, yaitu pembagian graf menjadi beberapa jalur berurutan. Begitu ada sisi lintas layanan, sebagian kombinasi prefiks menjadi tidak sah, sehingga jumlah ideal hanya dapat berkurang."
**Bukti:** Bagian 2.5 dan 3.2.3. **Buka:** B4.

### Q5. Mengapa DFA, bukan LTL atau Petri net?
**Sederhananya:** Alur pesanan yang ingin diperiksa di sini pendek dan sederhana, jadi lebih mudah digambar sebagai perpindahan dari satu status ke status lain. Bentuk itu juga langsung cocok dengan metode acuan saya. Metode lain memang menjawab kebutuhan yang berbeda, dan kecepatannya tidak saya bandingkan di sini.
**Jawaban:** "Karena alur kerja yang diperiksa kecil dan berhingga, dan DFA mudah ditulis pengembang sebagai YAML. Weil-Kennedy juga memakai automata, sehingga prosedurnya langsung berlaku. Sementara itu, *alignment* Petri net menghitung biaya penyimpangan dari log berurutan total, sedangkan saya menanyakan ada atau tidaknya urutan yang diterima. Saya tidak membandingkan kinerja dengan keduanya."
**Bukti:** Bagian 2.7, Listing 3.1. **Buka:** B4.

### Q6. Bukankah *oracle* Anda melingkar, karena labelnya mengikuti definisi verifier?
**Sederhananya:** Kekhawatiran itu wajar: jangan sampai kita menilai pekerjaan sendiri dengan kunci jawaban buatan sendiri. Untuk mengecek apakah programnya bebas salah hitung, kunci jawabannya dibuat dengan cara lain yang lebih sederhana, yakni mencoba semua urutan satu per satu. Untuk mengecek apakah kesalahan aplikasi benar-benar tertangkap, kunci jawabannya diambil dari catatan kejadian asli, dan di situ PORV tidak selalu menang.
**Jawaban:** "Sebagian benar, dan karena itu saya memisahkan dua label. *Oracle* enumerasi tidak memakai pencarian yang diuji, jadi E1 tetap sah sebagai uji implementasi. Namun label E2 memang mengikuti definisi eksistensial, sehingga nilai c pasti nol dan uji McNemar di E2 hanya eksploratif. Kemampuan mendeteksi kesalahan aplikasi dinilai di E4 dengan label dari catatan aksi. Di sana verifier saya memang tidak selalu menang."
**Bukti:** Bagian 3.4.4, 4.4, dan 4.6. **Buka:** B1, lalu B2.

### Q7. Mengapa namanya verifikasi *runtime* kalau pemeriksaannya *offline*?
**Sederhananya:** Sebutan *runtime* berarti yang diperiksa adalah bukti dari jalannya aplikasi yang sesungguhnya, bukan sekadar membaca kode program. Pemeriksaannya memang dilakukan setelah catatan selesai dikumpulkan, seperti meninjau rekaman setelah kejadian berakhir.
**Jawaban:** "Karena buktinya berasal dari eksekusi nyata aplikasi, bukan dari model atau kode. Literatur verifikasi *runtime* juga mencakup pemeriksaan rekaman secara *offline*. PORV baru memutuskan setelah ekspor ditutup. Jadi saya tidak mengklaim pemantauan *streaming* atau pencegahan pelanggaran saat aplikasi berjalan; itu masuk ke bagian saran."
**Bukti:** Bagian 1.3 butir 3, Bagian 2.6, Bagian 5.2 butir 4. **Buka:** slide 13 dan Bagian 4.9 skripsi.

## B. Eksperimen dan statistik E1–E3

### Q8. Apa yang dibuktikan E1? Mengapa hanya sampai n = 8?
**Sederhananya:** Percobaan pertama ini hanya memastikan program PORV tidak salah hitung, bukan membuktikan bahwa alat ini bermanfaat. Ukurannya sengaja dibuat kecil supaya komputer masih sanggup mencoba semua kemungkinan urutan sebagai pembanding.
**Jawaban:** "E1 membuktikan implementasinya sesuai definisi, bukan bahwa pendekatannya berguna. Ukurannya kecil karena *oracle* mengenumerasi semua urutan, dan graf terbesar saja sudah memiliki 1.260 urutan. Dari 1.400 graf, 880 kompatibel dan 520 tidak, tanpa satu pun ketidaksesuaian. Sebanyak 160 kombinasi dilewati karena struktur atau *seed*-nya tidak dapat dibangkitkan, dan itu tetap dicatat."
**Bukti:** Tabel 4.1, `synthetic/suite.csv`. **Buka:** `results/laptop-1/RUN-REPORT.md`.

### Q9. Skripsi menyebut FPR topologis 0,483, tetapi laporan menyebut 0,193. Mana yang benar?
**Sederhananya:** Keduanya berasal dari 145 kesalahan yang sama, hanya pembaginya berbeda. Kalau dibagi ke seluruh 750 kasus yang cocok, hasilnya tampak lebih kecil. Tetapi kalau hanya dibagi ke 300 kasus kelas campuran, yang hanya sebagian urutannya diterima, hasilnya jauh lebih tinggi dan lebih jelas menunjukkan kapan pencarian dibutuhkan.
**Jawaban:** "Keduanya benar, hanya penyebutnya berbeda. Kesalahannya sama, yaitu 145 graf. Bila dibagi 300 graf kelas *mixed*, FPR-nya 0,483. Bila dibagi seluruh 750 graf kompatibel, hasilnya 0,193. Saya menonjolkan kelas campuran karena pada kelas *all* nilainya memang nol, dan mencampur keduanya menyembunyikan kapan pencarian berguna."
**Bukti:** Tabel 4.2, `synthetic/confusion.csv`. **Buka:** B1.

### Q10. Model acak Anda sengaja dibuat campuran. Bukankah angka 48,3% itu buatan?
**Sederhananya:** Betul, angka pasti 48,3% itu bergantung pada aturan buatan di komputer, bukan data perusahaan nyata. Jadi angka itu tidak bisa digeneralisasi ke semua sistem. Pelajaran utamanya adalah polanya: mencari urutan alternatif hanya membantu ketika sebuah aturan pilih-pilih soal urutan kejadian.
**Jawaban:** "Besarannya memang bergantung pada generator, dan saya tidak menggeneralisasinya. Himpunan keadaan penerima dipilih agar setiap kelas berjumlah cukup. Yang dapat diambil adalah polanya: pencarian berguna bila model hanya menerima sebagian urutan, dan tidak berguna bila semua pertukaran diterima. Frekuensi model campuran pada sistem nyata tidak diuji; itu menjadi saran pertama saya."
**Bukti:** Bagian 4.9 butir 1, Bagian 5.2 butir 1. **Buka:** B1.

### Q11. Mengapa n maksimum 20, w maksimum 4, dan DFA hanya delapan keadaan?
**Sederhananya:** Penelitian ini menargetkan alur kerja kecil untuk satu pesanan, bukan seluruh catatan produksi raksasa. Jumlah status di aturan yang diuji juga kecil. Jadi untuk alur besar dengan ratusan kejadian atau banyak jalur bersamaan, alat ini memang belum diuji di sini.
**Jawaban:** "Profil itu mewakili alur kerja kecil per pesanan yang menjadi sasaran, bukan satu *trace* produksi yang besar. Bab III menargetkan profil 2 sampai 16 keadaan, tetapi korpus resmi E2 dan E3 memakai delapan keadaan, sedangkan E1 memakai empat. Jadi pengaruh ukuran DFA tidak saya ukur. Lebar 8 dan graf dengan ratusan peristiwa juga berada di luar eksperimen."
**Bukti:** Bagian 3.4.2 dan 4.2; `experiments/manifest-final.json` pada PORV, kunci `states`. **Buka:** slide 7 dan Tabel 4.5 skripsi.

### Q12. Pemeriksaan lokal justru lebih lambat. Mengapa dipertahankan?
**Sederhananya:** Pemeriksaan awal di tiap layanan memang menambah sedikit waktu pada kasus yang lolos, karena akhirnya tetap harus dicek secara penuh. Untungnya, kalau satu layanan sudah jelas melanggar aturan, alat ini bisa langsung menolak sambil menyebut layanan mana yang bermasalah.
**Jawaban:** "Karena manfaatnya penjelasan, bukan kecepatan. Pada n = 20 dan w = 4, mediannya naik dari 9,3 menjadi 24,4 mikrodetik, sebab observasi kompatibel tetap harus menjalani pencarian penuh. Sebagai gantinya, 202 dari 450 observasi tidak kompatibel langsung ditolak sambil menyebut nama layanan penyebab. Keputusan akhirnya sama. Bila hanya membutuhkan kecepatan, ada opsi `--no-local`."
**Bukti:** Bagian 4.4 dan 4.5. **Buka:** slide 7 dan Tabel 4.5 skripsi.

### Q13. Mengapa hasil waktu di mesin awan berbeda?
**Sederhananya:** Komputer yang berbeda wajar menyelesaikan hitungan dengan kecepatan berbeda. Yang penting, keputusan diterima atau ditolaknya sama persis sampai ke isi berkasnya. Karena itu yang dibahas adalah pola pertumbuhannya saat data membesar, bukan angka waktunya yang pasti.
**Jawaban:** "Waktunya memang bergantung pada mesin, tetapi keputusannya tidak. P95 tertinggi adalah 1,21 milidetik di laptop dan 0,82 milidetik di mesin awan. Jumlah konfigurasinya sama persis, dan berkas keputusan E1 maupun E2 identik per *byte*. Karena itu yang saya tafsirkan adalah pola terhadap n dan w, bukan angka absolutnya."
**Bukti:** Bagian 4.2, 4.5, dan 4.9 butir 5; `results/final-1/`. **Buka:** `results/laptop-1/RUN-REPORT.md`.

## C. Aplikasi terkontrol dan S7 (E4)

### Q14. S7 jelas salah, tetapi verifier Anda menerimanya. Bukankah alat ini gagal?
**Sederhananya:** Ya, untuk kasus seperti S7, pemeriksaan ini memang punya titik buta. Pada S7 barang dikirim sebelum pembayaran, tetapi tidak ada catatan sebab-akibat di antara keduanya, sehingga urutan bayar dulu masih terlihat mungkin. Kalau bisnis mewajibkan pembayaran mendahului pengiriman, perlu pemeriksaan tambahan khusus prasyarat.
**Jawaban:** "Untuk kesalahan seperti S7, ya, verifier eksistensial tidak cukup. Pengiriman terjadi sebelum pembayaran, tetapi tidak ada sisi yang merekamnya, sehingga urutan pembayaran lebih dulu masih mungkin. Seluruh 30 eksekusi S7 lolos, dan itulah 30 FN saya. Bila bisnis mewajibkan pembayaran sebagai pendahulu, analisis prasyarat menangkap ketiga puluhnya. Secara keseluruhan verifier menangkap 150 dari 180 kesalahan, dan 30 sisanya seluruhnya S7. S11b yang dilewatkan analisis prasyarat justru tertangkap, jadi keduanya saling melengkapi."
**Bukti:** Tabel 4.6 dan 4.7, Bagian 4.6. **Buka:** slide 11, lalu B2.

### Q15. *Timestamp* mendeteksi 180 dari 180 kesalahan. Mengapa tidak dipakai saja?
**Sederhananya:** Mengurutkan memakai jam memang bisa dipakai kalau semua layanan berbagi satu jam yang pasti akurat dan kita menanyakan urutan aslinya. Masalahnya, saat jam di E4 digeser 100 milidetik ke arah yang sengaja dipilih untuk menyulitkan, cara itu menolak semua pesanan yang sebenarnya benar. Arah sebaliknya tidak diuji di E4.
**Jawaban:** "Boleh, bila jamnya terjamin selaras dan yang ditanyakan adalah urutan yang benar-benar terjadi. PORV menanyakan hal lain, yaitu apakah ada urutan yang diterima model. Tanpa pergeseran jam pun, pada E2 *timestamp* menolak 147 dari 300 graf kompatibel di kelas campuran. Pada E4 semua layanan memakai satu jam mesin, jadi kondisinya ideal bagi *timestamp*. Setelah pergeseran 100 milidetik, ia menolak seluruh 90 eksekusi benar. Perlu dicatat, arah pergeserannya sengaja menekan: payment dan notification maju, shipping mundur, sehingga jarak relatif payment dan shipping berubah 200 milidetik. Arah sebaliknya tidak diuji di E4."
**Bukti:** Tabel 4.2 dan 4.9, Bagian 4.2; `internal/shop/evaluate.go:47`. **Buka:** B3.
> Dugaan, bukan hasil: pada arah sebaliknya eksekusi benar mungkin tidak tertolak, tetapi kesalahan seperti S4 dapat tertutupi.

### Q16. Satu urutan topologis menangkap 18 dari 30 S7. Berarti lebih baik daripada PORV?
**Sederhananya:** Tidak, angka 18 itu murni kebetulan. Karena pembayaran dan pengiriman tidak tercatat mana yang duluan, alat itu memilihnya berdasarkan nomor acak. Di kasus lain, cara menebak seperti itu justru sering menolak pesanan yang seharusnya diterima.
**Jawaban:** "Tidak, angka 18 itu kebetulan. Pada S7 pembayaran dan pengiriman tidak terurut, sehingga pemenangnya ditentukan oleh identitas *span* yang dibangkitkan acak. McNemar memang memberi 0 banding 18 dengan p terkoreksi 5,3 × 10⁻⁵. Namun bermakna secara statistik tidak sama dengan mampu mendeteksi. Strategi yang sama justru menolak 145 dari 300 observasi kompatibel di E2."
**Bukti:** Bagian 4.6, Tabel 4.8. **Buka:** B2.

### Q17. Bagaimana S7 dibuat? Apakah urutannya alami?
**Sederhananya:** S7 memang sengaja dibuat untuk menguji titik buta PORV. Pengaman urutan dimatikan, pembayaran dan pengiriman dipanggil bersamaan, lalu pembayaran ditahan sebentar supaya pengiriman pasti tercatat lebih dulu. Jadi tujuannya bukan menggambarkan seberapa sering masalah itu terjadi di sistem nyata.
**Jawaban:** "S7 adalah kesalahan yang sengaja disuntikkan. Penegakan prasyarat dimatikan, lalu pembayaran dan pengiriman dipanggil bersamaan. Pembayaran diberi jeda tambahan 150 milidetik agar pengiriman pasti tersimpan lebih dulu, di luar jeda acak 5 sampai 20 milidetik yang berlaku untuk semua layanan. Jeda 150 milidetik ini tertulis di Bagian 4.1. Jadi S7 menguji apakah kesalahan tersebut terdeteksi, bukan seberapa sering ia terjadi."
**Bukti:** `internal/shop/scenario.go:103–114`, Bagian 3.4.1 dan 4.1. **Buka:** B2.

### Q18. Mengapa McNemar, dan mengapa koreksi Holm?
**Sederhananya:** Semua metode menilai daftar pesanan yang sama persis, jadi yang perlu dibandingkan cukup kasus yang jawabannya berbeda. Karena ada sepuluh perbandingan sekaligus, batas penilaian statistiknya diperketat supaya kita tidak tertipu hasil yang hanya kebetulan.
**Jawaban:** "Karena semua strategi menilai eksekusi yang sama, jadi datanya berpasangan dan yang informatif adalah pasangan yang tidak selaras. Saya memakai versi eksak dua sisi. Ada lima pembanding pada dua kelas aplikasi, sehingga sepuluh uji dalam satu keluarga diberi koreksi Holm pada 0,05. Empat bermakna, semuanya pada kelas salah: *multitrace* 60:0, topologis 0:18, *timestamp* 0:30, dan interval 0:30."
**Bukti:** Bagian 3.4.2, Tabel 4.8, `e4/e4_mcnemar.csv`. **Buka:** B2.

### Q19. Apakah 30 ulangan per skenario cukup? Skenarionya kan deterministik.
**Sederhananya:** Tiga puluh itu batas minimal rancangan eksperimen, bukan hasil hitungan rumus statistik tertentu. Ulangannya terutama menunjukkan bahwa hasilnya stabil tiap kali dijalankan. Jadi angka kesalahannya mengikuti rancangan skenario saya, bukan peluang kesalahan di sistem nyata.
**Jawaban:** "Tiga puluh adalah minimum desain per sel, bukan hasil perhitungan daya uji. Untuk skenario yang keputusannya ditentukan graf, ulangan terutama menunjukkan kestabilan. Karena itu interval kepercayaannya hanya berlaku untuk prosedur eksekusi ini. FNR verifier adalah 0,167 dengan interval 0,115 sampai 0,229, dan angka itu mengikuti porsi S7 dalam rancangan, yaitu 30 dari 180. Itu bukan peluang kesalahan di produksi."
**Bukti:** Bagian 3.4.2, `e4/report.md`. **Buka:** B2.

### Q20. Interval tidak pernah salah di E4. Bukankah itu yang terbaik?
**Sederhananya:** Metode rentang waktu itu tidak pernah salah karena sering memilih tidak menjawab saat jamnya diragukan. Di E4, begitu jam digeser 100 milidetik, ia menahan semua atau hampir semua keputusan. Jadi pilihannya bergantung pada mana yang lebih mahal: kesalahan yang lolos atau keputusan yang tertunda.
**Jawaban:** "Ia tidak salah karena menahan keputusan. Tanpa pergeseran, cakupannya 86 persen pada k = 1. Setelah pergeseran 100 milidetik, cakupannya turun ke nol, dan pada k = 0,5 hanya 10 persen. Verifier eksistensial tetap memutuskan 90 persen, dengan 30 kesalahan yang seluruhnya S7. Jadi pilihannya bergantung pada mana yang lebih mahal: kesalahan yang lolos atau keputusan yang ditahan."
**Bukti:** Tabel 4.9, `e4/report.md`. **Buka:** B3.
> Bila ditanya k = 0: pada E4 ia memutuskan 268 dari 300, bukan 270, karena interval yang bersinggungan tidak dipaksa berurutan.

## D. OpenTelemetry Demo (E5)

### Q21. Kalau semua strategi menerima jalur normal, apa gunanya E5?
**Sederhananya:** Percobaan kelima ini bukan untuk mengadu siapa paling hebat, melainkan membuktikan bahwa PORV bisa dipasang di aplikasi buatan pihak lain. Kita memastikan catatannya bisa dirangkai utuh, dan kalau ada data yang hilang, alat ini tidak asal menyalahkan aplikasi.
**Jawaban:** "E5 membuktikan integrasi, bukan keunggulan pencarian. Kedua urutan jalur normal diterima model, sehingga pencarian memang tidak diperlukan. Yang ditunjukkan adalah kontraknya dapat dipasang pada aplikasi pihak lain, 30 pesanan membentuk graf lengkap, dan telemetri yang hilang tidak berubah menjadi penolakan. Manfaat pencarian diuji di E2, sedangkan deteksi kesalahan aplikasi diuji di E4."
**Bukti:** Bagian 3.3.1 dan 4.7. **Buka:** Lampiran A skripsi.

### Q22. Mengapa kesalahan bisnis tidak diuji pada OpenTelemetry Demo?
**Sederhananya:** Untuk membuktikan PORV menangkap kesalahan di aplikasi orang lain, saya perlu bukti terpisah yang pasti tentang kapan aplikasi itu benar-benar salah. Di demo tersebut saya tidak punya pembanding itu. Menghapus catatan hanya meniru data hilang, bukan kesalahan proses belanja.
**Jawaban:** "Karena saya tidak punya *oracle* independen untuk kesalahan bisnis pada aplikasi itu. Menghapus peristiwa dari ekspor hanya mensimulasikan kehilangan telemetri, bukan kesalahan bisnis. Untuk mengklaim deteksi, aplikasinya harus benar-benar dijalankan salah dan dibuktikan secara terpisah. Itu saya tulis sebagai saran kedua."
**Bukti:** Bagian 3.3.1, 4.7, dan 5.2 butir 2. **Buka:** Lampiran A skripsi.

### Q23. Bagaimana Anda tahu tidak ada telemetri yang hilang?
**Sederhananya:** Saya mencocokkan tiga catatan sekaligus: catatan aksi dari layanan, hasil ekspor telemetri, dan jumlah serta nomor pesan di perantara pesan. Pesanan baru dianggap lengkap kalau ketiganya cocok. Jaminan ini hanya berlaku untuk tiga kejadian dalam pesanan itu, bukan seluruh catatan aplikasi.
**Jawaban:** "Dengan mencocokkan tiga sumber: catatan aksi, ekspor telemetri, dan *offset* Kafka. Setelah respons selesai, kedua layanan dibekukan, *offset* broker diperiksa harus tepat satu pesan, lalu kolektor ditutup secara normal. Kelengkapan hanya diberikan bila semuanya cocok. Jaminannya terbatas pada tiga peristiwa dalam satu pesanan, bukan seluruh telemetri aplikasi."
**Bukti:** Lampiran A, `experiments/otel-pilot/check_completeness.py`. **Buka:** Lampiran A skripsi.

### Q24. Kehilangan telemetri selalu "tidak dapat disimpulkan". Bukankah itu pasti terjadi?
**Sederhananya:** Benar, di bagian E5 itu memang sengaja dicek apakah pengaman awalnya berjalan: kalau data ditandai hilang, alat tidak boleh asal menolak pesanan. Sedangkan ujian apakah kehilangan data bisa dikenali dari awal sudah dilakukan pada percobaan terpisah.
**Jawaban:** "Pada 60 varian E5, ya. Skrip evaluasi menghapus peristiwanya sekaligus mencabut penanda kelengkapan. Jadi yang diuji di sana adalah gerbang bukti: tidak ada strategi yang mengubahnya menjadi penolakan. Kemampuan mengenali kehilangan diuji di tempat lain, yaitu 30 eksekusi S8 yang dicocokkan dengan catatan aksi, dan satu uji kelayakan saat kolektornya berhenti terlalu dini."
**Bukti:** `experiments/e5/evaluate_e5.py:58`, Tabel 4.6, Tabel A.1. **Buka:** Lampiran A skripsi.

### Q25. Apakah c berarti Kafka sudah menyimpan pesan?
**Sederhananya:** Belum tentu. Di pengaturan demo ini, pengirim tidak menunggu balasan konfirmasi dari perantara pesan, jadi status sukses hanya berarti pengirim selesai melepasnya. Bukti bahwa pesan benar-benar tersimpan baru dilihat dari nomor dan jumlah pesan di perantara pesan serta catatan penerimanya.
**Jawaban:** "Tidak. Demo memakai `sarama.NoResponse`, jadi c hanya berarti klien melaporkan sukses. Bukti pesan tersimpan berasal dari *offset* broker dan posisi konsumen. Karena itu c dan p juga tidak saya beri sisi kausal, dan model menerima baik *acp* maupun *apc*."
**Bukti:** Tabel 3.4, Lampiran A. **Buka:** Lampiran A skripsi.

### Q26. Mengapa *timestamp* hanya menolak 31 dari 180?
**Sederhananya:** Karena jam hanya memicu penolakan ketika pergeserannya cukup besar sampai membuat urutan peristiwa tampak terbalik dari hubungan sebab-akibat yang tercatat. Pada layanan *accounting* yang digeser di E5, pergeseran kecil atau arah maju tidak sampai membalikkan urutan itu.
**Jawaban:** "Karena hanya pergeseran mundur yang cukup besar yang membalik p menjadi sebelum a. Mundur lima menit menolak 30 eksekusi, mundur satu detik menolak satu, dan pergeseran lainnya nol. Pembanding interval tidak menolak, tetapi menahan 120 keputusan pada pergeseran satu detik dan lima menit. Jadi dampak jam bergantung pada arah, besar pergeseran, dan jarak antarperistiwa."
**Bukti:** Tabel 4.10, `e5/e5.csv`. **Buka:** slide 9 dan Tabel 4.10 skripsi.

### Q27. Anda mengubah demo: memakai Podman dan menghapus batas memori. Apakah hasilnya masih sah?
**Sederhananya:** Ya, karena yang diubah hanya cara menjalankan wadah komputernya supaya tidak mati kehabisan memori, bukan logika pesanan atau cara PORV memeriksanya. Semua perubahan lingkungan itu juga sudah dicatat di laporan.
**Jawaban:** "Ya untuk klaim integrasi, dan perubahannya saya laporkan. Biner checkout hasil kompilasi Go 1.27.5 kehabisan memori pada batas bawaan 20 MiB. Tiga percobaan penyiapan gagal sebelum korpus resmi dan saya pisahkan. Yang berubah hanya lingkungan; model, manifest, *seed*, dan logika verifikasi tetap sama. Saya tidak mengklaim kinerja demo, jadi batas memori itu tidak memengaruhi kesimpulan."
**Bukti:** Bagian 4.7 dan 4.9 butir 6, `RUN-REPORT.md`. **Buka:** Lampiran A skripsi.

## E. Instrumentasi dan praktis

### Q28. Apakah ini bisa dipakai dengan OpenTelemetry standar tanpa mengubah kode?
**Sederhananya:** Belum bisa langsung dipakai tanpa penyesuaian. Pencatatan standar memang merekam alur panggilan, tetapi tidak tahu kapan sebuah pembayaran dianggap berhasil. Pengembang tetap harus menambahkan penanda momen bisnis itu, nomor pesanan, dan catatan peristiwa pendahulunya.
**Jawaban:** "Belum. *Trace* standar memberi struktur dan korelasi, tetapi tidak tahu kapan pembayaran dianggap berhasil. Pengembang harus menambahkan titik bisnis, `order.id`, dan `porv.predecessors` bila sisinya tidak tersedia dari konteks. Atribut `porv.*` adalah atribut penelitian, bukan standar OpenTelemetry. Adapun *overhead* instrumentasi pada aplikasi tidak saya ukur."
**Bukti:** Bagian 3.2.2, `docs/OTEL-OBSERVATION-CONTRACT.md`. **Buka:** slide 5.

### Q29. Bagaimana kalau pengembang salah menulis `porv.predecessors`?
**Sederhananya:** Kalau salahnya berupa format rusak atau hubungan yang melingkar, alat langsung tahu dan tidak mau memberi keputusan. Tetapi kalau formatnya rapi namun artinya keliru, misalnya lupa mencatat hubungan dari pembayaran ke pengiriman, PORV akan percaya saja.
**Jawaban:** "Kesalahan struktur tertangkap, sedangkan kesalahan makna tidak. Rujukan yang tidak ada, korelasi hilang, dan siklus menghasilkan status tidak dapat disimpulkan; ini diuji pada 90 varian S9. Namun bila sisinya sah bentuknya tetapi keliru artinya, verifier akan mempercayainya. Sisi yang lupa ditulis mengarah ke penerimaan seperti S7, sedangkan sisi yang salah dapat menimbulkan penolakan keliru. Kebenaran kontrak adalah asumsi penelitian."
**Bukti:** Bagian 3.2.2, 3.4.4, dan 4.3. **Buka:** slide 5.

### Q30. Bisa tunjukkan bahwa hasil ini dapat diulang?
**Sederhananya:** Bisa, dan prosesnya cepat. Kita cukup menjalankan ulang uji kecilnya dari daftar konfigurasi yang tersimpan, lalu mencocokkan kode sidik jari berkas hasilnya untuk memastikan isinya sama persis.
**Jawaban:** "Bisa, E1 selesai dalam hitungan detik. Saya jalankan *suite* dari manifest `final-1`, lalu cocokkan SHA-256 `suite.csv`, yang berawalan 29c44fa3. Kodenya adalah PORV *commit* 8f50a8b. Berkas `porv-commit.txt` memuat d6c6d9f karena pesan *commit*-nya ditulis ulang pada 29 Desember; isi kode keduanya identik, dan dapat dibuktikan dengan `git diff`."
**Bukti:** `RUN-REPORT.md` bagian 3, `synthetic/manifest.json`. **Buka:** `results/laptop-1/RUN-REPORT.md`.

### Q31. Mana data mentah E4 dan keputusan E2 per graf?
**Sederhananya:** Repositori utama hanya menyimpan ringkasannya agar tidak terlalu besar. Sebagian data bisa dibuat ulang dari angka awal pengacakan dengan hasil identik, sedangkan eksekusi aplikasi langsung tidak bisa diulang sama persis sampai ke waktunya.
**Jawaban:** "Repositori skripsi menyimpan ringkasannya, bukan berkas mentah besarnya. Untuk E4 ada ringkasan per skenario, uji McNemar, dan laporan. Untuk E2 ada matriks dan perbandingan berpasangan. `e4.csv`, `decisions.csv`, dan `timing.csv` tidak ikut disimpan. `decisions.csv` dapat dibangkitkan ulang dari *seed* dalam hitungan detik dan *hash*-nya cocok. Untuk E4, eksekusinya hidup, jadi berkasnya tidak dapat diulang persis. E5 lengkap, 1.350 baris di `e5.csv`."
**Bukti:** `results/laptop-1/`. **Buka:** `results/laptop-1/RUN-REPORT.md`.
> Bila folder mentah sudah disalin ke laptop sidang, tunjukkan langsung. Bab III menyebut data waktu mentah disertakan, jadi sebaiknya folder itu memang tersedia.

### Q32. Kapan tim seharusnya memakai PORV?
**Sederhananya:** PORV paling cocok kalau jam antarlayanan tidak bisa dipercaya, hubungan sebab-akibat bisa dicatat, dan alur kerjanya kecil. Kalau jamnya pasti akurat dan yang ditanyakan adalah urutan yang benar-benar terjadi, metode berbasis jam bisa dipakai, tetapi metode itu tetap bisa menolak catatan yang masih cocok dengan aturan. Kalau semua urutan diterima, mengecek satu urutan saja sudah cukup.
**Jawaban:** "Ketika jam antarlayanan tidak dapat dipercaya, sisi kausal dapat direkam, dan alur kerjanya kecil. Bila jam terjamin dan batas galatnya diketahui, interval *timestamp* bisa menangkap S7. Namun ia menilai urutan yang benar-benar terjadi, sehingga pada E2 ikut menolak 55 dari 102 graf kompatibel yang diputuskannya di kelas campuran. Bila aturannya eksplisit, tambahkan analisis prasyarat. Bila model menerima semua pertukaran, satu urutan topologis sudah cukup dan lebih sederhana."
**Bukti:** Bagian 4.8. **Buka:** slide 9 dan 10.

## F. Batasan dan ancaman validitas

### Q33. Apa kelemahan terbesar penelitian ini?
**Sederhananya:** Ada dua kekurangan utama. Pertama, kesalahan yang tidak meninggalkan catatan sebab-akibat tidak akan ketahuan. Kedua, bukti bahwa pencarian urutan itu membantu masih berasal dari aturan buatan komputer, jadi belum diketahui seberapa sering situasi serupa terjadi di sistem nyata.
**Jawaban:** "Dua hal. Pertama, S7: kesalahan tanpa sisi kausal tidak terdeteksi. Kedua, bukti manfaat pencarian berasal dari model acak, karena jalur OpenTelemetry Demo menerima kedua urutannya. Jadi saya dapat menjelaskan kapan pencarian berguna, tetapi belum dapat mengatakan seberapa sering kondisi itu muncul pada sistem nyata."
**Bukti:** Bagian 4.8, 4.9, dan 5.2. **Buka:** slide 13 dan Bagian 4.9 skripsi.

### Q34. Jam digeser secara *offline* pada satu mesin. Apakah itu realistis?
**Sederhananya:** Ini bukan tiruan kondisi jam di server sungguhan, melainkan uji tekan untuk mengisolasi pengaruh jam saja. Karena jam digeser setelah eksekusi selesai, peristiwa dan hubungannya tetap sama, jadi perubahan keputusan pasti murni akibat jam.
**Jawaban:** "Itu uji tekan, bukan tiruan distribusi jam produksi. Keuntungannya, peristiwa dan sisinya tetap sama sehingga perubahan keputusan pasti berasal dari jam. Kelemahannya, tidak ada *drift* yang berubah selama eksekusi. Menjalankan layanan pada mesin dengan jam terpisah adalah saran ketiga."
**Bukti:** Bagian 3.4.2, 4.9 butir 2, dan 5.2 butir 3. **Buka:** B3.

### Q35. Mengapa layanan diberi jeda 5–20 ms?
**Sederhananya:** Karena semua layanan jalan di satu laptop yang sangat cepat, jarak antarperistiwanya jadi terlalu rapat. Jeda kecil ditambahkan supaya lebih mirip pemrosesan nyata, dan itu justru menolong metode berbasis jam agar tidak terus-menerus menahan keputusan.
**Jawaban:** "Supaya jarak antarperistiwa menyerupai pemrosesan nyata. Tanpa jeda, peristiwa pada satu mesin berjarak kurang dari satu milidetik, sehingga pembanding interval hampir selalu menahan keputusan. Jadi jeda ini justru membantu pembanding berbasis waktu. Verifier eksistensial tidak memakai jarak waktu, dan pilihan ini saya catat sebagai ancaman validitas."
**Bukti:** Bagian 4.1 butir 8, Bagian 4.9 butir 3. **Buka:** slide 13 dan Bagian 4.9 skripsi.

### Q36. Bagaimana kalau catatan aksinya sendiri salah?
**Sederhananya:** Kalau catatan acuan itu ikut salah, penilaian eksperimen juga ikut meleset. Untuk mengurangi risiko itu, catatan disimpan lewat jalur terpisah dan langsung ditulis ke penyimpanan. Namun karena catatan itu ditulis oleh proses yang sama dan memakai jam yang sama, pemisahannya tidak sepenuhnya mutlak.
**Jawaban:** "Maka labelnya ikut salah; catatan aksi memang asumsi yang dipercaya. Mitigasinya, catatan ditulis setelah aksi tersimpan, disinkronkan ke disk, dan jalurnya terpisah dari ekspor telemetri. Labelnya juga cocok dengan rancangan skenario pada 300 dari 300 eksekusi. Namun pencatatannya ada di proses yang sama dan urutannya memakai jam mesin yang sama, jadi independensinya tidak mutlak."
**Bukti:** Bagian 3.4.4, Bagian 4.9 butir 4; `internal/shop/service.go:127`. **Buka:** slide 13 dan Bagian 4.9 skripsi.

### Q37. Landasan utama Anda masih *preprint*. Apakah tidak berisiko?
**Sederhananya:** Memang ada risikonya memakai rujukan yang belum ditelaah sejawat. Karena itu saya tidak bergantung pada satu makalah itu saja: batas langkahnya saya turunkan ulang sendiri, tingkat kesulitannya merujuk makalah konferensi resmi, dan hasilnya saya cocokkan langsung lewat pengujian komputer.
**Jawaban:** "Ada risikonya, karena itu saya tidak hanya bersandar pada *preprint* tersebut. Definisi penerimaannya sederhana dan dapat diperiksa langsung, batas kompleksitasnya saya turunkan ulang dengan Dilworth, dan kesulitannya didukung Amarilli dan Paperman yang terbit di ICALP 2018. Implementasinya juga diperiksa terhadap enumerasi pada 1.400 graf."
**Bukti:** Persamaan 2.1, 2.2, dan 3.1; Tabel 4.1. **Buka:** B4, Daftar Pustaka skripsi.

---

## Bila tidak tahu jawabannya

- "Itu tidak diuji dalam penelitian ini. Yang dapat saya tunjukkan adalah …"
- "Dugaan saya …, tetapi itu belum didukung data."
- "Izin saya buka berkasnya, Bapak/Ibu." Lalu gunakan `source-map.md`.

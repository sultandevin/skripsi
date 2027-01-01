# Bank Pertanyaan Sidang

Setiap jawaban dirancang untuk 30–60 detik. Kalimat pertama adalah jawabannya; sisanya bukti. Angka berasal dari `content/skripsi/tables/` dan `results/laptop-1/`.

**Jika diminta merangkum dalam satu kalimat:** "PORV memeriksa apakah ada satu urutan yang sesuai sebab-akibat dan diterima model, sehingga hasilnya tidak bergantung pada jam, tetapi kesalahan yang tidak meninggalkan sisi kausal tetap bisa lolos."

---

## A. Metodologi dan formalisme

### Q1. Apa kebaruan penelitian ini dibanding Weil-Kennedy dkk.?
**Jawaban:** "Prosedur dasarnya milik mereka; yang saya tambahkan adalah graf kausal, kontrak OpenTelemetry, dan pengukuran manfaatnya. Observasi mereka berupa satu rantai per lokasi. Saya memperumumnya menjadi graf yang juga memuat sisi lintas layanan. Tanpa sisi itu, 118 dari 450 observasi tidak kompatibel lolos. Pencarian atas ideal urutan sendiri sudah dikenal, jadi tidak saya klaim sebagai algoritma baru."
**Bukti:** Bagian 2.5 dan 2.8, Tabel 2.1, Tabel 4.2. **Buka:** B4, lalu B1.

### Q2. Mengapa eksistensial? Mengapa tidak mewajibkan semua urutan diterima?
**Jawaban:** "Karena observasi hanya memberi tahu urutan mana yang mungkin, dan saya menanyakan apakah ada penjelasan yang diizinkan model. Bila semua urutan harus diterima, pengiriman yang tidak terurut terhadap pembayaran akan ditolak walaupun kenyataannya benar. Semantik universal menjawab pertanyaan yang lebih kuat. Harga pilihan ini adalah S7, dan itu saya laporkan sebagai batas, bukan saya sembunyikan."
**Bukti:** Bagian 2.6, `docs/adr/0001-existential-workflow-conformance.md`. **Buka:** B4.

### Q3. Masalahnya NP-*complete*. Mengapa Anda mengklaim polinomial?
**Jawaban:** "Polinomialnya hanya untuk lebar tetap. Secara umum persoalan ini NP-*hard*, bahkan untuk bahasa tetap (ab)\*, menurut Amarilli dan Paperman. Himpunan yang sudah diproses selalu berupa ideal urutan. Menurut Dilworth, graf dengan lebar w terbagi menjadi w rantai, sehingga jumlah ideal paling banyak (n+1)^w. Pangkatnya tetap bergantung pada w, jadi lebar besar tetap mahal."
**Bukti:** Persamaan 3.1, Bagian 3.2.3. **Buka:** B4.

### Q4. Apa hubungan batas Anda dengan batas Weil-Kennedy?
**Jawaban:** "Keduanya sama bila grafnya hanya berisi rantai lokal. Batas mereka adalah hasil kali panjang *trace* tambah satu, dikalikan jumlah keadaan. Batas saya memakai rantai Dilworth. Begitu ada sisi lintas layanan, sebagian kombinasi prefiks menjadi tidak sah, sehingga jumlah ideal hanya dapat berkurang."
**Bukti:** Bagian 2.5 dan 3.2.3. **Buka:** B4.

### Q5. Mengapa DFA, bukan LTL atau Petri net?
**Jawaban:** "Karena alur kerja yang diperiksa kecil dan berhingga, dan DFA mudah ditulis pengembang sebagai YAML. Weil-Kennedy juga memakai automata, sehingga prosedurnya langsung berlaku. *Alignment* Petri net menghitung biaya penyimpangan dari log berurutan total, sedangkan saya menanyakan ada atau tidaknya urutan yang diterima. Saya tidak membandingkan kinerja dengan keduanya."
**Bukti:** Bagian 2.7, Listing 3.1. **Buka:** B4.

### Q6. Bukankah *oracle* Anda melingkar, karena labelnya mengikuti definisi verifier?
**Jawaban:** "Sebagian benar, dan karena itu saya memisahkan dua label. *Oracle* enumerasi tidak memakai pencarian yang diuji, jadi E1 sah sebagai uji implementasi. Tetapi label E2 tetap mengikuti definisi eksistensial, sehingga nilai c pasti nol dan uji McNemar di E2 hanya eksploratif. Kemampuan mendeteksi kesalahan aplikasi dinilai di E4 dengan label dari catatan aksi. Di sana verifier saya memang tidak selalu menang."
**Bukti:** Bagian 3.4.4, 4.4, dan 4.6. **Buka:** B1, lalu B2.

### Q7. Mengapa namanya verifikasi *runtime* kalau pemeriksaannya *offline*?
**Jawaban:** "Karena buktinya berasal dari eksekusi nyata, bukan dari model atau kode. Literatur verifikasi *runtime* juga mencakup pemeriksaan rekaman secara *offline*. PORV memutuskan setelah ekspor ditutup. Jadi saya tidak mengklaim pemantauan *streaming* atau pencegahan pelanggaran; itu masuk saran."
**Bukti:** Bagian 1.3 butir 3, Bagian 2.6, Bagian 5.2 butir 4. **Buka:** slide 13 dan Bagian 4.9 skripsi.

## B. Eksperimen dan statistik E1–E3

### Q8. Apa yang dibuktikan E1? Mengapa hanya sampai n = 8?
**Jawaban:** "E1 membuktikan implementasinya sesuai definisi, bukan bahwa pendekatannya berguna. Ukurannya kecil karena *oracle* mengenumerasi semua urutan, dan graf terbesar saja sudah memiliki 1.260 urutan. Dari 1.400 graf, 880 kompatibel dan 520 tidak, tanpa ketidaksesuaian. Sebanyak 160 kombinasi dilewati karena struktur atau *seed*-nya tidak dapat dibangkitkan, dan itu dicatat."
**Bukti:** Tabel 4.1, `synthetic/suite.csv`. **Buka:** `results/laptop-1/RUN-REPORT.md`.

### Q9. Skripsi menyebut FPR topologis 0,483, tetapi laporan menyebut 0,193. Mana yang benar?
**Jawaban:** "Keduanya benar, hanya penyebutnya berbeda. Kesalahannya sama, yaitu 145 graf. Bila dibagi 300 graf campuran hasilnya 0,483. Bila dibagi seluruh 750 graf kompatibel hasilnya 0,193. Saya menonjolkan kelas campuran karena pada kelas *all* nilainya memang nol, dan mencampur keduanya menyembunyikan kapan pencarian berguna."
**Bukti:** Tabel 4.2, `synthetic/confusion.csv`. **Buka:** B1.

### Q10. Model acak Anda sengaja dibuat campuran. Bukankah angka 48,3% itu buatan?
**Jawaban:** "Besarannya memang bergantung pada generator, dan saya tidak menggeneralisasinya. Himpunan keadaan penerima dipilih agar setiap kelas berjumlah cukup. Yang dapat diambil adalah polanya: pencarian berguna bila model menerima hanya sebagian urutan, dan tidak berguna bila semua pertukaran diterima. Frekuensi model campuran pada sistem nyata tidak diuji; itu saran pertama saya."
**Bukti:** Bagian 4.9 butir 1, Bagian 5.2 butir 1. **Buka:** B1.

### Q11. Mengapa n maksimum 20, w maksimum 4, dan DFA hanya delapan keadaan?
**Jawaban:** "Profil itu mewakili alur kerja kecil per pesanan yang menjadi sasaran, bukan satu *trace* produksi yang besar. Bab III menargetkan profil 2 sampai 16 keadaan, tetapi korpus resmi E2 dan E3 memakai delapan keadaan, dan E1 memakai empat. Jadi pengaruh ukuran DFA tidak saya ukur. Lebar 8 dan graf ratusan peristiwa juga di luar eksperimen."
**Bukti:** Bagian 3.4.2 dan 4.2; `experiments/manifest-final.json` pada PORV, kunci `states`. **Buka:** slide 7 dan Tabel 4.5 skripsi.

### Q12. Pemeriksaan lokal justru lebih lambat. Mengapa dipertahankan?
**Jawaban:** "Karena manfaatnya penjelasan, bukan kecepatan. Pada n = 20 dan w = 4 mediannya naik dari 9,3 menjadi 24,4 mikrodetik, karena observasi kompatibel tetap harus menjalani pencarian penuh. Sebagai gantinya, 202 dari 450 observasi tidak kompatibel langsung ditolak dengan nama layanan penyebab. Keputusan akhirnya sama. Bila hanya butuh kecepatan, ada opsi `--no-local`."
**Bukti:** Bagian 4.4 dan 4.5. **Buka:** slide 7 dan Tabel 4.5 skripsi.

### Q13. Mengapa hasil waktu di mesin awan berbeda?
**Jawaban:** "Waktunya bergantung pada mesin, tetapi keputusannya tidak. P95 tertinggi 1,21 milidetik di laptop dan 0,82 milidetik di mesin awan. Jumlah konfigurasinya sama persis, dan berkas keputusan E1 dan E2 identik per *byte*. Karena itu yang saya tafsirkan adalah pola terhadap n dan w, bukan angka absolutnya."
**Bukti:** Bagian 4.2, 4.5, dan 4.9 butir 5; `results/final-1/`. **Buka:** `results/laptop-1/RUN-REPORT.md`.

## C. Aplikasi terkontrol dan S7 (E4)

### Q14. S7 jelas salah, tetapi verifier Anda menerimanya. Bukankah alat ini gagal?
**Jawaban:** "Untuk kesalahan seperti S7, ya, verifier eksistensial tidak cukup. Pengiriman terjadi sebelum pembayaran, tetapi tidak ada sisi yang merekamnya, sehingga urutan pembayaran lebih dulu masih mungkin. Seluruh 30 eksekusi lolos, dan itulah 30 FN saya. Bila bisnis mewajibkan pembayaran menjadi pendahulu, analisis prasyarat menangkap ketiga puluhnya. Secara keseluruhan verifier menangkap 150 dari 180 kesalahan, dan 30 sisanya seluruhnya S7. S11b yang dilewatkan analisis prasyarat justru tertangkap, jadi keduanya saling melengkapi."
**Bukti:** Tabel 4.6 dan 4.7, Bagian 4.6. **Buka:** slide 11, lalu B2.

### Q15. *Timestamp* mendeteksi 180 dari 180 kesalahan. Mengapa tidak dipakai saja?
**Jawaban:** "Boleh, bila jamnya terjamin selaras dan yang ditanyakan memang urutan yang benar-benar terjadi. PORV menanyakan hal lain, yaitu apakah ada urutan yang diterima. Karena itu, tanpa pergeseran jam pun, pada E2 *timestamp* menolak 147 dari 300 graf kompatibel di kelas campuran. Pada E4 semua layanan memakai satu jam mesin, jadi kondisinya ideal bagi *timestamp*. Setelah pergeseran 100 milidetik, ia menolak seluruh 90 eksekusi benar. Perlu saya jelaskan bahwa arah pergeserannya sengaja menekan: payment dan notification maju, shipping mundur, sehingga jarak relatif payment dan shipping berubah 200 milidetik. Arah sebaliknya tidak diuji di E4."
**Bukti:** Tabel 4.2 dan 4.9, Bagian 4.2; `internal/shop/evaluate.go:47`. **Buka:** B3.
> Dugaan, bukan hasil: pada arah sebaliknya eksekusi benar mungkin tidak tertolak, tetapi kesalahan seperti S4 dapat tertutupi.

### Q16. Satu urutan topologis menangkap 18 dari 30 S7. Berarti lebih baik daripada PORV?
**Jawaban:** "Tidak, angka 18 itu kebetulan. Pada S7 pembayaran dan pengiriman tidak terurut, sehingga pemenangnya ditentukan oleh identitas *span* yang dibangkitkan acak. McNemar memang memberi 0 banding 18 dengan p terkoreksi 5,3 × 10⁻⁵. Tetapi bermakna secara statistik tidak sama dengan mampu mendeteksi. Strategi yang sama menolak 145 dari 300 observasi kompatibel di E2."
**Bukti:** Bagian 4.6, Tabel 4.8. **Buka:** B2.

### Q17. Bagaimana S7 dibuat? Apakah urutannya alami?
**Jawaban:** "S7 adalah kesalahan yang sengaja disuntikkan. Penegakan prasyarat dimatikan, lalu pembayaran dan pengiriman dipanggil bersamaan. Pembayaran diberi jeda tambahan 150 milidetik supaya pengiriman pasti tersimpan lebih dulu, di luar jeda acak 5 sampai 20 milidetik yang berlaku untuk semua layanan. Jeda 150 milidetik ini tertulis di Bagian 4.1. S7 menguji apakah kesalahan itu terdeteksi, bukan seberapa sering ia terjadi."
**Bukti:** `internal/shop/scenario.go:103–114`, Bagian 3.4.1 dan 4.1. **Buka:** B2.

### Q18. Mengapa McNemar, dan mengapa koreksi Holm?
**Jawaban:** "Karena semua strategi menilai eksekusi yang sama, jadi datanya berpasangan dan yang informatif adalah pasangan yang tidak selaras. Saya memakai versi eksak dua sisi. Ada lima pembanding pada dua kelas aplikasi, jadi sepuluh uji dalam satu keluarga, dikoreksi Holm pada 0,05. Empat bermakna, semuanya pada kelas salah: *multitrace* 60:0, topologis 0:18, *timestamp* 0:30, dan interval 0:30."
**Bukti:** Bagian 3.4.2, Tabel 4.8, `e4/e4_mcnemar.csv`. **Buka:** B2.

### Q19. Apakah 30 ulangan per skenario cukup? Skenarionya kan deterministik.
**Jawaban:** "Tiga puluh adalah minimum desain per sel, bukan hasil perhitungan daya uji. Untuk skenario yang keputusannya ditentukan graf, ulangan terutama menunjukkan kestabilan. Karena itu interval kepercayaannya hanya berlaku untuk prosedur eksekusi ini. FNR verifier 0,167 dengan interval 0,115 sampai 0,229, dan angka itu mengikuti porsi S7 dalam rancangan, yaitu 30 dari 180. Itu bukan peluang kesalahan di produksi."
**Bukti:** Bagian 3.4.2, `e4/report.md`. **Buka:** B2.

### Q20. Interval tidak pernah salah di E4. Bukankah itu yang terbaik?
**Jawaban:** "Ia tidak salah karena menahan keputusan. Tanpa pergeseran cakupannya 86 persen pada k = 1. Setelah pergeseran 100 milidetik cakupannya nol, dan pada k = 0,5 hanya 10 persen. Verifier eksistensial tetap memutuskan 90 persen, dengan 30 kesalahan yang semuanya S7. Jadi pilihannya bergantung pada mana yang lebih mahal: kesalahan yang lolos atau keputusan yang ditahan."
**Bukti:** Tabel 4.9, `e4/report.md`. **Buka:** B3.
> Bila ditanya k = 0: pada E4 ia memutuskan 268 dari 300, bukan 270, karena interval yang bersinggungan tidak dipaksa berurutan.

## D. OpenTelemetry Demo (E5)

### Q21. Kalau semua strategi menerima jalur normal, apa gunanya E5?
**Jawaban:** "E5 membuktikan integrasi, bukan keunggulan. Kedua urutan jalur normal diterima model, sehingga pencarian memang tidak diperlukan. Yang ditunjukkan adalah kontraknya dapat dipasang pada aplikasi pihak lain, 30 pesanan membentuk graf lengkap, dan telemetri yang hilang tidak berubah menjadi penolakan. Manfaat pencarian diuji di E2, sedangkan deteksi kesalahan aplikasi diuji di E4."
**Bukti:** Bagian 3.3.1 dan 4.7. **Buka:** Lampiran A skripsi.

### Q22. Mengapa kesalahan bisnis tidak diuji pada OpenTelemetry Demo?
**Jawaban:** "Karena saya tidak punya *oracle* independen untuk kesalahan di aplikasi itu. Menghapus peristiwa dari ekspor hanya mensimulasikan kehilangan telemetri, bukan kesalahan bisnis. Untuk mengklaim deteksi, aplikasinya harus benar-benar dijalankan salah dan dibuktikan terpisah. Itu saya tulis sebagai saran kedua."
**Bukti:** Bagian 3.3.1, 4.7, dan 5.2 butir 2. **Buka:** Lampiran A skripsi.

### Q23. Bagaimana Anda tahu tidak ada telemetri yang hilang?
**Jawaban:** "Dengan mencocokkan tiga sumber: catatan aksi, ekspor telemetri, dan *offset* Kafka. Setelah respons, kedua layanan dibekukan, *offset* broker diperiksa harus tepat satu pesan, lalu kolektor ditutup secara normal. Kelengkapan hanya diberikan bila semuanya cocok. Jaminannya terbatas pada tiga peristiwa dalam satu pesanan, bukan seluruh telemetri aplikasi."
**Bukti:** Lampiran A, `experiments/otel-pilot/check_completeness.py`. **Buka:** Lampiran A skripsi.

### Q24. Kehilangan telemetri selalu "tidak dapat disimpulkan". Bukankah itu pasti terjadi?
**Jawaban:** "Pada 60 varian E5, ya. Skrip evaluasi menghapus peristiwanya dan sekaligus mencabut penanda kelengkapan. Jadi yang diuji di sana adalah gerbang buktinya: tidak ada strategi yang mengubahnya menjadi penolakan. Kemampuan mengenali kehilangan diuji di tempat lain, yaitu 30 eksekusi S8 yang dicocokkan dengan catatan aksi, dan satu uji kelayakan yang kolektornya berhenti terlalu dini."
**Bukti:** `experiments/e5/evaluate_e5.py:58`, Tabel 4.6, Tabel A.1. **Buka:** Lampiran A skripsi.

### Q25. Apakah c berarti Kafka sudah menyimpan pesan?
**Jawaban:** "Tidak. Demo memakai `sarama.NoResponse`, jadi c hanya berarti klien melaporkan sukses. Bukti pesan tersimpan berasal dari *offset* broker dan posisi konsumen. Karena itu c dan p juga tidak saya beri sisi, dan model menerima baik *acp* maupun *apc*."
**Bukti:** Tabel 3.4, Lampiran A. **Buka:** Lampiran A skripsi.

### Q26. Mengapa *timestamp* hanya menolak 31 dari 180?
**Jawaban:** "Karena hanya pergeseran mundur yang cukup besar yang membalik p menjadi sebelum a. Mundur lima menit menolak 30, mundur satu detik menolak satu, dan pergeseran lainnya nol. Pembanding interval tidak menolak, tetapi menahan 120 keputusan pada pergeseran satu detik dan lima menit. Jadi dampak jam bergantung pada arah, besar pergeseran, dan jarak antarperistiwa."
**Bukti:** Tabel 4.10, `e5/e5.csv`. **Buka:** slide 9 dan Tabel 4.10 skripsi.

### Q27. Anda mengubah demo: memakai Podman dan menghapus batas memori. Apakah hasilnya masih sah?
**Jawaban:** "Ya untuk klaim integrasi, dan perubahannya saya laporkan. Biner checkout hasil Go 1.27.5 kehabisan memori pada batas bawaan 20 MiB. Tiga percobaan penyiapan gagal sebelum korpus resmi dan dipisahkan. Yang berubah hanya lingkungan; model, manifest, *seed*, dan logika verifikasi tetap. Saya tidak mengklaim kinerja demo, jadi batas memori itu tidak memengaruhi kesimpulan."
**Bukti:** Bagian 4.7 dan 4.9 butir 6, `RUN-REPORT.md`. **Buka:** Lampiran A skripsi.

## E. Instrumentasi dan praktis

### Q28. Apakah ini bisa dipakai dengan OpenTelemetry standar tanpa mengubah kode?
**Jawaban:** "Belum. *Trace* standar memberi struktur dan korelasi, tetapi tidak tahu kapan pembayaran dianggap berhasil. Pengembang harus menambahkan titik bisnis, `order.id`, dan `porv.predecessors` bila sisinya tidak tersedia dari konteks. `porv.*` adalah atribut penelitian, bukan standar OpenTelemetry. Overhead instrumentasi pada aplikasi tidak saya ukur."
**Bukti:** Bagian 3.2.2, `docs/OTEL-OBSERVATION-CONTRACT.md`. **Buka:** slide 5.

### Q29. Bagaimana kalau pengembang salah menulis `porv.predecessors`?
**Jawaban:** "Kesalahan struktur tertangkap, kesalahan makna tidak. Rujukan yang tidak ada, korelasi hilang, dan siklus menghasilkan tidak dapat disimpulkan; itu diuji pada 90 varian S9. Tetapi bila sisinya sah bentuknya dan keliru artinya, verifier akan mempercayainya. Sisi yang lupa ditulis mengarah ke penerimaan seperti S7, sedangkan sisi yang salah dapat menimbulkan penolakan keliru. Kebenaran kontrak adalah asumsi penelitian."
**Bukti:** Bagian 3.2.2, 3.4.4, dan 4.3. **Buka:** slide 5.

### Q30. Bisa tunjukkan bahwa hasil ini dapat diulang?
**Jawaban:** "Bisa, E1 selesai dalam hitungan detik. Saya jalankan *suite* dari manifest `final-1`, lalu bandingkan SHA-256 `suite.csv`, yang berawalan 29c44fa3. Kodenya PORV *commit* 8f50a8b. Berkas `porv-commit.txt` memuat d6c6d9f karena pesan *commit* ditulis ulang pada 29 Desember; isi kedua *commit* identik, dan bisa dibuktikan dengan `git diff`."
**Bukti:** `RUN-REPORT.md` bagian 3, `synthetic/manifest.json`. **Buka:** `results/laptop-1/RUN-REPORT.md`.

### Q31. Mana data mentah E4 dan keputusan E2 per graf?
**Jawaban:** "Repositori skripsi menyimpan ringkasannya, bukan berkas mentah besarnya. Untuk E4 ada ringkasan per skenario, uji McNemar, dan laporan. Untuk E2 ada matriks dan perbandingan berpasangan. `e4.csv`, `decisions.csv`, dan `timing.csv` tidak ikut disimpan. `decisions.csv` dapat dibangkitkan ulang dari *seed* dalam hitungan detik dan *hash*-nya cocok. Untuk E4, eksekusinya hidup, jadi berkasnya tidak dapat diulang persis. E5 lengkap, 1.350 baris di `e5.csv`."
**Bukti:** `results/laptop-1/`. **Buka:** `results/laptop-1/RUN-REPORT.md`.
> Bila folder mentah sudah disalin ke laptop sidang, tunjukkan langsung. Bab III menyebut data waktu mentah disertakan, jadi sebaiknya folder itu memang tersedia.

### Q32. Kapan tim seharusnya memakai PORV?
**Jawaban:** "Ketika jam antarlayanan tidak dapat dipercaya, sisi kausal dapat direkam, dan alur kerjanya kecil. Bila jam terjamin dan batas galatnya diketahui, interval *timestamp* bisa menangkap S7. Tetapi ia menilai urutan yang benar-benar terjadi, sehingga pada E2 ia juga menolak 55 dari 102 graf kompatibel yang diputuskannya di kelas campuran. Bila aturannya eksplisit, tambahkan analisis prasyarat. Bila model menerima semua pertukaran, satu urutan topologis sudah cukup dan lebih sederhana."
**Bukti:** Bagian 4.8. **Buka:** slide 9 dan 10.

## F. Batasan dan ancaman validitas

### Q33. Apa kelemahan terbesar penelitian ini?
**Jawaban:** "Dua hal. Pertama, S7: kesalahan tanpa sisi kausal tidak terdeteksi. Kedua, bukti manfaat pencarian berasal dari model acak, karena jalur OpenTelemetry Demo menerima kedua urutannya. Jadi saya dapat menjelaskan kapan pencarian berguna, tetapi belum dapat mengatakan seberapa sering kondisi itu muncul pada sistem nyata."
**Bukti:** Bagian 4.8, 4.9, dan 5.2. **Buka:** slide 13 dan Bagian 4.9 skripsi.

### Q34. Jam digeser secara *offline* pada satu mesin. Apakah itu realistis?
**Jawaban:** "Itu uji tekan, bukan tiruan distribusi jam produksi. Keuntungannya, peristiwa dan sisinya tetap sama sehingga perubahan keputusan pasti berasal dari jam. Kelemahannya, tidak ada *drift* yang berubah selama eksekusi. Menjalankan layanan pada mesin dengan jam terpisah adalah saran ketiga."
**Bukti:** Bagian 3.4.2, 4.9 butir 2, dan 5.2 butir 3. **Buka:** B3.

### Q35. Mengapa layanan diberi jeda 5–20 ms?
**Jawaban:** "Supaya jarak antarperistiwa menyerupai pemrosesan nyata. Tanpa jeda, peristiwa pada satu mesin berjarak kurang dari satu milidetik dan pembanding interval hampir selalu menahan keputusan. Jadi jeda ini justru membantu pembanding berbasis waktu. Verifier eksistensial tidak memakai jarak waktu, dan pilihan ini saya catat sebagai ancaman validitas."
**Bukti:** Bagian 4.1 butir 8, Bagian 4.9 butir 3. **Buka:** slide 13 dan Bagian 4.9 skripsi.

### Q36. Bagaimana kalau catatan aksinya sendiri salah?
**Jawaban:** "Maka labelnya ikut salah; catatan aksi memang asumsi yang dipercaya. Mitigasinya, catatan ditulis setelah aksi tersimpan, disinkronkan ke disk, dan jalurnya terpisah dari ekspor telemetri. Labelnya juga cocok dengan rancangan skenario pada 300 dari 300 eksekusi. Tetapi pencatatannya ada di proses yang sama dan urutannya memakai jam mesin yang sama, jadi independensinya tidak mutlak."
**Bukti:** Bagian 3.4.4, Bagian 4.9 butir 4; `internal/shop/service.go:127`. **Buka:** slide 13 dan Bagian 4.9 skripsi.

### Q37. Landasan utama Anda masih *preprint*. Apakah tidak berisiko?
**Jawaban:** "Ada risikonya, karena itu saya tidak hanya bersandar pada makalah tersebut. Definisi penerimaannya sederhana dan dapat diperiksa langsung, batas kompleksitasnya saya turunkan ulang dengan Dilworth, dan kesulitannya didukung Amarilli dan Paperman yang terbit di ICALP 2018. Implementasinya juga diperiksa terhadap enumerasi pada 1.400 graf."
**Bukti:** Persamaan 2.1, 2.2, dan 3.1; Tabel 4.1. **Buka:** B4, Daftar Pustaka skripsi.

---

## Bila tidak tahu jawabannya

- "Itu tidak diuji dalam penelitian ini. Yang dapat saya tunjukkan adalah …"
- "Dugaan saya …, tetapi itu belum didukung data."
- "Izin saya buka berkasnya, Bapak/Ibu." Lalu gunakan `source-map.md`.

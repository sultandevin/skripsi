# Penelusuran Skripsi dan Kode

Buka berkas ini kalau penguji meminta Anda memperlihatkan kode program, menjalankan demo langsung, atau menelusuri asal angka dari berkas data. Setiap bagian menjelaskan dulu tugas kode dengan bahasa sederhana, baru menunjukkan nama berkas dan nomor barisnya.

Nomor baris PORV berlaku pada *commit* (titik simpan versi kode) `8f50a8b`. Cabang `main` PORV sudah direstrukturisasi, jadi jangan memakainya untuk mencocokkan nomor baris.

## 1. Persiapan (sebelum sidang)

Perintah di bawah membuat salinan terpisah dari kode versi `8f50a8b`, lalu menyusun dua program yang dipakai saat demo (`porv` dan `conformance-eval`).

```bash
cd ~/university/porv
git worktree add ../porv-8f50a8b 8f50a8b
cd ../porv-8f50a8b
go build -o bin/porv ./cmd/porv
go build -o bin/conformance-eval ./cmd/conformance-eval
```

## 2. Hubungan bab, kode, dan data

**Sederhananya:** Diagram ini memetakan bagian skripsi ke folder kodenya. Bab II berisi aturan dasar, Bab III berisi kode utama yang membaca catatan kejadian lalu memeriksa urutannya, dan Bab IV berisi skrip eksperimen yang menghasilkan data hingga menjadi tabel di skripsi.

```text
Bab II  semantik eksistensial (Pers. 2.2)
   │
Bab III kontrak ─────► observation.go      ekspor → graf + gerbang bukti
        model YAML ──► model.go            YAML → DFA
        pencarian ───► search.go           (S,q) + memo + pemeriksaan lokal
        pembanding ──► comparators.go      multitrace, topologis, jam, interval
        prasyarat ───► verification/       lintasan pembayaran → pengiriman
   │
Bab IV  E1–E3 ──► synth/, conformance/ ──► synthetic/*.csv ─┐
        E4 ─────► shop/ ─────────────────► e4/*.csv ────────┼─► make_tables.py ─► tab-*.tex
        E5 ─────► experiments/e5/ ───────► e5/e5.csv ───────┘
```

## 3. Demo langsung (di bawah satu menit)

Semua perintah dijalankan dari `porv-8f50a8b`. Variabel `M` dan `T` dari Demo A dipakai lagi di Demo B dan C, jadi gunakan terminal yang sama.

### Demo A: jam tertinggal, urutan kausal tetap benar

**Sederhananya:** Demo ini menunjukkan satu pesanan yang sebenarnya benar (bayar dulu baru kirim), tetapi jam layanan pengirimannya tertinggal sehingga terlihat terbalik. PORV tetap menerima karena hubungan sebab-akibatnya benar, sedangkan pembanding berbasis jam menolaknya.

```bash
M=examples/workflow/checkout.yaml; T=examples/workflow/worked-example.json
./bin/porv conform --model $M --trace $T
./bin/porv conform --model $M --trace $T --strategy timestamp
```

Keluaran yang diharapkan:

```text
COMPATIBLE (existential, model checkout)
- order.id=42: compatible, witness found [e1 e2 e3 e4]

INCOMPATIBLE (timestamp, model checkout)
- order.id=42: incompatible, raw timestamp order; the single order is rejected; contradicts a recorded causal edge
```

Kalimat pengantar: "Ini contoh Tabel 3.2. Jam pengiriman tertinggal, sehingga *timestamp* menolak, sedangkan graf kausal tetap menerima."

### Demo B: pengiriman benar-benar mendahului pembayaran

**Sederhananya:** Demo ini membalik hubungan sebab-akibatnya sehingga catatan sistem benar-benar menunjukkan pengiriman terjadi sebelum pembayaran. PORV menolaknya, tetapi pembanding tanpa hubungan antarlayanan tetap menerimanya karena petunjuk lintas layanan itu diabaikan.

```bash
sed -e '/"e2"/s/\["e1"\]/["e1","e3"]/' -e '/"id": "e3"/s/\["e2"\]/["e1"]/' $T > /tmp/early.json
./bin/porv conform --model $M --trace /tmp/early.json
./bin/porv conform --model $M --trace /tmp/early.json --strategy multitrace
```

```text
INCOMPATIBLE (existential, model checkout)
- order.id=42: incompatible, exhaustive: no causally compatible order is accepted

COMPATIBLE (multitrace, model checkout)
- order.id=42: compatible, witness found [e1 e2 e3 e4]
```

Kalimat pengantar: "Sisinya sekarang merekam pengiriman sebelum pembayaran. Verifier menolak. *Multitrace* tetap menerima karena sisi antarlayanan itu dibuang."

### Demo C: batas S7

**Sederhananya:** Demo ini menghapus hubungan sebab-akibat dari pembayaran ke pengiriman, sehingga kedua kejadian tampak tidak saling terhubung. PORV menerimanya karena urutan pembayaran lebih dulu masih mungkin terjadi, walaupun aplikasinya bisa saja mengirim lebih dulu. Inilah keterbatasan S7.

```bash
sed -e '/"id": "e3"/s/\["e2"\]/["e1"]/' $T > /tmp/s7.json
./bin/porv conform --model $M --trace /tmp/s7.json
```

```text
COMPATIBLE (existential, model checkout)
- order.id=42: compatible, witness found [e1 e2 e3 e4]
```

Kalimat pengantar: "Sisi pembayaran ke pengiriman dihapus. Verifier menerima, karena urutan pembayaran lebih dulu masih mungkin. Inilah batas S7."

### Demo D: mengulang E1

**Sederhananya:** Demo ini menjalankan ulang pengujian kebenaran pada graf kecil, lalu memeriksa bahwa berkas hasil barunya sama persis dengan data di skripsi dan bahwa isi kode kedua titik simpan tidak berbeda.

```bash
./bin/conformance-eval --manifest experiments/manifest-final.json --only suite --out /tmp/e1
sha256sum /tmp/e1/suite.csv ~/university/skripsi/results/laptop-1/synthetic/suite.csv
git diff --quiet d6c6d9f 8f50a8b && echo "isi kode identik"
```

Keluaran baris pertama: `suite: 1400 graphs, 0 disagreements, 160 skipped (infeasible cell or seed)`. Kedua *hash* harus berawalan `29c44fa3`.

Kode keluar `porv conform`: 0 kompatibel, 1 tidak kompatibel, 2 kesalahan masukan, 3 tidak dapat disimpulkan.

## 4. Kontrak observasi menjadi graf

**Sederhananya:** Kode pada bagian ini mengubah catatan mentah dari aplikasi menjadi peta kejadian untuk setiap pesanan. Sebelum pemeriksaan dimulai, ada gerbang pemeriksa bukti yang langsung menahan keputusan jika catatan tampak rusak, tidak lengkap, atau berputar melingkar, tanpa melihat aturan alur kerja sama sekali.

Istilah singkat: OTLP JSON adalah format berkas ekspor OpenTelemetry, `porv.predecessors` menyimpan daftar kejadian yang mendahului suatu peristiwa, dan lebar `w` adalah jumlah terbanyak kejadian yang tidak saling berurutan.

| Langkah | Skripsi | Kode |
| --- | --- | --- |
| Membaca OTLP JSON | Bagian 3.2.2 | `internal/trace/otlp.go:125` `adaptOTLP` |
| Mengambil `porv.predecessors` | Bagian 3.2.2 | `internal/trace/otlp.go:108` `explicit` |
| Mengelompokkan per `order.id` dan membentuk graf | Bagian 3.2.2 | `internal/workflow/observation.go:190` `FromTrace` |
| Menahan keputusan bila bukti cacat | Bagian 3.2.2 | `internal/workflow/observation.go:154` `Gate` |
| Menghitung lebar w | Bagian 3.2.3 | `internal/workflow/observation.go:121` `Width` |

Yang perlu ditunjukkan pada `Gate`: ada tiga alasan menahan keputusan, yaitu cacat bukti, kelengkapan tidak dinyatakan, dan siklus. Tidak satu pun memakai hasil DFA.

## 5. Pencarian dan pembanding

**Sederhananya:** Setelah peta kejadian siap, kode ini mencari paling sedikit satu urutan yang diterima aturan alur kerja sambil mencatat posisi yang sudah dicoba agar pekerjaan tidak diulang. Program menolak lebih awal jika urutan satu layanan saja sudah mustahil, dan berhenti dengan jawaban belum bisa diputuskan jika melewati batas waktu atau jumlah langkah. Bagian ini juga berisi kode empat pembanding, pemeriksa jawaban acuan, dan pemeriksaan prasyarat tambahan dari pembayaran ke pengiriman.

Istilah singkat: memoisasi berarti menyimpan posisi yang sudah dicoba agar tidak diulang; *bitset* adalah cara ringkas menandai kejadian mana yang sudah diproses; proyeksi DFA adalah aturan alur kerja yang disaring khusus untuk satu layanan; *oracle* adalah pemeriksa jawaban acuan yang dibuat terpisah; dan pembanding interval memberi rentang batas galat pada jam.

| Yang ditanyakan | Kode | Yang ditunjukkan |
| --- | --- | --- |
| Alur utama verifier | `internal/workflow/search.go:225` `Check` | Gerbang, pemeriksaan lokal, lalu pencarian penuh |
| Memoisasi (S,q) | `search.go:57` `seen` | Himpunan S disimpan sebagai *bitset* untuk tiap keadaan |
| Pencarian mendalam | `search.go:79` `dfs` | Peristiwa dipilih hanya bila semua pendahulunya sudah di S |
| Batas 10 detik dan 10⁶ | `search.go:26`, `:84`, `:88` | Batas menghasilkan tidak dapat disimpulkan |
| Pemeriksaan lokal | `search.go:191` `localCheck`; `model.go:174` `Project` | Proyeksi DFA per layanan |
| *Multitrace* | `comparators.go:7` | Pencariannya sama, sisi lintas layanan dibuang |
| Satu urutan topologis | `comparators.go:42` | Satu urutan, tanpa mencoba yang lain |
| *Timestamp* langsung | `comparators.go:61` | Diurutkan menurut jam |
| Interval | `comparators.go:107` | Menahan keputusan bila interval bersinggungan |
| *Oracle* independen | `oracle.go:10` dan `:52` | Enumerasi tanpa memo; program dinamis atas ideal |
| Analisis prasyarat | `internal/verification/verify.go:47`; `internal/shop/prerequisite.yaml` | Aturan `pay_first` dan `ship_once` |

## 6. Eksperimen

### E1–E3, sintetis

**Sederhananya:** Kode pada bagian ini membuat ribuan contoh grafik kejadian buatan beserta aturan alur kerjanya secara acak, lalu membandingkan keputusan PORV dengan jawaban acuan dan keempat pembanding. Program ini juga menggeser jam buatan dan mencatat waktu pemeriksaan agar kita tahu kapan tiap metode berhasil, kapan salah, dan seberapa cepat ia berjalan.

1. `experiments/manifest-final.json` memuat *seed* (angka awal pengacak), n, w, kelas, jumlah unit, dan batas.
2. `internal/synth/synth.go:117` `Generate` membentuk graf (`:43`) dan DFA acak (`:94`), lalu memilih keadaan penerima agar kelasnya *all* (semua urutan diterima), *none* (tidak ada urutan diterima), atau *mixed* (hanya sebagian urutan diterima).
3. `internal/synth/synth.go:200` `Apply` memberi *timestamp*. Tanda pergeserannya acak per layanan.
4. `internal/conformance/run.go:108` `Suite` menjalankan E1, dan `:171` `Corpus` menjalankan E2 dan E3.
5. `experiments/analysis/analyze.py` menghitung matriks (tabel benar-salah), McNemar (uji beda dua metode), *bootstrap* (perkiraan rentang ketidakpastian lewat sampel ulang), dan ringkasan waktu.

### E4, aplikasi terkontrol

**Sederhananya:** Bagian ini menjalankan aplikasi toko contoh berisi layanan pesanan, pembayaran, pengiriman, dan notifikasi dalam berbagai skenario benar maupun yang sengaja dibuat salah. Setiap kali satu aksi selesai, aplikasi menulis dua catatan terpisah: catatan telemetri untuk diperiksa PORV, dan catatan aksi tepercaya sebagai acuan apakah aplikasi benar-benar melakukan kesalahan.

| Langkah | Kode |
| --- | --- |
| Daftar skenario dan label | `internal/shop/scenario.go:21` |
| S7: pembayaran dan pengiriman dipanggil bersamaan, pembayaran diberi jeda 150 ms | `internal/shop/scenario.go:103–114` |
| Simpan aksi, rekam telemetri, tulis catatan aksi | `internal/shop/service.go:127` `commit` |
| Label kesalahan dari catatan aksi | `internal/shop/scenario.go:153` `AppFacts` |
| Arah pergeseran jam | `internal/shop/evaluate.go:47` `shiftSign` |
| Tiga cacat S9 | `internal/shop/evaluate.go:64` `defects` |
| Label enumerasi | `internal/shop/evaluate.go:97` `observationLabel` |

Arah pergeseran E4 tetap: payment dan notification maju, shipping mundur. Ini berbeda dari E2 (acak per layanan) dan E5 (accounting maju dan mundur).

### E5, OpenTelemetry Demo

**Sederhananya:** Bagian ini memasang tiga titik pencatatan pada aplikasi toko sumber terbuka, lalu menjalankan 30 pesanan normal satu per satu dari kondisi bersih. Setelah catatan terkumpul dan dicocokkan dengan catatan aksi, skrip terpisah menggeser jam atau menghapus satu kejadian dan mencabut tanda lengkap pada salinan data untuk melihat apakah PORV tetap stabil dan menahan keputusan saat bukti hilang.

| Langkah | Berkas di repositori skripsi |
| --- | --- |
| Menambahkan titik a, c, p pada demo | `experiments/otel-pilot/business-checkpoints.patch` |
| Menjalankan 30 pesanan, lingkungan baru tiap pesanan | `experiments/e5/run_orders.sh` |
| Membekukan sumber dan menutup kolektor | `experiments/otel-pilot/close_run.py` |
| Mencocokkan catatan aksi dan ekspor | `experiments/otel-pilot/check_completeness.py:12` `reconcile` |
| Model penerima *acp* dan *apc* | `experiments/e5/model.yaml` |
| Membentuk 9 varian per pesanan | `experiments/e5/evaluate_e5.py:58` `variants` |
| Memanggil `porv conform` | `experiments/e5/evaluate_e5.py:75` `conform` |

Varian kehilangan dibentuk dengan menghapus satu peristiwa **dan** menetapkan `complete = False` di skrip. Jadi 60 keputusan tertahan pada E5 menguji gerbang bukti. Deteksi kehilangannya sendiri diuji oleh rekonsiliasi pada uji kelayakan dan S8, bukan oleh 60 varian itu.

## 7. Dari CSV ke tabel skripsi

**Sederhananya:** Skrip pembuat tabel membaca berkas data hasil eksperimen, lalu otomatis menyusun tabel siap pakai untuk naskah skripsi. Dengan cara ini, angka di laporan tidak diketik ulang satu per satu sehingga mengurangi risiko salah salin.

`experiments/results/make_tables.py` membaca folder mentah dan menulis `content/skripsi/tables/`.

| Baris | Membaca | Menulis |
| --- | --- | --- |
| 36–49 | `synthetic/suite.csv` | `tab-e1.tex` |
| 52–69 | `synthetic/confusion.csv` | `tab-e2-confusion.tex`, `tab-e2-interval.tex` |
| 74–77 | `synthetic/paired.csv` | `tab-e2-paired.tex` |
| 80–98 | `synthetic/scaling.csv` | `tab-e3.tex`, `e3-*.dat` |
| 101–162 | `e4/e4.csv`, `e4/e4_mcnemar.csv` | `tab-e4-*.tex`, `e4-summary.csv` |
| 165–180 | `e5/e5.csv` | `tab-e5.tex` |

**Jangan menjalankan `make skripsi-tables RESULTS=results/laptop-1` saat sidang.** `e4/e4.csv` tidak ada, sehingga skrip berhenti di baris 101 setelah menulis ulang tabel E1–E3. Untuk menunjukkan bahwa tabel E1–E3 dapat dibangkitkan ulang, tulis ke folder sementara:

```bash
cd ~/university/skripsi && mkdir -p /tmp/tab
python3 experiments/results/make_tables.py results/laptop-1 /tmp/tab   # berhenti di E4, ini diharapkan
diff /tmp/tab/tab-e3.tex content/skripsi/tables/tab-e3.tex && echo sama
```

Diuji pada 29 Desember 2026: seluruh berkas E1–E3 yang ditulis identik dengan yang ada di `content/skripsi/tables/`.

## 8. Menghitung ulang angka langsung dari CSV

**Sederhananya:** Jika penguji ingin melihat bahwa angka di slide benar-benar tertulis di berkas data, perintah di bawah langsung menghitung ulang lima angka utama dari berkas tabel data tersebut.

```bash
cd ~/university/skripsi/results/laptop-1
# E1: jumlah graf per label
tail -n +2 synthetic/suite.csv | cut -d, -f7 | sort | uniq -c
# E2: 118 FN multitrace dan 145 FP topologis
grep -E '^(multitrace,none|topological,mixed),' synthetic/confusion.csv | cut -d, -f1-8
# E3: sel terbesar
grep '^existential,4,20' synthetic/scaling.csv
# E4: seluruh strategi pada S7
grep '^s7' e4/e4-summary.csv
# E5: timestamp pada varian geser jam
awk -F, '$4 ~ /^shift/ && $6=="timestamp" {print $8}' e5/e5.csv | sort | uniq -c
```

Hasil yang diharapkan: 880 dan 520; kolom FN `118` dan kolom FP `145`; P95 `1210.197` dan maksimum `5692`; S7 `30,0,0` untuk `existential`; serta 149 dan 31. Kolom `confusion.csv` berurutan `inputs, TP, FP, FN, TN, abstain`.

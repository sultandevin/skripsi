# Penelusuran Skripsi dan Kode

Panduan navigasi bila penguji meminta melihat kode atau data. Nomor baris PORV berlaku pada *commit* `8f50a8b`. Cabang `main` PORV sudah direstrukturisasi, jadi jangan memakainya untuk mencocokkan nomor baris.

## 1. Persiapan (sebelum sidang)

```bash
cd ~/university/porv
git worktree add ../porv-8f50a8b 8f50a8b
cd ../porv-8f50a8b
go build -o bin/porv ./cmd/porv
go build -o bin/conformance-eval ./cmd/conformance-eval
```

## 2. Hubungan bab, kode, dan data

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

```bash
./bin/conformance-eval --manifest experiments/manifest-final.json --only suite --out /tmp/e1
sha256sum /tmp/e1/suite.csv ~/university/skripsi/results/laptop-1/synthetic/suite.csv
git diff --quiet d6c6d9f 8f50a8b && echo "isi kode identik"
```

Keluaran baris pertama: `suite: 1400 graphs, 0 disagreements, 160 skipped (infeasible cell or seed)`. Kedua *hash* harus berawalan `29c44fa3`.

Kode keluar `porv conform`: 0 kompatibel, 1 tidak kompatibel, 2 kesalahan masukan, 3 tidak dapat disimpulkan.

## 4. Kontrak observasi menjadi graf

| Langkah | Skripsi | Kode |
| --- | --- | --- |
| Membaca OTLP JSON | Bagian 3.2.2 | `internal/trace/otlp.go:125` `adaptOTLP` |
| Mengambil `porv.predecessors` | Bagian 3.2.2 | `internal/trace/otlp.go:108` `explicit` |
| Mengelompokkan per `order.id` dan membentuk graf | Bagian 3.2.2 | `internal/workflow/observation.go:190` `FromTrace` |
| Menahan keputusan bila bukti cacat | Bagian 3.2.2 | `internal/workflow/observation.go:154` `Gate` |
| Menghitung lebar w | Bagian 3.2.3 | `internal/workflow/observation.go:121` `Width` |

Yang perlu ditunjukkan pada `Gate`: ada tiga alasan menahan keputusan, yaitu cacat bukti, kelengkapan tidak dinyatakan, dan siklus. Tidak satu pun memakai hasil DFA.

## 5. Pencarian dan pembanding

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

1. `experiments/manifest-final.json` memuat *seed*, n, w, kelas, jumlah unit, dan batas.
2. `internal/synth/synth.go:117` `Generate` membentuk graf (`:43`) dan DFA acak (`:94`), lalu memilih keadaan penerima agar kelasnya *all*, *none*, atau *mixed*.
3. `internal/synth/synth.go:200` `Apply` memberi *timestamp*. Tanda pergeserannya acak per layanan.
4. `internal/conformance/run.go:108` `Suite` menjalankan E1, dan `:171` `Corpus` menjalankan E2 dan E3.
5. `experiments/analysis/analyze.py` menghitung matriks, McNemar, *bootstrap*, dan ringkasan waktu.

### E4, aplikasi terkontrol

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

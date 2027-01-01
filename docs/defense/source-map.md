# Peta Sumber Bukti

Gunakan berkas ini saat penguji bertanya "angka ini dari mana?" atau meminta bukti suatu klaim. Cari klaim, tabel, atau gambarnya, lalu buka berkas yang tertulis di kolom terakhir.

**Singkatan:** `L1/` = `results/laptop-1/`, `T/` = `content/skripsi/tables/`, `BAB3` = `content/skripsi/chapters/bab3-metodologi.tex` (pola yang sama untuk bab lain). Berkas berawalan `PORV:` berada di repositori PORV pada *commit* (titik simpan versi kode) `8f50a8b`; nomor barisnya hanya berlaku pada versi itu.

Versi yang disusun menurut klaim juga tersedia di [`docs/reproducibility/claim-traceability.md`](../reproducibility/claim-traceability.md).

## 1. Klaim utama

**Sederhananya:** Tabel ini membantu Anda membuktikan angka apa pun yang disebut saat sidang. Jika penguji meminta sumber suatu klaim, cari barisnya lalu buka berkas pada kolom paling kanan.

Istilah singkat pada tabel:

- *Oracle*: jawaban acuan yang dihitung terpisah.
- *Multitrace*: pembanding yang mengabaikan hubungan sebab-akibat antarlayanan.
- FPR dan FNR: bagian kasus yang seharusnya diterima tetapi ditolak, dan bagian yang seharusnya ditolak tetapi lolos.
- *Abstain*: alat tidak memutuskan karena bukti tidak cukup.
- TP, FN, TN: kesalahan yang tertangkap, kesalahan yang lolos, dan kasus benar yang diterima.
- P95: batas waktu yang dipenuhi 95 persen pengukuran.
- McNemar: uji untuk membandingkan dua metode pada data yang sama.

Kolom Slide menunjukkan slide tentang klaim itu; tidak semua angkanya tertulis di slide.

| Klaim | Skripsi | Slide | Berkas bukti |
| --- | --- | --- | --- |
| 1.400 graf, 880 kompatibel, 520 tidak, 0 ketidaksesuaian, 160 dilewati | Bagian 4.3, Tabel 4.1 | 7 | `L1/synthetic/suite.csv` kolom `oracle`, `search`, `search_local`, `agree`; `L1/synthetic/report.md` |
| Graf E1 terbesar memiliki 1.260 urutan | Bagian 4.3 | – | `L1/synthetic/suite.csv` kolom `total_orders` |
| 1.290 observasi E4 sama dengan enumerasi | Bagian 4.3 | – | `L1/e4/report.md` |
| 30 S8 dan 90 varian S9 tidak dapat disimpulkan | Bagian 4.3 | 7, B2 | S8: `L1/e4/e4-summary.csv`; S9: `L1/e4/report.md` (melalui 1.290 observasi); rinciannya di `e4.csv` mentah |
| *Multitrace* meloloskan 118/450 (FNR 0,262) | Bagian 4.4, Tabel 4.2 | 8, B1 | `L1/synthetic/confusion.csv` baris `multitrace,none` |
| Topologis menolak 145/300 (FPR 0,483) | Bagian 4.4, Tabel 4.2 | 8, B1 | `L1/synthetic/confusion.csv` baris `topological,mixed` |
| Interval k=1 memutuskan 452/1.200 (37,7%) | Bagian 4.4, Tabel 4.4 | B1 | `L1/synthetic/confusion.csv`; `L1/synthetic/paired.csv` kolom `eligible_pairs` |
| Selisih galat dan interval kepercayaan 95% | Tabel 4.3 | B1 | `L1/synthetic/paired.csv` kolom `error_diff`, `ci_lo`, `ci_hi` |
| Pemeriksaan lokal menolak 202/450; 98/1.200 urutan jam melawan sisi kausal | Bagian 4.4 | – | Hanya di `decisions.csv` mentah; bangkitkan ulang (bagian 6), lalu hitung alasan `local:` dan `contradicts` |
| P95 tertinggi 1,21 ms, 5.692 konfigurasi, 0 terhenti | Bagian 4.5, Tabel 4.5 | 7 | `L1/synthetic/scaling.csv` baris `existential,4,20` |
| Lokal 24,4 µs, tanpa lokal 9,3 µs | Bagian 4.5 | – | `L1/synthetic/scaling.csv` baris `existential,4,20` dan `existential_nolocal,4,20` |
| P95 tertinggi di mesin awan 0,82 ms | Bagian 4.5 | – | `results/final-1/synthetic/scaling.csv` |
| 300 eksekusi, 0 kegagalan, catatan aksi cocok 300/300 | Bagian 4.2 dan 4.6 | – | `L1/e4/report.md`, `L1/RUN-REPORT.md` bagian 4 |
| Verifier TP 150, FN 30, TN 90, *abstain* 30 | Bagian 4.6, Tabel 4.7 | 10, B2 | `L1/e4/report.md`; dapat dijumlahkan dari `L1/e4/e4-summary.csv` |
| Seluruh 30 FN adalah S7 | Bagian 4.6, Tabel 4.6 | 10, 11, B2 | `L1/e4/e4-summary.csv` baris `s7-unordered-prerequisite` |
| Geser 100 ms: *timestamp* menolak 90/90 | Bagian 4.6, Tabel 4.9 | 9, B3 | `T/tab-e4-shift.tex`; `L1/e4/report.md` (k=0, risiko 0,333) |
| McNemar 60:0, 0:18, 0:30, 0:30, 30:30 | Tabel 4.8 | B2 | `L1/e4/e4_mcnemar.csv` |
| E5: 30 pesanan, 270 observasi, 1.350 keputusan | Bagian 4.7, Lampiran A | 9 | `L1/e5/e5.csv` (1.350 baris data) |
| *Timestamp* menolak 31/180, interval menahan 120/180 | Bagian 4.7, Tabel 4.10 | 9 | `L1/e5/e5.csv` kolom `variant`, `strategy`, `verdict` |
| E1 dan E2 identik per *byte* pada dua mesin | Bagian 4.2 | – | `suite.csv` di `L1/synthetic/` dan `results/final-1/synthetic/`; *hash* `decisions.csv` di `L1/RUN-REPORT.md` bagian 3 |

## 2. Tabel

Daftar ini menunjukkan letak setiap tabel di naskah LaTeX serta berkas data asal yang dipakai untuk membuatnya.

| Tabel | Isi | Berkas LaTeX | Data asal |
| --- | --- | --- | --- |
| 2.1 | Pemetaan konsep Weil-Kennedy | `BAB2`, label `tab:wk-mapping` | Makalah Weil-Kennedy dkk. |
| 2.2 | Penelitian terkait | `BAB2`, `tab:related` | `content/skripsi/references.bib`, `docs/SOURCE-NOTES.md` |
| 3.1 | Dasar tiga keputusan | `BAB3`, `tab:verdict` | `PORV:internal/workflow/search.go:225` |
| 3.2 | Contoh observasi satu pesanan | `BAB3`, `tab:example-trace` | `PORV:examples/workflow/worked-example.json` |
| 3.3 | Langkah pencarian | `BAB3`, `tab:example-search` | `PORV:internal/workflow/workflow_test.go:57` |
| 3.4 | Titik a, c, p pada demo | `BAB3`, `tab:external-checkpoints` | `docs/OTEL-OBSERVATION-CONTRACT.md`, `experiments/otel-pilot/business-checkpoints.patch` |
| 3.5 | Skenario S1–S11 | `BAB3`, `tab:scenarios` | `PORV:internal/shop/scenario.go:21` |
| 4.1 | E1 | `T/tab-e1.tex` | `L1/synthetic/suite.csv` |
| 4.2 | E2, galat per kelas | `T/tab-e2-confusion.tex` | `L1/synthetic/confusion.csv` |
| 4.3 | E2, berpasangan | `T/tab-e2-paired.tex` | `L1/synthetic/paired.csv` |
| 4.4 | E2, interval | `T/tab-e2-interval.tex` | `L1/synthetic/confusion.csv` baris `interval k=… offset=…` |
| 4.5 | E3 | `T/tab-e3.tex` | `L1/synthetic/scaling.csv` |
| 4.6 | E4 per skenario | `T/tab-e4-scenario.tex` | `L1/e4/e4-summary.csv`; mentahnya `e4.csv` |
| 4.7 | E4, matriks keputusan | `T/tab-e4-confusion.tex` | `L1/e4/report.md`; mentahnya `e4.csv` |
| 4.8 | E4, McNemar | `T/tab-e4-mcnemar.tex` | `L1/e4/e4_mcnemar.csv` |
| 4.9 | E4, pergeseran jam | `T/tab-e4-shift.tex` | `e4.csv` mentah; ringkasan k di `L1/e4/report.md` |
| 4.10 | E5 | `T/tab-e5.tex` | `L1/e5/e5.csv` |
| A.1 | Uji kelayakan penutupan | `lampiran-integrasi.tex`, `tab:pilot-closure` | `experiments/otel-pilot/completeness-observations.json` |

## 3. Gambar, listing, dan persamaan

Daftar ini menunjukkan berkas sumber untuk setiap gambar, potongan kode atau konfigurasi (*listing*), dan rumus utama di skripsi.

| Nomor | Isi | Berkas |
| --- | --- | --- |
| Gambar 2.1 | Urutan parsial pesanan | `content/skripsi/diagrams/partial-order.tex` |
| Gambar 3.1 | Alur observasi, pemeriksa, pembanding | `content/skripsi/diagrams/architecture-overview.tex` |
| Gambar 3.2 | Tahapan penelitian | `content/skripsi/diagrams/experiment-flow.tex` |
| Gambar 3.3 | DFA pemesanan | `content/skripsi/diagrams/workflow-dfa.tex` |
| Gambar 4.1 | Skala P95 dan konfigurasi | `T/e3-existential-w{1,2,4}.dat` |
| Listing 2.1–2.3 | Prosedur Weil-Kennedy | `BAB2` |
| Listing 3.1 | Model YAML pemesanan | `PORV:examples/workflow/checkout.yaml` |
| Listing 3.2 | Peristiwa demo | `experiments/e5/model.yaml` |
| Persamaan 2.1 | Penerimaan *multitrace* | `BAB2`, `eq:wk-accept`; `PORV:internal/workflow/comparators.go:7` |
| Persamaan 2.2 | Kesesuaian eksistensial | `BAB2`, `eq:existential`; `PORV:internal/workflow/search.go:225` |
| Persamaan 3.1 | Batas ideal dan konfigurasi | `BAB3`, Bagian 3.2.3; `PORV:internal/workflow/search.go:57` |
| FPR, FNR, *precision*, *recall*, cakupan | Metrik | `BAB3`, Bagian 3.4.2; `PORV:experiments/analysis/analyze.py` |

## 4. Rancangan dan keputusan

| Pertanyaan | Dokumen |
| --- | --- |
| Mengapa semantik eksistensial? | `docs/adr/0001-existential-workflow-conformance.md` |
| Kapan target dan *seed* dibekukan? | `docs/EVALUATION-PROTOCOL.md`, `L1/manifest-final.json`, `PORV:experiments/manifest.json` |
| Apa isi kontrak demo? | `docs/OTEL-OBSERVATION-CONTRACT.md` |
| Mengapa OpenTelemetry Demo? | `docs/APPLICATION-FEASIBILITY.md` |
| Bagaimana hasil uji awal? | `docs/OTEL-PILOT-RESULTS.md` |
| Bagaimana menjalankan ulang semuanya? | `docs/LAPTOP-RUNBOOK.md`, `L1/RUN-REPORT.md` |
| Bagaimana sumber pustaka diperiksa? | `docs/SOURCE-NOTES.md` |

## 5. Identitas eksperimen

**Sederhananya:** Bagian ini menyimpan identitas pasti dari kode, angka acak awal, dan berkas hasil yang dipakai pada sidang. Penguji bisa memakainya untuk memastikan bahwa angka Anda benar-benar berasal dari versi program dan isi data yang sama, bukan tertukar dengan percobaan lama.

Istilah singkat: *seed* adalah angka awal pembangkit data acak agar eksperimen bisa diulang persis sama, dan SHA-256 adalah *hash* (sidik jari digital) untuk mengecek apakah isi dua berkas sama persis.

| Butir | Nilai | Berkas |
| --- | --- | --- |
| *Commit* PORV | `8f50a8b` (dahulu `d6c6d9f`, isi identik) | `L1/RUN-REPORT.md` bagian 3; `L1/porv-commit.txt` memuat *hash* lama |
| *Seed* resmi / kalibrasi | 2026122206 / 1 | `L1/manifest-final.json`; Bagian 4.2 |
| SHA-256 `suite.csv` | `29c44fa38df8d575fb2daaadad2194372b93433b258c4d0fd38b6acfd4dcef90` | dapat dihitung ulang |
| SHA-256 `decisions.csv` | `b78307be978bc8360399920e14237087dfaef161622be5874229ed03b8e62307` | tercatat di `L1/RUN-REPORT.md` |
| Revisi OpenTelemetry Demo | `63649d6d6a59de88fb421b88c3c3a6185b6d21ad` | Lampiran A |
| Mesin resmi | AMD Ryzen AI 7 350, WSL2, Go 1.27.5 | `L1/synthetic/environment.json`, `L1/RUN-REPORT.md` bagian 2 |

## 6. Yang tidak ada di repositori ini

**Sederhananya:** Beberapa berkas data mentah tidak ikut disimpan di repositori ini, tetapi sebagian angkanya tetap bisa dicek lewat berkas ringkasan. Khusus untuk daftar keputusan eksperimen sintetis, Anda bisa membuatnya ulang dalam hitungan detik dengan hasil yang persis sama.

| Berkas | Akibat | Pengganti |
| --- | --- | --- |
| `e4/e4.csv` | Tabel 4.6, 4.7, dan 4.9 tidak dapat dibangkitkan ulang; `make_tables.py` berhenti di sini | `L1/e4/e4-summary.csv`, `L1/e4/report.md` |
| `synthetic/decisions.csv` | Angka 202/450 dan 98/1.200 tidak dapat ditelusuri dari repositori saja | Bangkitkan ulang dari *seed*, sekitar lima detik |
| `synthetic/timing.csv` | Sampel waktu mentah tidak dapat dibuka | `scaling.csv` |
| `.research/otel-pilot/runs/` | Bukti mentah E5 per pesanan hanya disimpan lokal | `L1/e5/e5.csv` |

Untuk membuat ulang `decisions.csv` dari PORV `8f50a8b` (sekitar lima detik) dan mengecek kecocokan angkanya:

```bash
./bin/conformance-eval --manifest experiments/manifest-final.json --only corpus --out /tmp/corpus
sha256sum /tmp/corpus/decisions.csv                                  # b78307be…
grep ',existential,' /tmp/corpus/decisions.csv | grep -c 'local: no order'            # 202
awk -F, '$10=="0" && $11=="timestamp"' /tmp/corpus/decisions.csv | grep -c contradicts  # 98
```

Diuji pada 29 Desember 2026: *hash* sama dengan yang tercatat di `RUN-REPORT.md`. Isi `timing.csv` akan berbeda karena bergantung pada mesin.

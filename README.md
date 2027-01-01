# Skripsi: Verifikasi Runtime Berbasis Partial Order pada Interaksi Layanan Asinkron Menggunakan OpenTelemetry

> Program Studi Ilmu Komputer, Departemen Ilmu Komputer dan Elektronika, FMIPA UGM

Satu pesanan di aplikasi biasanya melewati beberapa layanan, misalnya pesan, bayar, lalu kirim. Jam di tiap layanan bisa berbeda, jadi urutan kejadian tidak selalu bisa dibaca dari jam. Skripsi ini membuat **PORV**, alat yang memeriksa urutan itu dari catatan sebab-akibat. PORV menerima suatu pesanan jika ada paling sedikit **satu** urutan yang cocok dengan aturan. Cocok dengan aturan belum tentu berarti aplikasinya benar.

Yang ditemukan:

- Keputusan PORV tidak berubah saat jam digeser.
- Mencoba urutan lain hanya terbukti membantu pada data buatan yang aturannya menerima sebagian urutan saja (*mixed*).
- Bila pemeriksaan kelengkapan menemukan kejadian yang hilang, PORV menjawab "tidak dapat disimpulkan". Hubungan sebab-akibat yang lupa dicatat tidak ikut terdeteksi.
- PORV melewatkan S7, yaitu barang dikirim sebelum dibayar tanpa catatan sebab-akibat di antara keduanya.

Repository ini berisi naskah LaTeX lengkap, materi sidang, artefak reproduksibilitas (bahan untuk mengulang eksperimen), dan hasil eksperimen untuk skripsi **Sultan Devino Suyudi** (`23/521686/PA/22442`):

- **Judul (ID):** Verifikasi *Runtime* Berbasis *Partial Order* pada Interaksi Layanan Asinkron Menggunakan OpenTelemetry
- **Judul (EN):** Partial-Order-Based Runtime Verification of Asynchronous Service Interactions Using OpenTelemetry
- **Pembimbing:** Dr.techn. Guntur Budi Herwanto, S.Kom., M.Cs.
- **Penguji:** Faizal Makhrus, S.Kom., M.Sc., Ph.D. & Prof. Dr.-Ing. Mhd. Reza M. I. Pulungan, S.Si., M.Sc.
- **Prototipe:** **PORV** (*Partial-Order Runtime Verification*), verifikasi *runtime offline* yang memeriksa kesesuaian observasi OpenTelemetry terhadap spesifikasi alur kerja berbentuk DFA.

---

## Ringkasan Artefak

| Artefak | Lokasi Utama | Perintah Build / Cek |
| --- | --- | --- |
| **Naskah Skripsi** (Bab I–V + Lampiran A) | [content/skripsi/main.pdf](content/skripsi/main.pdf) | `make skripsi` |
| **Slide Sidang Skripsi** (14 utama + 4 cadangan + skrip bicara) | [presentation/skripsi/main.pdf](presentation/skripsi/main.pdf), [script.md](presentation/skripsi/contents/script.md) | `make presentation-skripsi` |
| **Panduan & Q&A Sidang** | [defense-master-guide.md](docs/defense/defense-master-guide.md), [qa.md](docs/defense/qa.md), [source-map.md](docs/defense/source-map.md), [thesis-and-code-walkthrough.md](docs/defense/thesis-and-code-walkthrough.md) | — |
| **Reproduksibilitas & Hasil Eksperimen** (E1–E5) | [results/laptop-1/](results/laptop-1/RUN-REPORT.md), [make_tables.py](experiments/results/make_tables.py), [claim-traceability.md](docs/reproducibility/claim-traceability.md) | `make skripsi-tables RESULTS=results/laptop-1` |
| **Audit Gaya Naskah** | [scripts/check_thesis_style.py](scripts/check_thesis_style.py) | `make thesis-style` |
| **Arsip Proposal** (naskah & slide seminar) | [content/proposal/main.pdf](content/proposal/main.pdf), [presentation/proposal/main.pdf](presentation/proposal/main.pdf) | `make proposal`, `make presentation` |

---

## Ringkasan Hasil Eksperimen (`results/laptop-1`)

**Sederhananya:** Ada lima uji (E1 sampai E5) untuk melihat apakah PORV menghitung dengan benar, cukup cepat, dan bisa dipakai pada aplikasi contoh. Hasilnya, PORV sama persis dengan pengecekan semua urutan yang mungkin pada kasus kecil, tetap cepat pada ukuran yang diuji (sampai 20 kejadian, paling banyak 4 di antaranya tidak saling berurutan), dan tidak tertipu saat jam komputer antarlayanan bergeser. Batasannya, pencarian banyak urutan hanya membantu pada kasus sintetis yang menerima sebagian urutan saja, dan bug kirim sebelum bayar tanpa catatan sebab-akibat tetap tidak bisa ditangkap.

Seluruh eksperimen resmi E1–E5 dijalankan pada 23 Desember 2026 (lihat [results/laptop-1/RUN-REPORT.md](results/laptop-1/RUN-REPORT.md) untuk rincian lingkungan, commit, hash, dan catatan kompatibilitas Podman):

Istilah yang dipakai di bawah:

- **Verifier eksistensial:** PORV, yang mencari minimal satu urutan yang cocok.
- ***Oracle*:** jawaban acuan yang dibuat terpisah. Pada E4 acuannya adalah catatan aksi aplikasi (*ledger*).
- **FPR dan FNR:** bagian kasus yang keliru ditolak, dan bagian kasus yang keliru diterima. FP dan FN adalah jumlahnya.
- **`cov`:** bagian kasus yang diberi keputusan.
- ***Multitrace*:** pembanding yang hanya melihat urutan di dalam tiap layanan.
- ***Timestamp* langsung:** pembanding yang mengurutkan kejadian dari jam.
- ***Cutoff*:** pemeriksaan dihentikan karena mencapai batas waktu atau jumlah langkah.

Hasil tiap uji:

- **E1 (Validasi Oracle, 1.400 graf kecil $n \le 8$):** 0 ketidakcocokan antara verifier eksistensial PORV dan enumerasi seluruh urutan topologis.
- **E2 (Graf Sintetis, 1.200 graf dasar):** verifier eksistensial mencapai `FPR = 0,000` dan `FNR = 0,000` (`cov = 1,000`). Menghapus sisi lintas layanan (*multitrace*) menghasilkan `FNR = 0,262` (`FN = 118`); satu urutan topologis menghasilkan `FPR = 0,193` (`FP = 145`); *timestamp* langsung menghasilkan `FPR = 0,203` dan `FNR = 0,013`.
- **E3 (Skalabilitas, hingga $n = 20, w = 4$):** 0 *cutoff*, `cov = 1,000`, dengan latensi persentil ke-95 tertinggi `1.210,2 µs` (`1,21 ms`).
- **E4 (Aplikasi Terkontrol 4 Layanan, 300 eksekusi):** kecocokan *ledger oracle* `300/300` dan kecocokan dengan enumerasi `1.290/1.290`. Pergeseran jam 100 ms membuat *timestamp* langsung menolak seluruh 90 eksekusi benar yang diputuskan sementara verifier eksistensial tidak berubah; batas deteksi muncul pada skenario S7 yang tidak meninggalkan sisi kausal.
- **E5 (OpenTelemetry Demo, 30 pesanan):** `1.350` keputusan dari lima strategi pada `270` observasi; `270` keputusan verifier eksistensial semuanya sama dengan label yang diharapkan; stabil terhadap pergeseran jam hingga `±5 menit` dan mengembalikan *inconclusive* saat telemetri hilang.

---

## Quick Start

### Opsi A: Kompilasi Lokal (WSL TeX Live 2026)

TeX Live 2026 terpasang lokal di `/home/molly/.local/share/texlive/2026` (mencakup `pdflatex`, `xelatex`, `bibtex`, `latexmk` 4.88, `makeindex`, Babel Indonesia, TikZ, pgfplots, `natbib`, `nomencl`, dan `listings`).

Sesi `zsh` baru memuat instalasi melalui `~/.config/texlive/env.sh`. Untuk terminal yang sudah terbuka:

```sh
. "$HOME/.config/texlive/env.sh"
```

`Makefile` juga menambahkan jalur TeX Live langsung ke `PATH`, sehingga perintah `make` tetap berjalan tanpa perlu me-restart terminal.

```sh
# Skripsi & materi sidang
make skripsi                       # Kompilasi diagram + Bab I-V + Lampiran A -> content/skripsi/main.pdf
make skripsi-diagrams              # Kompilasi ulang diagram TikZ skripsi saja
make skripsi-tables RESULTS=results/laptop-1   # Regenerasi tabel/data pgfplots Bab IV
make presentation-skripsi          # Kompilasi slide sidang (XeLaTeX) -> presentation/skripsi/main.pdf
make thesis-style                  # Jalankan audit gaya naskah (scripts/check_thesis_style.py)

# Arsip proposal & utilitas
make proposal                      # Kompilasi arsip proposal -> content/proposal/main.pdf
make proposal-diagrams             # Kompilasi ulang diagram TikZ proposal
make presentation                  # Kompilasi slide seminar proposal (XeLaTeX)
make watch                         # Rebuild otomatis proposal saat sumber berubah
make reference                     # Kompilasi checkout proposal referensi (.reference/skripsi)
make clean                         # Hapus file bantu kompilasi, pertahankan PDF
```

### Opsi B: Docker (tanpa TeX Live lokal)

```sh
make build-docker                  # Build image skripsi-latex:latest dari docker/Dockerfile
make skripsi-docker                # Kompilasi content/skripsi/main.pdf di Docker
make presentation-skripsi-docker   # Kompilasi presentation/skripsi/main.pdf di Docker
make proposal-docker               # Kompilasi content/proposal/main.pdf di Docker
make presentation-docker           # Kompilasi presentation/proposal/main.pdf di Docker
```

Untuk menambahkan paket LaTeX baru pada instalasi lokal:

```sh
tlmgr install package-name
```

---

## Struktur Repository

```text
skripsi/
├── content/
│   ├── skripsi/                       # Naskah skripsi utama (Bab I-V + Lampiran A)
│   │   ├── main.tex / main.pdf
│   │   ├── ugmskripsi.cls
│   │   ├── ugmplainnat.bst
│   │   ├── references.bib
│   │   ├── chapters/                  # bab1-pendahuluan.tex .. bab5-kesimpulan-dan-saran.tex, lampiran-integrasi.tex
│   │   ├── diagrams/                  # partial-order, workflow-dfa, architecture-overview, experiment-flow (.tex/.pdf)
│   │   ├── figures/                   # logougm.png
│   │   └── tables/                    # Tabel & file .dat hasil experiments/results/make_tables.py
│   └── proposal/                      # Arsip proposal yang telah diseminarkan
├── presentation/
│   ├── skripsi/                       # Slide sidang skripsi (main.tex, main.pdf, contents/script.md)
│   └── proposal/                      # Arsip slide seminar proposal
├── docs/
│   ├── defense/                       # Panduan sidang, Q&A, source map, walkthrough naskah & kode
│   ├── reproducibility/               # Ketertelusuran klaim (claim-traceability.md)
│   ├── adr/                           # Catatan keputusan arsitektur (0001-existential-workflow-conformance.md)
│   └── *.md                           # Kontrak observasi, protokol evaluasi, runbook, catatan pilot
├── experiments/
│   ├── e5/                            # Skrip eksekusi OpenTelemetry Demo (E5)
│   ├── otel-pilot/                    # Konfigurasi & pemeriksaan kelengkapan pilot OTel
│   └── results/make_tables.py         # Generator tabel & data plot Bab IV dari hasil mentah
├── results/
│   ├── laptop-1/                      # Hasil resmi eksperimen E1-E5 & RUN-REPORT.md
│   └── final-1/                       # Ringkasan awal E1-E4
├── scripts/
│   └── check_thesis_style.py          # Pemeriksaan gaya & konsistensi naskah
├── docker/
│   └── Dockerfile                     # Image build LaTeX
├── .github/workflows/
│   └── compile-latex.yml              # CI: kompilasi otomatis PDF
├── Makefile
├── .latexmkrc
├── CHANGELOG.md
├── CONTEXT.md
└── REFERENCE-NOTES.md
```

---

## Troubleshooting

| Masalah | Solusi |
| --- | --- |
| `latexmk: not found` | Muat `~/.config/texlive/env.sh` atau jalankan lewat `make` / target `*-docker`. |
| Sitasi tampil `[?]` | Pastikan kompilasi melalui `latexmk` (`make skripsi`), yang otomatis menjalankan BibTeX dan pengulangan `pdflatex`. |
| PDF tidak terbarui | Jalankan `make clean` lalu kompilasi ulang (`make skripsi` atau `make presentation-skripsi`). |
| Docker gagal | Pastikan daemon Docker/Podman berjalan dan image sudah dibangun via `make build-docker`. |

---

## Provenance Template

Kelas `ugmskripsi.cls` dan `logougm.png` diadaptasi dari snapshot `vityasyyy/skripsi` yang dicatat pada [REFERENCE-NOTES.md](REFERENCE-NOTES.md), dengan atribusi penulis asli tetap dipertahankan. Untuk merekonstruksi checkout referensi terpisah (tidak termasuk dalam riwayat Git repo ini):

```sh
mkdir -p .reference
git clone https://github.com/vityasyyy/skripsi.git .reference/skripsi
git -C .reference/skripsi checkout 1d4be15f23b5ba4e60425de5a0795f6452c1b6c0
make reference
```

Catatan riwayat perubahan utama tersedia di [CHANGELOG.md](CHANGELOG.md).

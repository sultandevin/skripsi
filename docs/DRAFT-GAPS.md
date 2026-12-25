# What the Dec 28 draft still needs (checked Dec 26, branch bab4-hasil)

Bab IV (laptop-1 numbers) and Bab V (draft) are in. The items below are still proposal text.

## Abstracts (main.tex, both languages)
- Written in the future tense: "Penelitian diharapkan menghasilkan ..." / "Expected contributions are ...".
  Replace the last 2 to 3 sentences with the results: 1,400/1,400 oracle agreement, multitrace misses 26.2%,
  one topological order wrongly rejects 48.3% on mixed models, timestamps fail after a 100 ms shift,
  S7 limit, E5 integration on 30 orders.
- Both abstracts promise "explanation size"; it is not reported (see below).

## Bab I
- Line 12: "Proposal ini memeriksa ..." -> "Penelitian ini ...".
- 1.6 Sistematika (line 43): says the proposal has four chapters and Bab IV is the schedule.
  Needs five chapters: Bab IV Hasil dan Pembahasan, Bab V Kesimpulan dan Saran.
- Manfaat (line 38): "diharapkan" can stay, but reads better as what the results show.

## Bab II
- "proposal ini" at lines 6 and 202, and the table header at line 210 ("ruang lingkup proposal").

## Bab III (methods written as plans)
- Line 225: says the existential search, local check and four comparators "perlu dikembangkan dan diuji". They are built.
- Line 227: hardware "akan dicatat"; "Nilai perangkat keras tidak ditetapkan sebelum mesin eksperimen dipilih". Point to 4.2 instead.
- Line 263 to 267 (Status Uji Kelayakan Awal): ends with "merupakan pekerjaan berikutnya". Point to Bab IV.
- Line 271: "Jika jadwal terancam ..." (reduction plan). Say no reduction was needed.
- Line 341: heading "Rencana Analisis Statistik" -> "Analisis Statistik".
- Line 69: "format finalnya ditetapkan saat implementasi". The final format is the porv YAML model.
- 3 remaining "akan" (Bab II 1, Bab III 3, one is the table cell at line 249 that is fine).

## Not reported yet
- Explanation size (Bab III line 324 lists it as a main metric; 4.9 says it is not reported).
  Either compute it (events in each rejection explanation, from the E4 runs) or drop it from Bab III and the abstracts.

## Other
- main.tex line 22 comment says Bab I to III are still the proposal text; remove once fixed.
- docs/EVALUATION-PROTOCOL.md says 3 comparators and 8 tests; Bab III and Bab IV use 4 and 10. Repo doc only.

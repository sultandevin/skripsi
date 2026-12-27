SHELL := /bin/sh
ROOT := $(abspath .)
TEXLIVE_BIN ?= $(HOME)/.local/share/texlive/2026/bin/x86_64-linux
export PATH := $(TEXLIVE_BIN):$(PATH)

.PHONY: help reference proposal proposal-diagrams skripsi skripsi-tables presentation watch clean

help:
	@echo 'make reference  Compile the separate reference proposal'
	@echo 'make proposal   Compile our proposal once proposal/main.tex exists'
	@echo 'make proposal-diagrams  Regenerate the proposal diagrams'
	@echo 'make skripsi    Compile the draft skripsi (Bab IV results) to content/skripsi/main.pdf'
	@echo 'make skripsi-tables RESULTS=<dir>  Regenerate Bab IV tables from raw results'
	@echo 'make presentation  Compile the UGM proposal slides (XeLaTeX)'
	@echo 'make watch      Rebuild our proposal whenever its sources change'
	@echo 'make clean      Remove generated LaTeX files while keeping PDFs'

reference:
	@test -f .reference/skripsi/content/proposal/main.tex || { echo 'Reference checkout is missing; see README.md.'; exit 1; }
	mkdir -p build/reference/chapters
	latexmk -norc -r "$(ROOT)/.latexmkrc" -cd -outdir="$(ROOT)/build/reference" .reference/skripsi/content/proposal/main.tex

proposal: proposal-diagrams
	@test -f content/proposal/main.tex || { echo 'Proposal source is missing.'; exit 1; }
	mkdir -p build/proposal/chapters
	latexmk -norc -r "$(ROOT)/.latexmkrc" -cd -outdir="$(ROOT)/build/proposal" content/proposal/main.tex
	cp build/proposal/main.pdf content/proposal/main.pdf

proposal-diagrams:
	mkdir -p build/proposal-diagrams
	@for diagram in partial-order workflow-dfa architecture-overview experiment-flow; do \
		latexmk -norc -r "$(ROOT)/.latexmkrc" -cd -outdir="$(ROOT)/build/proposal-diagrams" "content/proposal/diagrams/$$diagram.tex" || exit 1; \
		cp "build/proposal-diagrams/$$diagram.pdf" "content/proposal/diagrams/$$diagram.pdf" || exit 1; \
	done

skripsi:
	mkdir -p build/skripsi/chapters
	latexmk -norc -r "$(ROOT)/.latexmkrc" -cd -outdir="$(ROOT)/build/skripsi" content/skripsi/main.tex
	cp build/skripsi/main.pdf content/skripsi/main.pdf

skripsi-tables:
	@test -n "$(RESULTS)" || { echo 'Set RESULTS to the raw final-1 results folder.'; exit 1; }
	python3 -I experiments/results/make_tables.py "$(RESULTS)" content/skripsi/tables

presentation:
	mkdir -p build/presentation
	latexmk -norc -r "$(ROOT)/presentation/proposal/latexmkrc" -cd -outdir="$(ROOT)/build/presentation" presentation/proposal/main.tex
	cp build/presentation/main.pdf presentation/proposal/main.pdf

watch: proposal-diagrams
	@test -f content/proposal/main.tex || { echo 'Proposal source is missing.'; exit 1; }
	mkdir -p build/proposal/chapters
	latexmk -norc -r "$(ROOT)/.latexmkrc" -cd -pvc -view=none -outdir="$(ROOT)/build/proposal" content/proposal/main.tex

clean:
	@if test -f presentation/proposal/main.tex; then latexmk -norc -r "$(ROOT)/presentation/proposal/latexmkrc" -cd -c -outdir="$(ROOT)/build/presentation" presentation/proposal/main.tex; fi
	@if test -f .reference/skripsi/content/proposal/main.tex; then latexmk -norc -r "$(ROOT)/.latexmkrc" -cd -c -outdir="$(ROOT)/build/reference" .reference/skripsi/content/proposal/main.tex; fi
	@if test -f content/proposal/main.tex; then latexmk -norc -r "$(ROOT)/.latexmkrc" -cd -c -outdir="$(ROOT)/build/proposal" content/proposal/main.tex; fi
	@if test -f content/skripsi/main.tex; then latexmk -norc -r "$(ROOT)/.latexmkrc" -cd -c -outdir="$(ROOT)/build/skripsi" content/skripsi/main.tex; fi
	@for diagram in partial-order workflow-dfa architecture-overview experiment-flow; do \
		latexmk -norc -r "$(ROOT)/.latexmkrc" -cd -c -outdir="$(ROOT)/build/proposal-diagrams" "content/proposal/diagrams/$$diagram.tex" || exit 1; \
	done

SHELL := /bin/sh
ROOT := $(abspath .)
TEXLIVE_BIN ?= $(HOME)/.local/share/texlive/2026/bin/x86_64-linux
export PATH := $(TEXLIVE_BIN):$(PATH)

DOCKER_IMAGE := skripsi-latex
DOCKER_TAG := latest
DOCKER_RUN := docker run --rm -v "$(ROOT):/work" -w /work $(DOCKER_IMAGE):$(DOCKER_TAG)

DIAGRAMS := partial-order workflow-dfa architecture-overview experiment-flow

.PHONY: help reference proposal proposal-diagrams skripsi skripsi-diagrams skripsi-tables \
	presentation presentation-skripsi presentation-skripsi-diagrams thesis-style \
	build-docker proposal-docker skripsi-docker presentation-docker presentation-skripsi-docker \
	watch clean

help:
	@echo 'Local builds:'
	@echo '  make skripsi                       Compile the completed thesis (Bab I-V + Lampiran A) to content/skripsi/main.pdf'
	@echo '  make skripsi-diagrams              Regenerate standalone TikZ diagram PDFs for the thesis'
	@echo '  make skripsi-tables RESULTS=<dir>  Regenerate Bab IV tables and plots from raw results (e.g. results/laptop-1)'
	@echo '  make presentation-skripsi          Compile the thesis defense slides (XeLaTeX) to presentation/skripsi/main.pdf'
	@echo '  make presentation-skripsi-diagrams Regenerate TikZ diagrams for the defense slides (no-op if none exist)'
	@echo '  make thesis-style                  Run automated thesis prose and style checks (scripts/check_thesis_style.py)'
	@echo '  make proposal                      Compile the archived proposal to content/proposal/main.pdf'
	@echo '  make proposal-diagrams             Regenerate standalone TikZ diagram PDFs for the proposal'
	@echo '  make presentation                  Compile the archived proposal slides (XeLaTeX) to presentation/proposal/main.pdf'
	@echo '  make reference                     Compile the separate reference proposal checkout'
	@echo '  make watch                         Rebuild the proposal whenever its sources change'
	@echo '  make clean                         Remove auxiliary LaTeX build files while keeping PDFs'
	@echo ''
	@echo 'Docker builds (no local TeX Live required):'
	@echo '  make build-docker                  Build the $(DOCKER_IMAGE):$(DOCKER_TAG) image from docker/Dockerfile'
	@echo '  make skripsi-docker                Compile content/skripsi/main.pdf in Docker'
	@echo '  make proposal-docker               Compile content/proposal/main.pdf in Docker'
	@echo '  make presentation-docker           Compile presentation/proposal/main.pdf in Docker'
	@echo '  make presentation-skripsi-docker   Compile presentation/skripsi/main.pdf in Docker'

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
	@for diagram in $(DIAGRAMS); do \
		latexmk -norc -r "$(ROOT)/.latexmkrc" -cd -outdir="$(ROOT)/build/proposal-diagrams" "content/proposal/diagrams/$$diagram.tex" || exit 1; \
		cp "build/proposal-diagrams/$$diagram.pdf" "content/proposal/diagrams/$$diagram.pdf" || exit 1; \
	done

skripsi: skripsi-diagrams
	@test -f content/skripsi/main.tex || { echo 'Skripsi source is missing.'; exit 1; }
	mkdir -p build/skripsi/chapters
	latexmk -norc -r "$(ROOT)/.latexmkrc" -cd -outdir="$(ROOT)/build/skripsi" content/skripsi/main.tex
	cp build/skripsi/main.pdf content/skripsi/main.pdf

skripsi-diagrams:
	mkdir -p build/skripsi-diagrams
	@for diagram in $(DIAGRAMS); do \
		latexmk -norc -r "$(ROOT)/.latexmkrc" -cd -outdir="$(ROOT)/build/skripsi-diagrams" "content/skripsi/diagrams/$$diagram.tex" || exit 1; \
		cp "build/skripsi-diagrams/$$diagram.pdf" "content/skripsi/diagrams/$$diagram.pdf" || exit 1; \
	done

skripsi-tables:
	@test -n "$(RESULTS)" || { echo 'Set RESULTS to a raw results folder (e.g. RESULTS=results/laptop-1).'; exit 1; }
	python3 -I experiments/results/make_tables.py "$(RESULTS)" content/skripsi/tables

presentation:
	@test -f presentation/proposal/main.tex || { echo 'Proposal presentation source is missing.'; exit 1; }
	mkdir -p build/presentation
	latexmk -norc -r "$(ROOT)/presentation/proposal/latexmkrc" -cd -outdir="$(ROOT)/build/presentation" presentation/proposal/main.tex
	cp build/presentation/main.pdf presentation/proposal/main.pdf

presentation-skripsi-diagrams:
	@if ls presentation/skripsi/diagrams/*.tex >/dev/null 2>&1; then \
		mkdir -p build/presentation-skripsi-diagrams; \
		for tex in presentation/skripsi/diagrams/*.tex; do \
			name=$$(basename "$$tex" .tex); \
			xelatex -interaction=nonstopmode -halt-on-error -output-directory="$(ROOT)/build/presentation-skripsi-diagrams" "$$tex" || exit 1; \
			cp "build/presentation-skripsi-diagrams/$$name.pdf" "presentation/skripsi/diagrams/$$name.pdf" || exit 1; \
		done; \
	fi

presentation-skripsi: presentation-skripsi-diagrams
	@test -f presentation/skripsi/main.tex || { echo 'Skripsi presentation source is missing.'; exit 1; }
	mkdir -p build/presentation-skripsi
	latexmk -norc -r "$(ROOT)/presentation/skripsi/latexmkrc" -cd -outdir="$(ROOT)/build/presentation-skripsi" presentation/skripsi/main.tex
	cp build/presentation-skripsi/main.pdf presentation/skripsi/main.pdf

thesis-style:
	python3 scripts/check_thesis_style.py

build-docker:
	docker build -t $(DOCKER_IMAGE):$(DOCKER_TAG) -f docker/Dockerfile .

proposal-docker:
	$(DOCKER_RUN) sh -c '\
		mkdir -p build/proposal-diagrams build/proposal/chapters && \
		for diagram in $(DIAGRAMS); do \
			latexmk -norc -r /work/.latexmkrc -cd -outdir=/work/build/proposal-diagrams "content/proposal/diagrams/$$diagram.tex" || exit 1; \
			cp "build/proposal-diagrams/$$diagram.pdf" "content/proposal/diagrams/$$diagram.pdf" || exit 1; \
		done && \
		latexmk -norc -r /work/.latexmkrc -cd -outdir=/work/build/proposal content/proposal/main.tex && \
		cp build/proposal/main.pdf content/proposal/main.pdf'

skripsi-docker:
	$(DOCKER_RUN) sh -c '\
		mkdir -p build/skripsi-diagrams build/skripsi/chapters && \
		for diagram in $(DIAGRAMS); do \
			latexmk -norc -r /work/.latexmkrc -cd -outdir=/work/build/skripsi-diagrams "content/skripsi/diagrams/$$diagram.tex" || exit 1; \
			cp "build/skripsi-diagrams/$$diagram.pdf" "content/skripsi/diagrams/$$diagram.pdf" || exit 1; \
		done && \
		latexmk -norc -r /work/.latexmkrc -cd -outdir=/work/build/skripsi content/skripsi/main.tex && \
		cp build/skripsi/main.pdf content/skripsi/main.pdf'

presentation-docker:
	$(DOCKER_RUN) sh -c '\
		mkdir -p build/presentation && \
		latexmk -norc -r /work/presentation/proposal/latexmkrc -cd -outdir=/work/build/presentation presentation/proposal/main.tex && \
		cp build/presentation/main.pdf presentation/proposal/main.pdf'

presentation-skripsi-docker:
	$(DOCKER_RUN) sh -c '\
		if ls presentation/skripsi/diagrams/*.tex >/dev/null 2>&1; then \
			mkdir -p build/presentation-skripsi-diagrams; \
			for tex in presentation/skripsi/diagrams/*.tex; do \
				name=$$(basename "$$tex" .tex); \
				xelatex -interaction=nonstopmode -halt-on-error -output-directory=/work/build/presentation-skripsi-diagrams "$$tex" || exit 1; \
				cp "build/presentation-skripsi-diagrams/$$name.pdf" "presentation/skripsi/diagrams/$$name.pdf" || exit 1; \
			done; \
		fi && \
		mkdir -p build/presentation-skripsi && \
		latexmk -norc -r /work/presentation/skripsi/latexmkrc -cd -outdir=/work/build/presentation-skripsi presentation/skripsi/main.tex && \
		cp build/presentation-skripsi/main.pdf presentation/skripsi/main.pdf'

watch: proposal-diagrams
	@test -f content/proposal/main.tex || { echo 'Proposal source is missing.'; exit 1; }
	mkdir -p build/proposal/chapters
	latexmk -norc -r "$(ROOT)/.latexmkrc" -cd -pvc -view=none -outdir="$(ROOT)/build/proposal" content/proposal/main.tex

clean:
	@if test -f presentation/proposal/main.tex; then latexmk -norc -r "$(ROOT)/presentation/proposal/latexmkrc" -cd -c -outdir="$(ROOT)/build/presentation" presentation/proposal/main.tex; fi
	@if test -f presentation/skripsi/main.tex; then latexmk -norc -r "$(ROOT)/presentation/skripsi/latexmkrc" -cd -c -outdir="$(ROOT)/build/presentation-skripsi" presentation/skripsi/main.tex; fi
	@if test -f .reference/skripsi/content/proposal/main.tex; then latexmk -norc -r "$(ROOT)/.latexmkrc" -cd -c -outdir="$(ROOT)/build/reference" .reference/skripsi/content/proposal/main.tex; fi
	@if test -f content/proposal/main.tex; then latexmk -norc -r "$(ROOT)/.latexmkrc" -cd -c -outdir="$(ROOT)/build/proposal" content/proposal/main.tex; fi
	@if test -f content/skripsi/main.tex; then latexmk -norc -r "$(ROOT)/.latexmkrc" -cd -c -outdir="$(ROOT)/build/skripsi" content/skripsi/main.tex; fi
	@if test -d build/proposal-diagrams; then \
		for diagram in $(DIAGRAMS); do \
			latexmk -norc -r "$(ROOT)/.latexmkrc" -cd -c -outdir="$(ROOT)/build/proposal-diagrams" "content/proposal/diagrams/$$diagram.tex" || exit 1; \
		done; \
	fi
	@if test -d build/skripsi-diagrams; then \
		for diagram in $(DIAGRAMS); do \
			latexmk -norc -r "$(ROOT)/.latexmkrc" -cd -c -outdir="$(ROOT)/build/skripsi-diagrams" "content/skripsi/diagrams/$$diagram.tex" || exit 1; \
		done; \
	fi
	@rm -rf build/presentation-skripsi-diagrams

# Computer Networks manuscript template

One source, two builds.

    make          # build/main.pdf   — cas-dc, double column, matches the published article
    make review   # build/review.pdf — elsarticle, single column double spaced, line numbers
    make all

`scripts/build.py` does the same thing with error triage and a word-count report;
prefer it over `make` during drafting.

## Layout

    main.tex              class selection, preamble, front matter, back matter
    sections/*.tex        one file per section — this is where drafting happens
    refs.bib              only entries that survived the literature pass
    figures/              vector PDFs regenerated from results/

## Things that will bite you

**The abstract lives inline in `main.tex`, not in `sections/`.** `cas-dc` writes
the abstract body verbatim to `\jobname.abs` and reads it back on a later pass,
so `\input{}` inside `\begin{abstract}` prints the literal path instead of the
file. The abstract sits outside the `\ifdefined\REVIEW` branch so there is still
only one copy of it.

**Both builds need three passes plus bibtex.** The CAS class resolves the
abstract, the running heads, and the citation numbers across passes; a single
run will show `??` and an empty abstract.

**`\biboptions` vs `\usepackage{natbib}`.** `elsarticle` loads natbib itself, so
the review branch passes options through `\biboptions` — loading natbib directly
in both branches raises an option clash.

**Notation macros are defined once in `main.tex`.** Use `\vect`, `\mat`, `\set`,
and `\method` throughout. Changing the method acronym should mean editing one
line, never every section.

**Figures are PDF, not PNG.** Column width is 88 mm; full width is 180 mm.

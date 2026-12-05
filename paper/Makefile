# Computer Networks manuscript — two builds from one source.
#   make          -> build/main.pdf    (cas-dc, double column, published look)
#   make review   -> build/review.pdf  (elsarticle, single column, double spaced)
#   make all      -> both
#   make clean    -> remove build artefacts
TEX = pdflatex -interaction=nonstopmode -halt-on-error
BIB = bibtex

.PHONY: all main review clean
all: main review

main:
	$(TEX) main.tex && $(BIB) main; $(TEX) main.tex >/dev/null; $(TEX) main.tex

review:
	$(TEX) -jobname=review "\def\REVIEW{}\input{main}" && $(BIB) review; \
	$(TEX) -jobname=review "\def\REVIEW{}\input{main}" >/dev/null; \
	$(TEX) -jobname=review "\def\REVIEW{}\input{main}"

clean:
	rm -f *.aux *.bbl *.blg *.log *.out *.abs *.spl *.fls *.fdb_latexmk

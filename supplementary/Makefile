# Supplementary Material: regenerate tables and data archive from the results, then build the PDF.
all:
	python3 build_supp.py
	pdflatex -interaction=nonstopmode supplementary.tex >/dev/null; pdflatex -interaction=nonstopmode supplementary.tex >/dev/null

## CypherCoin whitepaper build config (IEEEtran, BibTeX).
##
## Usage:
##   latexmk WHITEPAPER           # build PDF (auto-runs bibtex as needed)
##   latexmk -pvc WHITEPAPER      # watch mode: rebuilds on save
##   latexmk -c                   # clean aux files but keep PDF
##   latexmk -C                   # clean everything including PDF

$pdf_mode = 1;                 # produce PDF directly via pdflatex
$pdflatex = 'pdflatex -interaction=nonstopmode -halt-on-error -file-line-error %O %S';
$bibtex_use = 2;               # always run bibtex when needed

## Extensions cleaned by `latexmk -c`.
$clean_ext = 'aux bbl blg fdb_latexmk fls log out synctex.gz toc';

## CypherCoin whitepaper build config.
##
## Usage:
##   latexmk WHITEPAPER           # build PDF (auto-runs biber as needed)
##   latexmk -pvc WHITEPAPER      # watch mode: rebuilds on save
##   latexmk -c                   # clean aux files but keep PDF
##   latexmk -C                   # clean everything including PDF

$pdf_mode = 1;                 # produce PDF directly via pdflatex
$pdflatex = 'pdflatex -interaction=nonstopmode -halt-on-error -file-line-error %O %S';
$bibtex_use = 2;               # always run biber/bibtex when needed
$biber = 'biber --validate-datamodel %O %S';

## Extensions cleaned by `latexmk -c`.
$clean_ext = 'aux bbl bcf blg fdb_latexmk fls log out run.xml synctex.gz toc';

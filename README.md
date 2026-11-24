# CypherCoin whitepaper

LaTeX source of the CypherCoin whitepaper. The node, CLI and desktop wallet
live in the `cyphercoin` repository; the compiled PDF is published as a
release asset of this repository.

## Build

The paper uses the IEEE two-column journal layout (`IEEEtran`) with BibTeX
and `IEEEtran.bst` for references. It needs a TeX distribution with
`pdflatex`, `bibtex`, `latexmk` and the `IEEEtran`, `cite` and `hyphenat`
packages (all in TeX Live).

```sh
latexmk WHITEPAPER        # build WHITEPAPER.pdf
latexmk -pvc WHITEPAPER   # rebuild on save
latexmk -C                # remove all build output
```

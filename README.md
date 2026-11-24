# CypherCoin whitepaper

LaTeX source of the CypherCoin whitepaper. The node, CLI and desktop wallet
live in the `cyphercoin` repository; the compiled PDF is published as a
release asset of this repository.

## Build

Needs a TeX distribution with `pdflatex`, `biber` and `latexmk`.

```sh
latexmk WHITEPAPER        # build WHITEPAPER.pdf
latexmk -pvc WHITEPAPER   # rebuild on save
latexmk -C                # remove all build output
```

# CypherCoin whitepaper

The CypherCoin whitepaper and its LaTeX source. Read the paper here:
[`WHITEPAPER.pdf`](WHITEPAPER.pdf).

The testnet has not started, and the code is not public yet.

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

## Contribute

- **You found a mistake?** Open an issue. Name the section and tell us what is
  wrong. Add a source if you have one.
- **You want to change the text?** Fork this repository, change
  `WHITEPAPER.tex` and open a pull request. Say why the change is needed.

Use short sentences and simple words. Each claim about another project needs a
source. The maintainer reads each pull request and decides if it goes in.

## License

The paper and its source are released under the [MIT license](LICENSE). When
you contribute, you agree that your change has the same license.

# Coprime realizations for Tărnăuceanu's normality-degree conjecture: extending Ahearn, Huber and Sherman

`note.tex` contains the complete text and bibliography. Build `note.pdf`
with Tectonic 0.17.0:

```sh
tectonic note.tex
```

Alternatively, run `pdflatex note.tex` twice with Latin Modern and the
standard LaTeX packages listed in `note.tex`. No bibliography tool is needed.

The written proof counts subgroups in the split family with arbitrary
prime-power complements. It realizes each positive rational at most one
by infinitely many groups of pairwise coprime orders. The Lean declaration
[`TarnauceanuRationalRealization.result`](https://github.com/the-omega-institute/trureturing/blob/8966ca5362ce5b03a16fa74689bb21c4de43cfd0/D5/S3/FiniteGroups/NormalityDegree/TarnauceanuRationalRealization.lean#L519)
proves unrestricted realization; the auxiliary theorem
[`split_counts`](https://github.com/the-omega-institute/trureturing/blob/8966ca5362ce5b03a16fa74689bb21c4de43cfd0/D5/S3/FiniteGroups/NormalityDegree/TarnauceanuRationalRealization.lean#L456)
gives both subgroup counts for cyclic 2-group complements.

Run `python3 check_counts.py` to enumerate the subgroups and test normality
in the twelve groups listed in `counts.txt`. These checks concern those
twelve groups; the written proof establishes the formulas for the family.

The note is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

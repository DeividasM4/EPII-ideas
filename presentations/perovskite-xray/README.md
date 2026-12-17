# Low-dose X-ray imaging with perovskite films

A 16-slide Beamer talk and speaking transcript on Liu et al., "Ultralow-dose X-ray imaging enabled by vertically homogeneous perovskite films", *National Science Review* 13 (15), nwag391 (2026), https://doi.org/10.1093/nsr/nwag391 (CC BY 4.0).

| File | Contents |
|---|---|
| `main.pdf` | The slides (16:9) |
| `main.tex` | LaTeX source (Beamer, XeLaTeX, Fira Sans, TikZ/pgfplots) |
| `transcript.md` | Speaking notes per slide, plus presenter notes |
| `transcript.pdf` | The same transcript as a PDF (`transcript.tex`, generated from the Markdown) |
| `figures/` | Panels reproduced from the paper and its supplement, with credits on each slide |

Build with XeLaTeX (needs the Fira Sans fonts from TeX Live `fonts-extra`):

```bash
latexmk -xelatex main.tex
```

Figures were taken from the open-access copy on Europe PMC (PMC13455612). Main-text panels are cropped from the 669-pixel-wide published images and enlarged, so they are soft; supplementary panels are full resolution.

Slides 12 to 14 (markets and prices, manufacturing and cost, freedom to operate) are not from the paper. They come from a web search made in December 2026: market sizes are market-research estimates, prices are retail, the film cost is an estimate made for the talk, and the patent table is a landscape check on Google Patents, not legal advice.

To rebuild the transcript PDF after editing `transcript.md`:

```bash
python3 md2tex.py && latexmk -xelatex transcript.tex
```

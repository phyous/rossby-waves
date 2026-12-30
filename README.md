# How rare are extreme matches between planetary waves?

[Interactive explanation](https://phyous.github.io/rossby-waves/) · [Paper (PDF)](https://phyous.github.io/rossby-waves/paper.pdf) · [Download the research files](https://phyous.github.io/rossby-waves/verification.zip)

Two ocean waves can give a third a push, like pushing a swing at just the right moment. We found a formula for counting rare combinations of three wave patterns that can line up this way. Across a range of conditions in one model test we predicted 21.54 million groups and counted 21.58 million.

Each group of waves needs particular conditions. We can express those conditions as a distance called the deformation radius. In the range studied, halving the maximum radius leaves about one quarter of the groups. This is the same rule as doubling the paper’s threshold for the inverse squared radius and finding about half as many groups.

The estimate can [help researchers check a search](https://phyous.github.io/rossby-waves/#why-this-matters). Several groups may require the same conditions. The formula counts groups and makes no prediction of how much energy moves in a real ocean.

**Research draft · 29 December 2026**  
Philip Youssef and GPT 6.3 Astra (AI collaborator). The derivation and draft are AI-assisted. Independent review of the result and its novelty is pending.

## Check the work

- [Interactive example counts](demo/counts.csv) and [script](demo/reproduce.py). Run `python3 demo/reproduce.py` from the repository root with a C++17 compiler. This repeats the four counts with the paper’s interval search and checks the two overlapping test cases against the archived data.
- [Reproduction and review guide](research/README.md)
- [Paper source](research/paper/paper.tex) and [archived PDF](research/paper/paper.pdf)
- [Related research](https://arxiv.org/pdf/1210.2036v2#page=18) — Bustamante and Hayat, Section 7

The [download](https://phyous.github.io/rossby-waves/verification.zip) contains the contents of the research directory. Run `shasum -a 256 -c SHA256SUMS` in the extracted folder to check the files before rebuilding.

## Website

[docs](docs) contains the static GitHub Pages site. To preview locally, run `python3 -m http.server 8000 --bind 127.0.0.1 --directory docs` and open [localhost](http://127.0.0.1:8000/). The bundled [Newsreader and DM Sans fonts](docs/fonts) include their licenses.

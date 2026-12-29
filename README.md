# How rare are extreme matches between planetary waves?

[Interactive explanation](https://phyous.github.io/rossby-waves/) · [Paper (PDF)](https://phyous.github.io/rossby-waves/paper.pdf) · [Download the research files](https://phyous.github.io/rossby-waves/verification.zip)

Three waves can resonate when their shapes and rhythms fit together. In a standard model, we can ask what setting each trio would need to resonate. Far out in the range the paper studies, doubling the minimum setting leaves about half as many trios.

The draft derives a formula for counting these rare possibilities. Several trios may share a setting. Counting unique settings is a separate problem. Real energy transfer also depends on how the waves interact.

**Research draft · 29 December 2026**  
Philip Youssef and GPT 6.3 Astra (AI collaborator). The derivation and draft are AI-assisted. Independent review of the result and its novelty is pending.

## Check the work

- [Reproduction and review guide](research/README.md)
- [Paper source](research/paper/paper.tex) and [archived PDF](research/paper/paper.pdf)
- [Related research](https://arxiv.org/pdf/1210.2036v2#page=18) — Bustamante and Hayat, Section 7

The [download](https://phyous.github.io/rossby-waves/verification.zip) contains the contents of the research directory. Run `shasum -a 256 -c SHA256SUMS` in the extracted folder to check the files before rebuilding.

## Website

[docs](docs) contains the static GitHub Pages site. To preview locally, run `python3 -m http.server 8000 --bind 127.0.0.1 --directory docs` and open [localhost](http://127.0.0.1:8000/). The bundled [Newsreader and DM Sans fonts](docs/fonts) include their licenses.

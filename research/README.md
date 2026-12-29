# How rare are extreme resonances between planetary waves?

[Read the nine-page paper](paper/paper.pdf) · [LaTeX source](paper/paper.tex) · [Numerical data](intervals.csv)

**Research draft, 29 December 2026.** All experiments are internal. The mathematics and priority need independent human review.

## What the calculation means

Rossby waves are enormous ripples in a rotating ocean or atmosphere. Three waves can reinforce one another when their spatial patterns fit and their frequencies line up. In a standard model we can pick three patterns and ask which value of an environmental parameter would make them line up exactly. The parameter, called F, is related to the distance over which rotation matters.

For very large thresholds, **doubling the threshold roughly halves the number of wave trios above it** in the range studied. The draft derives both the exponent and the constant in this rule, and shows how extreme the rarest matches can get. It predicts opportunities for resonance in a periodic square. Energy transfer in the real ocean depends on the actual environment, forcing, coupling and how much mismatch the waves tolerate.

[Bustamante and Hayat, Section 7, Eq. 51 and Figure 8](https://arxiv.org/pdf/1210.2036v2#page=18) had already found the formula for tuning a single trio. They plotted a histogram of 308,544 **different positive settings**. We reproduced that number. The main tail theorem instead counts **trios**, so a setting that works for six different trios contributes six. The leading law for different settings remains open.

## What advanced beyond the pilot

1. **Extreme settings.** Section 2 gives an explicit infinite family. If L is the largest allowed wave index in either direction, typical settings have scale L². The largest possible setting grows on the order of L⁵, even if the setting must be a whole number and the wave indices share no common factor. For example, the family at n = 184 gives F = 550119668618845.
2. **Tail.** Section 3 derives a count of about 0.020058895 L⁴/x trios requiring F above xL² as x grows, provided x/L^(4/3) tends to zero. The previous volume argument only justified x/L tending to zero. Curvature estimates let the proof cover x=L and extend to fixed congruence classes.
3. **Distinct settings.** Section 4 proves at least order L^(3−ε) distinct settings above every fixed threshold xL², for every ε>0. It uses a divisor identity and a count of the cases where the two integers in Eq. 51 have no common factor. Their predicted share is about 8.522%. The direct count at L=240 gave 8.601% of 161,439,116 positive trios. The proportion of trios requiring integer F tends to zero. The explicit integer family shows why this does not rule out huge integer examples.
4. **Independent numerical routes.** Section 5 compares two charts for the integral and direct enumeration with a new interval search. The latter counts matches in order L³ log L operations per threshold before sorting. At L=1,024 and x=32 it counted 681,106,444 trios. The scaled count was 0.019822806, about 1.18% below the limiting constant. At the same L and x=L the scaled count was 0.020095518, about 0.18% above the limit. These are finite-size comparisons. No coefficient was fitted.

At L=x=1,024, grouping 21,577,398 trios into reflected pairs leaves 10,788,699 pairs and 10,788,665 distinct settings. The 34 surplus pairs encourage a closer look at repetition. This single comparison does not prove that collisions are asymptotically negligible.

## Reproduce

Use a disposable copy. The script replaces the supplied tables and PDF. You need Bash, Python 3, uv with Python 3.12, Tectonic, and Clang or GCC with C++17 and signed 128-bit integer support. A first run may download dependencies. Keep assertions enabled. A local run takes roughly a minute. Allow at least 1 GB of available memory. No cloud or external scientific data are required.

~~~sh
bash reproduce.sh
~~~

To audit the supplied outputs without repeating the larger computations, run `python3 compare.py`. To rebuild only the PDF, run `cd paper && tectonic paper.tex`.

| File | What to check |
|---|---|
| [arithmetic.py](arithmetic.py) · [log](arithmetic.txt) | Polynomial identities, exact substitutions, local common-zero counts through prime 31 and Euler product truncated at one million. |
| [tail.py](tail.py) · [integral.py](integral.py) | Independent coordinates for the same integral. One uses Eq. 5 directly. The other integrates the vertical width of Eq. 4 using a = p/(p+q), y = ((p+q)/u)² and the stable smaller root d = (1−a+3a(1−a)y)/(1+√(1−a(1−a)−3a²(1−a)y)). Integrating u yields the weight a(1−a)[1−d²+(2a−1)y]²/[12(1−ad) max(1,y)³]. Both use SciPy quadrature. Reported outer error estimates are not validated bounds. |
| [signed.py](signed.py) · [log](signed.txt) | Independent signed enumeration and exact frequency substitution at three small sizes. |
| [triads.cpp](triads.cpp) · [log](triads.txt) | Direct four-loop enumeration including L=60 and checks against the published counts. Values above the sorting cutoff alone are stored at larger sizes. |
| [growing.cpp](growing.cpp) · [log](growing.txt) | Smaller direct sweep for x=√L, inherited from the pilot. |
| [profile.cpp](profile.cpp) · [table](profile.csv) | Common factors, primitive indices and integer settings from direct enumeration through L=240. |
| [fast.cpp](fast.cpp) · [table](intervals.csv) | Exact interval search. Distinct and surplus columns equal −1 when sorting was omitted to save memory. The maximum columns show the unreduced ratio and the four indices attaining it. |
| [compare.py](compare.py) · [plot.py](plot.py) | Count agreement at 13 common conditions, four overlapping distinct counts, exact checks of maximizing witnesses, agreement of quadratures and the paper figure. |

## What a referee should challenge

* Check the convention in Section 2, especially vertical reflections and equal horizontal indices. For background see the [2013 dispute](https://arxiv.org/abs/1307.8272), [reply](https://arxiv.org/abs/1309.0405), [comment](https://arxiv.org/abs/1309.0992), [second reply](https://arxiv.org/abs/1309.5513) and [final comment](https://arxiv.org/abs/1310.5625). We make no count of independent dynamical degrees of freedom.
* Check the thin-strip discrepancy estimate at small horizontal indices, the moving endpoint and the diagonal convention. Check the common-zero count when the squared norm vanishes modulo a prime. The proof of the lower bound for distinct settings requires x fixed.
* Search wider literature for an equivalent theorem. This investigation used targeted Crossref and arXiv searches and inspected the cited primary texts. Prior arithmetic work by [Kopp](https://arxiv.org/abs/1605.04637) and [Hayat et al.](https://arxiv.org/abs/1804.03092) analyzes F=0. [Harris et al.](https://arxiv.org/abs/1212.5336) study resonance broadening. The present argument uses classical exponential sums, congruences and elementary arithmetic. It assumes no result from the anonymous Langlands announcement and has not been verified in Lean.

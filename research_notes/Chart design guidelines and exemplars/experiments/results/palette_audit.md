# Palette audit

Smallest pairwise difference among the first k colours a tool assigns (all pairs). OKLab x100; CVD = worse of protan and deutan (Machado 2009, severity 1).

| palette | default in | k | normal | CVD | tritan | lightness | CIEDE2000 | below 3:1 on white | worst CVD pair |
|---|---|---|---|---|---|---|---|---|---|
| matplotlib default (tab10) | matplotlib, pandas .plot, D3 category10 | 3 | 25.2 | 0.7 | 6.8 | 7.0 | 52.4 | 1 | #ff7f0e vs #2ca02c |
| matplotlib default (tab10) | matplotlib, pandas .plot, D3 category10 | 4 | 18.6 | 0.7 | 6.8 | 1.8 | 26.5 | 1 | #ff7f0e vs #2ca02c |
| matplotlib default (tab10) | matplotlib, pandas .plot, D3 category10 | 5 | 14.2 | 0.7 | 6.8 | 1.8 | 26.4 | 1 | #ff7f0e vs #2ca02c |
| matplotlib default (tab10) | matplotlib, pandas .plot, D3 category10 | 6 | 14.2 | 0.7 | 6.8 | 1.8 | 16.2 | 1 | #ff7f0e vs #2ca02c |
| matplotlib default (tab10) | matplotlib, pandas .plot, D3 category10 | 8 | 11.3 | 0.7 | 4.2 | 0.1 | 16.2 | 2 | #ff7f0e vs #2ca02c |
| seaborn default (deep) | seaborn | 3 | 19.7 | 4.5 | 12.0 | 3.6 | 44.1 | 2 | #dd8452 vs #55a868 |
| seaborn default (deep) | seaborn | 4 | 13.7 | 4.5 | 12.0 | 2.9 | 21.4 | 2 | #dd8452 vs #55a868 |
| seaborn default (deep) | seaborn | 5 | 7.2 | 1.9 | 9.4 | 1.2 | 13.4 | 2 | #4c72b0 vs #8172b3 |
| seaborn default (deep) | seaborn | 6 | 7.2 | 1.9 | 6.5 | 0.0 | 13.4 | 2 | #4c72b0 vs #8172b3 |
| seaborn default (deep) | seaborn | 8 | 6.8 | 1.9 | 5.5 | 0.0 | 13.4 | 3 | #4c72b0 vs #8172b3 |
| Plotly default | plotly | 3 | 33.0 | 11.8 | 17.6 | 4.7 | 45.0 | 1 | #ef553b vs #00cc96 |
| Plotly default | plotly | 4 | 11.1 | 0.5 | 13.7 | 0.3 | 12.6 | 1 | #636efa vs #ab63fa |
| Plotly default | plotly | 5 | 11.1 | 0.5 | 13.7 | 0.3 | 12.6 | 2 | #636efa vs #ab63fa |
| Plotly default | plotly | 6 | 11.1 | 0.5 | 6.0 | 0.3 | 12.6 | 3 | #636efa vs #ab63fa |
| Plotly default | plotly | 8 | 10.7 | 0.5 | 5.8 | 0.3 | 12.6 | 5 | #636efa vs #ab63fa |
| Vega/Altair default (tableau10) | Vega-Lite, Altair | 3 | 12.8 | 10.7 | 7.9 | 8.1 | 25.5 | 1 | #f58518 vs #e45756 |
| Vega/Altair default (tableau10) | Vega-Lite, Altair | 4 | 12.8 | 10.7 | 7.9 | 0.6 | 25.5 | 2 | #f58518 vs #e45756 |
| Vega/Altair default (tableau10) | Vega-Lite, Altair | 5 | 12.8 | 1.2 | 7.9 | 0.0 | 23.5 | 2 | #e45756 vs #54a24b |
| Vega/Altair default (tableau10) | Vega-Lite, Altair | 6 | 12.8 | 1.2 | 7.9 | 0.0 | 23.5 | 3 | #e45756 vs #54a24b |
| Vega/Altair default (tableau10) | Vega-Lite, Altair | 8 | 12.8 | 1.2 | 7.9 | 0.0 | 18.1 | 4 | #e45756 vs #54a24b |
| Google Charts default (G10) | Google Charts / Sheets-era | 3 | 21.0 | 18.2 | 16.6 | 5.8 | 28.5 | 1 | #dc3912 vs #ff9900 |
| Google Charts default (G10) | Google Charts / Sheets-era | 4 | 21.0 | 2.9 | 7.1 | 0.5 | 28.5 | 1 | #dc3912 vs #109618 |
| Google Charts default (G10) | Google Charts / Sheets-era | 5 | 21.0 | 2.9 | 7.1 | 0.5 | 28.5 | 1 | #dc3912 vs #109618 |
| Google Charts default (G10) | Google Charts / Sheets-era | 6 | 14.2 | 2.9 | 7.1 | 0.5 | 22.2 | 1 | #dc3912 vs #109618 |
| Google Charts default (G10) | Google Charts / Sheets-era | 8 | 8.9 | 2.3 | 4.0 | 0.5 | 10.8 | 2 | #ff9900 vs #66aa00 |
| ggplot2 default hue (n=8) | ggplot2 (recomputed for each n) | 3 | 28.5 | 4.8 | 5.3 | 1.2 | 42.6 | 3 | #f8766d vs #00ba38 |
| ggplot2 default hue (n=8) | ggplot2 (recomputed for each n) | 4 | 18.5 | 6.3 | 10.5 | 0.1 | 34.0 | 4 | #f8766d vs #7cae00 |
| ggplot2 default hue (n=8) | ggplot2 (recomputed for each n) | 5 | 13.1 | 2.8 | 3.8 | 0.1 | 26.7 | 5 | #00b0f6 vs #e76bf3 |
| ggplot2 default hue (n=8) | ggplot2 (recomputed for each n) | 6 | 15.2 | 4.0 | 5.1 | 0.3 | 28.2 | 6 | #b79f00 vs #00ba38 |
| ggplot2 default hue (n=8) | ggplot2 (recomputed for each n) | 8 | 8.2 | 0.8 | 2.9 | 0.1 | 14.7 | 8 | #00bfc4 vs #ff61cc |
| Observable10 | Observable Plot (hex from D3 schemeObservable10 docs) | 3 | 16.7 | 9.5 | 14.1 | 7.9 | 33.9 | 2 | #efb118 vs #ff725c |
| Observable10 | Observable Plot (hex from D3 schemeObservable10 docs) | 4 | 16.7 | 9.5 | 14.1 | 3.5 | 33.9 | 3 | #efb118 vs #ff725c |
| Observable10 | Observable Plot (hex from D3 schemeObservable10 docs) | 5 | 14.3 | 6.2 | 10.9 | 3.5 | 18.8 | 3 | #ff725c vs #3ca951 |
| Observable10 | Observable Plot (hex from D3 schemeObservable10 docs) | 6 | 11.3 | 2.0 | 6.4 | 1.2 | 18.8 | 4 | #6cc5b0 vs #ff8ab7 |
| Observable10 | Observable Plot (hex from D3 schemeObservable10 docs) | 8 | 11.3 | 2.0 | 4.6 | 1.0 | 18.4 | 5 | #6cc5b0 vs #ff8ab7 |
| seaborn colorblind | - | 3 | 18.5 | 9.2 | 8.3 | 8.5 | 38.1 | 1 | #de8f05 vs #029e73 |
| seaborn colorblind | - | 4 | 11.4 | 9.1 | 8.3 | 0.1 | 17.0 | 1 | #de8f05 vs #d55e00 |
| seaborn colorblind | - | 5 | 11.4 | 8.4 | 6.3 | 0.1 | 17.0 | 1 | #0173b2 vs #cc78bc |
| seaborn colorblind | - | 6 | 6.4 | 3.2 | 3.5 | 0.1 | 11.6 | 2 | #029e73 vs #ca9161 |
| seaborn colorblind | - | 8 | 6.4 | 3.2 | 3.5 | 0.1 | 11.6 | 3 | #029e73 vs #ca9161 |
| Okabe-Ito (no black) | - | 3 | 18.4 | 11.4 | 11.2 | 1.8 | 34.7 | 2 | #e69f00 vs #009e73 |
| Okabe-Ito (no black) | - | 4 | 17.0 | 11.4 | 11.2 | 1.8 | 21.7 | 3 | #e69f00 vs #009e73 |
| Okabe-Ito (no black) | - | 5 | 17.0 | 11.4 | 8.6 | 1.8 | 21.7 | 3 | #e69f00 vs #009e73 |
| Okabe-Ito (no black) | - | 6 | 15.6 | 11.0 | 8.6 | 0.2 | 21.7 | 3 | #009e73 vs #d55e00 |
| ColorBrewer Set2 | - | 3 | 13.1 | 9.0 | 7.9 | 0.6 | 29.8 | 3 | #66c2a5 vs #8da0cb |
| ColorBrewer Set2 | - | 4 | 13.1 | 1.5 | 4.6 | 0.1 | 26.3 | 4 | #8da0cb vs #e78ac3 |
| ColorBrewer Set2 | - | 5 | 13.1 | 1.5 | 4.6 | 0.1 | 22.5 | 5 | #8da0cb vs #e78ac3 |
| ColorBrewer Set2 | - | 6 | 11.8 | 1.5 | 4.6 | 0.1 | 20.8 | 6 | #8da0cb vs #e78ac3 |
| ColorBrewer Set2 | - | 8 | 9.0 | 1.5 | 3.8 | 0.1 | 16.8 | 8 | #8da0cb vs #e78ac3 |
| ColorBrewer Dark2 | - | 3 | 19.9 | 11.6 | 10.7 | 0.6 | 39.4 | 0 | #1b9e77 vs #d95f02 |
| ColorBrewer Dark2 | - | 4 | 18.2 | 1.7 | 4.9 | 0.4 | 28.0 | 0 | #1b9e77 vs #e7298a |
| ColorBrewer Dark2 | - | 5 | 10.5 | 1.7 | 4.9 | 0.4 | 19.3 | 1 | #1b9e77 vs #e7298a |
| ColorBrewer Dark2 | - | 6 | 10.5 | 1.7 | 4.9 | 0.4 | 19.3 | 2 | #1b9e77 vs #e7298a |
| ColorBrewer Dark2 | - | 8 | 9.9 | 1.7 | 4.9 | 0.4 | 17.4 | 2 | #1b9e77 vs #e7298a |
| ColorBrewer Set1 | - | 3 | 24.4 | 7.8 | 9.7 | 1.0 | 49.0 | 1 | #e41a1c vs #4daf4a |
| ColorBrewer Set1 | - | 4 | 16.7 | 3.5 | 9.7 | 1.0 | 32.3 | 1 | #377eb8 vs #984ea3 |
| ColorBrewer Set1 | - | 5 | 16.7 | 3.5 | 9.7 | 1.0 | 24.9 | 2 | #377eb8 vs #984ea3 |
| ColorBrewer Set1 | - | 6 | 16.7 | 3.5 | 9.7 | 1.0 | 24.9 | 3 | #377eb8 vs #984ea3 |
| ColorBrewer Set1 | - | 8 | 13.0 | 3.1 | 6.6 | 0.6 | 15.4 | 4 | #e41a1c vs #a65628 |
| Plotly Safe | - | 3 | 17.8 | 16.6 | 16.0 | 2.9 | 41.7 | 2 | #88ccee vs #ddcc77 |
| Plotly Safe | - | 4 | 17.8 | 9.5 | 16.0 | 2.9 | 39.2 | 2 | #cc6677 vs #117733 |
| Plotly Safe | - | 5 | 17.8 | 9.5 | 16.0 | 2.9 | 39.2 | 2 | #cc6677 vs #117733 |
| Plotly Safe | - | 6 | 12.9 | 9.5 | 9.3 | 2.9 | 19.8 | 2 | #cc6677 vs #117733 |
| Plotly Safe | - | 8 | 12.9 | 5.2 | 9.3 | 1.0 | 16.1 | 3 | #cc6677 vs #44aa99 |
| bundled dataviz skill (light) | - | 3 | 23.0 | 12.6 | 10.8 | 0.0 | 41.2 | 2 | #f47230 vs #00b894 |
| bundled dataviz skill (light) | - | 4 | 12.4 | 8.4 | 10.8 | 0.0 | 21.9 | 3 | #f47230 vs #f2a600 |
| bundled dataviz skill (light) | - | 5 | 12.4 | 4.4 | 5.6 | 0.0 | 21.9 | 4 | #00b894 vs #ee7fac |
| bundled dataviz skill (light) | - | 6 | 12.4 | 3.6 | 5.6 | 0.0 | 21.9 | 4 | #f47230 vs #008a17 |
| bundled dataviz skill (light) | - | 8 | 9.4 | 3.6 | 5.6 | 0.0 | 16.7 | 4 | #f47230 vs #008a17 |
| Paul Tol bright | - | 3 | 20.0 | 8.9 | 3.3 | 0.5 | 43.0 | 0 | #ee6677 vs #228833 |
| Paul Tol bright | - | 4 | 20.0 | 8.9 | 3.3 | 0.5 | 31.7 | 1 | #ee6677 vs #228833 |
| Paul Tol bright | - | 5 | 20.0 | 8.9 | 3.3 | 0.5 | 27.2 | 2 | #ee6677 vs #228833 |
| Paul Tol bright | - | 6 | 18.0 | 8.3 | 3.3 | 0.5 | 23.7 | 2 | #4477aa vs #aa3377 |
| Paul Tol muted | - | 3 | 26.4 | 21.7 | 23.6 | 20.6 | 40.6 | 1 | #cc6677 vs #ddcc77 |
| Paul Tol muted | - | 4 | 26.4 | 9.5 | 17.5 | 13.6 | 39.2 | 1 | #cc6677 vs #117733 |
| Paul Tol muted | - | 5 | 17.8 | 9.5 | 16.0 | 2.9 | 39.2 | 2 | #cc6677 vs #117733 |
| Paul Tol muted | - | 6 | 17.8 | 9.0 | 16.0 | 2.9 | 23.7 | 2 | #117733 vs #882255 |
| Paul Tol muted | - | 8 | 13.0 | 5.2 | 13.5 | 1.0 | 16.1 | 3 | #cc6677 vs #44aa99 |
| Paul Tol vibrant | - | 3 | 19.8 | 19.9 | 19.2 | 4.7 | 22.7 | 2 | #0077bb vs #33bbee |
| Paul Tol vibrant | - | 4 | 16.3 | 10.7 | 8.4 | 4.7 | 22.7 | 2 | #0077bb vs #ee3377 |
| Paul Tol vibrant | - | 5 | 12.9 | 10.7 | 7.0 | 0.7 | 18.3 | 2 | #0077bb vs #ee3377 |
| Paul Tol vibrant | - | 6 | 12.9 | 6.2 | 6.1 | 0.7 | 18.3 | 2 | #ee3377 vs #009988 |

## Largest series count that stays distinct (all pairs)

| palette | nv>=15 & cvd>=8 | nv>=10 & cvd>=6 | lightness spread >=10 for all pairs |
|---|---|---|---|
| matplotlib default (tab10) | 2 | 2 | 2 |
| seaborn default (deep) | 2 | 2 | 2 |
| Plotly default | 3 | 3 | 1 |
| Vega/Altair default (tableau10) | 2 | 4 | 2 |
| Google Charts default (G10) | 3 | 3 | 1 |
| ggplot2 default hue (n=8) | 2 | 2 | 1 |
| Observable10 | 4 | 5 | 2 |
| seaborn colorblind | 3 | 5 | 2 |
| Okabe-Ito (no black) | 6 | 7 | 1 |
| ColorBrewer Set2 | 2 | 3 | 1 |
| ColorBrewer Dark2 | 3 | 3 | 1 |
| ColorBrewer Set1 | 2 | 3 | 1 |
| Plotly Safe | 5 | 6 | 2 |
| bundled dataviz skill (light) | 3 | 4 | 2 |
| Paul Tol bright | 6 | 7 | 2 |
| Paul Tol muted | 6 | 6 | 4 |
| Paul Tol vibrant | 4 | 7 | 2 |

## Colormaps (64 samples)

| colormap | L start | L mid | L end | L min | L max | lightness turns | step unevenness (CV) | smallest deutan step / mean |
|---|---|---|---|---|---|---|---|---|
| viridis | 28.5 | 59.9 | 91.8 | 28.5 | 91.8 | 0 | 0.11 | 0.71 |
| cividis | 25.9 | 58.9 | 92.1 | 25.9 | 92.1 | 0 | 0.13 | 0.59 |
| magma | 4.8 | 55.0 | 97.9 | 4.8 | 97.9 | 0 | 0.22 | 0.63 |
| Blues | 98.6 | 71.5 | 32.2 | 32.2 | 98.6 | 0 | 0.27 | 0.62 |
| YlOrRd | 98.8 | 74.4 | 38.1 | 38.1 | 98.8 | 0 | 0.29 | 0.56 |
| Greys | 100.0 | 66.3 | 0.0 | 0.0 | 100.0 | 0 | 0.87 | 0.19 |
| jet | 27.1 | 89.8 | 37.7 | 27.1 | 95.3 | 3 | 0.44 | 0.0 |
| rainbow | 53.0 | 90.9 | 62.8 | 52.1 | 90.9 | 2 | 0.38 | 0.12 |
| turbo | 25.0 | 90.2 | 36.6 | 25.0 | 90.3 | 1 | 0.36 | 0.08 |
| hsv | 62.8 | 89.8 | 62.9 | 45.3 | 95.8 | 5 | 0.52 | 0.06 |
| coolwarm | 47.5 | 89.4 | 48.7 | 47.5 | 89.4 | 1 | 0.28 | 0.45 |
| RdBu_r | 31.3 | 97.0 | 32.7 | 31.3 | 97.0 | 1 | 0.3 | 0.3 |
| seismic | 18.8 | 97.8 | 37.7 | 18.8 | 97.8 | 1 | 0.45 | 0.13 |
| Spectral_r | 48.4 | 97.8 | 44.8 | 44.8 | 98.1 | 1 | 0.3 | 0.12 |
| bwr | 45.2 | 98.9 | 62.8 | 45.2 | 98.9 | 1 | 0.39 | 0.08 |

# Colour and accessibility for data charts

Notes for a data-skills pack skill that makes an agent choose, build and check chart colours. Reads were made on 7–8 Dec 2026.

Each source is marked with how much of it was read:
- **full**: I read the whole text in this session.
- **partial**: I read part of a long page.
- **abstract**: I read only the abstract or a summary page.
- **via X**: I did not read it. Another source describes it.

Locations (§, Fig., Table) point into each source. Whenever a threshold comes from CIELAB, CIEDE2000 or CAM02-UCS rather than Oklab, the note says so. Tolerances that are my suggestions, not a source's, are marked "(our tolerance)".

---

## 1. Colour scales by data type and how to build them

### Takeaway
Put ordered data on lightness. In a sequential map, lightness should change steadily and in one direction. In a diverging map, lightness should change symmetrically away from a light neutral middle that sits on a real reference value. Jet and the classic rainbow fail these checks, and Liu & Heer (2018) found jet worst for both speed and error. Newer work (Reda & Szafir 2021; Ware, Stone & Szafir 2023) shows that hue variation on top of a lightness ramp helps some tasks. So the rule is "monotonic lightness, plus hue if you like", not "single hue only".

### Cited Findings

#### Moreland (2009), diverging colour maps: [colour-map page](https://www.kennethmoreland.com/color-maps/) and [colour-advice page](https://www.kennethmoreland.com/color-advice/). Both pages **full**. The paper is **not read**: the expanded PDF was too large to fetch.
**Design standards it sets**
- Offers the cool–warm diverging map (blue to red through a light grey) as a default that performs well in general, with an algorithm for building custom diverging maps (paper abstract on the colour-map page).
- On shaded 3D surfaces, keep colours fairly bright, because shading needs room to change brightness. Diverging maps suit 3D because they narrow the brightness range. The current recommended 3D default is "Fast" (ParaView's default), which replaced Smooth Cool Warm and Bent Cool Warm (colour-advice page, 3D section).
- Flat 2D images have no shading, so they can use the full black-to-white range: Black Body, Inferno, Kindlmann and Extended Kindlmann (colour-advice page, 2D section).
- Viridis and Plasma are perceptually uniform with monotonic luminance, but their dark end may need trimming for 3D (colour-advice page).

**Checks a skill could enforce**
- On a shaded 3D surface, reject maps whose low end is near black.
- In a diverging map, check that both ends are saturated and darker than the middle, and that the middle is a light neutral.

**Numbers worth keeping**
- Smooth cool–warm: low end RGB (0.230, 0.299, 0.754), high end RGB (0.706, 0.016, 0.150), midpoint RGB (0.865, 0.865, 0.865), in 0–1 sRGB (colour-map page table).
- Tables are published with 33 and 257 entries (colour-map page). The colour-advice maps come in 8 to 1024 entries.

#### Kovesi (2015), "Good colour maps: how to design them": [arXiv PDF](https://arxiv.org/pdf/1509.03700), **full**
**Design standards it sets**
- Core rule: the perceived lightness change per unit of data should be the same everywhere in the map (abstract; method in §4.1).
- CIELAB is perceptually uniform only at very low spatial frequencies. At fine scales, chromatic acuity is far below luminance acuity, so lightness is what carries detail (§2).
- Linear (sequential) maps: lightness changes linearly. Keep L* within about 10–95 rather than 0–100, because screens and printers reproduce the extremes poorly (§4.3).
- Diverging maps:
  - A lightness reversal at the centre creates a false feature and a flat spot. Smoothing removes the false feature but leaves a small flat spot (§4.4).
  - Values on either side of the centre become nearly isoluminant and hard to resolve (§4.4).
  - A linear-diverging map with no reversal, such as blue–grey–yellow, avoids this (§4.4, Fig. 10).
- Diverging endpoints need equal chroma, and equal lightness when lightness reverses. Pure sRGB red and blue are not symmetric (§4.4).
- The data's reference value must land on the map's centre. Many tools normalise min-to-max by default, which breaks this (§4.4).
- Rainbow maps are generally not recommended. To build a less bad one, leave out cyan and use a darker green so the lightness gradient can be evened out. Yellow inside the map creates an ordering conflict (§4.5).
- Test maps on a sine wave laid over a ramp, which exposes flat spots and false features (§1.1, Appendix A).

**Checks a skill could enforce**
- Sample the map at 256 points and convert to CIELAB.
  - Sequential maps: L* must be monotonic.
  - Per-step |ΔL*| should be roughly constant. Flag runs of near-zero ΔL* as flat spots, for example any 10% stretch whose total ΔL* is under 2 (our tolerance).
- To even out a map, re-space it so cumulative ΔL* is linear in the data. Use CIE76 ΔE for low-lightness-contrast maps (§4.1).
- Diverging maps:
  - |L*left − L*right| and |C*left − C*right| should be small, for example under 3 units (our tolerance).
  - The plotting code must centre the scale on the reference value, for example matplotlib `TwoSlopeNorm`/`CenteredNorm`, or a scale domain with an explicit midpoint.
- Render the sine-on-ramp test image. The ripple should be equally visible across the whole width.
- No sequential map may contain a lightness reversal.

**Numbers worth keeping** (all CIELAB)
- Flat spots in vendor maps can hide a feature about one tenth of the data range wide (abstract).
- Test image (Appendix A):
  - Sine peak-to-trough is 10% of the data range.
  - Wavelength is 8 px; a 512 px image holds 64 cycles.
  - At 0.25 mm pixel pitch and 600 mm viewing distance this is about 5.2 cycles per degree, inside the 3–7 cycles-per-degree band of peak contrast sensitivity.
- Chromatic acuity (§2):
  - Drops above about 3 cycles per degree and fails at about 11–12.
  - Colour discrimination falls sharply below 0.5° of visual angle.
  - Below about 0.3° a normal observer becomes effectively dichromatic.
- Linear maps: L* about 10–95 (§4.3).
- Diverging smoothing: a Gaussian with standard deviation of about 5–7 entries in a 256-entry map (§4.4).
- sRGB pure red is L* 53, C* 105. sRGB pure blue is L* 32, C* 134 (§4.4).
- Kovesi gives no colour-vision-deficiency guidance in this paper. Dichromacy is mentioned only in the small-field point above.

#### matplotlib, "Choosing Colormaps": [docs](https://matplotlib.org/stable/users/explain/colors/colormaps.html), **full**
**Design standards it sets**
- Four classes (Classes section, after Moreland):
  - Sequential for ordered data.
  - Diverging when there is a critical middle value.
  - Cyclic for phase, direction or time of day.
  - Qualitative for unordered data.
- For many uses a perceptually uniform map (viridis, plasma, inferno, magma, cividis) is best. Viewers read monotonically increasing lightness better than hue changes (Overview).
- Diverging: L* rises monotonically to a peak near 100 and then falls, with about equal minimum L* at both ends. BrBG and RdBu are good. coolwarm is good but has a narrow L* range (Diverging section).
- Cyclic: L* is symmetric and the halves differ only in hue. HSV is poor (Cyclic section).
- Avoid maps that contain both red and green, because red–green is the most common deficiency (colour vision deficiency section).
- Greyscale:
  - Maps that are monotonic in L* print reasonably in greyscale.
  - Accent, hsv, jet and turbo go dark–light–dark and become impossible to read in grey.
  - coolwarm loses detail in grey (greyscale section).

**Checks a skill could enforce**
- Lint the code:
  - Flag `jet`, `hsv`, `rainbow`, `gist_rainbow`, `turbo` and qualitative maps (`Accent`, `tab10`) when the data are ordered.
  - Flag `coolwarm` when fine detail matters.
- Plot lightness along the map and check it is monotonic. The docs compute this as CAM02-UCS J′ through colorspacious, although the prose describes CIELAB.
- Greyscale test: convert colours to lightness only and check the data order survives.

**Numbers worth keeping**
- Some sequential maps start near L* 20 instead of 0, which gives them a smaller perceptual range (Sequential section).

#### Viridis design rationale (van der Walt & Smith): [BIDS page](https://bids.github.io/colormap/), **full**. The SciPy 2015 talk is not watched.
**Design standards it sets**
- Goals:
  - Perceptually uniform.
  - Still uniform when printed in black and white.
  - Usable by people with common colour-blindness.
  - Pleasant to look at.
- Built in CAM02-UCS with the `viscm` tool. viscm shows a plot of perceptual steps between entries, lightness and greyscale views, and colour-blindness simulations.

**Checks a skill could enforce**
- Use viscm-style plots:
  - Perceptual step size (CAM02-UCS ΔE′) between consecutive entries should be flat.
  - The greyscale view should be evenly graded.
  - A colour-blindness simulation should keep the map ordered.

**Numbers worth keeping**
- A data change from 0.1 to 0.2 should look about as large as one from 0.8 to 0.9.
- The page says moderate deuteranomaly affects about 5% of white men.

#### Nuñez, Anderton & Renslow (2018), cividis: [PLOS ONE](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0199239), **full**
**Design standards it sets**
- Optimise a map for colour-blind and normal vision together (Results, Methods):
  - Equal steps in a uniform space (CIECAM02-UCS).
  - Lightness rising linearly.
  - The widest lightness range the sRGB gamut allows.
- Colour-blindness model: Machado et al. (2009) through colorspacious, deuteranomaly at severity 100. Full severity covers milder cases (Methods).

**Checks a skill could enforce**
- Simulate deuteranomaly (Machado, severity 100), convert to CAM02-UCS, and check that perceptual steps are flat and J′ is linear.

**Numbers worth keeping**
- Prevalence:
  - Colour-vision deficiency affects more than 4% of people (abstract).
  - Up to 8% of men and 0.5% of women, citing Birch 2012 and Sharpe 1999 (Introduction).
  - The Results section states "more than 600 million" people worldwide without a citation. This conflicts with Machado's figure of about 200 million (section 3).
- Residual perceptual-step error is below 0.2 for cividis and above 0.8 for jet. Mean J′ linearisation error is about 0.47%.
- Viridis is already close to optimal for colour-blind viewers. It is still preferred for normal vision because it covers more colours (Results).

#### Crameri, Shephard & Heron (2020), "The misuse of colour in science communication": [Nature Communications via PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC7595127/), **full**
**Design standards it sets**
- "Scientific" colour maps are perceptually uniform, perceptually ordered, readable with colour-vision deficiency, and readable in greyscale (Figs 2–4, Box 2).
- Data centred on a value need a diverging or multi-sequential map (Figs 5–6).
- Four quick checks for an unscientific map (section on recognising them):
  - Uneven steps in the colour bar.
  - Red and green of similar lightness.
  - A rainbow.
  - Not described as scientific by its maker.
- Always show a colour bar. Don't stretch or squeeze a map. Background lightness changes perceived contrast.

**Checks a skill could enforce**
- Every continuous colour encoding has a colour bar or legend.
- No red and green pair used for data has a lightness difference under about 10 L* units (our tolerance).
- Not a rainbow: the hue path should not span the spectrum while L* goes up and down.

**Numbers worth keeping**
- Colour-vision deficiency affects about 0.5% of women and 8% of men. It is lower in sub-Saharan Africa and probably higher in populations of mostly European ancestry (Introduction).
- Jet can create a visual error of more than 7% of the displayed data variation (Fig. 3f).

#### Liu & Heer (2018), "Somewhere over the rainbow": [CHI PDF](https://idl.cs.washington.edu/files/2018-QuantitativeColor-CHI.pdf), **full**
**Design standards it sets**
- For continuous scalar fields such as heatmaps, multi-hue maps that ramp in lightness (viridis) are preferable (Discussion).
- Single-hue maps are fine for discrete scales of about 5–7 classes, but lose resolution over small data spans (Discussion).
- Drop jet: it was worst for time and error (Discussion).
- Very dark map regions on a white background gave much higher error than colour models predict. The authors expect the same problem for very light colours on a dark background (Discussion; "Performance degrades in low luminance regions").
- A diverging map (blueorange) erred more when the compared values straddled the midpoint (Discussion).

**Checks a skill could enforce**
- Ordered data drawn with jet or a rainbow fails.
- On a white background, warn when data values map to near-black entries. On a dark background, warn when they map to near-white entries. No threshold was given.
- A classed map with more than about 7 bins of a single hue gets a warning.

**Numbers worth keeping**
- Design (Methods):
  - Nine maps: viridis, magma, plasma, jet, blueorange, blues, greys, greens, oranges.
  - Triplet judgement task on a 0–100 domain, spans of 15, 30 and 60.
  - The far comparison point sat at twice the distance of the near one. Halving that offset roughly doubled the error rate in pilots.
- 56, 56 and 54 Mechanical Turk subjects across the three experiments.
- Viridis and blues were faster than blueorange (p < 0.01) and jet (p < 0.001). Viridis made fewer errors than blues and jet (p < 0.001) (Results).
- Modelling:
  - CIELAB or CAM02-UCS distance plus colour-name difference predicted better than either alone.
  - But the model explained only R² = 0.108 of the variance in error.
  - It ranked the maps with ρ = 0.45, which was not significant.

#### Reda & Szafir (2021), "Rainbows revisited": [author copy](https://par.nsf.gov/servlets/purl/10213649), **full**
**Design standards it sets**
- For graphical inference, meaning judging which of several fields comes from a different model, maps that cross many nameable colours were more accurate than single-hue ramps (abstract; §5.5.4). Rainbows, jet and turbo scored highest.
- No evidence that colourful maps caused more false positives (§6).
- The paper's unorthodox guideline: maximise the range of nameable colours in a ramp. A simpler stand-in is to maximise the log of the map's CIELAB curve length (§7).
- Weigh this against access for colour-blind readers. Plasma combines high name variation with monotonic luminance and is a strong candidate (§7, limitations).

**Checks a skill could enforce**
- Score a candidate map by its CIELAB arc length (log) as a proxy for discriminative power.
- Prefer multi-hue maps with monotonic lightness, such as plasma or viridis, as the compromise.

**Numbers worth keeping**
- Experiment 1 (§5):
  - 180 participants, 12 maps sampled from a corpus of 235, 15,840 judgements.
  - Mean accuracy 66.5% against 25% chance.
- Accuracy by map family (§5.5.4): rainbow 69.1% (95% CI 67.0–71.1), multi-hue 67.4%, diverging 66.2%, single-hue 63.3%.
- Log-LAB length correlates with name variation at r = 0.946 (§5).
  - Each step increase multiplies the odds of a correct inference by 1.2.
  - The model predicts odds 1.17× higher with jet than with viridis.
- Across the 235-map corpus, name variation correlates with L*, C* and h* at r = 0.754, 0.727 and 0.718 (§4.1).
- Experiment 2 (§6):
  - 60 participants, mean accuracy 74.2%, sensitivity 68.8%.
  - Name variation did not predict specificity (p = 0.464).
  - Cool–warm had lower specificity than viridis.

#### Quinan, Padilla, Creem-Regehr & Meyer (2019), implicit discretization: [project page](https://vdl.sci.utah.edu/publications/2019_eurovis_implicit-discretization/), **abstract**
**Design standards it sets**
- People split three common rainbow maps into hue bands, and largely agree on where the bands fall. The bands shift with the dataset, so the community's model of rainbows is incomplete (abstract).

**Checks a skill could enforce**
- If a spectral map is used, assume readers will see bands. Put band edges on meaningful values, or use a stepped legend (inference).

**Numbers worth keeping**
- None read.

#### Schloss et al. (2019), "Mapping color to meaning in colormap data visualizations": [PDF copy](http://robingutzen.com/publications/slides/2020-06-25_IT-Design-Talk_Color/images/2019-Schloss-Mapping_Color_to_Meaning_in_Colormap_Data_Visualizations.pdf). This is a third-party copy of the TVCG paper (DOI 10.1109/TVCG.2018.2865147; [Caltech record](https://authors.library.caltech.edu/89412)). **full**
**Design standards it sets**
- If a map does not look like it varies in opacity, people assume darker means more (the "dark-is-more" bias).
- If it does look like it fades into the background, people assume more opaque means more. That reverses on dark backgrounds and can override the dark-is-more bias (abstract; §5).
- For maps shown on several backgrounds, such as white and black slides: encode larger values as darker, and avoid maps that look like they fade into any background (§5). A map that curves strongly through colour space, such as Hot, cannot look like it fades.

**Checks a skill could enforce**
- On a light background, larger values must have lower L*.
- Flag maps whose low end converges on the background colour, especially on dark backgrounds. No threshold was given.

**Numbers worth keeping**
- Two experiments with 30 and 36 undergraduates, using response time.
- Responses were faster with dark-more encoding.

#### Ware, Stone & Szafir (2023), "Rainbow colormaps are not all bad" (recent): [IEEE CG&A copy](https://repository.library.noaa.gov/view/noaa/58953/noaa_58953_DS1.pdf), **full**
**Design standards it sets**
- Summarises Borland & Taylor (2007) and the three standard arguments against rainbows:
  - Lightness is not monotonic, which distorts the shapes people infer.
  - The map is not perceptually uniform, which distorts perceived variation.
  - Hue bands create false divisions.
- Counter-evidence:
  - Rainbows have repeatedly been most accurate when a value is read off a key.
  - Rainbows with a diverging lightness profile (Turbo, ParaView Uniform) keep much of the benefit.
- How well a map resolves small features depends mostly on the gradient of L*. Flat L* stretches resolve little.
- Align hue bands with meaningful breaks. For example, place hues on quartiles so the map works as a "colour ruler" (Fig. 7).
- Full rainbows are hard to make accessible. Information carried by luminance survives every type of colour-vision deficiency.
- On white, scatterplots and lines conventionally use darker for more.

**Checks a skill could enforce**
- Compute dL*/dx along the map and flag stretches with near-zero gradient.
- If hue bands are visible, check that their edges sit on meaningful data breaks (quantiles or thresholds).

**Numbers worth keeping**
- Tableau's density rainbow places blue at 0%, green 25%, yellow 50%, orange 75% and red 100% (Fig. 7).

#### ColorBrewer "learn more": [page](https://colorbrewer2.org/learnmore/schemes_full.html), **full**. Harrower & Brewer (2003) itself is not read.
**Design standards it sets**
- Sequential: light for low values, dark for high. Lightness does most of the work.
- Diverging: light midpoint and dark contrasting hues at both ends. The midpoint can be moved by dropping classes from one side.
- Qualitative: hue does the work and lightness differences are subtle. "Paired" schemes give related categories a light–dark pair. "Accent" schemes highlight a few classes and should not be spent on unimportant ones.

**Checks a skill could enforce**
- On a light background, a sequential map goes low → light and high → dark.
- A diverging map has its lightest class at the reference value.

#### Smart, Wu & Szafir (2019), "Color crafting": [arXiv](https://arxiv.org/abs/1908.00629), **full**
**Design standards it sets**
- Designer-made ramps follow curved paths through CIELAB, with small smooth hue shifts and chroma changes, not straight lines.
- Ramps generated from models of these curves were at least as accurate and as pleasing as designer ramps, and beat straight-line interpolation between two colours (abstract; §4–5).

**Checks a skill could enforce**
- When generating a ramp from one seed colour, prefer a gently curved path with a wide lightness range over a straight two-point interpolation (inference).

**Numbers worth keeping**
- Corpus of 222 designer ramps: 180 sequential and 42 diverging. 118 of them come from ColourLovers.
- 35 designers recruited, 31 analysed.
- The straight-line baseline used seeds at least 40 L* apart (mean ΔL* 61.3 ± 9.2) and still underperformed.

### Inferences
- **Recipe for ordered data:** choose a sequential or diverging map from a vetted set: viridis, cividis, plasma, Crameri's maps (batlow and others), ColorBrewer or Tol. Check L* monotonicity (or J′ in CAM02-UCS), step evenness, greyscale order, and order under a deuteranomaly simulation.
- **Where the sources agree:** single-hue versus multi-hue is not the real issue. The ramp should be monotonic in lightness. Hue variation on top of that helps discrimination (Liu & Heer) and inference (Reda & Szafir).
- **Rainbows:** for value lookup with a key, a well-made rainbow (Turbo-style diverging lightness) is defensible (Ware et al.). Report it as a choice with a colour-blindness cost, not as a default.
- **Background:** dark-is-more (Schloss) and "dark ends hurt on white" (Liu & Heer) pull against each other. The common fix is to stop the dark end short of black, as in Kovesi's L* floor of about 10 and Moreland's advice to trim dark ends.
- **OKLCH:** build ramps as monotonic paths in OKLCH L. Bring out-of-gamut colours back by reducing chroma at fixed L and h, which is the CSS gamut-mapping method (section 4). Then run the lightness checks in CIELAB as well. Kovesi's 10–95 range, Liu & Heer's dark-end finding and the matplotlib L* curves are all defined in CIELAB or CAM02-UCS, and no source read gives OKLab equivalents.

### Gaps
- No source read gives a numeric tolerance for "evenly spaced" steps. Kovesi and viscm show plots but no cut-off. The tolerances above are mine.
- I did not read Moreland's paper itself (Msh space, construction algorithm), Harrower & Brewer (2003) or Borland & Taylor (2007). See "Not read".
- For Quinan et al. (2019) I read only the abstract, so I have no band counts or model fits.

---

## 2. Categorical colours: how many, how far apart, and which

### Takeaway
Keep categorical palettes small:
- Healey (1996) found at most 7 equal-lightness colours stay fast to find.
- Tol says to switch scheme type above 9.
- Chartability flags more than 5 categories.
- Datawrapper suggests a base palette of 3–10.

Make neighbouring colours differ in lightness as well as hue. Scale the colour difference to the mark: small points and thin lines need several times the textbook difference (Szafir 2018). Check under colour-vision-deficiency simulation. Use meaningful colours when categories have them; Lin et al. (2013) measured about 1 s faster per question. Every published distance threshold found is in CIELAB or CIEDE2000.

### Cited Findings

#### Healey (1996), "Choosing effective colours for data visualization": [UBC TR-96-10 PDF](https://www.cs.ubc.ca/sites/default/files/tr/1996/TR-96-10_0.pdf), **full**
**Design standards it sets**
- Colours stay quick to find only if three things are controlled together (Discussion):
  - Colour distance, measured in CIE LUV.
  - Linear separation, meaning a target can be separated from the other colours by a straight line in colour space.
  - Colour category, meaning the colours fall in different named colour regions.
- Colour category alone does not guarantee good identification (§ on the 7-colour study).

**Checks a skill could enforce**
- Count distinct hues. Over 7 equal-lightness hues means slower and less accurate search.
- Make sure no two palette colours fall in the same colour-name category, for example two greens.

**Numbers worth keeping**
- An equal-lightness slice of a monitor gamut gave up to 7 colours that could each be found rapidly and accurately among the others (Discussion).
- 3- and 5-colour displays: mean response times 459–661 ms, errors about 2.5%.
- 7-colour displays: errors about 3.3%, but green and green-yellow targets needed slow serial search.
- 9-colour displays: errors 8.1% overall, about 14% for green, green-yellow and red-purple targets.
- The paper quotes a military-design rule of thumb of no more than 5–7 colours at a time, which came with no explanation (Introduction).

#### Szafir (2018), "Modeling color difference for visualization design": [author copy](https://par.nsf.gov/servlets/purl/10074616), **full**
**Design standards it sets**
- Noticeable colour difference shrinks as mark size grows.
- Elongated marks (bars, lines) are easier to tell apart than points of the same thickness.
- Real web viewing needs larger differences than laboratory colour science predicts (abstract; §8).
- Designers should choose a minimum mark size and a detection probability p, then rescale CIELAB per axis (Eq. 4).

**Checks a skill could enforce**
- Convert each mark's smallest dimension to visual angle s. The paper assumes 96 dpi at 30 inches, where 0.25° ≈ 6 px, 2° ≈ 50 px and 5° ≈ 125 px.
- Compute the noticeable difference for each CIELAB axis: ND_x(p, s) = p / (c_x + k_x/s) (Eq. 3).
- Normalise the colour difference: ΔE_p,s = √[(ΔL/ND_L)² + (Δa/ND_a)² + (Δb/ND_b)²]. A value of at least 1 means p% of viewers notice (Eq. 4).
- Require every pair of adjacent series, and every adjacent pair of ramp steps, to reach at least 1 at p = 50%. Use a higher p to be robust.
- Constants as recovered from the PDF text. Verify the equation layout against the paper before coding.
  - Points (diameter s): L c = 0.0937, k = −0.0085; a* c = 0.0775, k = −0.0121; b* c = 0.0611, k = −0.0096 (Eqs 5–7).
  - Lines (thickness s): L c = 0.0742, k = −0.0023; a* c = 0.0623, k = −0.0015; b* c = 0.0425, k = −0.0009 (Eqs 14–16).

**Numbers worth keeping**
- Points: 72 participants. Differences were detected more often on L* (74.9%) than on a* (61.7%) or b* (60.2%) (§5.2.1). This is evidence for using lightness differences.
- A 0.5° scatterplot point needs an a* difference of 10.47 ΔE to be noticed, against 8.42 for an isolated mark (§6).
- A 2° scatterplot point's noticeable difference was roughly 3× the laboratory prediction (§8).
- 13 of 18 ColorBrewer 9-step sequential ramps lose at least one noticeable step between neighbours at Tableau-like sizes (10 px points, 4 px lines). Only YlGn, YlGnBl (as printed; presumably YlGnBu), OrRd, YlOrBr, YlOrRd and Reds kept one noticeable difference or more between steps (§8).
- All thresholds are CIELAB ΔE.

#### Stone, Albers Szafir & Setlur (2014), size model: **via** [Szafir 2018](https://par.nsf.gov/servlets/purl/10074616) and [Colorgorical](http://gramaz.io/pdf/gramazio-2016-ccd.pdf)
- A crowdsourced CIELAB model in which one ND(50, size) is the difference noticed 50% of the time for marks of a given size. Szafir 2018 builds on it, and Colorgorical uses it as its floor. The paper itself is not read; Tableau's site returned 403.

#### Gramazio, Laidlaw & Schloss (2017), Colorgorical: [preprint PDF](http://gramaz.io/pdf/gramazio-2016-ccd.pdf), **full**
**Design standards it sets**
- Build categorical palettes by trading off discriminability against aesthetic preference. Scores (§3):
  - Perceptual distance (CIEDE2000).
  - Name difference.
  - Pair preference.
  - Name uniqueness, later dropped because it had little effect.
- A palette is only as good as its worst pair, so the minimum pairwise score is the one that matters (§4).

**Checks a skill could enforce**
- Minimum pairwise CIEDE2000 across the palette, compared against Stone et al.'s size-based noticeable difference.
- Lightness clamp: every colour within L* 25–85, so it stays visible on both black and white backgrounds.
- No colour in the disliked dark yellow-green region (CIE LCh L 35–75, h 85°–114°).

**Numbers worth keeping**
- Discriminability floor: Stone et al.'s noticeable difference at a small 1/3° visual angle, multiplied by 3 for safety (§4.1).
- Colours are sampled from 8,325 discretised D65 CIELAB colours (§4.1).
- Palette sizes tested: 3, 5 and 8. 77 participants did the discrimination task and 60 the preference task (§6.1).
- Pairwise preference models stopped predicting preference well at 8 colours (§6.2).
- Colorgorical palettes were as discriminable as, and at least as preferred as, ColorBrewer, Microsoft, Tableau and random palettes (abstract).

#### Lin, Fortuna, Kulkarni, Stone & Heer (2013), semantically resonant colours: [EuroVis PDF](https://tableau.com/sites/default/files/2023-01/2013-SemanticColor-EuroVis_0.pdf), **full**
**Design standards it sets**
- When categories have colour associations (fruit, oceans, brands), assign colours that match. The candidate palette should already have good perceptual properties; the paper uses Tableau 20 (§3).
- The benefit is largest for concrete categories and small for abstract ("iconic") ones (§4).

**Checks a skill could enforce**
- If category names have strong colour associations, check the assignment doesn't contradict them, for example "banana" drawn in blue.

**Numbers worth keeping**
- Experiment 1: 144 Mechanical Turk workers; 4 who reported colour-blindness were excluded.
  - Mean time per question was 9.1 s with ordered (default) colours, against 8.2 s for the algorithm's assignment and 8.1 s for the expert's. That is about 1 s faster (Cohen's d = 0.15 and 0.17).
- Experiment 2: 302 workers; categories had 4–8 values (mean 5.7) (§5).

#### Okabe & Ito, "Color Universal Design": [jfly page](https://jfly.uni-koeln.de/color/), **full**
**Design standards it sets**
- Label chart elements directly instead of relying on a colour key.
- Pair colour with shape, line style or hatching. Use thicker lines and larger symbols.
- In two-colour fluorescence images, use magenta instead of red alongside green.
- Avoid red text on dark backgrounds and red on green. Prefer bold sans-serif type for coloured text.
- Alternate warm and cool colours. If two colours are both warm or both cool, make their brightness or saturation clearly different.
- Avoid combinations that are low in both saturation and brightness.
- Don't refer to elements only by colour name.
- The 8-colour set (black, orange, sky blue, bluish green, yellow, blue, vermillion, reddish purple) appears only as an image. Its hex values are not in the page text I read.

**Checks a skill could enforce**
- Every colour-coded series also has a direct label or a distinct marker or dash.
- No red text on a dark or green background.
- Pairs of the same temperature (both warm or both cool) must differ clearly in lightness.

**Numbers worth keeping**
- Red–green colour blindness affects about 1 in 12 Caucasian men (8%), 1 in 20 Asian men (5%) and 1 in 25 African men (4%). Tritan types are rare; the page says about 0.001%.
- A room of 250 people holds more than 10 colour-blind people.
- Three white male reviewers have about a 22% chance that at least one is colour-blind (1 − 0.92³).

#### Paul Tol, colour schemes: [Tol's notes page](https://sronpersonalpages.nl/~pault/), **full**. The PDF technical note is not read.
**Design standards it sets**
- Qualitative colours should:
  - Be distinct for all readers, including colour-blind ones.
  - Be distinct from black and white.
  - Be distinct on screen and on paper.
  - Go well together.
- Designed with CIEDE2000 distances, equal vividness and the print (CMYK) gamut in mind.
- For more than 9 distinct colours, (mis)use a banded sequential or rainbow scheme instead.
- Sequential and diverging schemes:
  - Diverging schemes do not survive greyscale conversion.
  - YlOrBr works in greyscale.
  - Iridescent has linear luminance, so it works in monochrome print.
  - Discrete rainbow must not be interpolated.
- Colour-blind confusion pairs to avoid: yellow/green, blue/violet, cyan/pink/grey.
- Simulators are approximate and built for screens. Tol notes that pure red and green can in fact be distinguished, contrary to popular belief.
- The "pale" scheme is for backgrounds behind black text, not for lines or map areas.

**Checks a skill could enforce**
- More than 9 categorical colours → change the design (facet, group, label).
- No palette may contain both members of a confusion pair at similar lightness.
- If greyscale survival matters, use high-contrast (in the order blue, yellow, red) or YlOrBr.

**Numbers worth keeping**
- Bright (7): #4477AA #EE6677 #228833 #CCBB44 #66CCEE #AA3377 #BBBBBB.
- High-contrast (3, works in greyscale): #004488 #DDAA33 #BB5566.
- Muted (9): #CC6677 #332288 #DDCC77 #117733 #88CCEE #882255 #44AA99 #999933 #AA4499, with #DDDDDD for bad data.
- The "dark" scheme reaches at least 4.5:1 contrast against white, at the cost of being less distinct within itself.
- Sunset (diverging) has 11 colours. BuRd and PRGn have 9. YlOrBr has 9. Iridescent has 23. Discrete rainbow has 14 or 23.

#### Datawrapper, "A detailed guide to colors in data vis style guides" (Muth, 30 Mar 2022): [post](https://www.datawrapper.de/blog/colors-for-data-vis-style-guides/), **full** (read in two parts)
**Design standards it sets**
- Start a categorical palette with 3–10 colours.
- Give colours different lightnesses so they separate in black-and-white print.
- Colours must stay distinguishable at every size they appear, from thin lines to large areas. Use less saturated versions for big areas.
- Build shades in equal lightness steps, for example 15 units. Darker shades need more saturation.
- Keep a data grey for "other", "no data" and context. Non-data greys go from lightest (gridlines) to darkest (titles).
- Fade de-emphasised categories with opacity, but give translucent symbols an opaque outline.
- Gradients need a wide lightness range. Build a diverging scale as two sequential scales joined at their lightest colours.
- Dark mode:
  - Either keep a separate palette (dark saturated colours on light, bright saturated colours on dark),
  - or tune one palette to work on both, checking lightness in LCh.
- To size the palette, audit the last 30–50 charts. Don't design around outliers. Prefer labels or patterns to adding colours.
- Test palettes with a simulator such as Viz Palette, which checks size and name conflicts too.

**Checks a skill could enforce**
- Neighbouring categorical colours differ in lightness, not just hue.
- Sequential gradients span a wide lightness range.
- Faded marks keep an opaque outline.

**Numbers worth keeping**
- Datawrapper's default gradients span about 69 lightness points on average (the colour space was not stated in what I read).
- WCAG asks for 3:1 for graphics and 4.5:1 for text.
- Gradients that meet 3:1 against the background cover only about half the lightness range.
- Most real-world palettes fail 3:1. The author argues the rule wasn't designed for data vis.
- Colour blindness affects about 8% of men and 0.5% of women.

#### Datawrapper, "How to pick more beautiful colors for your data visualizations" (Muth, 4 Sep 2020): [post](https://www.datawrapper.de/blog/beautifulcolors/), **full**
**Design standards it sets**
- Use a few hues plus their neighbours. Blue with yellow, orange or red is a versatile, colour-blind-safe base.
- Greens should lean yellow (hue below 60°) or blue (above 160°).
- Avoid pure hues (0°, 60°, 120°, ...) and neon colours.
- Neighbouring colours need different lightness: check in greyscale or a simulator, or add a white border.
- Give categorical colours similar visual weight.
- Avoid too little contrast with the background (pastels for thin lines and dots) and too much (very dark saturated colours on white).

**Checks a skill could enforce** (HSB/HSV units)
- No colour with saturation and brightness both near 100%.
- Hue at least 5–10° away from the pure hues.
- Light background: lightness above 95%, saturation below 7%.
- Dark background: lightness 10–25%, saturation below 20%, never pure black.

#### R developer blog, "A new palette() for R" (Nov 2019): [R blog](https://developer.r-project.org/Blog/public/2019/11/21/a-new-palette-for-r/), **full** (authors not captured in my read)
**Design standards it sets**
- The old default palette was too saturated, and its lightness varied too much: yellow is much lighter than blue.
- The new "R4" palette:
  - Was picked in HCL space.
  - Balances chroma and luminance so no colour dominates.
  - Uses fairly dark colours for white backgrounds.
  - Stays distinguishable under deuteranomaly and protanomaly, checked with colorspace's `deutan()`/`protan()`.
- A December 2019 update made magenta redder and darker to separate it from blue for deutans, and yellow lighter to separate it from green for protans.
- The page shows hex values only as images, so none are recorded here.

**Checks a skill could enforce**
- Simulate deutan and protan vision and check the minimum pairwise difference.
- Check that no palette colour is far lighter than the rest, which makes it visually dominant.

### Inferences
- **Concrete limits a skill can use**
  - 5 categories as the soft limit (Chartability).
  - 7 for colours that must be found quickly (Healey; Liu & Heer's 5–7 classes for single-hue binning).
  - 9–10 as a hard ceiling (Tol 9; Datawrapper up to 10; Tableau 10 and Observable 10 have 10 colours by name, though their rationale was not read).
  - Beyond that, merge categories into "other" (grey), facet, or label directly.
- **Distance threshold**
  - A size-aware floor from Szafir 2018: normalised ΔE ≥ 1 at p = 50% for the actual mark size. Prefer p ≥ 80%.
  - As a cruder floor, Colorgorical's 3× Stone noticeable difference at 1/3°.
  - Both are CIELAB. For an OKLCH-first workflow, compute these checks in CIELAB. No OKLab version exists in the sources I read.
- **Lightness band**
  - Keep categorical colours within L* 25–85 (Colorgorical) so they show on black and white.
  - Within that band, adjacent series should differ in lightness, not just hue (Szafir's L* axis result, Okabe & Ito, Datawrapper, Tol).
- **Grey and emphasis:** reserve a neutral grey for "other" or "no data" (Datawrapper, Tol's bad-data colours). Don't let one colour dominate (R blog, Datawrapper's equal visual weight).

### Gaps
- Not read: the Observable10 rationale (Observable's blog returned HTTP 429 three times) and Maureen Stone's Tableau 10 post (HTTP 403 from every Tableau URL).
- No source read gives a validated categorical distance threshold in OKLab.
- None tests "how many colours can people remember" (as opposed to find). Lin et al. and the legend-lookup literature are the closest, so memory limits remain a gap.

---

## 3. Colour vision deficiency: prevalence, simulation and tools

### Takeaway
About 8% of men of European ancestry and about 0.4–0.5% of women have red–green deficiency. The figure is 4–6.5% for Chinese and Japanese men. Mild deuteranomaly is by far the most common type. Simulate with:
- Viénot 1999 or Brettel 1997 for full protan or deutan loss.
- Brettel 1997 for tritan.
- Machado 2009 for milder, anomalous forms.

Always convert sRGB to linear light first. Simulations are approximations that overstate the loss for most people with CVD.

### Cited Findings

#### Birch (2012), "Worldwide prevalence of red-green color deficiency", JOSA A 29(3): [Optica abstract page with tables](https://opg.optica.org/josaa/abstract.cfm?uri=josaa-29-3-313), **abstract** plus the tables shown on that page
**Design standards it sets**
- None. This is a prevalence source.

**Checks a skill could enforce**
- None directly. Use it for the audience-size argument.

**Numbers worth keeping**
- Prevalence:
  - About 8% of European Caucasian men and about 0.4% of women (abstract).
  - 4–6.5% of Chinese and Japanese men (abstract).
  - Survey tables: European men 7.75–8.95%, women 0.36–0.50%. Chinese men 4.0–6.5%. Japanese men 3.82–5.85%.
- By type, as % of European men, from anomaloscope studies:
  - Protanopia about 0.9–1.3.
  - Protanomaly about 1.0–1.2.
  - Deuteranopia about 1.0–1.4.
  - Deuteranomaly about 4.6–5.1, the most common type in every study listed.

#### Machado, Oliveira & Fernandes (2009): [project page](https://www.inf.ufrgs.br/~oliveira/pubs_files/CVD_Simulation/CVD_Simulation.html), **full** (page; the paper itself is not read)
**Design standards it sets**
- One model covers normal vision, anomalous trichromacy and dichromacy, with a severity from 0.0 to 1.0.
- Each simulation is a single 3×3 matrix applied to RGB.

**Checks a skill could enforce**
- Simulate protanomaly, deuteranomaly and tritanomaly at severities 0.6 and 1.0 using the published matrices. Interpolate linearly between the 0.1 steps.

**Numbers worth keeping**
- 33 matrices: 11 severities × 3 types.
- The page says about 200 million people worldwide have colour-vision deficiency. Cividis's "over 600 million" (section 1) conflicts with this.

#### DaltonLens, "Review of open source color blindness simulations" (19 Oct 2021, updated Nov 2021; author not named in what I read): [post](https://daltonlens.org/opensource-cvd-simulation/), **full**. Companion: [understanding CVD simulation](https://daltonlens.org/understanding-cvd-simulation/), **partial**
**Design standards it sets**
- Which model to use:
  - Protanopia and deuteranopia: Viénot 1999, Brettel 1997 and Machado 2009 are all solid, with a slight edge to Viénot.
  - Tritanopia: Brettel 1997 is the only valid choice among those reviewed.
  - Anomalous trichromacy: Machado 2009.
  - After feedback from colour-blind users in Nov 2021, Machado is recommended only for anomalous trichromacy.
- Tool verdicts:
  - Coblis v1 / "ColorMatrix" should never be used.
  - Code based on Fidaner et al. (2005), as listed on daltonize.org, is inaccurate because it skips sRGB decoding and so makes colours too dark.
  - colorspacious uses Machado's matrices.
  - Color Oracle uses Brettel for tritan and Viénot for protan and deutan.
  - The colorblindly extension moved to Viénot in Nov 2021.
- Linearise sRGB before simulating ("understanding" article, "Does it matter? Yes!").

**Checks a skill could enforce**
- In the skill's own simulation code:
  - Decode sRGB to linear first.
  - Use Viénot or Brettel for dichromacy and Machado for severity.
  - Never use the ColorMatrix coefficients.
- Run every palette through deuteranopia, protanopia and tritanopia (Brettel) and compare minimum pairwise differences.

**Numbers worth keeping**
- Validation studies often use fewer than 10 people, and tritanopes are almost never tested.
- Anomalous trichromats are the majority of people with CVD, and dichromat simulations look too strong for them.
- Simulations probably look too strong on large areas.
- Uncalibrated screens add error.

#### colorspacious: [reference docs](https://colorspacious.readthedocs.io/en/latest/reference.html), **full**
**Design standards it sets**
- Simulates CVD with Machado 2009 for protanomaly, deuteranomaly and tritanomaly. Severity runs 0–100, with 100 meaning complete dichromacy.
- Only severity 100 tritanomaly corresponds to documented real people.
- `deltaE` is Euclidean distance in a uniform space, CAM02-UCS by default. CAM02-LCD suits large differences and CAM02-SCD small ones.
- It has no CIEDE2000.

**Checks a skill could enforce**
- Python route: `cspace_convert(rgb, {"name": "sRGB1+CVD", "cvd_type": "deuteranomaly", "severity": 100}, "sRGB1")`, then `deltaE` in CAM02-UCS between palette pairs.

**Numbers worth keeping**
- Severity matrices are published at multiples of 10 and interpolated in between.

#### Other CVD figures from sources in sections 1–2 (all read)
- Okabe & Ito: 8% / 5% / 4% of Caucasian / Asian / African men.
- Crameri: 8% of men, 0.5% of women.
- cividis: more than 4% of people; 8% of men and 0.5% of women.
- Datawrapper: 8% of men, 0.5% of women.
- BIDS: moderate deuteranomaly in about 5% of white men.

### Inferences
- **Prevalence wording for the skill:** "about 1 in 12 men and 1 in 200 women of European ancestry; fewer in East Asian and African populations" (Birch; Okabe & Ito). Most of them are mildly anomalous, not dichromats.
- **Check recipe**
  - Simulate deutan, protan and tritan at full severity: Viénot for protan and deutan, Brettel for tritan, as in Color Oracle and DaltonLens.
  - Check that every pair of series stays separable. Lightness difference is the most robust separator under all three (Ware et al.; Szafir's L* result).
  - The pairwise threshold should be the same size-aware floor used for normal vision (section 2).
- **Reporting:** a simulation pass is evidence, not proof (DaltonLens caveats). That is why the pack's rule "never colour alone" still matters.

### Gaps
- Not read: Bang Wong (2011), Brettel et al. (1997) and Viénot et al. (1999) in the original, and Coblis's own page.
- DaltonLens is a single, careful practitioner source. I found no peer-reviewed head-to-head accuracy benchmark of the simulators.

---

## 4. Perceptual colour spaces for the job: Oklab/OKLCH vs CIELAB/CIEDE2000

### Takeaway
Oklab and OKLCH are good spaces to build palettes and ramps in. They have:
- Better hue linearity than CIELAB, especially for blue.
- Lightness that tracks CIELAB L* closely.
- A CSS standard: ΔEOK distance and a 0.02 just-noticeable difference, defined as equal to ΔE2000 = 2.

But every chart-specific discrimination threshold found comes from CIELAB, CIEDE2000 or CAM02-UCS:
- Mark-size noticeable differences (Szafir).
- Palette floors (Colorgorical).
- Lightness ranges (Kovesi, Colorgorical).

Oklab's author does not claim its Euclidean distance as a validated colour-difference metric.

### Cited Findings

#### Ottosson (2020), "A perceptual color space for image processing": [post](https://bottosson.github.io/posts/oklab/), **full**
**Design standards it sets**
- Oklab is an opponent space (L, a, b) designed to:
  - Predict lightness, chroma and hue well.
  - Blend evenly without hue shifts.
  - Assume D65 white and normal, well-lit viewing.
- Lightness and chroma were fitted to data generated with CAM16 within Pointer's gamut. Hue was fitted to the IPT hue-uniformity data. The exponent is fixed at 1/3.
- The a/b plane is scaled so the ratio of lightness to chroma differences matches CIEDE2000 near 50% grey.
- Errors were measured with CIEDE2000. The post does not claim Euclidean Oklab distance as a colour-difference formula, and it does not report behaviour at large differences.

**Checks a skill could enforce**
- Use OKLCH for building: monotonic L, controlled C, and smooth h for ramps.
- Do not treat a raw Euclidean Oklab distance as a calibrated perceptual threshold unless a source defines one (see CSS below).

**Numbers worth keeping** (RMS error, comparison table)
- Oklab: L 0.20, C 0.81, h 0.49.
- CIELAB: L 1.70, C 1.84, h 0.69.
- IPT: L 4.92, C 2.18, h 0.48.
- JzAzBz: L 2.38, C 1.79, h 0.43.
- HSV: L 11.59, C 3.38, h 1.10.
- CAM16-UCS scores 0 on L and C only because it generated that data.

#### Levien (2021), "An interactive review of Oklab": [post](https://raphlinus.github.io/color/2021/01/18/oklab-critique.html), **full**
**Design standards it sets**
- Oklab's lightness correlates with CIELAB L* much better than IPT's does. Equal-luma patches look more uniform in Oklab.
- Hue linearity in Oklab, IPT and ICtCp is a large improvement over CIELAB.
- Recommended for gradients and for most jobs where CIELAB is used today.
- Open question: the pure cube root gives less contrast near black than CIELAB. Levien would prefer an offset, as in XYB.

**Checks a skill could enforce**
- Near-black steps may look smaller than OKLab L suggests. Keep the dark end of a ramp off near-black, as section 1 already advises, or check dark-end steps in CIELAB.

**Numbers worth keeping**
- None beyond the qualitative comparisons.

#### CSS Color Module Level 4 (W3C Candidate Recommendation Draft, 7 Dec 2026, so current): [spec](https://www.w3.org/TR/css-color-4/), **partial** (§3.1, §9, §14)
**Design standards it sets**
- §9.1 gives the reasons for adding Oklab:
  - CIE LCH has poor hue linearity in blue: saturated blue turns purple as chroma drops (hue 270°–330°).
  - LCH hue is imperfectly uniform.
  - LCH over-predicts high-chroma differences.
  - ΔE2000 mitigates some of this but not the hue curvature.
- §9.2: Oklab improves hue linearity and hue and chroma uniformity. Its colour difference is plain Euclidean distance (ΔEOK, §20.3). Oklab hue angles are similar to, but not the same as, CIE LCH hue angles.
- §14.2: CSS gamut mapping keeps L and h fixed in OKLCH and lowers chroma until the colour fits, using a just-noticeable-difference test.
- §3.1: colour must not be the only way information is conveyed (citing WCAG 1.4.1).

**Checks a skill could enforce**
- Compute ΔEOK = Euclidean distance in Oklab.
- Treat ΔEOK < 0.02 as "not noticeably different" for large patches.
- Bring out-of-gamut palette colours into sRGB with the CSS method rather than RGB clipping.

**Numbers worth keeping**
- oklab()/oklch():
  - L runs 0–1 (0–100%).
  - a and b span ±0.4 at ±100%, and rarely exceed ±0.5 in practice.
  - C spans 0–0.4 at 0–100%, and rarely exceeds 0.5.
  - Hue is in degrees; it is treated as powerless when C ≤ 0.000004 (§9.4).
- One JND is 0.02 in ΔEOK. The spec notes that with ΔE2000 in CIE Lab one JND is 2, and that Oklab's 0–1 lightness range makes the OK value 100 times smaller (§14.2.1).
- Gamut-mapping search tolerance ε = 0.0001 (§14.2.2).

### Inferences
- **A rough bridge:** ΔEOK ≈ ΔE2000 / 100 holds only near threshold, because that is how CSS equates the two noticeable-difference values. No source read validates that mapping for larger, chart-scale differences.
- **Practical rule for the skill**
  - Build in OKLCH.
  - Check each threshold in the space where it was defined:
    - CIELAB L* for lightness ranges (Kovesi 10–95; Colorgorical 25–85).
    - Szafir's size-scaled CIELAB ΔE for mark discrimination.
    - CIEDE2000 for Tol- and Colorgorical-style distances.
    - CAM02-UCS for viridis- and cividis-style uniformity.
  - Libraries such as colorjs.io or culori (JS) and colorspacious (Python) compute all of these.
- **Pairwise floor:** ΔEOK ≥ 0.02 is far too small for categorical series. It is a large-patch threshold, and Szafir found small marks need several times the lab threshold. A 0.5° point needs about 10.47 ΔE on CIELAB a*, roughly 5 times the CSS "JND" of 2.
  - If an OK-only screen is unavoidable, about 0.10 ΔEOK for small points is a back-of-envelope figure: 10.47 ÷ 100.
  - It is unvalidated and doubly approximate. Szafir's values are per-axis CIELAB, not ΔE2000, and the ÷100 bridge is only defined at threshold.
  - Prefer computing Szafir's check in CIELAB.

### Gaps
- I found no published experiment that measures noticeable differences in Oklab for chart marks.
- I found no study comparing CIEDE2000 with Oklab Euclidean distance for predicting chart-palette discriminability. I did not run a dedicated search for 2024–2026 papers on this, so absence is not confirmed.

---

## 5. Text and mark contrast: WCAG 2.2 and APCA/WCAG 3 status

### Takeaway
WCAG 2.2 requires the following:
- **1.4.11:** 3:1 against adjacent colours for every graphical part needed to understand a chart. Each line against the background; each pie slice against its neighbour.
  - Not required when visible labels and values or an available table carry the same information.
  - Heat maps may fall under the "essential" exception.
- **1.4.3:** 4.5:1 for text, 3:1 for large text.
- **1.4.1:** colour is not the only cue. A 3:1 lightness difference counts as a second cue, unless the meaning depends on telling two particular colours apart.
- **1.1.1:** a short alternative plus a long description, ideally with the data table.

WCAG 3 (Working Draft, 10 Sep 2026) still has no contrast algorithm. APCA is not named in it, and WCAG 2.x remains the testable standard.

### Cited Findings

#### WCAG 2.2 Understanding 1.4.11 Non-text Contrast: [W3C](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html), **full**
**Design standards it sets**
- Parts of graphics required to understand the content need at least 3:1 against adjacent colours (Success Criterion; Graphical Objects).
- Line charts: each line must contrast with the background. Lines need not contrast with each other or with gridlines when they rarely overlap.
- Pie charts: slices must be distinguishable from each other when proportions are shown only graphically. A darker outline on a light slice fixes this.
- Not required when:
  - Visible text labels and values convey the same information; that text then falls under 1.4.3.
  - The information is available another way, such as a data table.
  - The graphic is decorative.
- Heat maps and similar gradients may fall under the "essential" exception.
- Test: hide the parts that fail 3:1 and see whether the meaning survives.
- Thin lines can render fainter than their CSS colour because of anti-aliasing. Avoid very thin lines or exceed the minimum (advisory).

**Checks a skill could enforce**
- For each series colour, compute the WCAG contrast ratio against the plot background. Require ≥ 3:1 unless every value is directly labelled or a table is provided.
- For adjacent fills (stacked bars, pie slices, map regions), require ≥ 3:1 between neighbours, or a separating stroke that is ≥ 3:1 against both.

**Numbers worth keeping**
- No rounding: 2.999:1 fails.
- Test the colours as defined in code, not as rendered on screen.

#### WCAG 2.2 Understanding 1.4.3 Contrast (Minimum): [W3C](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html), **full**
**Design standards it sets**
- Text needs 4.5:1; large text needs 3:1.
- Exceptions: incidental text (inactive, decorative or invisible) and logotypes.
- The page sends charts' graphical parts to 1.4.11. Chart labels are text, so they plausibly fall under 1.4.3 (this is my inference; the page does not say it).

**Checks a skill could enforce**
- Axis labels, tick labels, data labels, legends and annotations need ≥ 4.5:1 against what is behind them. Large text needs ≥ 3:1.
- Labels drawn on coloured bars or areas must be checked against the fill, not the page.

**Numbers worth keeping**
- Contrast ratio = (L1 + 0.05)/(L2 + 0.05), ranging from 1 to 21.
- The sRGB linearisation threshold is now 0.04045. It was 0.03928 before May 2021, which makes no practical difference.
- Large text is ≥ 18 pt, or ≥ 14 pt bold, which is about 24 px or 18.5 px.
- 4.5:1 compensates for contrast-sensitivity loss of about 20/40 vision. 7:1 (AAA) corresponds to about 20/80.
- No rounding: 4.499:1 fails.

#### WCAG 2.2 Understanding 1.4.1 Use of Color: [W3C](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html), **full**
**Design standards it sets**
- Colour can't be the only visual means of conveying information or distinguishing elements.
- A lightness difference of at least 3:1 counts as an extra visual cue.
- But when meaning depends on telling specific colours apart (green = valid, red = invalid), add a non-colour indicator regardless of contrast.
- Failure F13: a chart that encodes data only by colour, with a text alternative that omits it.
- Sufficient technique G111: use colour and pattern.

**Checks a skill could enforce**
- Every colour-coded distinction must also have a label, marker shape, dash pattern or texture. Alternatively, colours must differ by ≥ 3:1 and the reader must not need to identify a specific colour name.

**Numbers worth keeping**
- 3:1 as the lightness difference that counts as a second cue.

#### WCAG 2.2 Understanding 1.1.1 Non-text Content: [W3C](https://www.w3.org/WAI/WCAG22/Understanding/non-text-content.html), **full**
**Design standards it sets**
- Charts usually need a short text alternative that identifies the chart and points to more, plus a long description (Situation B).
- The long description:
  - Names the chart type.
  - Summarises the data and trends at a level comparable to the chart.
  - Gives the data in a table where practical.
- Placement options:
  - Adjacent link (G73).
  - Nearby text (G74).
  - `aria-describedby` (ARIA15).
- Failure F67: a long description that doesn't carry the same information.

**Checks a skill could enforce**
- Every exported chart has alt text naming chart type and subject.
- A long description or data table sits nearby or is linked.

#### WCAG 3.0 Working Draft (10 Sep 2026, recent): [W3C](https://www.w3.org/TR/wcag-3.0/), **partial** (first ~100k characters)
**Design standards it sets**
- "Text contrast sufficient" (minimum and enhanced, status Developing) uses a placeholder: the contrast measure is still to be determined. An editor's note says the algorithm is yet to be decided and will probably include a size and weight factor.
- APCA is not named in the text I read.
- "Graphical object contrast sufficient" (Developing) requires the parts of graphics needed for understanding to pass a contrast test, with no value set.
- "Hue not relied on" (Developing): information is not conveyed by hue alone.

**Checks a skill could enforce**
- None new. Keep WCAG 2.2 ratios as the computable checks. If APCA is offered, offer it only as an extra diagnostic.

**Numbers worth keeping**
- None yet. The draft has placeholders.

#### Chartability's contrast thresholds: see section 6.

### Inferences
- **Check list for every chart**
  - Text: 4.5:1 (large text 3:1) against its actual background.
  - Each series mark: 3:1 against the plot background.
  - Adjacent fills: 3:1 to each other, or a 3:1 separator stroke.
  - Thin lines are the hardest case, so give them a margin above 3:1.
- **Where 3:1 and good gradients clash:** Datawrapper notes that 3:1 gradients cover only about half the lightness range. Light ramp steps will fail 3:1 against white.
  - WCAG's own way out is labels or values, a data table, or the "essential" exception for heat maps.
  - The skill should require one of those whenever the light end of a ramp falls below 3:1 against the background, rather than compressing the ramp.
- **Projectors:** no source read measures projector contrast loss. The 4.5:1 and 3:1 rules plus Kovesi's L* 10–95 range are the best available proxies for the pack's "survive a projector" rule (gap).

### Gaps
- I did not read primary APCA documentation or the W3C decision record on APCA. Secondary blogs found by search say APCA left the WCAG 3 draft in 2023; this is unverified.

---

## 6. Accessible charts beyond colour

### Takeaway
Beyond colour, make sure the chart is found and announced by screen readers. Give:
- A short alternative: chart type, subject and key trend, in neutral wording.
- A sortable data table.
- Redundant encodings: direct labels, markers, dashes, textures.

Audit with Chartability's 14 critical heuristics. Screen-reader users without these extracted information 61% less accurately and took 211% longer (Sharif et al. 2021).

### Cited Findings

#### Chartability (Elavsky, Bennett & Moritz 2022): [heuristics site, POUR-CAF](https://chartability.github.io/POUR-CAF/), **full** (EuroVis paper not read)
**Design standards it sets**
- 50 heuristics under seven principles:
  - Perceivable, Operable, Understandable, Robust.
  - Compromising, Assistive, Flexible.
- 14 heuristics are critical:
  - Low contrast; content is only visual; small text; seizure risk.
  - Only one input type; no interaction cues; controls override assistive technology.
  - No explanation of purpose or how to read; no title, summary or caption; reading level inappropriate.
  - No table.
  - Data density inappropriate; navigation tedious.
  - User style changes not respected.
- Audit process:
  - Start with the critical set. If a test is inconclusive, assume failure.
  - Justify every failure you leave in.
  - Aim for zero critical failures.
  - Fast pass in five steps: visual, keyboard, screen reader, cognitive, context.

**Checks a skill could enforce**
- Geometries and large text: > 3:1. Regular text: > 4.5:1.
- No meaning carried by colour alone. Categorical schemes need texture, shape, size or dash.
- Palette passes a CVD checker with no major warnings.
- At least 1 px of white space between adjacent elements.
- No text under 9 pt / 12 px.
- Information complexity: at most one x and one y axis (no dual axes), no 3D unless the data are 3D, and at most 5 categories.
- Interaction states: ≥ 3:1 change, or a non-colour cue such as a stroke change of ≥ 2 px.
- Focus indicator: ≥ 4.5:1 and ≥ 2 px thick.
- Animations: 250 ms–2 s. Anything over 2 s or looping needs pause controls.

**Numbers worth keeping**
- A casual check takes an expert about 30 minutes. A full pass takes a newcomer 2–8 hours.

#### Lundgard & Satyanarayan (2022), four levels of semantic content: [paper page](https://vis.csail.mit.edu/pubs/vis-text-model/), **partial** (first ~100k characters, covering §3–§6)
**Design standards it sets**
- Four levels of description content (§4):
  - L1, elemental and encoded properties: chart type, title, axes, encodings.
  - L2, statistical concepts and relations: extremes, means, correlations, comparisons.
  - L3, perceptual and cognitive phenomena: trends, patterns, exceptions.
  - L4, contextual and domain insight: explanation and opinion.
- Blind readers ranked L2 and L3 most useful, and most did not want the author's interpretation (L4). Sighted readers ranked L3 and L4 most useful (§5).
- Combine levels. L1 alone is nearly useless (§5.4.4).
- Tailor descriptions to the audience, or let readers choose (§6.1).

**Checks a skill could enforce**
- The chart description contains at least one L2 statement (a number such as an extreme or mean) and one L3 statement (a trend).
- L4 interpretation is kept out of the alt text and put in the prose for sighted readers.

**Numbers worth keeping**
- Corpus: 582 descriptions (2,147 sentences) for 50 charts, by 120 people (§3.2).
- Evaluation: 30 blind and 90 sighted readers, 15 charts, 1,800 rankings per group (§5).
- About 63% of blind readers (19) said to avoid editorialising. About 41% of sighted readers (37) valued L4. 40% of blind readers (12) wanted levels combined.

#### Jung et al. (2022, TVCG; 2021 preprint), "Communicating visualizations without visuals": [ar5iv](https://ar5iv.labs.arxiv.org/html/2108.03657), **full**
**Design standards it sets** (§6.1)
- Open with the chart type and a topic summary. For unusual charts, compare to a familiar one.
- Give the axes and their ranges. Tick steps are not needed.
- Describe trends as a snapshot, using data values rather than colours, and say over what range each trend holds.
- Mention the colour mapping only if it encodes categories.
- Layer the description: brief first, then a signal such as "details follow", then details.
- For complex charts, provide a sorted, captioned data table. State the sort order and how fields were calculated, use short column names, and say if the data are sampled.
- Use plain, objective language with no judgement words such as "only" or "very large".
- For SVG charts, add a fallback `img` with alt text because some screen readers ignore `<desc>`.

**Checks a skill could enforce**
- The alt text's first sentence names the chart type.
- Axes and ranges are present.
- No subjective adjectives (keep a word list).
- A table exists for any chart with more than a handful of values.

**Numbers worth keeping**
- 2,278 publications with 7,493 figures; 40% of figures had alt text (VIS/TVCG 0%, ASSETS 65%, CHI 51%).
- Mean alt text length 3.5 sentences.
- 22 participants (21 blind, 1 low vision).
- 11/22 found chart type helpful; 14/22 wanted trends.
- Most wanted 2–8 sentences.
- None of 30 sampled news charts had alt text.

#### Sharif, Chintalapati, Wobbrock & Reinecke (2021, ASSETS): [PDF](https://faculty.washington.edu/wobbrock/pubs/assets-21.01.pdf), **full**
**Design standards it sets**
- Make charts discoverable: alt text plus ARIA, so screen readers don't announce "blank", "frame" or "graphic" (Recommendation 1).
- Give a holistic summary first and a drill-down (table) second (Recommendation 2).
- Screen-reader users asked for tables and text summaries.

**Checks a skill could enforce**
- The exported HTML or SVG chart has an accessible name (`role="img"` plus `aria-label`, or alt), a summary, and an attached data table.

**Numbers worth keeping**
- Screen-reader users extracted information 61.48% less accurately and spent 210.96% more time (abstract).
- Questions answered correctly: 87% for non-screen-reader users, 34% for screen-reader users.
- By library, for screen-reader users: Google Charts (which appends a table) 73% correct, D3 17%, Chart.js 11%.
- Google Charts took about 2 minutes per chart, against 1.3 min for D3 and 1 min for Chart.js.
- Study sizes: 9 interviewees; 36 + 36 in the experiment; 27 sampled web charts.

#### Kim, Joyner, Riegelhuth & Kim (2021), accessible visualization survey: [PDF](https://pages.cs.wisc.edu/~yeaseulkim/assets/papers/2021_acc_survey_eurovis.pdf), **full** (skimmed for colour and low vision)
**Design standards it sets**
- Seven design dimensions:
  - Target users (blind, low vision, sighted).
  - Task (read, create).
  - Chart type.
  - Interaction.
  - Information granularity (existence, overview, detail).
  - Sensory modality.
  - Assistive technology.
- A preliminary four-stage model: (1) tell the user the chart exists, (2) give an overview, (3) give details. My extract cut off before the fourth stage.
- Low-vision readers use their residual vision, so magnification and contrast enhancement can beat non-visual aids (§6.1).

**Checks a skill could enforce**
- Charts stay legible when magnified (vector output, no rasterised text).
- Charts respect high-contrast or forced-colour modes where the medium allows (inference).

**Numbers worth keeping**
- 56 papers; only 1 each from VIS and EuroVis.
- Only about 15% of people with visual impairments are blind, citing WHO 2010 (§6.1).
- Colour-deficiency papers were excluded, so this survey adds no CVD data.

#### Cesal (2020, updated 2021), "Writing alt text for data visualization": [Nightingale](https://nightingaledvs.com/writing-alt-text-for-data-visualization/), **full**
**Design standards it sets**
- Alt text gives:
  - The chart type.
  - The type of data (axis labels help).
  - Why the chart is there, meaning what to notice.
- Keep it short, because screen readers read linearly.
- Put the data-source link in the surrounding text.
- For complex or unconventional charts, add a long description and link the raw data.

**Checks a skill could enforce**
- The alt text contains chart type, data type and the takeaway, and contains no URL.

**Numbers worth keeping**
- None.

#### He, Zhong, Isenberg & Isenberg (2023, IEEE VIS 2023), black-and-white textures (recent): [arXiv HTML](https://arxiv.org/html/2307.10089v3), **partial** (first ~100k characters, covering §1–§8)
**Design standards it sets**
- Textures are repeated primitives:
  - Geometric textures use lines, dots or grids.
  - Iconic textures use icons.
  - They vary in density, size, orientation, black or white background, and randomness (§3).
- Experts told categories apart mainly by background, density and size (geometric), or by orientation and icon style (iconic).
- Experts used thick outlines and white halos to separate pie slices (§4.3).
- Keep equal "ink density" across categories so no pattern dominates.
- Show icons whole and upright.
- Avoid vertical-line textures on bars, and patterns that shimmer or alias (§4.3).

**Checks a skill could enforce**
- If textures are used, every category's texture differs in at least one of background, density or orientation.
- Ink coverage is similar across categories.
- No vertical stripes inside vertical bars.

**Numbers worth keeping**
- Design study: 30 experts made 66 designs.
- Aesthetic study: 150 participants. Iconic textures caused less vibration than geometric ones in all chart types.
- Reading study: 150 participants, 86 analysed. Accuracy was above 85% in all conditions, and textures cost less than 3.6% accuracy and less than 255 ms against plain colour.
- All charts were labelled, which may have hidden texture benefits.

#### Print, greyscale and projector survival: from sources above
- Greyscale checks:
  - matplotlib: L*-monotonic maps print well; jet, hsv, turbo and Accent don't.
  - BIDS: uniform in black and white.
  - Crameri: readable in greyscale.
  - Tol: high-contrast and YlOrBr work in grey; diverging schemes don't.
  - Datawrapper: different lightnesses so categories survive black-and-white print.
- Kovesi recommends L* 10–95 because devices reproduce the extremes poorly.
- Colorgorical's L* 25–85 keeps colours visible on black or white.

### Inferences
- **Minimum accessible export for the skill**
  1. An accessible name or alt text in Cesal/Jung form: type, subject, axes and ranges, one or two numeric facts (L2) and the main trend (L3), neutral wording.
  2. A data table or downloadable data.
  3. Direct labels or redundant marks for every colour distinction.
  4. WCAG contrast checks (section 5).
  5. The colour and simulation checks from sections 1–3.
- **Sighted versus blind audiences:** sighted audiences like the takeaway (L4), as in Cesal's "reason for including". Lundgard's blind readers did not want it in the description. Put the takeaway in the title and caption, and keep the alt text factual.

### Gaps
- Not read: the Chartability EuroVis paper (evaluation results), and Lundgard's §7 onward and He et al.'s appendices.
- No source read gives projector-specific measurements.

---

## Synthesis: rules that recur, and where sources disagree

Counts include only sources read in this session (full, partial or abstract). "via" sources are not counted.

1. **Encode order with lightness. Lightness must be monotonic for sequential data and symmetric about a light neutral midpoint for diverging data.** 12 sources:
   - [Kovesi](https://arxiv.org/pdf/1509.03700), [matplotlib](https://matplotlib.org/stable/users/explain/colors/colormaps.html), [BIDS](https://bids.github.io/colormap/), [cividis](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0199239)
   - [Crameri](https://pmc.ncbi.nlm.nih.gov/articles/PMC7595127/), [Liu & Heer](https://idl.cs.washington.edu/files/2018-QuantitativeColor-CHI.pdf), [ColorBrewer](https://colorbrewer2.org/learnmore/schemes_full.html), [Moreland advice](https://www.kennethmoreland.com/color-advice/)
   - [Ware et al.](https://repository.library.noaa.gov/view/noaa/58953/noaa_58953_DS1.pdf), [Tol](https://sronpersonalpages.nl/~pault/), [Datawrapper](https://www.datawrapper.de/blog/colors-for-data-vis-style-guides/), [Schloss](http://robingutzen.com/publications/slides/2020-06-25_IT-Design-Talk_Color/images/2019-Schloss-Mapping_Color_to_Meaning_in_Colormap_Data_Visualizations.pdf)
   - Disagreement:
     - Kovesi says a lightness reversal at the diverging midpoint creates a flat spot and a false feature, and suggests linear-diverging maps such as blue–grey–yellow.
     - matplotlib and ColorBrewer endorse light-midpoint diverging maps.
     - Liu & Heer measured more errors across the midpoint.
2. **Avoid jet and the classic rainbow for ordered data.** 7 for:
   - [Kovesi](https://arxiv.org/pdf/1509.03700), [matplotlib](https://matplotlib.org/stable/users/explain/colors/colormaps.html), [BIDS](https://bids.github.io/colormap/), [cividis](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0199239), [Crameri](https://pmc.ncbi.nlm.nih.gov/articles/PMC7595127/), [Liu & Heer](https://idl.cs.washington.edu/files/2018-QuantitativeColor-CHI.pdf), [Tol](https://sronpersonalpages.nl/~pault/)

   3 qualify it:
   - [Reda & Szafir](https://par.nsf.gov/servlets/purl/10213649): rainbows were most accurate for graphical inference.
   - [Ware et al. 2023](https://repository.library.noaa.gov/view/noaa/58953/noaa_58953_DS1.pdf): rainbows work for key lookup, and redesigned rainbows like Turbo help.
   - [Quinan](https://vdl.sci.utah.edu/publications/2019_eurovis_implicit-discretization/): the bands are consistent across people but depend on the data.

   This is the main live disagreement. Both camps agree that classic RGB rainbows have uneven lightness and are hard for colour-blind readers.
3. **Check that colours survive greyscale and print.** 6:
   - [matplotlib](https://matplotlib.org/stable/users/explain/colors/colormaps.html), [BIDS](https://bids.github.io/colormap/), [Crameri](https://pmc.ncbi.nlm.nih.gov/articles/PMC7595127/), [Tol](https://sronpersonalpages.nl/~pault/), [Datawrapper](https://www.datawrapper.de/blog/colors-for-data-vis-style-guides/), [Kovesi](https://arxiv.org/pdf/1509.03700) (device lightness range).
4. **Design for colour-vision deficiency: no red/green of similar lightness; test with a simulator.** 10:
   - [matplotlib](https://matplotlib.org/stable/users/explain/colors/colormaps.html), [Crameri](https://pmc.ncbi.nlm.nih.gov/articles/PMC7595127/), [Okabe & Ito](https://jfly.uni-koeln.de/color/), [Tol](https://sronpersonalpages.nl/~pault/), [Datawrapper](https://www.datawrapper.de/blog/beautifulcolors/)
   - [cividis](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0199239), [BIDS](https://bids.github.io/colormap/), [R blog](https://developer.r-project.org/Blog/public/2019/11/21/a-new-palette-for-r/), [Chartability](https://chartability.github.io/POUR-CAF/), [DaltonLens](https://daltonlens.org/opensource-cvd-simulation/)
   - Disagreement: Tol says pure red and green can be told apart, and Ware et al. say milder CVD separates many rainbow hues. The blanket "never red and green" overstates it. The robust form is "never red and green at similar lightness".
5. **Keep the categorical count small.** 6, with different numbers:
   - [Healey](https://www.cs.ubc.ca/sites/default/files/tr/1996/TR-96-10_0.pdf): ≤ 7 for fast search.
   - [Tol](https://sronpersonalpages.nl/~pault/): ≤ 9.
   - [Chartability](https://chartability.github.io/POUR-CAF/): ≤ 5 categories.
   - [Datawrapper](https://www.datawrapper.de/blog/colors-for-data-vis-style-guides/): 3–10.
   - [Liu & Heer](https://idl.cs.washington.edu/files/2018-QuantitativeColor-CHI.pdf): 5–7 classes for single-hue binning.
   - [Colorgorical](http://gramaz.io/pdf/gramazio-2016-ccd.pdf): preference models break at 8.
   - Disagreement: only in the exact ceiling, which ranges from 5 to 10.
6. **Vary lightness, not just hue, between colours that must be told apart.** 8:
   - [Szafir 2018](https://par.nsf.gov/servlets/purl/10074616): L* differences detected most.
   - [Okabe & Ito](https://jfly.uni-koeln.de/color/), [Tol](https://sronpersonalpages.nl/~pault/), [Datawrapper ×2](https://www.datawrapper.de/blog/beautifulcolors/)
   - [Ware et al.](https://repository.library.noaa.gov/view/noaa/58953/noaa_58953_DS1.pdf), [Kovesi](https://arxiv.org/pdf/1509.03700), [WCAG 1.4.1](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html): a 3:1 lightness difference counts as a cue.
7. **Colour difference must scale with mark size; small marks need more.** 5:
   - [Szafir 2018](https://par.nsf.gov/servlets/purl/10074616), [Colorgorical](http://gramaz.io/pdf/gramazio-2016-ccd.pdf), [Kovesi](https://arxiv.org/pdf/1509.03700) (acuity below 0.5°), [Datawrapper](https://www.datawrapper.de/blog/colors-for-data-vis-style-guides/), [Okabe & Ito](https://jfly.uni-koeln.de/color/) (thicker lines, larger symbols).
   - [WCAG 1.4.11](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) adds an advisory about thin lines.
8. **Never use colour alone; add labels, shapes, dashes or textures.** 7:
   - [WCAG 1.4.1](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html), [WCAG 3 WD](https://www.w3.org/TR/wcag-3.0/), [CSS Color 4 §3.1](https://www.w3.org/TR/css-color-4/), [Okabe & Ito](https://jfly.uni-koeln.de/color/), [Chartability](https://chartability.github.io/POUR-CAF/), [He et al.](https://arxiv.org/html/2307.10089v3), [Jung](https://ar5iv.labs.arxiv.org/html/2108.03657) (refer to values, not colours).
9. **3:1 for graphical marks and 4.5:1 for text.** 4:
   - [WCAG 1.4.11](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html), [WCAG 1.4.3](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html), [Chartability](https://chartability.github.io/POUR-CAF/), [Datawrapper](https://www.datawrapper.de/blog/colors-for-data-vis-style-guides/)
   - Disagreement: Datawrapper argues that 3:1 doesn't fit data vis gradients, since only about half the lightness range is available. WCAG resolves this through labels, tables or the "essential" exception.
10. **Keep away from lightness extremes.** 5:
    - [Kovesi](https://arxiv.org/pdf/1509.03700): L* 10–95.
    - [Colorgorical](http://gramaz.io/pdf/gramazio-2016-ccd.pdf): L* 25–85.
    - [Liu & Heer](https://idl.cs.washington.edu/files/2018-QuantitativeColor-CHI.pdf): dark ends err on white.
    - [Moreland](https://www.kennethmoreland.com/color-advice/): trim dark ends for shading.
    - [Datawrapper](https://www.datawrapper.de/blog/beautifulcolors/): avoid too little or too much contrast with the background.
    - Tension: Moreland's 2D advice and matplotlib's maps use the full 0–100 range for flat images, and Datawrapper wants a wide lightness range.
11. **On light backgrounds, darker means more.** 4:
    - [Schloss](http://robingutzen.com/publications/slides/2020-06-25_IT-Design-Talk_Color/images/2019-Schloss-Mapping_Color_to_Meaning_in_Colormap_Data_Visualizations.pdf), [ColorBrewer](https://colorbrewer2.org/learnmore/schemes_full.html), [Ware et al.](https://repository.library.noaa.gov/view/noaa/58953/noaa_58953_DS1.pdf), [Liu & Heer](https://idl.cs.washington.edu/files/2018-QuantitativeColor-CHI.pdf) (implicit).
    - Disagreement: on dark backgrounds, opaque-is-more can flip the expectation (Schloss). [matplotlib](https://matplotlib.org/stable/users/explain/colors/colormaps.html) sequential maps increase in lightness through the map, so by default high values are light, which goes against dark-is-more on white. No source read resolves this for heatmaps on white; reversing the map (`viridis_r`) is the obvious fix.
12. **Give a text alternative and the data.** 7:
    - [WCAG 1.1.1](https://www.w3.org/WAI/WCAG22/Understanding/non-text-content.html), [Chartability](https://chartability.github.io/POUR-CAF/), [Jung](https://ar5iv.labs.arxiv.org/html/2108.03657), [Lundgard](https://vis.csail.mit.edu/pubs/vis-text-model/), [Sharif](https://faculty.washington.edu/wobbrock/pubs/assets-21.01.pdf), [Cesal](https://nightingaledvs.com/writing-alt-text-for-data-visualization/), [Kim](https://pages.cs.wisc.edu/~yeaseulkim/assets/papers/2021_acc_survey_eurovis.pdf).
    - Disagreement on content: Cesal puts the "reason for including" (the takeaway) in alt text. Lundgard's blind readers and Jung's participants wanted no editorialising.
    - Disagreement on length: guidelines say 1–2 sentences; Jung's participants wanted 2–8.
13. **Build and check in a perceptual colour space.** 9 sources, with different spaces:
    - CIELAB: [Kovesi](https://arxiv.org/pdf/1509.03700), [Szafir](https://par.nsf.gov/servlets/purl/10074616).
    - CIEDE2000: [Colorgorical](http://gramaz.io/pdf/gramazio-2016-ccd.pdf), [Tol](https://sronpersonalpages.nl/~pault/).
    - CAM02-UCS: [BIDS](https://bids.github.io/colormap/), [cividis](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0199239).
    - Oklab: [CSS Color 4](https://www.w3.org/TR/css-color-4/), [Ottosson](https://bottosson.github.io/posts/oklab/).
    - HCL/LCh: [R blog](https://developer.r-project.org/Blog/public/2019/11/21/a-new-palette-for-r/).
    - Caveat from [Liu & Heer](https://idl.cs.washington.edu/files/2018-QuantitativeColor-CHI.pdf): perceptual-distance models explained only about 11% of error variance, so model thresholds are guides, not guarantees.

**Other disagreements worth flagging**
- **World CVD totals:** about 200 million ([Machado page](https://www.inf.ufrgs.br/~oliveira/pubs_files/CVD_Simulation/CVD_Simulation.html)) against "more than 600 million", uncited ([cividis](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0199239)). Use per-population rates from [Birch](https://opg.optica.org/josaa/abstract.cfm?uri=josaa-29-3-313) instead.
- **Which simulator:** DaltonLens downgrades Machado for full dichromacy. cividis and colorspacious use Machado at severity 100 for exactly that.
- **Single-hue versus multi-hue for binned data:** Liu & Heer accept single-hue for 5–7 bins. Szafir shows 13 of 18 ColorBrewer 9-step ramps are not robust at small mark sizes.

---

## Not read

- **Harrower & Brewer (2003)**, *Cartographic Journal* 40:27–37, DOI 10.1179/000870403235002042. Paywalled; no free copy found. Only the ColorBrewer "learn more" page was read.
- **Moreland (2009)**, "Diverging color maps for scientific visualization", paper. The expanded PDF exceeded the 10 MB fetch limit. Only the author's colour-map and colour-advice pages were read.
- **Borland & Taylor (2007)**, IEEE CG&A 27(2):14–17. The course-hosted copy returned empty text. Known only via Ware et al. (2023).
- **Quinan et al. (2019)**: abstract only. The full PDF exceeded the fetch size limit.
- **Viridis SciPy 2015 talk** (video): not watched. The BIDS page and matplotlib docs were read instead.
- **Stone, Albers Szafir & Setlur (2014)**, engineering model of colour difference by size: Tableau Research page returned 403. Known via Szafir (2018) and Colorgorical.
- **Maureen Stone's Tableau 10 palette post (2016)**: every Tableau URL returned 403. Search snippets say it used a CIELAB a*b* plane plus L* tool, light–dark pairs for Tableau 20, and compensation for large areas. These are unverified and not used above.
- **Observable10 rationale** ("Crafting data colors", Observable blog): HTTP 429 on three attempts. Search snippets say the authors used Color Oracle, found cyan and pink too close, and checked light and dark backgrounds. Unverified.
- **Bang Wong (2011)**, "Points of view: Color blindness", *Nature Methods*: nature.com redirected to a login, so not read. Okabe–Ito hex values from that column are therefore not recorded.
- **Brettel, Viénot & Mollon (1997)** and **Viénot, Brettel & Mollon (1999)**: originals not read. Known via DaltonLens.
- **Machado, Oliveira & Fernandes (2009)** paper: only the project page was read.
- **Coblis** (color-blindness.com): own page not read. Known via DaltonLens.
- **Chartability EuroVis 2022 paper** (Elavsky, Bennett & Moritz): not read. The heuristics site was read in full.
- **APCA primary documentation** and any W3C decision record on APCA: not read. Only the WCAG 3 Working Draft (10 Sep 2026) was read.
- **Lisa Charlotte Muth's other Datawrapper colour posts** (colour-blindness parts 1–2; "Which color scale to use"): not read.
- **Recent 2024–2026 papers** on chart colour or accessibility beyond those listed: no dedicated search was run, so newer work may exist.

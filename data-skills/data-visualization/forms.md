# Forms

Find the contract's comparison below. Each entry names the form, the least data it needs, and the failure it invites.

Every form puts the values the reader compares side by side on one common scale. Readers judge position along a shared axis more accurately than any other encoding.

A table serves better when the reader needs exact values, or when the chart makes no claim. One number with its comparison is a sentence.

## Size or rank across categories

Use horizontal bars sorted by value, each labelled at its end. When the values sit far from zero and the claim is about the differences between them, use dots on a cropped axis instead.

- Needs at least 4 categories.
- **Watch for** a reference line hidden behind the value labels: readers see it as broken. Place the labels clear of the line.

## Change over time

Use one line per series, with the claim's series in colour and the rest in grey, each labelled at its right end. Past four lines, use small multiples.

- Needs 8 or more time points. With fewer, use bars or a table.
- **Watch for** a title number taken over a different period from the one the line shows, such as a full-year total beside a December-to-December line.

## Change between two points

Use a dumbbell or slope chart: one row per category, both ends labelled, sorted by the change.

- **Watch for** changes inside the noise drawn as if they were real. Draw the interval of each change, or say which changes clear it.

## Part of a whole

Use a sorted bar chart of shares, or one stacked bar. Use a pie only for a single whole, with at most four slices, starting at 12 o'clock.

- **Across time or groups:** draw one line per share, with the claim's shares in colour. 100% stacked bars work only with four or fewer segments, and the claim's segment sits on the baseline.
- **Watch for** comparisons between middle segments of a stack, which have no common baseline. Pies set side by side across years are the wrong form for change over time.

## Distribution

Show every point, as a strip or dot plot, while each group has a few hundred or fewer. Use box plots with the points for several larger groups, and a histogram for one large group. Sort the groups by median.

- Needs n printed for each group.
- **Watch for** bars of means. They hide skew and small groups, and the mean of skewed data is not a typical value. When values span more than two orders of magnitude, use a log axis and label it.

## Relationship between two measures

Use a scatter plot. Add a fitted line only when the claim is about the trend, and draw its interval.

- Needs 12 to 20 points or more. With fewer, label each point or use a table.
- **Watch for** overplotting past a few hundred points. Use transparency or binning.

## Correlations among many measures

Use a full matrix heatmap:
- rows and columns in the same order;
- related measures next to each other;
- a diverging map fixed at −1 to +1 and centred on zero;
- each value printed in its cell.

When the claim is about one measure, use a sorted bar chart of its correlations with the others instead.

- **Watch for** a lower triangle. It splits one measure's correlations between a row and a column, so a reader who checks that measure's row finds only some of them.

## Effects from an experiment or a model

Use one dot per variant or segment with its interval, a reference line at no effect, sorted by the effect. Give the primary metric one panel and each guardrail its own, with the guardrail's limit drawn.

- **Watch for** a relative lift that reads as percentage points. Label it relative and print the absolute rates beside it.
- **Watch for** a "win" colour on an effect whose interval crosses zero. That colour belongs only on an effect whose interval clears zero.

## Two measures in different units over time

Use one of three forms:
- the ratio the claim is about, plotted;
- both series indexed to 100 at a common start;
- two panels that share the time axis.

- **Watch for** two value scales on one plot. Their ranges can be set to make the lines cross anywhere.

## Agreement scales in a survey

Use diverging stacked bars, with disagreement left of zero and agreement right of it, sorted by net agreement. Put the neutral share in its own column at the side, so both sides start at zero.

- **Watch for** a neutral share split across zero. The axis then disagrees with the printed shares.

## Two categories crossed

Use a heatmap, such as day by hour, on a sequential map:
- a tick on every row and column, or on every second one when crowded;
- the measure, the unit and the period in the colour scale's title.

- **Watch for** a cell value whose basis the chart does not state. Say whether it is a total over the period or an average week.

## Many series

Use small multiples on shared scales, up to about 12 panels, sorted by the claim. In each panel, draw that panel's series in colour and the others in grey.

- **Watch for** a summary figure, such as a total in a tile, that outweighs the panels.

## Place

Use a map only when location is the comparison, shaded by rates rather than counts. Otherwise, show the regions as sorted bars.

# Style

These are the defaults for step 3. They remove the failures code can find, so the linter passes on its first run and the checks that remain are about meaning.

## Size and type

| | Document column | Slide |
| --- | --- | --- |
| Figure width | 6.5 in | 10 in, the content area |
| Smallest text: source, notes | 7 pt | 14 pt |
| Ticks, labels, annotations | 8 to 9 pt | 16 pt |
| Title | 11 to 12 pt | the slide title carries the claim |

- Make the height about 0.6 of the width, and taller for many rows.
- Use one typeface, set horizontally. Long category names go on the vertical axis of horizontal bars.

## Words

- **Title:** the contract's claim, in 15 words or fewer. Each number in it is also printed beside its mark, at the same rounding.
- **Subtitle:** the measure, unit, population, period and interval type. "Orders refunded within 30 days, % of orders by category, Q3 2025. Lines show 95% intervals."
- **Source line:** bottom left, in the smallest text. It gives the dataset, the period and any exclusion. "Source: orders and refunds tables, Jul to Sep 2025. 49 rows with impossible values removed."
- **One left edge:** the title, subtitle and source line all start at the figure's left edge. In matplotlib, fix them to the figure and lay the plot out in the space between, with `layout="constrained"`:

  ```python
  def frame(fig, title, subtitle, source, sizes=(11, 8, 7)):
      """Title, subtitle and source line on the figure's left edge; the plot is laid out between them.

      sizes: the title, subtitle and source in points. On a slide the slide's own title
      carries the claim, so pass title="" and sizes=(16, 16, 14).
      """
      pt = 1 / (72 * fig.get_figheight())  # one point, as a fraction of the figure height
      title_pt, sub_pt, source_pt = sizes

      def height(text, size):  # in points, at matplotlib's default line spacing
          return 1.4 * size * (text.count("\n") + 1) if text else 0

      sub_y = 1 - (6 + height(title, title_pt) + 4) * pt
      top = sub_y - (height(subtitle, sub_pt) + 8) * pt
      bottom = (6 + height(source, source_pt) + 6) * pt
      fig.get_layout_engine().set(rect=(0, bottom, 1, top - bottom))
      fig.text(0.01, 1 - 6 * pt, title, va="top", fontsize=title_pt, fontweight="bold", color="#222222")
      fig.text(0.01, sub_y, subtitle, va="top", fontsize=sub_pt, color="#595959")
      fig.text(0.01, 6 * pt, source, va="bottom", fontsize=source_pt, color="#595959")
  ```

  Text anchored to the figure inside a constrained layout, such as a subtitle annotated at a figure x, moves the plot on every draw; the linter reports it as `layout_unstable`.
- **Basis words,** so no number can be read two ways:
  - A difference between two percentages is in **percentage points**, and a relative change says **relative**: "+0.7 points (4.19% → 4.92%), +17.6% relative".
  - Say **median** or **mean**, also inside multiples: "the median Enterprise order is 12× SMB's".
  - Say **total over** a period, or **average per** week, day or hour.
  - Name the denominator: "per $1M of revenue", "per 1,000 sessions".
- **Rounding:** two or three significant figures. Format each number once in the script, so the title, labels and text agree.
- **Labels on the marks:**
  - Put them at line ends and bar ends, in the series colour (its text version below).
  - Use a legend only where labels cannot reach, such as a colour scale or a dense scatter, and order it like the marks.
- **Ticks:** write dates in words, "Jan 2025". Put a tick on every category, or on every second one when crowded. Label every period of a time series.
- **Annotations:** only on the marks the claim names, at most four, each a short phrase.

## Emphasis and colour

Grey first: draw every mark in the context grey, then colour the marks in the contract's emphasis field, in this order.

| | Mark | Text in that colour | OKLCH of the mark |
| --- | --- | --- | --- |
| Context | #8C8C8C | — | oklch(0.64 0 0) |
| 1st | #4477AA blue | #4477AA | oklch(0.56 0.097 250) |
| 2nd | #EE6677 red | #CB465A | oklch(0.68 0.168 15) |
| 3rd | #228833 green | #228833 | oklch(0.55 0.153 146) |
| 4th | #AA3377 purple | #AA3377 | oklch(0.52 0.169 349) |
| 5th | #CCBB44 yellow | #83760E | oklch(0.78 0.138 101) |
| 6th | #66CCEE cyan | #067E9D | oklch(0.80 0.106 222) |

- **Where it comes from:** this is Paul Tol's bright scheme, reordered so the first four marks reach 3:1 against white.
- **Colour blindness:** every prefix stays at least 8.3 apart (OKLab ×100) under red-green colour-blindness simulation.
- **Text versions:** each is the same hue darkened in OKLCH, lowering L only, until text reaches 4.5:1 on white. Adjust any other colour the same way.

Rules for using it:
- **How many:** one named series gets one colour, and a contrast between two named things gets two. Past four, use small multiples or a table. In the palette audit behind this skill, no palette kept more than six colours apart for colour-blind readers.
- **Text:** use #222222 for the title and labels, and #595959 for the subtitle, source and ticks. Text lighter than #767676 falls below 4.5:1 on white.
- **Text on a coloured fill:** pure black or white, whichever contrasts more with that fill. Soft blacks and greys fall below 4.5:1 on mid-tone fills.
- **Gridlines:** 1 px #D9D9D9 on the value axis only, and the zero line at 1.5 px #B3B3B3, on a plain white background with no frame.
- **Colour scales:**
  - viridis or cividis for values in one direction;
  - a diverging map, RdBu or coolwarm, for signed values, centred on the meaningful midpoint (zero, or the target);
  - correlations fixed at −1 to +1.

  Lightness rises steadily along a good scale. Rainbow maps such as jet, turbo and hsv change direction, which invents bands and loses colour-blind readers.

## Axes and order

- **Bars and areas** start at zero, unbroken. When values sit far from zero, switch to dots rather than cropping the bars.
- **Cropped axes:** a line or dot axis may crop when the claim is about change. Keep a gap of a quarter to a third of the axis height below the lowest value.
- **Log axes:**
  - Use one only for values that span more than two orders of magnitude, or for a claim about growth rates. Label it "log scale".
  - General readers often misread log axes, so for them prefer small multiples or an index.
- **Consistency:** panels that are compared share their scales. A category keeps one colour, and one place in the order, across every chart in a document.
- **Order:** sort categories by value, unless they have a natural order: time, weekdays, months, scale points, age bands.
- **Gaps:** a missing period shows as a gap, with a note.

## Uncertainty

- **Inferences:** when the claim comes from a sample, an experiment or a model, draw the interval on the marks the claim rests on. Name its type in the subtitle, and print n for each group.
- **Individual outcomes:** when the claim is about them, such as what a typical order is worth, show the spread (the points, or quantiles) beside the interval of the mean.
- **Placement:** draw the interval the claim depends on on the chart. A footnote is for detail the claim does not depend on.

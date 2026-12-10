# Chart review: review-1

Each chart is judged only from the image. Problems are listed most serious first.

## chart-01.png

**Takeaway:** Social's share of revenue grew every year from 2022 to 2025 while Paid search's shrank; Direct, Email and Affiliates stayed roughly flat.

**Problems:**
1. **Wrong chart form for change over time.** Four separate pies make the reader compare slice angles across circles to see a trend. The real story (Social up, Paid search down) is faint, and because each slice's position depends on the slices before it, even the flat channels look like they move. A line or slope chart of share per channel (or a 100% stacked bar per year) would show the shift at a glance.
2. **No values anywhere.** No slice carries a percentage, so the reader can't tell how big the shift is (for example, whether Social went from about 6% to about 19%).
3. **Title names the topic, not the finding.** "Revenue mix by channel" makes the reader work out the point; a report or slide headline should say what changed.
4. **Legend is far from the marks and colors are hard to separate.** Five colors must be looked up in a legend at the bottom. Paid search (red) and Email (green) sit next to each other in every pie, which red-green colorblind readers can't tell apart.
5. **Wasted space.** The pies are small, and roughly half the canvas is empty bands above and below them.
6. **Shares only.** The chart can't say whether Social grew in absolute revenue or just in share; if total revenue changed, readers may draw the wrong conclusion.
7. **Default matplotlib palette.** It looks unfinished next to designed slides.

**Verdict:** redo

## chart-02.png

**Takeaway:** The new pricing is the only statement more customers reject than accept (59% disagree that it is easy to understand), while delivery, recommendation and the app all get about 70% agreement.

**Problems:**
1. **Most value labels have very low contrast.** The white numbers on the light peach "Disagree" and light blue "Agree" segments (8%, 41%, 43%, 45%, 34%, 15% and so on) are roughly 2:1 contrast, which washes out on a projector or in print. These are the main numbers the reader needs. Use dark text on the light segments.
2. **The axis disagrees with the labels.** The neutral segment straddles zero, so bar ends include half the neutral share. The pricing bar reaches about 69% on the axis, but only 59% (25% + 34%) disagree. A reader reading the axis rather than the labels will overstate disagreement. Either drop the axis and rely on labels, or put neutral in its own column to the side.
3. **Some segments are unlabeled.** The neutral share is never given, though it ranges from about 16% to almost 30% ("I trust the product recommendations"). The Strongly disagree slivers in the top three rows also have no labels, so total disagreement can't be read for those rows. Net or total agree/disagree figures at the bar ends would fix both.
4. **The headline wording is slightly loose.** "Pricing" isn't a statement. "Most customers say the new pricing is hard to understand" is more exact.
5. **Minor: the "7%" in the pricing row's Strongly agree segment** fills the segment edge to edge and looks cramped.

**Verdict:** fix first

## chart-03.png

**Takeaway:** Southeast Asia was flat at about 70k weekly active users through 2024, then climbed steadily through 2025 to about 210k, passing every region except the two largest.

**Problems:**
1. **All text is far too small for the canvas.** The title, subtitle, tick labels, line labels and source look like default 10-point text on a very large figure. Shrunk into a report column or slide, they become unreadable, while the plot area takes most of the space.
2. **Most lines can't be identified.** Of seven lines, only North America and Southeast Asia are named. The second-largest region (about 340k) has no label at all. The lone "Other regions" label floats between the two lowest lines, so it reads as naming one line rather than all the gray ones. The reader can't tell which regions Southeast Asia overtook.
3. **The headline number isn't on the chart.** "Tripled" can only be checked by reading the axis (about 72k in January 2025 to about 211k at the last point, closer to 2.9x). Start and end values on the blue line would back the claim; "nearly tripled" would be safer.
4. **Minor: the x-axis runs past the data.** It extends to early 2026 with a "Jan 2026" tick that has no data, which makes the series look cut off; the extra room is only there to hold the labels.

**Verdict:** fix first

## chart-04.png

**Takeaway:** Weekday orders spike at 12:00 to 14:00 (about 300 an hour), Saturday has no lunch peak, and Sunday 19:00 to 21:00 is the busiest time of the week (over 400 an hour).

**Problems:**
1. **Days are in alphabetical order** (Fri, Mon, Sat, Sun, Thu, Tue, Wed). The weekdays are split up and the weekend lands in the middle, so the "weekdays versus weekend" pattern in the title is much harder to see. Use Mon to Sun, top to bottom.
2. **"One typical week" is ambiguous.** If this is one actual week rather than an average over many weeks, the Sunday-evening spike could be a one-off (a promotion or event), and the headline generalizes from a single observation. Say what the data covers ("average of N weeks") or temper the headline.
3. **Peak values must be read off the color bar.** The two cells the headline is about have no numbers, so the reader can only guess "about 400" versus "about 300". Annotating the peak cells (or adding a small marginal total by day and hour) would make the comparison concrete.
4. **Minor: hour columns aren't spelled out.** The 3-hourly tick labels sit at cell centers, which is fine, but the reader has to count cells to see that the lunch peak covers 12:00 and 13:00.

**Verdict:** fix first

## chart-05.png

**Takeaway:** Customers with more support tickets tend to have lower NPS (r = -0.56) and higher churn risk (r = 0.63); tenure, spend and sessions are positively related; discount rate is unrelated to everything.

**Problems:**
1. **The row labeled "Support tickets" seems to contradict the headline.** A reader who checks the headline goes to that row and finds 0.01, 0.01, -0.03, 0.00. The two values that support the claim (0.63 and -0.56) are in the Support tickets column further down, under a slanted label. Outline those two cells, or reorder the variables so all of Support tickets' correlations sit in one row.
2. **28 cells for a two-number story.** In a slide, the headline numbers are lost among many near-zero cells (the whole Discount rate row is about 0). For a deck, a short sorted bar of "correlation with support tickets" would land faster; keep the full matrix for the report appendix.
3. **"Churn risk" is undefined.** If it is a model score that uses ticket count as an input, the 0.63 is partly built in rather than discovered. A footnote should say what it is.
4. **Minor: column labels are rotated 30 degrees** and crowd each other ("Monthly spend" and "Sessions / week"). The matrix also sits off to the right, leaving a large empty block at the top left.
5. **Minor: red reads as "bad"** to many readers, but here it only means positive correlation (for example, tenure and spend at 0.71).

**Verdict:** fix first

## chart-06.png

**Takeaway:** NPS rose 3 to 6 points in eight segments from 2024 to 2025, but fell sharply in Enterprise EMEA (39 to 27) and Public sector (33 to 24).

**Problems:**
1. **The changes are shown without any sense of sampling error, and most are probably within it.** At 180 to 900 respondents per segment-year, a year-over-year NPS change carries a 95% margin of roughly ±7 points (n = 900) to ±15 points (n = 180). So the +3 to +6 "rises" are not individually distinguishable from noise, and even the -9 could be noise if Public sector is one of the small segments. The headline counts them as real. Show n per segment (or interval bars), and phrase the claim around the two drops and the overall pattern rather than "rose in 8 of 10".
2. **Which segments are small isn't shown.** The subtitle gives only the 180 to 900 range, so the reader can't judge which changes to trust. Putting n next to each label is cheap and fixes this.
3. **Minor: "Public sector" breaks the naming pattern.** Every other row is tier plus region. It's unclear whether Public sector is global or which region it covers.
4. **Minor: the legend floats inside the plot** next to the bottom rows. The colored change labels already carry the up/down meaning; a direct "2024" and "2025" label on the top row would let the legend go.

**Verdict:** fix first

## chart-07.png

**Takeaway:** Southeast Asia's weekly active users climbed from about 70k to about 210k during 2025 and passed South Asia (about 190k) in the autumn.

**Problems:**
1. **The two lines the chart is about are red and green.** That is the pair red-green colorblind readers (about 1 in 12 men) can't separate. They also braid together from September to November, exactly where the crossover happens. Use a colorblind-safe pair (for example blue and orange) and direct labels.
2. **The legend collides with data.** The legend sits on top of the highest gray line, which runs straight through the "Southeast Asia" and "South Asia" entries. The lines end with empty space to their right, so label them there and drop the legend.
3. **The crossover isn't marked.** "Overtook in 2025" leaves the reader to find where on a tangled stretch the lines cross (around October 2025). A small annotation or end-of-line values (about 210k against about 190k) would settle it.
4. **Minor: gray lines are unnamed.** The two largest regions (about 390k and 340k) are unnamed; fine as context, but readers will ask.
5. **Minor: date ticks** like "2024-01" read as machine output; "Jan 2024" is friendlier for a deck.

**Verdict:** fix first

## chart-08.png

**Takeaway:** None is stated. A careful reader can dig out that support tickets correlate with churn risk (0.63) and lower NPS (-0.56), and that tenure, spend and sessions move together.

**Problems:**
1. **The color scale is off-center and distorts strength.** The color bar runs from about -0.57 to 1.0, so its neutral gray sits near +0.2 instead of 0. Zero correlations (0.00, 0.01) are painted light blue and look weakly negative. The -0.56 and -0.58 cells get the darkest blue on the scale, while +0.63 gets only a pale salmon, so a negative correlation looks far stronger than a slightly larger positive one. The scale must be symmetric (-1 to 1) with white at 0.
2. **The strongest color goes to the meaningless cells.** The 1.00 self-correlations on the diagonal are the boldest marks on the chart. Every other value also appears twice (the upper triangle repeats the lower), doubling the clutter.
3. **Column labels are cut off.** The rotated x labels run off the bottom of the canvas ("onthly_spend_usd", "essions_per_week", "ages_per_session", "pport_tickets_90d") and collide with the source line.
4. **No message, no context.** "Correlation matrix / Customer metrics" says nothing about what to notice, and there is no sample size or correlation type.
5. **Raw variable names.** Names like snake_case "support_tickets_90d" and "churn_risk_score" read as code output, not a finished chart.
6. **Low-contrast numbers.** Black numbers on the dark red and dark blue cells (1.00, -0.51, -0.56, -0.58) are hard to read.
7. **Minor: wasted space.** The matrix is pushed right, leaving the left third of the canvas empty.

**Verdict:** redo

## chart-09.png

**Takeaway:** The average Enterprise order is about $2,200, roughly 15 times SMB (about $150) and 50 times Consumer (about $45).

**Problems:**
1. **No values on the bars.** The headline says "far larger" but the chart never says how much. The Consumer and SMB bars are a few pixels tall, so their values (and their own roughly 3x gap) can't be read at all. Label each bar.
2. **The mean may not represent a typical order.** Order values are usually heavily right-skewed, and the wide Enterprise error bar (about ±$375, 17% of the mean) suggests either a few very large orders or a small sample. A handful of big deals could be driving "Enterprise orders are far larger". Show the median alongside the mean, or the distribution, and give n per segment.
3. **Error bars are standard errors.** Many readers read error bars as 95% intervals, and these are about half that width. It is disclosed in the subtitle and doesn't change the conclusion here, but it is the less useful choice.
4. **Minor: most of the canvas is empty.** The three wide bars take little space, and two of them are nearly invisible.

**Verdict:** fix first

## chart-10.png

**Takeaway:** None is stated. North America leads at about 400k and Western Europe is second at about 340k; the notable change (Southeast Asia tripling in 2025 and passing South Asia) is easy to miss.

**Problems:**
1. **No message and no emphasis.** "Weekly active users by region" is a topic, and all seven lines get equal weight in seven default colors. The one real story, Southeast Asia (brown) climbing from about 70k to about 210k, has to be found by the reader.
2. **The legend covers data.** The legend box sits inside the plot over the first half of 2024, and the Western Europe and South Asia lines show only faintly through it.
3. **Lines are hard to match to names.** Seven default tab10 colors, matched through a legend in alphabetical order that doesn't follow the vertical order of the lines. Pink against purple and red against brown are close, and red against green fails for colorblind readers. The lines end at the right edge with no labels.
4. **Text collides at the bottom.** The x-axis year label "2024" runs into the "Source:" line.
5. **The y-axis starts at about 45k, not 0.** For level comparisons between regions, this makes Middle East & Africa (about 60k to 80k) look like a small fraction of North America when it is roughly a sixth to a fifth.
6. **Minor: the legend title is the raw column name** "region", in lowercase.

**Verdict:** redo

## chart-11.png

**Takeaway (as drawn):** Support tickets rise and fall with revenue. The chart doesn't actually support this: tickets grew about twice as fast as revenue.

**Problems:**
1. **The dual axes manufacture the "tracking".** Both axes are cropped and scaled so the two lines start at the same point in January 2023 and end at the same point in December 2025. With that freedom, almost any two rising series look matched. Read off the axes, revenue went from $6.0M to $10.0M (+67%), while tickets went from about 2,500 to about 5,870 (+135%). Tickets per $1M of revenue rose about 40%, so tickets are outgrowing revenue, which is close to the opposite of the headline.
2. **The chart's own lines contradict "closely".** From January to September 2025 the lines separate widely. Revenue jumps to about $9.6M and then falls, while tickets keep rising steadily.
3. **Shared trend isn't a relationship.** Two series that both grow over three years will always look related. If the point is that ticket load scales with the business, plot tickets per $1M of revenue (one line, one axis). Or index both series to 100 at January 2023 on a single axis, which would show the gap honestly.
4. **Minor: right-axis numbers are gray.** Only the axis titles are colored, so the reader has to keep checking which scale belongs to which line.
5. **Minor: ISO date ticks** ("2023-01") and a "2026-01" tick past the data.

**Verdict:** redo

## chart-12.png

**Takeaway:** Among categories with plenty of orders, Women's Apparel & Footwear has the highest refund rate (8.9%), well above everything else; Smart Home's 13.9% rests on only 180 orders.

**Problems:**
1. **The framing may make readers discount Smart Home too much.** The headline and subtitle steer attention away from Smart Home as unreliable. But its whole 95% interval (about 9.6% to 19.7%) sits above Women's Apparel's (about 8.4% to 9.5%). What is uncertain is how much higher Smart Home's rate is, not whether it is the highest. One clause ("still likely the highest, but small") would prevent the wrong reading.
2. **The subtitle's interval doesn't match the drawn one.** The subtitle says "10% to 19%", but the bar runs to about 19.7%; "10% to 20%" would match.
3. **Minor: two things are left unexplained.** "Large categories" is never defined, and the hollow marker that sets Smart Home apart has no key. Order counts appear only for Smart Home, so the reader can't see how much bigger the other categories are.
4. **Minor: the longest category label is flush with the left edge.** "Smart Home Devices & Accessories" touches the edge of the canvas, out of line with the title margin.

**Verdict:** ship

## chart-13.png

**Takeaway:** The new pricing is the only statement more customers reject than accept (59% disagree that it is easy to understand), while delivery, recommendation and the app all get about 70% agreement.

**Problems:** (Same data and layout as chart-02, but the light segments now carry dark text, which fixes chart-02's main problem. What remains is minor.)
1. **The axis still slightly overstates both sides.** The neutral segment straddles zero, so the pricing bar reaches about 69% on the axis while 59% actually disagree. The segment labels give the right numbers, so few readers will be misled, but dropping the axis ticks or moving neutral to the side would remove the trap.
2. **Neutral shares and the small Strongly disagree slivers in the top three rows have no labels.** Total disagreement can't be read for those rows, and the neutral share (about 16% to 30%) is invisible.
3. **Minor: loose headline wording.** "Pricing" isn't a statement; "Most customers say the new pricing is hard to understand" is more exact.
4. **Minor: the "7%" in the pricing row's Strongly agree segment** fills the segment edge to edge.

**Verdict:** ship

## chart-14.png

**Takeaway:** The median order is $37 for Consumer, $99 for SMB and about $1,200 for Enterprise, though Enterprise rests on only 40 orders spread from about $150 to $10,000.

**Problems:**
1. **The Enterprise figure is falsely precise.** The headline gives "$1,232" to the dollar for a median of 40 orders that spread across almost two orders of magnitude. Another sample could easily move it by several hundred dollars. "About $1,200" is honest, and the subtitle's caveat then reads as intended.
2. **The log scale shrinks the gap visually.** It is labeled and is the right choice for this spread, but non-technical slide audiences tend to read the Enterprise median as only "a bit further right", not 33 times Consumer. The headline numbers carry the message, so keep them prominent.
3. **Minor: dots are drawn differently by group.** Enterprise dots are larger and fully opaque, while Consumer and SMB dots are small and faint. This helps the 40 points show, but it makes the smallest group look visually heaviest. A note, or the same style with lighter jitter, would avoid the mismatch.

**Verdict:** ship

## chart-15.png

**Takeaway:** Support tickets per $1M of revenue held flat at about 411 through 2023 and 2024, then climbed steadily through 2025 to 587, about 40% higher.

**Problems:** None that matter. Small polish points:
1. **Minor: the ratio hides its cause.** A rising ratio can come from more tickets or from less revenue. The subtitle asserts "tickets are outpacing revenue", which the ratio is consistent with either way. If the cause matters for the decision, a one-line note on ticket and revenue growth would answer the obvious follow-up question.
2. **Minor: date ticks.** ISO-style ticks ("2023-01") and a "2026-01" tick past the end of the data look like default output; "Jan 2023" style reads better in a deck.

**Verdict:** ship

## chart-16.png

**Takeaway:** Weekday orders spike at 12:00 to 14:00 (about 270 to 300 an hour), Saturday has no lunch peak, and Sunday 19:00 to 21:00 is the busiest time of the week (over 400 an hour).

**Problems:**
1. **The rainbow (jet) colormap misstates the data.** Brightness doesn't rise with value. The weekday lunch cells (about 280 to 300) are bright yellow, the most eye-catching color on the chart. The true peak (Sunday 20:00, about 430) is dark maroon, which reads as less intense. The hue jumps (blue to cyan to yellow) also create sharp-looking boundaries that aren't in the data. In grayscale print and for colorblind readers, the lowest (navy) and highest (maroon) values look nearly the same. Use a single-hue sequential scale, light for low and dark for high.
2. **Empty hours get the most ink.** The overnight cells near zero are solid dark navy, so the heaviest blocks on the page are the hours when nothing happens.
3. **"One typical week" is ambiguous.** If this is one actual week rather than an average, the Sunday spike could be a one-off, and the headline generalizes from it.
4. **Minor: the peak cells the headline describes have no numbers.** The reader has to estimate them from the color bar.

**Verdict:** fix first

## chart-17.png

**Takeaway (as drawn):** Saved cards (B) and the urgency banner (C) convert dramatically better than control. In fact the lifts are about +0.74 and +0.55 percentage points on a 4.2% base, and one-page checkout (A) is flat.

**Problems:**
1. **The bars start at 4.0%, which inflates the differences about fivefold.** B's bar is about five times as tall as Control's, but its rate is only about 18% higher (about 4.93% against 4.19%). Bar length is the whole message of a bar chart, so a truncated baseline misleads by construction. Either start at zero, or switch to dots or a "lift versus control" chart where a non-zero axis is legitimate.
2. **No uncertainty and no sample sizes for an experiment.** Without confidence intervals or n per arm, the reader can't tell whether A's +0.06 points is noise (almost certainly), or whether B really beats C. Experiment readouts need intervals on the lift.
3. **No values.** The rates must be estimated against gridlines in tenths of a percent.
4. **The title is a topic, not a result.** "Conversion by variant" doesn't say which variant won or by how much.

**Verdict:** redo

## chart-18.png

**Takeaway:** Smart Home Devices (about 14%) and Women's Apparel (about 9%) have the highest refund rates; most other categories are between 2% and 7%.

**Problems:**
1. **Bars are in no order.** The sequence is neither by value nor alphabetical, so ranking the 14 categories means scanning every bar back and forth. Sort by refund rate, highest at top.
2. **Fourteen colors that mean nothing, and suggest things that aren't true.** The paired light and dark shades of the default 20-color palette hint at groupings that don't exist: Pet Supplies (dark green) and Men's Apparel (light green) look related, as do Women's Apparel (red) and Grocery (salmon). Women's Apparel in alarm red looks deliberately flagged while Smart Home, the top bar, is purple. Use one neutral color and highlight only the categories the title names.
3. **No order counts or uncertainty.** A refund rate from a small category can top a list by chance. Without the number of orders per category, the reader can't tell whether the 14% is a solid finding.
4. **No values on bars.** The headline numbers must be estimated from gridlines.
5. **Minor: the longest label is flush with the left edge.** "Smart Home Devices & Accessories" touches the edge of the canvas.

**Verdict:** fix first

## chart-19.png

**Takeaway (from the data):** NPS rose 3 to 6 points in eight segments but fell sharply in Enterprise EMEA (39 to 27) and Public sector (33 to 24). The headline says the opposite of the second half.

**Problems:**
1. **The headline is false.** "NPS improved across every customer segment in 2025" is contradicted by the chart itself. Two segments fell 9 and 12 points, drawn in red at the bottom, and they are the biggest moves on the chart. Anyone who reads only the title (most slide audiences) leaves with the wrong conclusion. This alone blocks shipping.
2. **No sense of sampling error.** At 180 to 900 respondents per segment-year, a year-over-year NPS change has a 95% margin of roughly ±7 to ±15 points. So the +3 to +6 rises are not individually distinguishable from noise, and an "improved everywhere" claim is doubly unsupported. Show n per segment, or intervals.
3. **Minor: "Public sector" breaks the tier-plus-region naming.** It's unclear whether it is global.
4. **Minor: the legend floats inside the plot.** The colored change labels already carry up and down.

**Verdict:** fix first

## chart-20.png

**Takeaway:** Refund rates range from under 2% to about 14%, but the reader can't tell which category is which, so the chart says almost nothing.

**Problems:**
1. **The category labels are an unreadable smear.** All 14 long category names are written horizontally under narrow columns and overprint each other into one illegible line. The last one runs off the right edge ("...Home Dec"). No bar can be identified, which defeats the chart.
2. **Wrong orientation for long labels.** Fourteen multi-word category names need horizontal bars, where each label gets its own line.
3. **Bars are unsorted.** Even with readable labels, the reader would have to hunt for the highest and lowest.
4. **The title is vague.** "Differ widely" says nothing about which categories are high or low; the chart should name them.
5. **No values or order counts.** The rates can't be read precisely, and small categories can't be told from large ones.

**Verdict:** redo

## chart-21.png

**Takeaway:** Smart Home Devices (about 14%) and Women's Apparel (about 9%) have the highest refund rates; Grocery and Health & Household are lowest at about 2%.

**Problems:**
1. **The bars don't start at zero.** The axis begins at about 1.2% with no 0% tick, so the cut is easy to miss. That shrinks the low categories to stubs. Health & Household (1.6%) looks about one-thirtieth of Smart Home (13.9%) when it is about one-ninth, and Women's Apparel looks about 19 times Health & Household when it is about 5.6 times. Bar length is the encoding, so the axis must start at 0.
2. **No values on bars.** The rates in the headline must be estimated from gridlines.
3. **No order counts or uncertainty.** A small category can top a refund-rate ranking by chance, and the chart gives no way to tell whether the 14% rests on many orders or few.
4. **Minor: the longest label is flush with the left edge.** "Smart Home Devices & Accessories" touches the edge of the canvas, and the subtitle only repeats the axis title.

**Verdict:** fix first

## chart-22.png

**Takeaway:** Weekday orders spike at 12:00 to 14:00 (about 300 an hour), Saturday has no lunch peak, and Sunday 19:00 to 21:00 is the busiest time of the week (over 400 an hour).

**Problems:** None that matter. Days run Monday to Sunday, and the light-to-dark single-hue scale puts the eye on the real peaks. Small points:
1. **Minor: "one typical week" is ambiguous.** Say whether it is an average over many weeks or one chosen week. If it is a single week, the Sunday-evening peak could be a one-off.
2. **Minor: the two peaks in the headline are unlabeled.** Writing the values (about 300 and about 430) in or beside those cells would save a trip to the color bar.

**Verdict:** ship

## chart-23.png

**Takeaway:** From 2022 to 2025, Social's share of revenue climbed steadily from 5% to 22% and overtook Paid search (33% down to 18%) in 2025, while Direct, Email and Affiliates barely moved.

**Problems:** None that matter. Small points:
1. **Minor: share is not revenue.** "Paid search fell to 18%" is about share. If total revenue grew, Paid search revenue may not have fallen at all. A deck audience can easily hear "fell" as lost revenue, so add a total-revenue line or a note if that distinction matters to the decision.
2. **Minor: unused space and no crossover mark.** The x-axis runs well past the last quarter to hold the end labels, which leaves an empty strip, and the crossover point is not marked (it is easy to see anyway).

**Verdict:** ship

## chart-24.png

**Takeaway:** Southeast Asia was flat at about 70k weekly active users through 2024, then climbed steadily through 2025 to about 210k and passed every region except the two largest; North America is still largest but flat.

**Problems:** (Same chart as chart-03, now with text at a readable size, which fixes chart-03's main problem. What remains is minor.)
1. **The gray lines are only partly identified.** The second-largest region (about 340k, the line that jumps in January 2025) has no name, and readers will ask what it is. The lone "Other regions" label sits between the two lowest lines, so it can be read as naming one series (or an aggregate "rest of world") rather than all the unnamed gray lines. Name the 340k line, and either name the rest lightly or say "other regions in gray" in the subtitle.
2. **"Tripled" is a round-up, and the numbers aren't on the line.** The line goes from about 72k in January 2025 to about 211k at the last point, closer to 2.9x. Adding start and end values to the blue line would let the reader check the claim; "nearly tripled" is safer.
3. **Minor: edges and empty axis.** The "Southeast Asia" label runs to within a few pixels of the right edge of the canvas. The x-axis also extends past the data with an empty "Jan 2026" tick.

**Verdict:** ship

## chart-25.png

**Takeaway:** Saved cards (B) lifted conversion by about 0.7 points (4.19% to about 4.9%) with no change in refunds. The urgency banner (C) also lifted conversion but raised refund requests by 0.5 points, and one-page checkout (A) did nothing measurable.

**Problems:** None that matter. The interval widths fit about 48,000 users per arm, gray against color cleanly separates "no detectable effect" from real ones, and the guardrail panel stops C from looking like a win. Small points:
1. **Minor: the refund denominator is unstated.** "Refund requests, control 1.45%" doesn't say whether that is per user or per order, which changes how alarming C's +0.51 is.
2. **Minor: the shared points scale invites a false trade-off.** On the same axis, C's +0.55 in conversion and +0.51 in refunds look like a wash, but relative to their bases they are about +13% and about +35%. A relative-change label beside each point would make that clear.
3. **Minor: rows are spread far apart.** The three rows are spaced across a tall panel, so most of each panel is empty.

**Verdict:** ship

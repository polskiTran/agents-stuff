# Linter on the controlled set

| chart | planted defect | code should find | linter fails and warns | verdict |
|---|---|---|---|---|
| G01 | - | - | - | clean, no flags |
| D01 | bar_baseline | bar_baseline | bar_baseline | caught |
| D02 | text_overlap | text_overlap | bar_order, text_clipped, text_overlap | caught |
| D03 | unsorted_decorative_colour | bar_order | bar_order, cvd_collapse, too_many_colours | caught |
| G02 | - | - | - | clean, no flags |
| D15 | small_text | small_text | small_text | caught |
| D04 | default_spaghetti | cvd_collapse, legend_order | cvd_collapse, legend_covers_data, legend_order, text_on_line | caught |
| D05 | cvd_red_green | cvd_collapse | cvd_collapse, legend_covers_data, text_on_line | caught |
| G03 | - | - | - | clean, no flags |
| D11 | bar_of_means | - | - | not caught (needs a reader) |
| G04 | - | - | - | clean, no flags |
| D12 | bar_baseline_no_uncertainty | bar_baseline | bar_baseline | caught |
| G05 | - | - | - | clean, no flags |
| D13 | pies_across_time | - | - | not caught (needs a reader) |
| G06 | - | - | - | clean, no flags |
| D06 | dual_axis | dual_axis | dual_axis | caught |
| G07 | - | - | - | clean, no flags |
| D07 | title_contradicts_data | - | - | not caught (needs a reader) |
| G08 | - | - | - | clean, no flags |
| D14 | low_contrast_labels | text_contrast | text_contrast | caught |
| G09 | - | - | - | clean, no flags |
| D08 | rainbow_colormap | colormap_rainbow | colormap_rainbow | caught |
| D09 | alphabetical_days | - | ordinal_order | caught by calendar-order check |
| G10 | - | - | rotated_labels, text_contrast | clean, flagged: rotated_labels, text_contrast |
| D10 | uncentred_diverging_map | colormap_not_centred | colormap_not_centred, rotated_labels, small_text, text_clipped, text_contrast | caught |

Planted defects the linter was built to find: 11 caught, 0 missed. Clean charts with any fail or warn: 1 of 10.

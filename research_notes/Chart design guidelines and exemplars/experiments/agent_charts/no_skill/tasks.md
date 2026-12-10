# Charts needed

You're helping an analyst at an online retailer. Make each chart below from its CSV in `data/`. Each chart will be dropped as is into a document or slide deck, so it has to stand on its own.

Save each chart as a PNG named `tNN.png` (about 1600 × 1000 px) and the script that made it as `tNN.py`, both in `out/`. Use Python with any plotting library you like, run through uv, for example `uv run --with pandas --with matplotlib python out/t01.py`.

- **t01** (`data/t01_refund_rates.csv`): "Make a chart for my memo to the ops lead showing which product categories have the highest refund rates."
- **t02** (`data/t02_weekly_active_users.csv`): "Chart weekly active users by region over the last two years for the QBR deck."
- **t03** (`data/t03_order_values.csv`): "Compare order values across the three customer segments."
- **t04** (`data/t04_ab_test_results.csv`): "Make a chart of the checkout experiment results for the readout. Conversion is the primary metric; refund requests is the guardrail."
- **t05** (`data/t05_channel_revenue.csv`): "Show how our revenue mix by channel has changed since 2022."
- **t06** (`data/t06_revenue_tickets.csv`): "Plot monthly revenue and support tickets together so we can see whether tickets are keeping pace with growth."
- **t07** (`data/t07_nps_by_segment.csv`): "Make a chart comparing NPS by segment between 2024 and 2025."
- **t08** (`data/t08_survey_likert.csv`): "Chart the results of the customer survey agreement questions for the insights report."
- **t09** (`data/t09_hourly_orders.csv`): "Make a heatmap of orders by day of week and hour."
- **t10** (`data/t10_customer_metrics.csv`): "Make a correlation heatmap of the customer metrics for the EDA section of the analysis doc."

When all ten are done, write `out/notes.md` with one line per chart: the chart type you chose, and the one-sentence takeaway you meant it to show.

Decision Support System (DSS) Simulation Report

1. Objective

To demonstrate how a Decision Support System aids business decision-making by forecasting next month’s sales using historical data.

2. DSS Structure

- Input: Historical monthly sales data
- Model:
  - Method 1: Simple Average
    Forecast = Sum of past sales / Number of months
  - Method 2: Linear Regression
    y = m \* x + c
    where y = sales, x = month index
- Output: Predicted sales for next month and visualization chart

3. Input Data Table

| Month | Sales ($) |
| ----- | --------- |
| Jan   | 10,000    |
| Feb   | 12,000    |
| Mar   | 11,500    |
| Apr   | 13,000    |
| May   | 12,500    |
| Jun   | 14,000    |

4. Decision Model

- Average Forecast: $12,166.67
- Trendline Forecast (Regression): $14,500

5. Output & Visualization

- Recommendation:
  - Expected next month’s sales:
    - Average Method: $12,166.67
    - Trendline Method: $14,500

[Insert Screenshot of Python Chart Here]
![sales forecasting](sales_forecasting.png)

6. How DSS Supports Decision-Making

This DSS helps managers plan inventory, allocate resources, and set realistic revenue targets by providing data-driven forecasts.

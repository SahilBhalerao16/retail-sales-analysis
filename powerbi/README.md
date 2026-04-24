# Power BI Dashboard

A `.pbix` file cannot be generated programmatically — it must be authored in
Power BI Desktop. This folder contains a placeholder (`dashboard.pbix`) and
instructions to rebuild the equivalent visuals from the analytics layer.

## Data source
Point Power BI at either:
1. `../data/raw/transactions.csv`, `products.csv`, `customers.csv` (Get Data → Text/CSV), or
2. `../data/retail.db` (Get Data → ODBC / SQLite)

## Model
- `transactions` (fact) — `order_id`, `order_date`, `customer_id`, `product_id`, `quantity`, `region`, `discount_pct`
- `products` (dim) — `product_id`, `product_name`, `category`, `unit_price`, `unit_cost`
- `customers` (dim) — `customer_id`, `customer_name`, `city`

Relationships: `transactions[customer_id] → customers[customer_id]`,
`transactions[product_id] → products[product_id]`.

## Suggested DAX measures
```DAX
Net Revenue      = SUMX(transactions, transactions[quantity] * RELATED(products[unit_price]) * (1 - transactions[discount_pct]/100))
COGS             = SUMX(transactions, transactions[quantity] * RELATED(products[unit_cost]))
Profit           = [Net Revenue] - [COGS]
Profit Margin %  = DIVIDE([Profit], [Net Revenue])
AOV              = DIVIDE([Net Revenue], DISTINCTCOUNT(transactions[order_id]))
YoY Growth %     = VAR prev = CALCULATE([Net Revenue], SAMEPERIODLASTYEAR('Date'[Date])) RETURN DIVIDE([Net Revenue]-prev, prev)
```

## Suggested pages
1. **Overview** — KPI cards (Revenue, Orders, AOV, Margin) + monthly line chart
2. **Products** — Top 10 bar chart + category treemap
3. **Regions** — Map / bar of revenue by region, profit drill-down
4. **Customers** — Top 20 table + LTV distribution

# 📊 Power BI Executive Dashboard Guide
## AI-Powered E-Commerce Analytics Platform

### Overview
This guide shows you how to create a 4-page Power BI dashboard from the cleaned e-commerce data.

### Prerequisites
- Power BI Desktop (Free download from Microsoft)
- Cleaned data: `data/processed/cleaned_data.csv`

---

## 🚀 Quick Start

### 1. Load Data
1. Open Power BI Desktop
2. Click **Get Data** → **CSV**
3. Select `data/processed/cleaned_data.csv`
4. Click **Load**

### 2. Data Preparation
In Power Query Editor:
- Ensure `Order Date` is Date type
- Ensure `Sales`, `Profit`, `Discount` are Decimal numbers
- Ensure `Quantity` is Whole number
- Click **Close & Apply**

---

## 📄 Page 1: Executive Dashboard

### KPIs (Cards)
Create 5 card visuals:

| KPI | Field | Aggregation |
|-----|-------|-------------|
| Total Revenue | Sales | Sum |
| Total Profit | Profit | Sum |
| Total Orders | Order ID | Count (Distinct) |
| Total Customers | Customer ID | Count (Distinct) |
| Profit Margin | DAX Measure | See below |

**Profit Margin DAX:**
```
Profit Margin % = DIVIDE(SUM(orders[Profit]), SUM(orders[Sales])) * 100
```

### Visuals
1. **Line Chart**: Monthly Sales Trend
   - Axis: Order Date (by Month)
   - Values: Sales (Sum)
   
2. **Pie Chart**: Sales by Category
   - Legend: Category
   - Values: Sales (Sum)

3. **Bar Chart**: Sales by Region
   - Axis: Region
   - Values: Sales (Sum)

4. **Slicers**: Date range, Category, Region

---

## 📄 Page 2: Sales Analysis

### Visuals
1. **Line Chart**: Daily Sales Trend
   - Axis: Order Date
   - Values: Sales (Sum)

2. **Stacked Bar Chart**: Sales by Category & Region
   - Axis: Category
   - Values: Sales
   - Legend: Region

3. **Treemap**: Sales by State
   - Group: State
   - Values: Sales (Sum)

4. **Area Chart**: Profit Over Time
   - Axis: Order Date
   - Values: Profit (Sum)

5. **Matrix**: Monthly Sales × Year
   - Rows: Month
   - Columns: Year
   - Values: Sales (Sum)

---

## 📄 Page 3: Product Analysis

### Visuals
1. **Bar Chart**: Top 10 Products by Sales
   - Axis: Product Name (Top N = 10)
   - Values: Sales (Sum)

2. **Bar Chart**: Top 10 Products by Profit
   - Axis: Product Name (Top N = 10)
   - Values: Profit (Sum)

3. **Table**: Product Performance
   - Columns: Product Name, Category, Sales, Profit, Quantity
   - Sort by Sales descending

4. **Scatter Chart**: Profit vs Sales by Product
   - X-Axis: Sales
   - Y-Axis: Profit
   - Legend: Category

5. **Gauge**: Profit Margin %
   - Value: Profit Margin % measure
   - Target: 30%

---

## 📄 Page 4: Customer Analysis

### Visuals
1. **Bar Chart**: Top 10 Customers by Revenue
   - Axis: Customer Name (Top N = 10)
   - Values: Sales (Sum)

2. **Donut Chart**: Sales by Segment
   - Legend: Segment
   - Values: Sales (Sum)

3. **Clustered Bar Chart**: Avg Order Value by Segment
   - Axis: Segment
   - Values: AOV (DAX Measure)

**AOV DAX:**
```
AOV = DIVIDE(SUM(orders[Sales]), DISTINCTCOUNT(orders[Order ID]))
```

4. **Card**: Number of Customers (Distinct Count)

5. **Line Chart**: New Customers Over Time
   - Use Customer ID (first appearance date)

---

## 🎨 Formatting Tips

### Theme
- Use dark theme for modern look
- Color palette: Purple (#667eea), Pink (#f5576c), Blue (#4facfe), Green (#43e97b)

### Layout
- Consistent header on each page
- Company logo in top-left
- Page navigation buttons at bottom
- Slicers in a consistent panel (right or top)

### Interactivity
- Enable cross-filtering between visuals
- Add drill-through pages for deep dives
- Use bookmarks for different views

---

## 📤 Publishing

1. Save the file as `ecommerce_dashboard.pbix`
2. Click **Publish** → **Power BI Service**
3. Create a dashboard from the report
4. Set up scheduled refresh if needed

---

## 📊 Sample Insights to Look For

- **Which category has the highest profit margin?**
- **Which region needs marketing improvement?**
- **What's the trend in monthly sales?**
- **Who are the top 5% of customers?**
- **How do discounts affect profitability?**

---

## 🚀 Next Steps

1. Add **forecast visuals** using Power BI's built-in analytics
2. Create **DAX measures** for YoY growth
3. Set up **alerts** for KPIs
4. Share dashboard with stakeholders
5. Create **mobile layout** for on-the-go access
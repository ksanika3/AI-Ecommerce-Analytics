-- ============================================================
-- SQL Analytics Queries for E-Commerce Data
-- AI-Powered E-Commerce Analytics Platform
-- ============================================================

-- 1. Total Sales, Profit, and Profit Margin
SELECT 
    SUM(Sales) as TotalRevenue,
    SUM(Profit) as TotalProfit,
    ROUND((SUM(Profit) / SUM(Sales)) * 100, 2) as ProfitMarginPercent,
    COUNT(DISTINCT "Order ID") as TotalOrders,
    COUNT(DISTINCT "Customer ID") as TotalCustomers
FROM orders;

-- 2. Top 10 Products by Sales
SELECT 
    "Product Name",
    SUM(Sales) as TotalSales,
    SUM(Profit) as TotalProfit,
    SUM(Quantity) as TotalQuantity
FROM orders
GROUP BY "Product Name"
ORDER BY TotalSales DESC
LIMIT 10;

-- 3. Top 10 Products by Profit
SELECT 
    "Product Name",
    SUM(Profit) as TotalProfit,
    SUM(Sales) as TotalSales,
    ROUND((SUM(Profit) / SUM(Sales)) * 100, 2) as ProfitMargin
FROM orders
GROUP BY "Product Name"
ORDER BY TotalProfit DESC
LIMIT 10;

-- 4. Sales by Category
SELECT 
    Category,
    SUM(Sales) as TotalSales,
    SUM(Profit) as TotalProfit,
    COUNT(DISTINCT "Order ID") as OrderCount,
    ROUND((SUM(Profit) / SUM(Sales)) * 100, 2) as ProfitMargin
FROM orders
GROUP BY Category
ORDER BY TotalSales DESC;

-- 5. Sales by Region
SELECT 
    Region,
    SUM(Sales) as TotalSales,
    SUM(Profit) as TotalProfit,
    COUNT(DISTINCT "Order ID") as OrderCount,
    ROUND((SUM(Profit) / SUM(Sales)) * 100, 2) as ProfitMargin
FROM orders
GROUP BY Region
ORDER BY TotalSales DESC;

-- 6. Monthly Sales Trend
SELECT 
    Year,
    Month,
    SUM(Sales) as TotalSales,
    SUM(Profit) as TotalProfit,
    COUNT(DISTINCT "Order ID") as OrderCount
FROM orders
GROUP BY Year, Month, Month_Num
ORDER BY Year, Month_Num;

-- 7. Top 10 Customers by Revenue
SELECT 
    "Customer Name",
    SUM(Sales) as TotalSales,
    COUNT(DISTINCT "Order ID") as OrderCount,
    ROUND(SUM(Sales) / COUNT(DISTINCT "Order ID"), 2) as AvgOrderValue
FROM orders
GROUP BY "Customer Name"
ORDER BY TotalSales DESC
LIMIT 10;

-- 8. Sales by Customer Segment
SELECT 
    Segment,
    SUM(Sales) as TotalSales,
    SUM(Profit) as TotalProfit,
    COUNT(DISTINCT "Customer ID") as CustomerCount,
    ROUND(SUM(Sales) / COUNT(DISTINCT "Customer ID"), 2) as AvgSalesPerCustomer
FROM orders
GROUP BY Segment
ORDER BY TotalSales DESC;

-- 9. Discount Impact Analysis
SELECT 
    CASE 
        WHEN Discount = 0 THEN 'No Discount'
        WHEN Discount <= 0.05 THEN '5%'
        WHEN Discount <= 0.10 THEN '10%'
        WHEN Discount <= 0.15 THEN '15%'
        WHEN Discount <= 0.20 THEN '20%'
        ELSE '25%+'
    END as DiscountRange,
    COUNT(*) as TransactionCount,
    SUM(Sales) as TotalSales,
    SUM(Profit) as TotalProfit,
    ROUND((SUM(Profit) / SUM(Sales)) * 100, 2) as ProfitMargin
FROM orders
GROUP BY DiscountRange
ORDER BY ProfitMargin DESC;

-- 10. Shipping Mode Analysis
SELECT 
    "Shipping Mode",
    COUNT(*) as Orders,
    ROUND(AVG("Shipping Days"), 1) as AvgShippingDays,
    SUM(Sales) as TotalSales,
    ROUND(SUM(Sales) / COUNT(*), 2) as AvgOrderValue
FROM orders
GROUP BY "Shipping Mode"
ORDER BY TotalSales DESC;

-- 11. Year-over-Year Growth
SELECT 
    Year,
    SUM(Sales) as TotalSales,
    SUM(Profit) as TotalProfit,
    COUNT(DISTINCT "Order ID") as OrderCount,
    LAG(SUM(Sales)) OVER (ORDER BY Year) as PreviousYearSales,
    ROUND((SUM(Sales) - LAG(SUM(Sales)) OVER (ORDER BY Year)) / 
          LAG(SUM(Sales)) OVER (ORDER BY Year) * 100, 2) as SalesGrowthPercent
FROM orders
GROUP BY Year
ORDER BY Year;

-- 12. State-wise Performance (Top 10 by Sales)
SELECT 
    State,
    Region,
    SUM(Sales) as TotalSales,
    SUM(Profit) as TotalProfit,
    COUNT(DISTINCT "Order ID") as OrderCount,
    ROUND((SUM(Profit) / SUM(Sales)) * 100, 2) as ProfitMargin
FROM orders
GROUP BY State
ORDER BY TotalSales DESC
LIMIT 10;

-- 13. Products with Negative Profit (Loss-Making)
SELECT 
    "Product Name",
    Category,
    SUM(Sales) as TotalSales,
    SUM(Profit) as TotalProfit,
    ROUND((SUM(Profit) / SUM(Sales)) * 100, 2) as ProfitMargin,
    SUM(Quantity) as TotalQuantity
FROM orders
GROUP BY "Product Name"
HAVING SUM(Profit) < 0
ORDER BY TotalProfit ASC;

-- 14. Quarterly Performance
SELECT 
    Year,
    Quarter,
    SUM(Sales) as TotalSales,
    SUM(Profit) as TotalProfit,
    COUNT(DISTINCT "Order ID") as OrderCount,
    ROUND((SUM(Profit) / SUM(Sales)) * 100, 2) as ProfitMargin
FROM orders
GROUP BY Year, Quarter
ORDER BY Year, Quarter;

-- 15. Repeat Customer Analysis
WITH CustomerOrders AS (
    SELECT 
        "Customer Name",
        COUNT(DISTINCT "Order ID") as OrderCount,
        SUM(Sales) as TotalSpent
    FROM orders
    GROUP BY "Customer Name"
)
SELECT 
    CASE 
        WHEN OrderCount = 1 THEN 'One-Time'
        WHEN OrderCount <= 3 THEN '2-3 Orders'
        WHEN OrderCount <= 5 THEN '4-5 Orders'
        ELSE '5+ Orders'
    END as CustomerCategory,
    COUNT(*) as CustomerCount,
    SUM(TotalSpent) as TotalRevenue,
    ROUND(AVG(TotalSpent), 2) as AvgRevenuePerCustomer
FROM CustomerOrders
GROUP BY CustomerCategory
ORDER BY TotalRevenue DESC;
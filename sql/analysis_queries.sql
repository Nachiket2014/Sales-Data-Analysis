
USE superstore_analysis;

-- =====================================================
-- 1. OVERALL BUSINESS PERFORMANCE
-- =====================================================

SELECT
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit,
    SUM(Quantity) AS Total_Quantity,
    COUNT(DISTINCT `Order ID`) AS Total_Orders,
    ROUND(
        SUM(Sales) / COUNT(DISTINCT `Order ID`), 2
    ) AS Average_Order_Value,
    ROUND(SUM(Profit) / SUM(Sales) * 100, 2) AS Profit_Margin
FROM orders;


-- =====================================================
-- 2. CATEGORY AND SUB-CATEGORY ANALYSIS
-- =====================================================

SELECT
    Category,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit,
    SUM(Quantity) AS Total_Quantity,
    ROUND(SUM(Profit) / SUM(Sales) * 100, 2) AS Profit_Margin
FROM orders
GROUP BY Category
ORDER BY Total_Sales DESC;


SELECT
    Category,
    `Sub-Category`,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM orders
GROUP BY Category, `Sub-Category`
ORDER BY Total_Profit DESC;


-- =====================================================
-- 3. REGIONAL ANALYSIS
-- =====================================================

SELECT
    Region,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit,
    COUNT(DISTINCT `Order ID`) AS Total_Orders,
    SUM(Quantity) AS Total_Quantity,
    ROUND(SUM(Profit) / SUM(Sales) * 100, 2) AS Profit_Margin
FROM orders
GROUP BY Region
ORDER BY Total_Sales DESC;


-- =====================================================
-- 4. PRODUCT ANALYSIS
-- =====================================================

-- Top 10 products by sales

SELECT
    `Product ID`,
    `Product Name`,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM orders
GROUP BY `Product ID`, `Product Name`
ORDER BY Total_Sales DESC
LIMIT 10;


-- Top 10 products by profit

SELECT
    `Product ID`,
    `Product Name`,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM orders
GROUP BY `Product ID`, `Product Name`
ORDER BY Total_Profit DESC
LIMIT 10;


-- Top 10 loss-making products

SELECT
    `Product ID`,
    `Product Name`,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM orders
GROUP BY `Product ID`, `Product Name`
HAVING SUM(Profit) < 0
ORDER BY Total_Profit ASC
LIMIT 10;


-- =====================================================
-- 5. CUSTOMER AND SEGMENT ANALYSIS
-- =====================================================

-- Top 10 customers by sales

SELECT
    `Customer ID`,
    `Customer Name`,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit,
    COUNT(DISTINCT `Order ID`) AS Total_Orders
FROM orders
GROUP BY `Customer ID`, `Customer Name`
ORDER BY Total_Sales DESC
LIMIT 10;


-- Segment performance

SELECT
    Segment,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit,
    COUNT(DISTINCT `Order ID`) AS Total_Orders,
    SUM(Quantity) AS Total_Quantity
FROM orders
GROUP BY Segment
ORDER BY Total_Sales DESC;


-- =====================================================
-- 6. SHIPPING ANALYSIS
-- =====================================================

-- Aggregate shipping metrics at order level first

SELECT
    Ship_Mode,
    ROUND(SUM(Order_Sales), 2) AS Total_Sales,
    ROUND(SUM(Order_Profit), 2) AS Total_Profit,
    COUNT(*) AS Total_Orders,
    ROUND(AVG(Delivery_Days), 2) AS Avg_Delivery_Days
FROM (
    SELECT
        `Order ID`,
        `Ship Mode` AS Ship_Mode,
        SUM(Sales) AS Order_Sales,
        SUM(Profit) AS Order_Profit,
        DATEDIFF(MAX(`Ship Date`), MIN(`Order Date`))
            AS Delivery_Days
    FROM orders
    GROUP BY `Order ID`, `Ship Mode`
) AS order_summary
GROUP BY Ship_Mode
ORDER BY Total_Orders DESC;


-- =====================================================
-- 7. TIME ANALYSIS
-- =====================================================

-- Yearly performance

SELECT
    YEAR(`Order Date`) AS Order_Year,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit,
    COUNT(DISTINCT `Order ID`) AS Total_Orders
FROM orders
GROUP BY YEAR(`Order Date`)
ORDER BY Order_Year;


-- Quarterly performance

SELECT
    YEAR(`Order Date`) AS Order_Year,
    QUARTER(`Order Date`) AS Order_Quarter,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit,
    COUNT(DISTINCT `Order ID`) AS Total_Orders
FROM orders
GROUP BY YEAR(`Order Date`), QUARTER(`Order Date`)
ORDER BY Order_Year, Order_Quarter;


-- Monthly performance

SELECT
    YEAR(`Order Date`) AS Order_Year,
    MONTH(`Order Date`) AS Order_Month,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit,
    COUNT(DISTINCT `Order ID`) AS Total_Orders
FROM orders
GROUP BY YEAR(`Order Date`), MONTH(`Order Date`)
ORDER BY Order_Year, Order_Month;


-- =====================================================
-- 8. DISCOUNT AND PROFITABILITY ANALYSIS
-- =====================================================

SELECT
    Discount,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit,
    ROUND(AVG(Profit), 2) AS Avg_Row_Profit,
    ROUND(SUM(Profit) / SUM(Sales) * 100, 2) AS Profit_Margin,
    COUNT(*) AS Total_Rows
FROM orders
GROUP BY Discount
ORDER BY Discount;

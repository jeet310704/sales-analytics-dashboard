-- ================================================================
--  Sales Analytics Dashboard – SQL Analysis Queries
--  Phase 3 | Database: sales_analytics.db | Table: sales
-- ================================================================
--  Interview tip: Every query here solves a real business question.
--  Be ready to explain WHAT it answers and WHY you chose that SQL.
-- ================================================================


-- ──────────────────────────────────────────────────────────────
-- SECTION 1: OVERALL KPIs (Key Performance Indicators)
-- These four numbers are the first thing any manager asks for.
-- ──────────────────────────────────────────────────────────────

-- Q1. What is the total revenue across all orders?
-- SUM adds up all values in the column.
-- ROUND(..., 2) keeps the result to 2 decimal places.
SELECT
    ROUND(SUM(Revenue), 2) AS Total_Revenue
FROM sales;


-- Q2. What is the total profit across all orders?
SELECT
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM sales;


-- Q3. How many orders were placed in total?
-- COUNT(*) counts every row (= every order) in the table.
SELECT
    COUNT(*) AS Total_Orders
FROM sales;


-- Q4. What is the average order value (revenue per order)?
-- AVG divides the sum of Revenue by the number of rows.
SELECT
    ROUND(AVG(Revenue), 2) AS Avg_Order_Value
FROM sales;


-- ──────────────────────────────────────────────────────────────
-- SECTION 2: TIME TRENDS
-- Trends show whether the business is growing or shrinking.
-- ──────────────────────────────────────────────────────────────

-- Q5. What is the monthly revenue trend?
-- GROUP BY collapses all rows with the same Month-Year into one.
-- ORDER BY sorts chronologically so the chart reads left-to-right.
SELECT
    "Month-Year"                    AS Month_Year,
    COUNT(*)                        AS Orders,
    ROUND(SUM(Revenue), 2)          AS Monthly_Revenue,
    ROUND(SUM(Profit), 2)           AS Monthly_Profit
FROM sales
GROUP BY "Month-Year"
ORDER BY "Month-Year";


-- Q6. What is the monthly profit trend?
-- Separated so it can be pulled independently in Power BI.
SELECT
    "Month-Year"                    AS Month_Year,
    ROUND(SUM(Profit), 2)           AS Monthly_Profit,
    ROUND(AVG("Profit Margin %"), 2) AS Avg_Profit_Margin
FROM sales
GROUP BY "Month-Year"
ORDER BY "Month-Year";


-- Q7. Which quarter performed best by revenue?
-- Quarter is stored as "Q1", "Q2", etc. in the cleaned CSV.
-- We also break it down by year to compare 2023 vs 2024.
SELECT
    Year,
    Quarter,
    COUNT(*)                        AS Orders,
    ROUND(SUM(Revenue), 2)          AS Quarterly_Revenue,
    ROUND(SUM(Profit), 2)           AS Quarterly_Profit
FROM sales
GROUP BY Year, Quarter
ORDER BY Year, Quarter;


-- ──────────────────────────────────────────────────────────────
-- SECTION 3: CATEGORY PERFORMANCE
-- Tells you which product lines drive the business.
-- ──────────────────────────────────────────────────────────────

-- Q8. What is the revenue, profit, and profit margin by category?
-- ROUND(AVG(...), 2) gives the average margin across all orders
-- in that category — more meaningful than SUM of margins.
SELECT
    Category,
    COUNT(*)                            AS Orders,
    ROUND(SUM(Revenue), 2)              AS Total_Revenue,
    ROUND(SUM(Cost), 2)                 AS Total_Cost,
    ROUND(SUM(Profit), 2)               AS Total_Profit,
    ROUND(AVG("Profit Margin %"), 2)    AS Avg_Profit_Margin_Pct
FROM sales
GROUP BY Category
ORDER BY Total_Revenue DESC;


-- Q9. Profit by category only (for a simple bar chart in Power BI).
SELECT
    Category,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM sales
GROUP BY Category
ORDER BY Total_Profit DESC;


-- ──────────────────────────────────────────────────────────────
-- SECTION 4: PRODUCT PERFORMANCE
-- ──────────────────────────────────────────────────────────────

-- Q10. Top 5 products by total revenue.
-- LIMIT 5 returns only the first 5 rows after sorting.
SELECT
    Product,
    Category,
    COUNT(*)                            AS Orders,
    SUM(Quantity)                       AS Units_Sold,
    ROUND(SUM(Revenue), 2)              AS Total_Revenue,
    ROUND(SUM(Profit), 2)               AS Total_Profit,
    ROUND(AVG("Profit Margin %"), 2)    AS Avg_Profit_Margin_Pct
FROM sales
GROUP BY Product, Category
ORDER BY Total_Revenue DESC
LIMIT 5;


-- Q11. Top 5 products by total profit.
SELECT
    Product,
    Category,
    ROUND(SUM(Profit), 2)               AS Total_Profit,
    ROUND(AVG("Profit Margin %"), 2)    AS Avg_Profit_Margin_Pct
FROM sales
GROUP BY Product, Category
ORDER BY Total_Profit DESC
LIMIT 5;


-- ──────────────────────────────────────────────────────────────
-- SECTION 5: GEOGRAPHIC PERFORMANCE
-- Shows which markets to invest in and which to investigate.
-- ──────────────────────────────────────────────────────────────

-- Q12. Top 5 cities by total revenue.
SELECT
    City,
    State,
    COUNT(*)                        AS Orders,
    ROUND(SUM(Revenue), 2)          AS Total_Revenue,
    ROUND(SUM(Profit), 2)           AS Total_Profit
FROM sales
GROUP BY City, State
ORDER BY Total_Revenue DESC
LIMIT 5;


-- Q13. Revenue and profit by state (all states, for a map visual).
SELECT
    State,
    COUNT(*)                        AS Orders,
    ROUND(SUM(Revenue), 2)          AS Total_Revenue,
    ROUND(SUM(Profit), 2)           AS Total_Profit,
    ROUND(AVG("Profit Margin %"), 2) AS Avg_Profit_Margin_Pct
FROM sales
GROUP BY State
ORDER BY Total_Revenue DESC;


-- ──────────────────────────────────────────────────────────────
-- SECTION 6: CUSTOMER SEGMENT ANALYSIS
-- Different segments have different order sizes and margins.
-- ──────────────────────────────────────────────────────────────

-- Q14. Revenue, profit, and average order value by customer segment.
-- AVG(Revenue) here = average revenue per individual order,
-- not total revenue divided by number of customers.
SELECT
    "Customer Segment"              AS Customer_Segment,
    COUNT(*)                        AS Orders,
    ROUND(SUM(Revenue), 2)          AS Total_Revenue,
    ROUND(SUM(Profit), 2)           AS Total_Profit,
    ROUND(AVG(Revenue), 2)          AS Avg_Order_Value,
    ROUND(AVG("Profit Margin %"), 2) AS Avg_Profit_Margin_Pct
FROM sales
GROUP BY "Customer Segment"
ORDER BY Total_Revenue DESC;


-- Q15. Which customer segment has the highest average order value?
-- This isolates just the AOV ranking — a common interview question.
SELECT
    "Customer Segment"              AS Customer_Segment,
    ROUND(AVG(Revenue), 2)          AS Avg_Order_Value
FROM sales
GROUP BY "Customer Segment"
ORDER BY Avg_Order_Value DESC
LIMIT 1;


-- ──────────────────────────────────────────────────────────────
-- SECTION 7: BONUS – COMBINED INSIGHT QUERIES
-- Multi-dimension breakdowns that show SQL JOIN-free analysis.
-- ──────────────────────────────────────────────────────────────

-- Q16. Revenue by segment AND category (cross-tab style).
-- Useful for spotting which segment buys which category most.
SELECT
    "Customer Segment"              AS Customer_Segment,
    Category,
    ROUND(SUM(Revenue), 2)          AS Total_Revenue,
    COUNT(*)                        AS Orders
FROM sales
GROUP BY "Customer Segment", Category
ORDER BY "Customer Segment", Total_Revenue DESC;


-- Q17. Year-over-year comparison: 2023 vs 2024.
SELECT
    Year,
    COUNT(*)                        AS Orders,
    ROUND(SUM(Revenue), 2)          AS Total_Revenue,
    ROUND(SUM(Profit), 2)           AS Total_Profit,
    ROUND(AVG("Profit Margin %"), 2) AS Avg_Profit_Margin_Pct
FROM sales
GROUP BY Year
ORDER BY Year;

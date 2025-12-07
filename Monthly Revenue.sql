SELECT
    strftime('%Y-%m', date) AS month,      
	SUM(quantity * price) AS monthly_revenue
FROM sales
GROUP BY strftime('%Y-%m', date)
ORDER BY month;

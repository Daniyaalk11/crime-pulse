-- Crime Pulse - Exploratory Data Analysis

-- 1. Total crime count across the dataset
SELECT SUM(total_crime)
FROM crime_data;


-- 2. Total crime count by year
-- 2026 contains partial-year data (January to September)
SELECT year, SUM(total_crime)
FROM crime_data
GROUP BY year
ORDER BY year;


-- 3. Total crime count by category
SELECT category, SUM(total_crime)
FROM crime_data
GROUP BY category
ORDER BY SUM(total_crime) DESC;


-- 4. Total crime count by category in 2025
SELECT category, SUM(total_crime)
FROM crime_data
WHERE year = 2025
GROUP BY category
ORDER BY SUM(total_crime) DESC;


-- 5. Top 10 communities by crime count in 2025
SELECT community, SUM(total_crime)
FROM crime_data
WHERE year = 2025
GROUP BY community
ORDER BY SUM(total_crime) DESC
LIMIT 10;


-- 6. Monthly crime trends in 2025
SELECT month, SUM(total_crime)
FROM crime_data
WHERE year = 2025
GROUP BY month
ORDER BY month;


-- 7. Total crime count by police district in 2025
SELECT district, SUM(total_crime)
FROM crime_data
WHERE year = 2025
GROUP BY district
ORDER BY SUM(total_crime) DESC;


-- 8. Year-over-year percentage change in crime
-- Exclude 2026 because it is an incomplete year
WITH annual_totals AS (
    SELECT year,
           SUM(total_crime) AS current_total,
           LAG(SUM(total_crime)) OVER (ORDER BY year) AS previous_total
    FROM crime_data
    WHERE year < 2026
    GROUP BY year
)
SELECT year, current_total, previous_total,
       ROUND((current_total - previous_total) / previous_total * 100, 2) AS percentage_change
FROM annual_totals
ORDER BY year;
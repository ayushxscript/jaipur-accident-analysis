-- queries.sql
-- SQL queries used for the dashboard charts

USE jaipur_accidents;

-- 1. top areas by number of accidents
SELECT area, COUNT(*) AS total_accidents
FROM accidents
GROUP BY area
ORDER BY total_accidents DESC;

-- 2. accidents by hour of the day
SELECT hour, COUNT(*) AS total_accidents
FROM accidents
GROUP BY hour
ORDER BY hour;

-- 3. percent of serious accidents (Major + Fatal) by weather
SELECT weather,
       COUNT(*) AS total,
       ROUND(SUM(severity IN ('Major', 'Fatal')) * 100 / COUNT(*), 1) AS serious_percent
FROM accidents
GROUP BY weather
ORDER BY serious_percent DESC;

-- 4. accidents in each month
SELECT DATE_FORMAT(accident_date, '%Y-%m') AS month, COUNT(*) AS total_accidents
FROM accidents
GROUP BY month
ORDER BY month;

-- 5. accidents by vehicle type
SELECT vehicle_type, COUNT(*) AS total_accidents
FROM accidents
GROUP BY vehicle_type
ORDER BY total_accidents DESC;
USE restaurant_db;

SELECT CASE
         WHEN cost_for_two <= 300 THEN '1. Up to 300'
         WHEN cost_for_two <= 600 THEN '2. 301-600'
         WHEN cost_for_two <= 1000 THEN '3. 601-1000'
         ELSE '4. Above 1000'
       END AS price_band,
       COUNT(rating) AS rated_restaurants,
       ROUND(AVG(rating), 2) AS avg_rating
FROM restaurants
WHERE cost_for_two IS NOT NULL
GROUP BY price_band
ORDER BY price_band;
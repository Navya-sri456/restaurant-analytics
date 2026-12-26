USE restaurant_db;

SELECT location,
       COUNT(*) AS total_restaurants,
	   COUNT(rating) AS rated_restaurants,
       ROUND(AVG(rating), 2) AS avg_rating
FROM restaurants
WHERE location IS NOT NULL
GROUP BY location
HAVING COUNT(*) >= 50
ORDER BY avg_rating ASC
LIMIT 10;
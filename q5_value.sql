USE restaurant_db;

SELECT name, location, cost_for_two, rating, votes
FROM restaurants
WHERE cost_for_two <= 400
  AND rating >= 4.0
  AND votes >= 100
ORDER BY rating DESC, votes DESC
LIMIT 20;
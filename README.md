# Restaurant Analytics (Bangalore)



![Dashboard](restaurant_dashboard.png)



## Questions

1. Which areas with many restaurants have low ratings?

2. How do ratings differ by price range?

3. Which restaurants are cheap and well-rated?



## Data

Zomato Bangalore Restaurants, Kaggle (Himanshu Poddar).

51,717 listings, reduced to 12,499 restaurants.

One row per restaurant (same name and address), keeping the listing with the most votes.

## Method

Python (cleaning), MySQL (analysis), Power BI (dashboard)



## Findings

1. Bommanahalli has the lowest average rating (3.22) among areas with 50+ restaurants.

2. Restaurants above Rs 1000 average 4.11, compared with 3.55 up to Rs 300.

3. CTR is rated 4.8 from 4,421 votes at Rs 150 for two.



## Limits

- Old snapshot, not current data

- About 24% of restaurants have no rating

- Links between price and rating do not prove cause

- No order, delivery or revenue data



## How to run

1. Download zomato.csv from Kaggle and put it in a data folder.
2. Run: pip install -r requirements.txt
3. Create the MySQL database restaurant_db.
4. Run load.py, clean.py, then to_mysql.py.
5. Run the .sql files in MySQL Workbench.

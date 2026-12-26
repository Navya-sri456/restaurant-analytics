import pandas as pd
from getpass import getpass
from sqlalchemy import create_engine, URL

password = getpass("MySQL password: ")
url = URL.create("mysql+pymysql", username="root", password=password,
                 host="localhost", database="restaurant_db")
engine = create_engine(url)

df = pd.read_csv("data/restaurants.csv")
df.to_sql("restaurants", engine, if_exists="replace", index=False)
print("Loaded:", len(df))
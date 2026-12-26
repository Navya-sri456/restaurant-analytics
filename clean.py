import pandas as pd

df = pd.read_csv("data/raw_small.csv")

# "3.9 /5" -> 3.9 ; "NEW" or "-" -> empty
df["rating"] = pd.to_numeric(df["rate"].str.split("/").str[0].str.strip(), errors="coerce")

# "1,200" -> 1200
df["cost_for_two"] = pd.to_numeric(
    df["approx_cost(for two people)"].astype(str).str.replace(",", ""), errors="coerce")

# One row per restaurant: keep the listing with the most votes
df = df.sort_values("votes", ascending=False).drop_duplicates(["name", "address"])

cols = ["name", "address", "location", "rest_type", "cuisines",
        "online_order", "book_table", "rating", "votes", "cost_for_two"]
df[cols].to_csv("data/restaurants.csv", index=False)

print("Restaurants:", len(df))
print(df[["rating", "votes", "cost_for_two"]].describe().round(1))
print("No rating:", df["rating"].isna().sum())
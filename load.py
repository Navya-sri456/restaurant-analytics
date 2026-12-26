import pandas as pd

# Skip large text columns and phone numbers that we don't need
skip = ["url", "phone", "reviews_list", "menu_item"]
df = pd.read_csv("data/zomato.csv", usecols=lambda c: c not in skip)
df.to_csv("data/raw_small.csv", index=False)

df.info()
print(df.head(3).T)
print(df.isna().sum())
print(df["rate"].value_counts().head(10))
print("Same name and address:", df.duplicated(["name", "address"]).sum())
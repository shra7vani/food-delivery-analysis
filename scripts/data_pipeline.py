import pandas as pd
import sqlite3

# -----------------------------
# Load Orders CSV
# -----------------------------
orders = pd.read_csv("data/orders.csv")

# -----------------------------
# Load Users JSON
# -----------------------------
users = pd.read_json("data/users.json")

# -----------------------------
# Create SQLite DB from SQL file
# -----------------------------
conn = sqlite3.connect("data/restaurants.db")

with open("data/restaurants.sql", "r", encoding="utf-8") as file:
    sql_script = file.read()

conn.executescript(sql_script)

# -----------------------------
# Load Restaurants table
# -----------------------------
restaurants = pd.read_sql("SELECT * FROM restaurants", conn)

# -----------------------------
# Merge Data (LEFT JOINS)
# -----------------------------
orders_users = pd.merge(
    orders,
    users,
    on="user_id",
    how="left"
)

final_df = pd.merge(
    orders_users,
    restaurants,
    on="restaurant_id",
    how="left"
)

# -----------------------------
# Save Final Dataset
# -----------------------------
final_df.to_csv(
    "output/final_food_delivery_dataset.csv",
    index=False
)

print("✅ Final dataset created successfully!")

import pandas as pd
import sqlite3
import json

# -----------------------------
# Step 1: Load CSV Data (orders)
# -----------------------------
orders_path = "/mnt/data/orders.csv"
orders_df = pd.read_csv(orders_path)

# -----------------------------
# Step 2: Load JSON Data (users)
# -----------------------------
users_path = "/mnt/data/users.json"
with open(users_path, "r") as f:
    users_data = json.load(f)

users_df = pd.DataFrame(users_data)

# -----------------------------
# Step 3: Load SQL Data (restaurants)
# -----------------------------
restaurants_path = "/mnt/data/restaurants.sql"

# Create in-memory SQLite DB
conn = sqlite3.connect(":memory:")
cursor = conn.cursor()

# Execute SQL file
with open(restaurants_path, "r") as f:
    sql_script = f.read()
cursor.executescript(sql_script)

# Load restaurant table into DataFrame
restaurants_df = pd.read_sql_query(
    "SELECT * FROM restaurants",
    conn
)

# -----------------------------
# Step 4: Merge the Data
# Join Type: LEFT JOIN (retain all orders)
# -----------------------------

# orders ↔ users
merged_df = orders_df.merge(
    users_df,
    how="left",
    left_on="user_id",
    right_on="user_id"
)

# orders ↔ restaurants
merged_df = merged_df.merge(
    restaurants_df,
    how="left",
    left_on="restaurant_id",
    right_on="restaurant_id"
)

# -----------------------------
# Step 5: Create Final Dataset
# -----------------------------
output_path = "final_food_delivery_dataset.csv"
merged_df.to_csv(output_path, index=False)

print("✅ Final dataset created:", output_path)
print("📊 Shape:", merged_df.shape)
print("📄 Columns:")
print(merged_df.columns.tolist())
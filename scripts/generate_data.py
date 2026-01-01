import pandas as pd
import random
from faker import Faker
from datetime import datetime, timedelta
import os

fake = Faker()

# ---------- CONFIG ----------
NUM_CUSTOMERS = 500
NUM_PRODUCTS = 100
NUM_STORES = 10
NUM_SALES = 5000

RAW_PATH = "data/raw"
os.makedirs(RAW_PATH, exist_ok=True)

# ---------- CUSTOMERS ----------
customers = []
for i in range(1, NUM_CUSTOMERS + 1):
    customers.append({
        "customer_id": i,
        "name": fake.name(),
        "email": fake.email(),
        "city": fake.city(),
        "signup_date": fake.date_between(start_date="-2y", end_date="today")
    })

df_customers = pd.DataFrame(customers)

# ---------- PRODUCTS ----------
categories = ["Electronics", "Clothing", "Home", "Grocery", "Sports"]
products = []
for i in range(1, NUM_PRODUCTS + 1):
    products.append({
        "product_id": i,
        "product_name": fake.word().capitalize(),
        "category": random.choice(categories),
        "price": round(random.uniform(100, 5000), 2)
    })

df_products = pd.DataFrame(products)

# ---------- STORES ----------
regions = ["North", "South", "East", "West"]
stores = []
for i in range(1, NUM_STORES + 1):
    stores.append({
        "store_id": i,
        "store_city": fake.city(),
        "region": random.choice(regions)
    })

df_stores = pd.DataFrame(stores)

# ---------- SALES ----------
sales = []
start_date = datetime.now() - timedelta(days=365)

for i in range(1, NUM_SALES + 1):
    product = random.choice(products)
    quantity = random.randint(1, 5)
    revenue = round(quantity * product["price"], 2)

    sales.append({
        "sale_id": i,
        "sale_date": fake.date_between(start_date=start_date, end_date="today"),
        "customer_id": random.randint(1, NUM_CUSTOMERS),
        "product_id": product["product_id"],
        "store_id": random.randint(1, NUM_STORES),
        "quantity": quantity,
        "revenue": revenue
    })

df_sales = pd.DataFrame(sales)

# ---------- SAVE FILES ----------
df_customers.to_csv(f"{RAW_PATH}/customers.csv", index=False)
df_products.to_csv(f"{RAW_PATH}/products.csv", index=False)
df_stores.to_csv(f"{RAW_PATH}/stores.csv", index=False)
df_sales.to_csv(f"{RAW_PATH}/sales.csv", index=False)

print("✅ Synthetic retail data generated successfully")
print(f"Customers: {len(df_customers)}")
print(f"Products: {len(df_products)}")
print(f"Stores: {len(df_stores)}")
print(f"Sales: {len(df_sales)}")

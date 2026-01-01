import pandas as pd
import psycopg2
from psycopg2.extras import execute_batch

# ---------- DB CONFIG ----------
conn = psycopg2.connect(
    host="localhost",
    database="retail_dw",
    user="postgres",
    password="m1234"
)
cur = conn.cursor()

# ---------- LOAD CLEAN DATA ----------
customers = pd.read_csv("data/clean/customers_clean.csv")
products = pd.read_csv("data/clean/products_clean.csv")
stores = pd.read_csv("data/clean/stores_clean.csv")
sales = pd.read_csv("data/clean/sales_clean.csv")

# ---------- DIM DATE ----------
sales["sale_date"] = pd.to_datetime(sales["sale_date"])
dim_date = sales[["sale_date"]].drop_duplicates()
dim_date["year"] = dim_date["sale_date"].dt.year
dim_date["month"] = dim_date["sale_date"].dt.month
dim_date["day"] = dim_date["sale_date"].dt.day
dim_date.rename(columns={"sale_date": "date_id"}, inplace=True)

# ---------- INSERT FUNCTIONS ----------
def insert_data(query, data):
    execute_batch(cur, query, data)
    conn.commit()

# ---------- LOAD DIMENSIONS (EXPLICIT COLUMNS) ----------

insert_data(
    "INSERT INTO dim_customer (customer_id, name, email, city) VALUES (%s,%s,%s,%s) ON CONFLICT DO NOTHING",
    customers[["customer_id", "name", "email", "city"]].values.tolist()
)

insert_data(
    "INSERT INTO dim_product (product_id, product_name, category, price) VALUES (%s,%s,%s,%s) ON CONFLICT DO NOTHING",
    products[["product_id", "product_name", "category", "price"]].values.tolist()
)

insert_data(
    "INSERT INTO dim_store (store_id, store_city, region) VALUES (%s,%s,%s) ON CONFLICT DO NOTHING",
    stores[["store_id", "store_city", "region"]].values.tolist()
)

insert_data(
    "INSERT INTO dim_date (date_id, year, month, day) VALUES (%s,%s,%s,%s) ON CONFLICT DO NOTHING",
    dim_date[["date_id", "year", "month", "day"]].values.tolist()
)

insert_data(
    "INSERT INTO fact_sales (sale_id, sale_date, customer_id, product_id, store_id, quantity, revenue) VALUES (%s,%s,%s,%s,%s,%s,%s) ON CONFLICT DO NOTHING",
    sales[["sale_id", "sale_date", "customer_id", "product_id", "store_id", "quantity", "revenue"]].values.tolist()
)

# ---------- LOAD FACT ----------
insert_data(
    "INSERT INTO fact_sales VALUES (%s,%s,%s,%s,%s,%s,%s) ON CONFLICT DO NOTHING",
    sales.values.tolist()
)

cur.close()
conn.close()

print("✅ Data loaded into PostgreSQL successfully")

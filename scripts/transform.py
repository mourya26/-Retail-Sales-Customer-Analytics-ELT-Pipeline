import pandas as pd
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ---------- LOAD EXTRACTED DATA ----------
customers = pd.read_csv("data/raw/customers.csv")
products = pd.read_csv("data/raw/products.csv")
stores = pd.read_csv("data/raw/stores.csv")
sales = pd.read_csv("data/raw/sales.csv")

# ---------- CUSTOMERS ----------
customers.drop_duplicates(subset="customer_id", inplace=True)
customers["email"].fillna("unknown@email.com", inplace=True)
customers["city"].fillna("Unknown", inplace=True)
customers["signup_date"] = pd.to_datetime(customers["signup_date"])

logging.info(f"Customers cleaned | Rows: {len(customers)}")

# ---------- PRODUCTS ----------
products.drop_duplicates(subset="product_id", inplace=True)
products = products[products["price"] > 0]
products["price"] = products["price"].round(2)

logging.info(f"Products cleaned | Rows: {len(products)}")

# ---------- STORES ----------
stores.drop_duplicates(subset="store_id", inplace=True)
stores["region"] = stores["region"].str.upper()

logging.info(f"Stores cleaned | Rows: {len(stores)}")

# ---------- SALES ----------
sales.drop_duplicates(subset="sale_id", inplace=True)
sales["sale_date"] = pd.to_datetime(sales["sale_date"])
sales = sales[sales["quantity"] > 0]

# Join product price to validate revenue
sales = sales.merge(
    products[["product_id", "price"]],
    on="product_id",
    how="left"
)

sales = sales[sales["revenue"] >= sales["quantity"] * sales["price"]]
sales.drop(columns=["price"], inplace=True)

# FK validation
sales = sales[
    sales["customer_id"].isin(customers["customer_id"]) &
    sales["product_id"].isin(products["product_id"]) &
    sales["store_id"].isin(stores["store_id"])
]

logging.info(f"Sales cleaned | Rows: {len(sales)}")

# ---------- SAVE CLEAN DATA ----------
customers.to_csv("data/clean/customers_clean.csv", index=False)
products.to_csv("data/clean/products_clean.csv", index=False)
stores.to_csv("data/clean/stores_clean.csv", index=False)
sales.to_csv("data/clean/sales_clean.csv", index=False)

logging.info("Transformation completed successfully")

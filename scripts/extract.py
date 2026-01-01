import os
import pandas as pd
import logging

# ---------- CONFIG ----------
RAW_DATA_PATH = "data/raw"

EXPECTED_SCHEMAS = {
    "customers.csv": ["customer_id", "name", "email", "city", "signup_date"],
    "products.csv": ["product_id", "product_name", "category", "price"],
    "stores.csv": ["store_id", "store_city", "region"],
    "sales.csv": [
        "sale_id", "sale_date", "customer_id",
        "product_id", "store_id", "quantity", "revenue"
    ]
}

# ---------- LOGGING ----------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ---------- FUNCTIONS ----------
def validate_schema(df, expected_columns, filename):
    if list(df.columns) != expected_columns:
        raise ValueError(
            f"Schema mismatch in {filename}. "
            f"Expected {expected_columns}, got {list(df.columns)}"
        )

def extract_file(filename):
    file_path = os.path.join(RAW_DATA_PATH, filename)

    if not os.path.exists(file_path):
        raise FileNotFoundError(f"{filename} not found in raw folder")

    df = pd.read_csv(file_path)
    validate_schema(df, EXPECTED_SCHEMAS[filename], filename)

    logging.info(f"{filename} loaded successfully | Rows: {len(df)}")
    return df

# ---------- MAIN ----------
if __name__ == "__main__":
    extracted_data = {}

    for file in EXPECTED_SCHEMAS.keys():
        extracted_data[file] = extract_file(file)

    logging.info("All files extracted and validated successfully.")

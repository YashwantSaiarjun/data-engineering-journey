import pandas as pd
from sqlalchemy import create_engine
# Extract
df = pd.read_csv("01-data-pipeline/data/orders.csv")

required_columns = [
    "order_id",
    "customer_id",
    "product",
    "quantity",
    "price",
    "order_date"
]

missing_columns = set(required_columns) - set(df.columns)

if missing_columns:
    raise ValueError(f"Missing columns: {missing_columns}")

if (df["quantity"] <= 0).any():
    raise ValueError("Invalid quantity found")

if (df["price"] < 0).any():
    raise ValueError("Invalid price found")


if df["order_id"].duplicated().any():
    raise ValueError("Duplicate order_id found")

df["order_date"] = pd.to_datetime(
    df["order_date"],
    errors="raise"
)


print("Data validation successful!")
print(df)

# Transform
df["revenue"] = df["quantity"] * df["price"]

# Set appropriate data types
df["order_id"] = df["order_id"].astype(int)
df["quantity"] = df["quantity"].astype(int)
df["price"] = df["price"].astype(float)
df["revenue"] = df["revenue"].astype(float)

print("\nTransformed data:")
print(df)

# Connect to PostgreSQL
engine = create_engine(
    "postgresql+psycopg2://postgres:postgres@localhost:5432/ecommerce"
)


df.to_sql(
    "orders",
    engine,
    if_exists="append",
    index=False
)

print("\nData loaded into PostgreSQL successfully!")
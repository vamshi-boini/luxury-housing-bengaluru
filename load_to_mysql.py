import pandas as pd
from sqlalchemy import create_engine, URL

# 1) Load cleaned CSV
csv_path = "luxury_housing_clean_enriched.csv"
df = pd.read_csv(csv_path)

# Ensure datetime type
df["Purchase_Quarter"] = pd.to_datetime(df["Purchase_Quarter"])

# 2) MySQL connection details
USER = "root"
PASSWORD = "Root@123"      # your real password
HOST = "127.0.0.1"         # or "localhost"
PORT = 3306
DB = "lux_housing"

# 3) Build SQLAlchemy URL (handles @ in password)
db_url = URL.create(
    "mysql+mysqlconnector",
    username=USER,
    password=PASSWORD,
    host=HOST,
    port=PORT,
    database=DB,
)

engine = create_engine(db_url)

# 4) Write DataFrame to MySQL
df.to_sql(
    name="luxury_sales",
    con=engine,
    if_exists="append",   # use "replace" if you want to drop existing data
    index=False,
    chunksize=5000
)

print("Loaded", len(df), "rows into luxury_sales")

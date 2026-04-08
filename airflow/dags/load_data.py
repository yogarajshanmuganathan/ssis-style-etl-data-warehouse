import pandas as pd
import numpy as np
from sqlalchemy import create_engine

engine = create_engine("postgresql://admin:admin@postgres:5432/dwh")

df = pd.DataFrame({
    "order_id": range(1, 101),
    "customer_id": np.random.randint(1, 20, 100),
    "amount": np.random.randint(-100, 1000, 100),
    "order_date": pd.date_range(start="2024-01-01", periods=100)
})

df.to_sql("sales_raw", engine, schema="staging", if_exists="replace", index=False)

print("Data Loaded to staging.sales_raw")
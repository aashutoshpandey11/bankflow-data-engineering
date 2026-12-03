from src.utils.database import engine
from sqlalchemy import text

tables = ["customers", "accounts", "merchants", "transactions"]

with engine.connect() as conn:
    for table in tables:
        result = conn.execute(
            text(f"SELECT COUNT(*) FROM {table}")
        )
        print(f"{table}: {result.scalar()} rows")
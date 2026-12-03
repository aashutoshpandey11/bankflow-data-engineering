
import logging
from pathlib import Path

import pandas as pd
from sqlalchemy import inspect, text

from src.utils.database import engine


BASE_DIR = Path(__file__).resolve().parents[2]
PROCESSED_DATA_DIR = BASE_DIR / "data" / "processed"

# Parent tables must be loaded before child tables.
TABLES = {
    "customers": "customers_clean.csv",
    "accounts": "accounts_clean.csv",
    "merchants": "merchants_clean.csv",
    "transactions": "transactions_clean.csv",
}

# Child tables must be deleted before parent tables.
DELETE_ORDER = [
    "transactions",
    "accounts",
    "merchants",
    "customers",
]

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)

logger = logging.getLogger(__name__)


def load_dataframes():
    """Read and validate all processed CSV files."""

    dataframes = {}

    inspector = inspect(engine)

    for table_name, file_name in TABLES.items():
        file_path = PROCESSED_DATA_DIR / file_name

        if not file_path.exists():
            raise FileNotFoundError(f"Missing file: {file_path}")

        dataframe = pd.read_csv(file_path)

        database_columns = [
            column["name"]
            for column in inspector.get_columns(table_name)
        ]

        if list(dataframe.columns) != database_columns:
            raise ValueError(
                f"Column mismatch in {table_name}. "
                f"CSV: {list(dataframe.columns)}; "
                f"Database: {database_columns}"
            )

        if dataframe.empty:
            raise ValueError(f"{table_name} CSV is empty.")

        dataframes[table_name] = dataframe

        logger.info(
            "Validated %s: %s rows",
            table_name,
            len(dataframe),
        )

    # Check primary-key uniqueness.
    primary_keys = {
        "customers": "customer_id",
        "accounts": "account_id",
        "merchants": "merchant_id",
        "transactions": "transaction_id",
    }

    for table_name, primary_key in primary_keys.items():
        dataframe = dataframes[table_name]

        if dataframe[primary_key].isna().any():
            raise ValueError(f"Null primary key in {table_name}")

        if dataframe[primary_key].duplicated().any():
            raise ValueError(f"Duplicate primary key in {table_name}")

    # Validate foreign-key relationships.
    customers = set(dataframes["customers"]["customer_id"])
    accounts = set(dataframes["accounts"]["account_id"])
    merchants = set(dataframes["merchants"]["merchant_id"])

    if not dataframes["accounts"]["customer_id"].isin(customers).all():
        raise ValueError("Invalid customer references in accounts.")

    transactions = dataframes["transactions"]

    if not transactions["account_id"].isin(accounts).all():
        raise ValueError("Invalid account references in transactions.")

    if not transactions["merchant_id"].isin(merchants).all():
        raise ValueError("Invalid merchant references in transactions.")

    return dataframes


def main():
    logger.info("Starting BankFlow PostgreSQL loading.")

    dataframes = load_dataframes()

    # One transaction protects the entire refresh.
    with engine.begin() as connection:

        logger.info("Deleting existing records.")

        for table_name in DELETE_ORDER:
            connection.execute(
                text(f"DELETE FROM {table_name}")
            )

        logger.info("Inserting new records.")

        for table_name, dataframe in dataframes.items():

            dataframe.to_sql(
                name=table_name,
                con=connection,
                if_exists="append",
                index=False,
                chunksize=1000,
                method="multi",
            )

            logger.info(
                "Loaded %s rows into %s",
                len(dataframe),
                table_name,
            )

    logger.info("BANKFLOW POSTGRESQL LOAD COMPLETED.")


if __name__ == "__main__":
    main()

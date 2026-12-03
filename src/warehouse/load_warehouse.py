from src.utils.database import engine


def load_warehouse():
    connection = engine.raw_connection()
    cursor = connection.cursor()

    try:
        # Clear existing analytics data in dependency order.
        cursor.execute("DELETE FROM analytics.fact_transactions")
        cursor.execute("DELETE FROM analytics.dim_date")
        cursor.execute("DELETE FROM analytics.dim_merchants")
        cursor.execute("DELETE FROM analytics.dim_accounts")
        cursor.execute("DELETE FROM analytics.dim_customers")

        # 1. Load customer dimension.
        cursor.execute("""
            INSERT INTO analytics.dim_customers (
                customer_id, first_name, last_name,
                email, phone, date_of_birth, city, country
            )
            SELECT
                customer_id, first_name, last_name,
                email, phone, NULLIF(date_of_birth, '')::DATE,
                city, country
            FROM customers
            ORDER BY customer_id
        """)

        # 2. Load account dimension.
        cursor.execute("""
            INSERT INTO analytics.dim_accounts (
                account_id, customer_id, account_type,
                account_status, balance, opened_date
            )
            SELECT
                account_id, customer_id, account_type,
                account_status, balance::NUMERIC(18,2),
                NULLIF(opened_date, '')::DATE
            FROM accounts
            ORDER BY account_id
        """)

        # 3. Load merchant dimension.
        cursor.execute("""
            INSERT INTO analytics.dim_merchants (
                merchant_id, merchant_name,
                merchant_category, city, country
            )
            SELECT
                merchant_id, merchant_name,
                merchant_category, city, country
            FROM merchants
            ORDER BY merchant_id
        """)

        # 4. Generate a continuous calendar date dimension.
        cursor.execute("""
            INSERT INTO analytics.dim_date (
                date_key, full_date, year, quarter,
                month, month_name, day,
                day_of_week, day_name, is_weekend
            )
            SELECT
                TO_CHAR(d::DATE, 'YYYYMMDD')::INTEGER,
                d::DATE,
                EXTRACT(YEAR FROM d)::INTEGER,
                EXTRACT(QUARTER FROM d)::INTEGER,
                EXTRACT(MONTH FROM d)::INTEGER,
                TO_CHAR(d, 'FMMonth'),
                EXTRACT(DAY FROM d)::INTEGER,
                EXTRACT(ISODOW FROM d)::INTEGER,
                TO_CHAR(d, 'FMDay'),
                EXTRACT(ISODOW FROM d) IN (6, 7)
            FROM GENERATE_SERIES(
                (SELECT MIN(transaction_date::DATE) FROM transactions),
                (SELECT MAX(transaction_date::DATE) FROM transactions),
                INTERVAL '1 day'
            ) AS d
        """)

        # 5. Load transaction fact table.
        # Resolve all surrogate keys through dimension joins.
        cursor.execute("""
            INSERT INTO analytics.fact_transactions (
                transaction_id, customer_key, account_key,
                merchant_key, date_key, transaction_timestamp,
                transaction_type, amount, payment_method, status
            )
            SELECT
                t.transaction_id,
                dc.customer_key,
                da.account_key,
                dm.merchant_key,
                TO_CHAR(t.transaction_date::DATE, 'YYYYMMDD')::INTEGER,
                t.transaction_timestamp::TIMESTAMP,
                t.transaction_type,
                t.amount::NUMERIC(18,2),
                t.payment_method,
                t.status
            FROM transactions t
            JOIN accounts a
                ON t.account_id = a.account_id
            JOIN analytics.dim_customers dc
                ON a.customer_id = dc.customer_id
            JOIN analytics.dim_accounts da
                ON t.account_id = da.account_id
            JOIN analytics.dim_merchants dm
                ON t.merchant_id = dm.merchant_id
        """)

        # Verify that every source transaction was loaded.
        cursor.execute("SELECT COUNT(*) FROM transactions")
        source_count = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM analytics.fact_transactions")
        fact_count = cursor.fetchone()[0]

        if source_count != fact_count:
            raise ValueError(
                f"Transaction count mismatch: "
                f"source={source_count}, fact={fact_count}"
            )

        # Collect final dimension counts.
        tables = [
            "dim_customers",
            "dim_accounts",
            "dim_merchants",
            "dim_date",
            "fact_transactions"
        ]

        counts = {}

        for table in tables:
            cursor.execute(
                f"SELECT COUNT(*) FROM analytics.{table}"
            )
            counts[table] = cursor.fetchone()[0]

        connection.commit()

        print("\nBANKFLOW ANALYTICS WAREHOUSE LOADED")
        for table, count in counts.items():
            print(f"{table}: {count:,}")

        print("\nTransaction verification: PASSED")

    except Exception:
        connection.rollback()
        print("Warehouse loading failed. Changes rolled back.")
        raise

    finally:
        cursor.close()
        connection.close()


if __name__ == "__main__":
    load_warehouse()

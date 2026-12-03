
from datetime import datetime

from airflow import DAG
from airflow.operators.bash import BashOperator


with DAG(
    dag_id="bankflow_pipeline",
    start_date=datetime(2026, 8, 18),
    schedule=None,
    catchup=False,
    tags=["bankflow", "data-engineering", "postgresql"],
) as dag:

    generate_data = BashOperator(
        task_id="generate_data",
        bash_command="python /opt/airflow/src/ingestion/generate_data.py",
    )

    validate_data = BashOperator(
        task_id="validate_data",
        bash_command="python /opt/airflow/src/validation/validate_data.py",
    )

    transform_data = BashOperator(
        task_id="transform_data",
        bash_command="python /opt/airflow/src/transformation/transform_data.py",
    )

    load_postgres = BashOperator(
        task_id="load_postgres",
        bash_command="python -m src.loading.load_to_postgres",
        cwd="/opt/airflow",
    )

    verify_postgres = BashOperator(
        task_id="verify_postgres",
        bash_command="""
        python -c "
from sqlalchemy import text
from src.utils.database import engine

expected = {
    'customers': 1000,
    'accounts': 1500,
    'merchants': 200,
    'transactions': 50000,
}

with engine.connect() as connection:
    for table, expected_count in expected.items():
        actual = connection.execute(
            text(f'SELECT COUNT(*) FROM {table}')
        ).scalar()

        print(f'{table}: {actual} rows')

        if actual != expected_count:
            raise ValueError(
                f'{table}: expected {expected_count}, got {actual}'
            )

print('BANKFLOW POSTGRESQL VERIFICATION PASSED')
"
        """,
        cwd="/opt/airflow",
    )

    generate_data >> validate_data >> transform_data
    transform_data >> load_postgres >> verify_postgres

    load_warehouse = BashOperator(
        task_id="load_warehouse",
        bash_command="python -m src.warehouse.load_warehouse",
        cwd="/opt/airflow",
    )

    verify_postgres >> load_warehouse

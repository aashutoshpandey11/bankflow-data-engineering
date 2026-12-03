# BankFlow - Banking Data Engineering & Analytics Pipeline

An end-to-end data engineering project that generates, validates, transforms, and loads synthetic banking transaction data into a PostgreSQL analytics warehouse. The pipeline is orchestrated using Apache Airflow and Docker, with Power BI dashboards for analytics and reporting.

## Project Overview

BankFlow demonstrates a complete data engineering workflow, from data generation to analytical reporting.

The project processes **50,000 synthetic banking transactions** and builds a structured analytics warehouse using PostgreSQL.

### Key Features

- Automated synthetic banking data generation using Python and Faker
- Data validation and transformation with Pandas
- PostgreSQL database loading and verification
- Automated pipeline orchestration using Apache Airflow
- Docker-based environment for running Airflow services
- Dimensional data warehouse with fact and dimension tables
- SQL queries for business and transaction analysis
- Power BI dashboard with four analytical report pages

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data generation and processing |
| Pandas | Data transformation |
| PostgreSQL | Database and analytics warehouse |
| Apache Airflow | Workflow orchestration |
| Docker | Containerization |
| SQL | Data analysis and warehouse queries |
| Power BI | Data visualization and reporting |
| Faker | Synthetic data generation |

## Pipeline Architecture

```text
Synthetic Data Generation
          |
          v
     Data Validation
          |
          v
   Data Transformation
          |
          v
   PostgreSQL Loading
          |
          v
   Database Verification
          |
          v
 Analytics Warehouse Loading
          |
          v
     Power BI Dashboard
```

## Airflow Pipeline

The project uses an Apache Airflow DAG named `bankflow_pipeline`.

The DAG contains six sequential tasks:

1. **generate_data** - Generates synthetic banking data.
2. **validate_data** - Checks data quality, missing values, duplicates, and relationships.
3. **transform_data** - Cleans and prepares the data for loading.
4. **load_postgres** - Loads processed data into PostgreSQL.
5. **verify_postgres** - Verifies the loaded database records.
6. **load_warehouse** - Builds the analytics warehouse tables.

### Successful Pipeline Execution

The complete six-task Airflow pipeline was successfully executed.

The warehouse loading task reported:

| Warehouse Table | Records |
|---|---:|
| dim_customers | 1,000 |
| dim_accounts | 1,500 |
| dim_merchants | 200 |
| dim_date | 366 |
| fact_transactions | 50,000 |

**Transaction verification: PASSED**

## Analytics Warehouse

The project uses a dimensional warehouse structure with:

**Dimension tables**

- `analytics.dim_customers`
- `analytics.dim_accounts`
- `analytics.dim_merchants`
- `analytics.dim_date`

**Fact table**

- `analytics.fact_transactions`

This structure supports analytical queries across customers, accounts, merchants, dates, and transactions.

## SQL Analytics

The project includes SQL queries for:

- Monthly transaction analysis
- Top merchant analysis
- Category-based transaction analysis
- Customer transaction analysis
- Transaction status analysis

SQL files are available in the `sql/analytics/` directory.

## Power BI Dashboard

The Power BI report contains four pages:

1. **Overview** - Key performance indicators and overall transaction insights.
2. **Category Analysis** - Transaction activity across merchant categories.
3. **Customer Analysis** - Customer-level transaction insights.
4. **Transaction Status Analysis** - Analysis of completed, pending, and failed transactions.

The dashboard connects to the PostgreSQL analytics warehouse.

Report file: `BankFlow_Analytics_Dashboard.pbix`

## Project Structure

```text
bankflow-data-engineering/
│
├── config/
├── dags/
│   └── bankflow_pipeline.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── plugins/
├── sql/
│   ├── analytics/
│   └── warehouse/
│
├── src/
│   ├── ingestion/
│   │   └── generate_data.py
│   ├── loading/
│   │   ├── load_to_postgres.py
│   │   └── load_to_snowflake.py
│   ├── transformation/
│   │   └── transform_data.py
│   ├── utils/
│   │   └── database.py
│   ├── validation/
│   │   └── validate_data.py
│   └── warehouse/
│       └── load_warehouse.py
│
├── .dockerignore
├── .env.example
├── .gitignore
├── Dockerfile
├── docker-compose-airflow.yml
├── requirements.txt
├── check_tables.py
├── README.md
└── BankFlow_Analytics_Dashboard.pbix
```

Generated data, local environment files, database backups, Python virtual environments, and Airflow logs are excluded from Git tracking.

## Getting Started

### Prerequisites

Make sure you have installed:

- Python
- Docker Desktop
- PostgreSQL
- Git
- Power BI Desktop (for viewing the dashboard)

### 1. Clone the Repository

```powershell
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd bankflow-data-engineering
```

### 2. Configure Environment Variables

Create your local environment file from the provided example:

```powershell
Copy-Item .env.example .env
```

Open `.env` and update the PostgreSQL configuration:

```env
DB_HOST=host.docker.internal
DB_PORT=5432
DB_NAME=your_database_name
DB_USER=your_database_user
DB_PASSWORD=your_database_password
```

Make sure your PostgreSQL database is running and accessible from Docker.

The project uses `host.docker.internal` to connect from Airflow containers to PostgreSQL running on the host machine.

Never commit `.env` or expose your database credentials.

### 3. Start the Airflow Environment

Make sure Docker Desktop is running, then execute:

```powershell
docker compose -f docker-compose-airflow.yml up -d --build
```

Docker builds the custom Airflow image using the `Dockerfile` and installs the dependencies listed in `requirements.txt`.

### 4. Access Apache Airflow

Open the Airflow web interface:

`http://localhost:8080`

The local development configuration creates an Airflow administrator account:

- Username: `admin`
- Password: `admin`

These are development credentials. Change them before exposing the Airflow interface beyond your local environment.

### 5. Run the Pipeline

1. Log in to the Airflow web interface.
2. Locate the `bankflow_pipeline` DAG.
3. Trigger a DAG run.
4. Monitor the six tasks in the Graph or Grid view.
5. Check the task logs to review execution results.

### 6. View the Power BI Dashboard

Open `BankFlow_Analytics_Dashboard.pbix` using Power BI Desktop.

Connect to your configured PostgreSQL analytics database if prompted.

## Data Quality and Verification

The project includes validation and verification steps to check:

- Required columns
- Missing values
- Duplicate identifiers
- Referential relationships
- Transaction amount validity
- Database record counts
- Analytics warehouse transaction records

The successful pipeline execution confirmed that all six Airflow tasks completed and the warehouse transaction verification passed.

## Future Improvements

- Add automated unit and integration tests.
- Introduce incremental data loading.
- Add more advanced data quality checks.
- Improve pipeline monitoring and failure handling.
- Expand analytical reporting.

## Notes

- All banking data in this project is synthetic and does not represent real customers or financial transactions.
- PostgreSQL is the active database and analytics warehouse.
- Snowflake integration code and its dependency are retained in the project, but Snowflake is not used in the current executed pipeline.
- The project is configured primarily for local development using Docker and PostgreSQL.

## Author

**Aashutosh Pandey**

- GitHub: https://github.com/aashutoshpandey11
- LinkedIn: https://linkedin.com/in/aashutoshpandey11
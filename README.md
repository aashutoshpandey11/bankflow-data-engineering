# BankFlow – Banking Data Engineering & Analytics Pipeline

An end-to-end Data Engineering and Analytics project that generates, validates, transforms, and processes synthetic banking transaction data using Python, PostgreSQL, and Apache Airflow. The project also includes interactive dashboards, Docker-based orchestration, CI/CD automation, Infrastructure as Code, and application logging.

**BankFlow processes 50,000 synthetic banking transactions** through an automated data pipeline and loads them into a PostgreSQL analytics warehouse for reporting and analysis.

## Live Dashboard

**[Open BankFlow Analytics Dashboard](https://bankflow-analytics.streamlit.app/)**

The interactive Streamlit dashboard connects to a cloud-hosted PostgreSQL database and provides insights into banking transactions.

## Project Overview

BankFlow demonstrates an end-to-end data engineering workflow, from synthetic data generation to analytics and dashboard deployment.

### Key Features

- Synthetic banking data generation using Python and Faker.
- Data validation and transformation using Pandas.
- PostgreSQL database loading and verification.
- Automated workflow orchestration using Apache Airflow.
- Docker and Docker Compose for containerized services.
- Dimensional data warehouse with fact and dimension tables.
- SQL queries for business and transaction analysis.
- Power BI dashboard for analytical reporting.
- Interactive Streamlit dashboard using Plotly.
- Neon PostgreSQL for cloud database hosting.
- GitHub Actions for continuous integration.
- Azure Bicep for Infrastructure as Code validation.
- Centralized Python logging for application monitoring.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12.6 | Data generation and processing |
| Pandas | Data transformation |
| PostgreSQL | Database and analytics warehouse |
| Apache Airflow | Workflow orchestration |
| Docker | Containerization |
| Docker Compose | Multi-container environment |
| SQL | Data analysis and warehouse queries |
| Faker | Synthetic data generation |
| Power BI | Business intelligence and reporting |
| Streamlit | Interactive web dashboard |
| Plotly | Interactive data visualizations |
| Neon | Cloud-hosted PostgreSQL database |
| Git and GitHub | Version control and source code management |
| GitHub Actions | CI/CD and automated validation |
| Pytest | Automated testing |
| Azure Bicep | Infrastructure as Code |
| Python Logging | Application monitoring and debugging |

## System Architecture

```text
              SYNTHETIC DATA
              Python + Faker
                    |
                    v
              DATA VALIDATION
                    |
                    v
             TRANSFORMATION
                Pandas
                    |
                    v
             POSTGRESQL
              Data Loading
                    |
                    v
          DATABASE VERIFICATION
                    |
                    v
          ANALYTICS WAREHOUSE
          Fact & Dimension Tables
                    |
             +------+------+
             |             |
             v             v
         POWER BI       STREAMLIT
         Reporting      Dashboard
                            |
                            v
                     PLOTLY CHARTS
```

### DevOps and Deployment Workflow

```text
       DEVELOPER CHANGES
              |
              v
        GITHUB REPOSITORY
              |
              v
       GITHUB ACTIONS CI
              |
       +------+------+
       |             |
       v             v
   PYTHON TESTS   BICEP VALIDATION
       |             |
       +------+------+
              |
              v
       VALIDATION RESULTS

       STREAMLIT CLOUD
              |
              v
       BANKFLOW DASHBOARD
              |
              v
       NEON POSTGRESQL
```

## Data Engineering Pipeline

The project uses an Apache Airflow DAG named `bankflow_pipeline`.

The DAG contains six sequential tasks:

1. **generate_data** – Generates synthetic banking data.
2. **validate_data** – Checks data quality, missing values, duplicates, and relationships.
3. **transform_data** – Cleans and prepares the data for loading.
4. **load_postgres** – Loads processed data into PostgreSQL.
5. **verify_postgres** – Verifies the loaded database records.
6. **load_warehouse** – Loads data into the analytics warehouse.

The pipeline is orchestrated using Apache Airflow and runs in a Docker-based environment.

### Successful Pipeline Execution

The complete six-task Airflow pipeline was successfully executed.

The analytics warehouse contains:

| Warehouse Table | Records |
|---|---:|
| dim_customers | 1,000 |
| dim_accounts | 1,500 |
| dim_merchants | 200 |
| dim_date | 366 |
| fact_transactions | 50,000 |

**Transaction verification: PASSED**

## Analytics Warehouse

The project uses a dimensional data warehouse structure to support analytical queries.

### Dimension Tables

- `analytics.dim_customers`
- `analytics.dim_accounts`
- `analytics.dim_merchants`
- `analytics.dim_date`

### Fact Table

- `analytics.fact_transactions`

The warehouse supports analysis across customers, accounts, merchants, dates, and transactions.

## SQL Analytics

The project includes SQL queries for:

- Monthly transaction analysis.
- Top merchant analysis.
- Category-based transaction analysis.
- Customer transaction analysis.
- Transaction status analysis.

SQL files are available in the `sql/analytics/` directory.

## Dashboards and Reporting

### Streamlit Analytics Dashboard

The Streamlit dashboard provides interactive visualizations of the banking transaction warehouse.

Features include:

- Transaction KPIs.
- Transaction amount analysis.
- Transaction status analysis.
- Merchant and category analysis.
- Interactive Plotly charts.
- PostgreSQL data integration.

**Live application:** [BankFlow Analytics](https://bankflow-analytics.streamlit.app/)

### Power BI Dashboard

The Power BI report contains four analytical pages:

1. **Overview** – Key performance indicators and overall transaction insights.
2. **Category Analysis** – Transaction activity across merchant categories.
3. **Customer Analysis** – Customer-level transaction insights.
4. **Transaction Status Analysis** – Completed, pending, and failed transaction analysis.

Report file: `BankFlow_Analytics_Dashboard.pbix`

## DevOps and CI/CD

BankFlow incorporates DevOps practices to automate validation and improve application reliability.

### Docker and Docker Compose

- Containerized the Airflow environment.
- Used Docker Compose to manage multiple services.
- Created a custom Dockerfile for the Airflow environment.

### GitHub Actions

Implemented a GitHub Actions workflow to automate:

- Python dependency installation.
- Python compilation checks.
- Pytest execution.
- Azure Bicep template validation.
- Bicep linting and build checks.

Workflow configuration: `.github/workflows/ci.yml`

### Infrastructure as Code – Azure Bicep

Created Azure Bicep templates to define infrastructure configuration.

The current template includes:

- Azure Storage Account.
- Standard locally redundant storage configuration.
- HTTPS-only traffic.
- Minimum TLS version configuration.
- Public blob access disabled.

The Bicep templates have been validated locally and through GitHub Actions.

**Note:** Azure resources have not been deployed. The project currently demonstrates Infrastructure as Code development and validation.

## Application Logging and Monitoring

Implemented centralized Python logging to improve application debugging and operational visibility.

The logging implementation includes:

- Timestamps.
- Log severity levels.
- Module names.
- PostgreSQL connection status.
- Database query results.
- Dashboard startup events.
- Transaction data-loading events.
- Exception logging for database and dashboard errors.

Example application logs:

```text
2026-12-07 11:24:50 | INFO | __main__ |
Loading transaction data from PostgreSQL.

2026-12-07 11:24:54 | INFO | __main__ |
Successfully loaded 50000 transactions.
```

Logging is available in the local terminal and Streamlit Cloud application logs.

## Cloud Infrastructure

The project uses:

| Service | Purpose |
|---|---|
| Neon PostgreSQL | Cloud-hosted analytics database |
| Streamlit Community Cloud | Public dashboard hosting |
| GitHub | Source code and version control |
| GitHub Actions | Automated CI workflow |

The Streamlit dashboard is deployed separately from the local Docker-based Airflow environment.

## Project Structure

```text
bankflow-data-engineering/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── dashboard/
│   ├── app.py
│   └── requirements.txt
│
├── dags/
│   └── bankflow_pipeline.py
│
├── infra/
│   └── azure/
│       ├── main.bicep
│       └── dev.bicepparam
│
├── sql/
│   ├── analytics/
│   └── warehouse/
│       └── create_warehouse.sql
│
├── src/
│   ├── ingestion/
│   ├── loading/
│   │   └── load_to_postgres.py
│   ├── transformation/
│   ├── utils/
│   │   ├── database.py
│   │   └── logger.py
│   ├── validation/
│   └── warehouse/
│       └── load_warehouse.py
│
├── tests/
│
├── .dockerignore
├── .env.example
├── .gitignore
├── Dockerfile
├── docker-compose-airflow.yml
├── requirements.txt
├── README.md
└── BankFlow_Analytics_Dashboard.pbix
```

*The structure above highlights the main project components.*

## Getting Started

### Prerequisites

Install the following tools:

- Python 3.12
- Docker Desktop
- PostgreSQL
- Git
- Power BI Desktop (optional, for viewing the Power BI report)

### 1. Clone the Repository

```powershell
git clone https://github.com/aashutoshpandey11/bankflow-data-engineering.git

cd bankflow-data-engineering
```

### 2. Configure Environment Variables

Create a local environment file:

```powershell
Copy-Item .env.example .env
```

Update the PostgreSQL configuration in `.env` with your own local database credentials.

Example configuration:

```env
DB_HOST=host.docker.internal
DB_PORT=5432
DB_NAME=your_database_name
DB_USER=your_database_user
DB_PASSWORD=your_database_password
```

The `host.docker.internal` hostname allows Docker containers to connect to PostgreSQL running on the host machine.

Make sure PostgreSQL is running and accessible.

**Security:** Never commit `.env` files, database passwords, or other credentials to GitHub.

### 3. Start the Airflow Environment

Make sure Docker Desktop is running.

Execute:

```powershell
docker compose -f docker-compose-airflow.yml up -d --build
```

Docker builds the custom Airflow image using the project Dockerfile and starts the configured services.

### 4. Access Apache Airflow

Open:

```text
http://localhost:8080
```

Log in using the Airflow administrator credentials configured for your local environment.

### 5. Run the Pipeline

1. Locate the `bankflow_pipeline` DAG.
2. Enable the DAG if required.
3. Trigger a DAG run.
4. Monitor the six tasks in the Graph or Grid view.
5. Review task logs to inspect execution results.

### 6. Run the Streamlit Dashboard Locally

Install dashboard dependencies:

```powershell
pip install -r dashboard/requirements.txt
```

Start the application:

```powershell
streamlit run dashboard/app.py
```

Configure the appropriate PostgreSQL connection settings before starting the dashboard.

### 7. View the Power BI Dashboard

Open `BankFlow_Analytics_Dashboard.pbix` using Power BI Desktop.

Connect to the appropriate PostgreSQL analytics database if prompted.

## Data Quality and Testing

The project includes validation and verification steps for:

- Required columns.
- Missing values.
- Duplicate identifiers.
- Referential relationships.
- Transaction amount validity.
- Database record counts.
- Analytics warehouse transaction records.

Automated tests are maintained in the `tests/` directory and executed through the GitHub Actions CI workflow.

The successful pipeline execution confirmed that all six Airflow tasks completed and the warehouse transaction verification passed.

## Future Improvements

Potential improvements include:

- Expand automated unit and integration test coverage.
- Implement incremental data loading.
- Add database health checks.
- Introduce more advanced data quality checks.
- Improve pipeline failure notifications and recovery.
- Expand analytical reporting.
- Deploy the Azure infrastructure when an appropriate environment is available.

## Notes

- All banking data is synthetic and does not represent real customers or financial transactions.
- PostgreSQL is the active database and analytics warehouse.
- Neon PostgreSQL is used for the deployed dashboard.
- The Airflow pipeline is configured for local Docker-based execution.
- Azure Bicep templates are validated but Azure infrastructure has not been deployed.
- Streamlit Community Cloud hosts the public analytics dashboard.
- Credentials and environment files must remain outside version control.

## Author

**Aashutosh Pandey**

- GitHub: [aashutoshpandey11](https://github.com/aashutoshpandey11)
- LinkedIn: [Aashutosh Pandey](https://linkedin.com/in/aashutoshpandey11)
- Project Repository: [BankFlow Data Engineering](https://github.com/aashutoshpandey11/bankflow-data-engineering)

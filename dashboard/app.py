import sys
from pathlib import Path

import streamlit as st
import pandas as pd
import plotly.express as px
from sqlalchemy import text

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from src.utils.logger import get_logger
from src.utils.database import engine

logger = get_logger(__name__)
logger.info("BankFlow Analytics dashboard started.")


st.set_page_config(
    page_title="BankFlow Analytics",
    page_icon="🏦",
    layout="wide",
)

st.title("🏦 BankFlow Analytics Dashboard")
st.caption("Banking transactions | PostgreSQL Analytics Warehouse")

# Load data
@st.cache_data(ttl=300)
def load_data():
    logger.info("Loading transaction data from PostgreSQL.")

    query = """
        SELECT
            f.transaction_id,
            f.transaction_timestamp,
            f.amount,
            f.status,
            f.transaction_type,
            f.payment_method,
            c.customer_id,
            m.merchant_name,
            m.merchant_category,
            d.year,
            d.month,
            d.month_name
        FROM analytics.fact_transactions f
        JOIN analytics.dim_customers c
            ON f.customer_key = c.customer_key
        JOIN analytics.dim_merchants m
            ON f.merchant_key = m.merchant_key
        JOIN analytics.dim_date d
            ON f.date_key = d.date_key
    """

    try:
        with engine.connect() as connection:
            df = pd.read_sql(text(query), connection)

        logger.info(
            "Successfully loaded %s transactions.",
            len(df),
        )

        return df

    except Exception:
        logger.exception("Failed to load transaction data.")
        raise


try:
    df = load_data()

    if df.empty:
        st.warning("No transaction data found.")
        st.stop()

    df["transaction_timestamp"] = pd.to_datetime(
        df["transaction_timestamp"]
    )

    # Sidebar filters
    st.sidebar.header("Dashboard Filters")

    min_date = df["transaction_timestamp"].min().date()
    max_date = df["transaction_timestamp"].max().date()

    selected_dates = st.sidebar.date_input(
        "Transaction date range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date,
    )

    categories = sorted(df["merchant_category"].dropna().unique())

    selected_categories = st.sidebar.multiselect(
        "Merchant categories",
        options=categories,
        default=categories,
    )

    if len(selected_dates) == 2:
        start_date, end_date = selected_dates

        filtered_df = df[
            (df["transaction_timestamp"].dt.date >= start_date)
            & (df["transaction_timestamp"].dt.date <= end_date)
        ]
    else:
        filtered_df = df.copy()

    filtered_df = filtered_df[
        filtered_df["merchant_category"].isin(selected_categories)
    ]

    # KPI calculations
    total_transactions = len(filtered_df)
    total_value = filtered_df["amount"].sum()
    average_value = (
        filtered_df["amount"].mean() if total_transactions else 0
    )
    completed = (
        filtered_df["status"].str.lower() == "completed"
    ).sum()

    # KPI cards
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Transactions", f"{total_transactions:,}")
    col2.metric("Transaction Value", f"{total_value:,.2f}")
    col3.metric("Average Transaction", f"{average_value:,.2f}")
    col4.metric(
        "Completed Transactions",
        f"{completed:,}",
    )

    st.divider()

    # Monthly transaction trend
    st.subheader("Monthly Transaction Trend")

    monthly = (
        filtered_df.groupby(["year", "month", "month_name"])
        .agg(
            total_transactions=("transaction_id", "count"),
            transaction_value=("amount", "sum"),
        )
        .reset_index()
        .sort_values(["year", "month"])
    )

    if not monthly.empty:
        monthly["period"] = (
            monthly["month_name"] + " " + monthly["year"].astype(str)
        )

        fig_monthly = px.line(
            monthly,
            x="period",
            y="transaction_value",
            markers=True,
            title="Monthly Transaction Value",
            labels={
                "period": "Month",
                "transaction_value": "Transaction Value",
            },
        )
        st.plotly_chart(fig_monthly, width="stretch")

    # Status and category charts
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Transaction Status")

        status_data = (
            filtered_df["status"]
            .str.title()
            .value_counts()
            .reset_index()
        )
        status_data.columns = ["Status", "Transactions"]

        if not status_data.empty:
            fig_status = px.pie(
                status_data,
                names="Status",
                values="Transactions",
                hole=0.45,
            )
            st.plotly_chart(fig_status, width="stretch")

    with col2:
        st.subheader("Merchant Category Analysis")

        category_data = (
            filtered_df.groupby("merchant_category")["amount"]
            .sum()
            .reset_index()
            .sort_values("amount", ascending=False)
        )

        if not category_data.empty:
            fig_category = px.bar(
                category_data,
                x="merchant_category",
                y="amount",
                title="Transaction Value by Category",
                labels={
                    "merchant_category": "Category",
                    "amount": "Transaction Value",
                },
            )
            st.plotly_chart(fig_category, width="stretch")

    # Top merchants
    st.subheader("Top 10 Merchants")

    top_merchants = (
        filtered_df.groupby("merchant_name")
        .agg(
            transactions=("transaction_id", "count"),
            transaction_value=("amount", "sum"),
        )
        .reset_index()
        .sort_values("transaction_value", ascending=False)
        .head(10)
    )

    st.dataframe(top_merchants, width="stretch")

    # Raw transaction data
    with st.expander("Explore Transaction Records"):
        st.dataframe(
            filtered_df.sort_values(
                "transaction_timestamp", ascending=False
            ),
            width="stretch",
        )

    st.caption("Data source: BankFlow PostgreSQL Analytics Warehouse")

except Exception:
    logger.exception(
        "BankFlow dashboard encountered an unexpected error."
    )
    st.error(
        "Unable to load BankFlow analytics data. Please try again later."
    )


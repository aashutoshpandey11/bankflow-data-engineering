
import os

import streamlit as st
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL, make_url
from src.utils.logger import get_logger

load_dotenv()

logger = get_logger(__name__)


# Prefer the DATABASE_URL environment variable.
# If unavailable, read it from Streamlit Cloud secrets.
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    try:
        DATABASE_URL = st.secrets.get("DATABASE_URL")
    except Exception:
        DATABASE_URL = None

# Fall back to the existing local .env configuration.
if DATABASE_URL:
    database_url = make_url(DATABASE_URL)

    if database_url.drivername in ("postgresql", "postgres"):
        database_url = database_url.set(
            drivername="postgresql+psycopg2"
        )

    engine = create_engine(
        database_url,
        pool_pre_ping=True,
    )
else:
    DB_HOST = os.getenv("DB_HOST")
    DB_PORT = os.getenv("DB_PORT", "5432")
    DB_NAME = os.getenv("DB_NAME")
    DB_USER = os.getenv("DB_USER")
    DB_PASSWORD = os.getenv("DB_PASSWORD")

    local_url = URL.create(
        drivername="postgresql+psycopg2",
        username=DB_USER,
        password=DB_PASSWORD,
        host=DB_HOST,
        port=int(DB_PORT),
        database=DB_NAME,
    )

    engine = create_engine(
        local_url,
        pool_pre_ping=True,
    )


def test_connection():
    try:
        with engine.connect() as connection:
            result = connection.execute(text("SELECT 1"))

            logger.info("PostgreSQL connection successful.")
            logger.info("Database test result: %s", result.scalar())

    except Exception:
        logger.exception("PostgreSQL connection failed.")
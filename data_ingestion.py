# data_ingestion.py
import pandas as pd
from sqlalchemy import create_engine, text
import logging

logger = logging.getLogger("data_ingestion")
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

def create_db_engine(db_path: str):
    """Create a database engine given a path."""
    try:
        engine = create_engine(db_path)
        with engine.connect() as conn:
            pass
        logger.info("Database engine created successfully.")
        return engine
    except Exception as e:
        logger.error(f"Failed to create database engine. Error: {e}")
        raise

def query_data(engine, sql_query: str):
    """Run a SQL query and return a pandas DataFrame."""
    try:
        with engine.connect() as conn:
            df = pd.read_sql(text(sql_query), conn)
        if df.empty:
            raise ValueError("The query returned an empty DataFrame.")
        logger.info("Query executed successfully.")
        return df
    except Exception as e:
        logger.error(f"Error querying data: {e}")
        raise

def read_from_web_CSV(url: str):
    """Read CSV from a web URL into a DataFrame."""
    try:
        df = pd.read_csv(url)
        logger.info("CSV file read successfully from the web.")
        return df
    except Exception as e:
        logger.error(f"Failed to read CSV from {url}. Error: {e}")
        raise



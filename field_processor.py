# field_processor.py
import logging
from data_ingestion import create_db_engine, query_data

class FieldDataProcessor:
    def __init__(self, db_path="sqlite:///student_data.db", sql_query="SELECT * FROM students"):
        self.db_path = db_path
        self.sql_query = sql_query
        self.df = None
        logging.basicConfig(level=logging.INFO)

    def ingest_sql_data(self):
        try:
            engine = create_db_engine(self.db_path)
            df = query_data(engine, self.sql_query)
            if df is not None:
                self.df = df
                logging.info("Successfully loaded data.")
            else:
                logging.warning("Query returned no results.")
        except Exception as e:
            logging.error(f"Failed to ingest SQL data: {e}")
            self.df = None

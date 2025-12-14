{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "18f0fcbd-78d1-4da1-9ccd-daae9591033e",
   "metadata": {},
   "outputs": [],
   "source": [
    "# data_ingestion.py\n",
    "import pandas as pd\n",
    "from sqlalchemy import create_engine, text\n",
    "\n",
    "def create_db_engine(db_path: str):\n",
    "    \"\"\"Create a database engine given a path.\"\"\"\n",
    "    return create_engine(db_path)\n",
    "\n",
    "def query_data(engine, sql_query: str):\n",
    "    \"\"\"Run a SQL query and return a pandas DataFrame.\"\"\"\n",
    "    with engine.connect() as conn:\n",
    "        return pd.read_sql(text(sql_query), conn)\n",
    "\n",
    "def read_from_web_CSV(url: str):\n",
    "    \"\"\"Read CSV from a web URL into a DataFrame.\"\"\"\n",
    "    return pd.read_csv(url)\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "44cee9a5-690e-4ff6-bd91-7d3c737c14d7",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python [conda env:base] *",
   "language": "python",
   "name": "conda-base-py"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.13.5"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}

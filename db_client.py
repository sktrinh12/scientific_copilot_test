import sqlite3
import pandas as pd
from config import DB_FILE


def run_query(query):
    with sqlite3.connect(DB_FILE) as conn:
        df = pd.read_sql_query(query, conn)

    if df.empty:
            return "Query returned no results."
    return df.to_string()

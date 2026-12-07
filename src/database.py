import sqlite3
from pathlib import Path
import pandas as pd

DB_PATH = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "enterprise.db"
)

def get_connection() -> sqlite3.Connection:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    return sqlite3.connect(DB_PATH)

def save_sales_data(df: pd.DataFrame) -> None:
    connection = get_connection()
    try:
        df.to_sql(
            "sales",
            connection,
            if_exists="replace",
            index=False
        )
    finally:
        connection.close()

def get_sales_data() -> pd.DataFrame:
    connection = get_connection()

    try:
        return pd.read_sql_query(
            "select * from sales",
            connection
        )
    finally:
        connection.close()
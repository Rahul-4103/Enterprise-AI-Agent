import pandas as pd

def load_data(file) -> pd.DataFrame:
    df = pd.read_csv(file)
    required_colums={
        "order_id",
        "product",
        "region",
        "quantity",
        "price"
    }

    if not required_colums.issubset(df.columns):
        raise ValueError("Required Columns are missing.")

    df = df.dropna(subset=list(required_colums))

    df["quantity"] = pd.to_numeric(df["quantity"])
    df["price"] = pd.to_numeric(df["price"])

    if df.empty:
        raise ValueError("No valid sales record found.")

    df["revenue"] = df["quantity"] * df["price"]
    return df

def get_summary(df: pd.DataFrame) -> dict:
    return {
        "total_revenue": float(df["revenue"].sum()),
        "total_orders": float(df["order_id"].nunique()),
        "total_regions": float(df["region"].nunique())
    }

def revenue_by_region(df: pd.DataFrame):
    return df.groupby("region")["revenue"].sum()
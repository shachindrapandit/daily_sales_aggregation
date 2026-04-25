import pandas as pd
import logging

def aggregate_daily_sales(input_path, output_path):
    df = pd.read_csv(input_path)

    # Validation
    if df.empty:
        raise ValueError("Input data is empty")

    if df['amount'].isnull().any():
        logging.warning("Missing amounts found")

    df['order_date'] = pd.to_datetime(df['order_date'])
    df['amount'] = df['amount'].astype(float)

    daily_sales = df.groupby('order_date').agg(
        total_revenue=('amount', 'sum'),
        total_orders=('order_id', 'count'),
        avg_order_value=('amount', 'mean')
    ).reset_index()

    daily_sales.to_csv(output_path, index=False)

    return df, daily_sales


def top_products(df):   # MUST be at top level
    top = df.groupby('product_id').agg(
        total_sales=('amount', 'sum'),
        total_orders=('order_id', 'count')
    ).reset_index().sort_values(by='total_sales', ascending=False)

    print("\n Top Products:")
    print(top)

    return top
from src.aggregate import aggregate_daily_sales, top_products
import logging

logging.basicConfig(level=logging.INFO)

if __name__ == "__main__":
    logging.info("Starting aggregation job...")

    df, daily_sales = aggregate_daily_sales(
        input_path="data/orders_cleaned.csv",
        output_path="output/daily_sales.csv"
    )

    top_products(df)

    logging.info("Aggregation job completed successfully!")
import pandas as pd
from pathlib import Path


# Find the project folder
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Define input and output paths
RAW_FILE = PROJECT_DIR / "data" / "raw" / "da_realestate_listings.csv"
PROCESSED_DIR = PROJECT_DIR / "data" / "processed"
OUTPUT_FILE = PROCESSED_DIR / "cleaned_realestate_listings.csv"


def load_data():
    """Load the raw real estate dataset."""

    print("Loading real estate dataset...")

    df = pd.read_csv(RAW_FILE)

    print(f"Loaded {len(df)} records.")

    return df


def clean_data(df):
    """Clean and prepare the dataset."""

    print("Cleaning dataset...")

    # Convert listing date into datetime format
    df["listed_date"] = pd.to_datetime(
        df["listed_date"],
        errors="coerce"
    )

    # Remove duplicate records
    df = df.drop_duplicates()

    # Remove rows with missing essential values
    essential_columns = [
        "listing_id",
        "city",
        "locality",
        "type",
        "price_per_sqft",
        "transaction_type"
    ]

    df = df.dropna(subset=essential_columns)

    # Keep valid positive property prices and areas
    df = df[
        (df["price_per_sqft"] > 0) &
        (df["area_sqft"] > 0)
    ]

    print(f"Cleaned dataset contains {len(df)} records.")

    return df


def calculate_baseline_metrics(df):
    """Calculate baseline business metrics."""

    sale_df = df[df["transaction_type"] == "Sale"].copy()

    total_listings = len(df)
    sale_listings = len(sale_df)
    rental_listings = len(df[df["transaction_type"] == "Rent"])

    sold_listings = len(sale_df[sale_df["sold"] == 1])

    sold_rate = (
        sold_listings / sale_listings * 100
        if sale_listings > 0 else 0
    )

    average_price = (
        sale_df["price_per_sqft"].mean()
        if sale_listings > 0 else 0
    )

    median_price = (
        sale_df["price_per_sqft"].median()
        if sale_listings > 0 else 0
    )

    metrics = {
        "Total Listings": total_listings,
        "Sale Listings": sale_listings,
        "Rental Listings": rental_listings,
        "Sold Properties": sold_listings,
        "Sold Rate (%)": round(sold_rate, 2),
        "Average Sale Price per Sq.Ft.": round(average_price, 2),
        "Median Sale Price per Sq.Ft.": round(median_price, 2)
    }

    return metrics


def save_data(df):
    """Save the cleaned dataset."""

    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    df.to_csv(OUTPUT_FILE, index=False)

    print(f"Cleaned data saved to: {OUTPUT_FILE}")


def main():

    df = load_data()

    cleaned_df = clean_data(df)

    metrics = calculate_baseline_metrics(cleaned_df)

    print("\nBASELINE BUSINESS METRICS")
    print("------------------------")

    for metric, value in metrics.items():
        print(f"{metric}: {value}")

    save_data(cleaned_df)

    print("\nData pipeline completed successfully!")


if __name__ == "__main__":
    main()
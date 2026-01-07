"""Run a small demo reproducing the notebook's EDA steps.
This script reads files from the `data/` folder and prints summaries.
"""
from pathlib import Path
import pandas as pd
import numpy as np

DATA_DIR = Path(__file__).parent / "data"


def main():
    # Load data
    price_fp = DATA_DIR / "airbnb_price.csv"
    room_fp = DATA_DIR / "airbnb_room_type.xlsx"
    review_fp = DATA_DIR / "airbnb_last_review.tsv"

    # Check files exist and give a helpful error if not
    missing = [str(p) for p in (price_fp, room_fp, review_fp) if not p.exists()]
    if missing:
        raise FileNotFoundError(f"Missing data files: {', '.join(missing)}. Ensure you run from the repository root or that the `data/` folder is present.")

    print("Reading data files from:", DATA_DIR)
    airbnb_price = pd.read_csv(price_fp)
    airbnb_room_type = pd.read_excel(room_fp, engine="openpyxl")
    airbnb_last_review = pd.read_csv(review_fp, sep="\t")

    # Merge
    airbnb_listings = pd.merge(airbnb_price, airbnb_room_type, on="listing_id")
    airbnb_listings = pd.merge(airbnb_listings, airbnb_last_review, on="listing_id")

    print("\nMerged dataframe shape:", airbnb_listings.shape)
    print("\nSample rows:\n", airbnb_listings.head().to_string(index=False))

    # Clean / transform
    # Remove trailing " dollars" and convert to numeric
    if airbnb_listings['price'].dtype == object:
        airbnb_listings["price"] = (
            airbnb_listings["price"].str.replace(" dollars", "", regex=False)
            .str.replace(",", "", regex=False)
        )
    airbnb_listings["price"] = pd.to_numeric(airbnb_listings["price"], errors="coerce")

    airbnb_listings["room_type"] = airbnb_listings["room_type"].str.lower()
    airbnb_listings["last_review"] = pd.to_datetime(airbnb_listings['last_review'], format='%B %d %Y', errors='coerce')

    # Basic analysis
    lowest_price_listing = airbnb_listings.nsmallest(10, "price")[['listing_id', 'price']]
    highest_price_listing = airbnb_listings.nlargest(10, "price")[['listing_id', 'price']]

    print("\nTop 10 Lowest Prices:\n", lowest_price_listing.to_string(index=False))
    print("\nTop 10 Highest Prices:\n", highest_price_listing.to_string(index=False))

    first_reviewed = airbnb_listings["last_review"].min()
    last_reviewed = airbnb_listings["last_review"].max()
    nb_private_rooms = (airbnb_listings["room_type"] == "private room").sum()
    avg_price = airbnb_listings["price"].mean()

    print(f"\nEarliest review: {first_reviewed.date() if pd.notnull(first_reviewed) else 'N/A'} | Latest review: {last_reviewed.date() if pd.notnull(last_reviewed) else 'N/A'}")
    print(f"Number of private rooms: {nb_private_rooms}")
    print(f"Average listing price: {avg_price:.2f}")

    review_dates = pd.DataFrame({
        'first_reviewed': [first_reviewed],
        'last_reviewed': [last_reviewed],
        'nb_private_rooms': [nb_private_rooms],
        'avg_price': [round(avg_price, 2) if not pd.isna(avg_price) else None]
    })

    print("\nReview dates summary:\n", review_dates.to_string(index=False))



if __name__ == '__main__':
    import sys
    try:
        main()
    except Exception as exc:
        # Print helpful message and exit with non-zero code so CI catches failures
        print(f"Demo failed: {exc}")
        sys.exit(1)
    sys.exit(0)

"""Run a small demo reproducing the notebook's EDA steps.
This script reads files from a data folder and prints summaries.

Changes made for testability:
- `main(data_dir=None)` accepts a path to data; falls back to `RUN_DEMO_DATA_DIR` env var or repo `data/`.
- Returns the merged DataFrame so tests can assert on results.
- Uses `logging` instead of `print`.
- Uses flexible date parsing with `pd.to_datetime(..., errors='coerce')`.
"""
from pathlib import Path
import os
import logging
import argparse
import pandas as pd
import numpy as np

logger = logging.getLogger(__name__)

# Default data directory (can be overridden via param or RUN_DEMO_DATA_DIR env var)
DEFAULT_DATA_DIR = Path(__file__).parent / "data"


def main(data_dir: str | Path | None = None) -> pd.DataFrame:
    """Run the demo EDA and return the merged DataFrame.

    Args:
        data_dir: optional path to directory containing the three input files. If None,
            the function checks the RUN_DEMO_DATA_DIR env var, then falls back to
            the repository's `data/` directory.

    Returns:
        pd.DataFrame: the merged DataFrame of listings
    """
    # Resolve data directory preference
    if data_dir is None:
        env_dir = os.getenv("RUN_DEMO_DATA_DIR")
        data_path = Path(env_dir) if env_dir else DEFAULT_DATA_DIR
    else:
        data_path = Path(data_dir)

    price_fp = data_path / "airbnb_price.csv"
    room_fp = data_path / "airbnb_room_type.xlsx"
    review_fp = data_path / "airbnb_last_review.tsv"

    # Check files exist and give a helpful error if not
    missing = [str(p) for p in (price_fp, room_fp, review_fp) if not p.exists()]
    if missing:
        raise FileNotFoundError(
            f"Missing data files: {', '.join(missing)}. Ensure `data/` exists or pass `--data-dir`/RUN_DEMO_DATA_DIR."
        )

    logger.info("Reading data files from: %s", data_path)

    airbnb_price = pd.read_csv(price_fp)
    airbnb_room_type = pd.read_excel(room_fp, engine="openpyxl")
    airbnb_last_review = pd.read_csv(review_fp, sep="\t")

    # Merge
    airbnb_listings = pd.merge(airbnb_price, airbnb_room_type, on="listing_id")
    airbnb_listings = pd.merge(airbnb_listings, airbnb_last_review, on="listing_id")

    logger.info("Merged dataframe shape: %s", airbnb_listings.shape)

    # Clean / transform
    if airbnb_listings["price"].dtype == object:
        airbnb_listings["price"] = (
            airbnb_listings["price"].str.replace(" dollars", "", regex=False).str.replace(",", "", regex=False)
        )
    airbnb_listings["price"] = pd.to_numeric(airbnb_listings["price"], errors="coerce")

    airbnb_listings["room_type"] = airbnb_listings["room_type"].str.lower()
    # Use flexible parsing to handle varied date formats
    airbnb_listings["last_review"] = pd.to_datetime(airbnb_listings["last_review"], errors="coerce")

    # Basic analysis
    lowest_price_listing = airbnb_listings.nsmallest(10, "price")[['listing_id', 'price']]
    highest_price_listing = airbnb_listings.nlargest(10, "price")[['listing_id', 'price']]

    logger.info("Top 10 Lowest Prices:\n%s", lowest_price_listing.to_string(index=False))
    logger.info("Top 10 Highest Prices:\n%s", highest_price_listing.to_string(index=False))

    first_reviewed = airbnb_listings["last_review"].min()
    last_reviewed = airbnb_listings["last_review"].max()
    nb_private_rooms = (airbnb_listings["room_type"] == "private room").sum()
    avg_price = airbnb_listings["price"].mean()

    logger.info(
        "Earliest review: %s | Latest review: %s",
        first_reviewed.date() if pd.notnull(first_reviewed) else "N/A",
        last_reviewed.date() if pd.notnull(last_reviewed) else "N/A",
    )
    logger.info("Number of private rooms: %s", nb_private_rooms)
    logger.info("Average listing price: %.2f", avg_price if not np.isnan(avg_price) else float('nan'))

    review_dates = pd.DataFrame(
        {
            "first_reviewed": [first_reviewed],
            "last_reviewed": [last_reviewed],
            "nb_private_rooms": [nb_private_rooms],
            "avg_price": [round(avg_price, 2) if not pd.isna(avg_price) else None],
        }
    )

    logger.info("Review dates summary:\n%s", review_dates.to_string(index=False))

    return airbnb_listings


def _parse_args():
    parser = argparse.ArgumentParser(description="Run a small Airbnb demo EDA")
    parser.add_argument("--data-dir", help="Path to data directory containing input files", default=None)
    parser.add_argument("--debug", help="Enable debug logging", action="store_true")
    return parser.parse_args()


if __name__ == '__main__':
    args = _parse_args()
    log_level = logging.DEBUG if args.debug else logging.INFO
    logging.basicConfig(level=log_level, format="%(levelname)s: %(message)s")
    try:
        main(args.data_dir)
    except Exception as exc:
        logger.exception("Demo failed: %s", exc)
        raise SystemExit(1)
    raise SystemExit(0)

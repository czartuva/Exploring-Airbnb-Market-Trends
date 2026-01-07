import os
import sys
import pandas as pd

# Ensure the repository root is on PYTHONPATH so tests can import top-level modules
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import run_demo


def test_run_demo_hermetic(tmp_path, caplog):
    """Hermetic test: create small sample files in tmp_path and run the demo against them."""
    # Arrange: create small sample data files
    price = pd.DataFrame({"listing_id": [1, 2], "price": ["100 dollars", "200 dollars"], "nbhood_full": ["A,B", "C,D"]})
    room = pd.DataFrame({"listing_id": [1, 2], "description": ["x", "y"], "room_type": ["Private Room", "Entire home"]})
    review = pd.DataFrame({"listing_id": [1, 2], "host_name": ["Alice", "Bob"], "last_review": ["Jan 01 2019", "2019-02-15"]})

    price_fp = tmp_path / "airbnb_price.csv"
    room_fp = tmp_path / "airbnb_room_type.xlsx"
    review_fp = tmp_path / "airbnb_last_review.tsv"

    price.to_csv(price_fp, index=False)
    room.to_excel(room_fp, index=False, engine="openpyxl")
    review.to_csv(review_fp, sep="\t", index=False)

    # Act: run the demo pointing at tmp_path
    caplog.set_level("INFO")
    df = run_demo.main(data_dir=tmp_path)

    # Assert: DataFrame has expected shape and columns
    assert df.shape[0] == 2
    assert set(["listing_id", "price", "room_type", "last_review"]).issubset(df.columns)

    # Prices were parsed as numeric and average computed in the demo without NaN
    assert pd.api.types.is_numeric_dtype(df["price"]) and df["price"].notna().all()

    # Dates parsed successfully for at least one row
    assert df["last_review"].notna().any()

import pandas as pd
import numpy as np
import sqlite3

def run_six_dimension_audit(df: pd.DataFrame) -> dict:
    """Audits raw dataframe across 6 data quality dimensions."""
    audit = {
        "1_completeness_nulls": df.isnull().sum()[df.isnull().sum() > 0].to_dict(),
        "2_uniqueness_exact_duplicates": int(df.duplicated().sum()),
        "3_validity_zero_guests": int(((df["adults"] + df["children"].fillna(0) + df["babies"]) == 0).sum()),
        "4_validity_negative_or_zero_adr": int((df["adr"] <= 0).sum()),
        "5_accuracy_extreme_adr_outliers": int((df["adr"] > 1000).sum()),
        "6_consistency_hotel_types": df["hotel"].unique().tolist()
    }
    return audit

def clean_hotel_data(filepath: str) -> tuple[pd.DataFrame, pd.DataFrame, list[str]]:
    """Cleans raw hotel booking CSV, logs steps, and splits into two relational tables."""
    log = []
    df = pd.read_csv(filepath)
    log.append(f"Loaded raw dataset: {df.shape[0]:,} rows, {df.shape[1]} columns.")

    # 1. Handle missing values
    df["children"] = df["children"].fillna(0).astype(int)
    df["country"] = df["country"].fillna("Unknown")
    df["agent"] = df["agent"].fillna(0).astype(int)
    df["company"] = df["company"].fillna(0).astype(int)
    log.append("Imputed missing values: children->0, country->'Unknown', agent/company->0.")

    # 2. Remove invalid ghost bookings (0 total guests)
    total_guests = df["adults"] + df["children"] + df["babies"]
    ghost_count = (total_guests == 0).sum()
    df = df[total_guests > 0].copy()
    log.append(f"Removed {ghost_count:,} ghost bookings where total guests == 0.")

    # 3. Filter invalid ADR (negative values or extreme >$1000 data-entry outlier)
    bad_adr = ((df["adr"] < 0) | (df["adr"] > 1000)).sum()
    df = df[(df["adr"] >= 0) & (df["adr"] <= 1000)].copy()
    log.append(f"Removed {bad_adr:,} records with negative ADR or extreme outliers (>$1,000).")

    # 4. Standardize arrival_date (YYYY-MM-DD)
    date_str = (
        df["arrival_date_year"].astype(str) + "-" +
        df["arrival_date_month"] + "-" +
        df["arrival_date_day_of_month"].astype(str)
    )
    df["arrival_date"] = pd.to_datetime(date_str, format="%Y-%B-%d").dt.strftime("%Y-%m-%d")
    df["arrival_year_month"] = pd.to_datetime(df["arrival_date"]).dt.to_period("M").astype(str)
    log.append("Created standardized ISO arrival_date and arrival_year_month columns.")

    # 5. Feature engineering: stay nights & expected revenue
    df["total_nights"] = df["stays_in_weekend_nights"] + df["stays_in_week_nights"]
    df["expected_revenue"] = (df["adr"] * df["total_nights"]).round(2)
    df["realized_revenue"] = np.where(df["is_canceled"] == 0, df["expected_revenue"], 0.0)
    log.append("Engineered total_nights, expected_revenue, and realized_revenue.")

    # 6. Create surrogate keys and split into 2 normalized tables
    df = df.reset_index(drop=True)
    df["booking_id"] = df.index + 1
    df["guest_id"] = df.index + 100001

    bookings_cols = [
        "booking_id", "guest_id", "hotel", "arrival_date", "arrival_year_month",
        "lead_time", "stays_in_weekend_nights", "stays_in_week_nights", "total_nights",
        "adr", "expected_revenue", "realized_revenue", "is_canceled",
        "market_segment", "distribution_channel", "deposit_type", "reservation_status"
    ]
    guests_cols = [
        "guest_id", "country", "customer_type", "is_repeated_guest",
        "adults", "children", "babies", "meal",
        "reserved_room_type", "assigned_room_type",
        "previous_cancellations", "previous_bookings_not_canceled",
        "booking_changes", "total_of_special_requests"
    ]

    bookings_df = df[bookings_cols].copy()
    guests_df = df[guests_cols].copy()
    log.append(f"Split into bookings ({len(bookings_df):,} rows) and guest_profiles ({len(guests_df):,} rows).")

    return bookings_df, guests_df, log

def load_to_sqlite(bookings_df: pd.DataFrame, guests_df: pd.DataFrame, db_path: str):
    """Loads clean tables into SQLite database."""
    with sqlite3.connect(db_path) as conn:
        bookings_df.to_sql("bookings", conn, if_exists="replace", index=False)
        guests_df.to_sql("guest_profiles", conn, if_exists="replace", index=False)

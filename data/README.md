# Dataset Documentation & Ethics Statement

## Data Source & Licence
* **Dataset:** Hotel Booking Demand Dataset
* **Authors:** Nuno Antonio, Ana de Almeida, and Luis Nunes (*Data in Brief*, Volume 22, February 2019, pp. 41–49)
* **Source:** Kaggle / ScienceDirect Open Data
* **Licence:** Creative Commons Attribution 4.0 International (CC BY 4.0)
* **Date Accessed:** December 11, 2026
* **Raw File:** `data/hotel_bookings.csv` (119,390 raw records)

## Table Grain & Schema (`data/hotel_revenue.db`)
The raw dataset is cleaned and normalized into two relational tables inside SQLite:

1. **`bookings` (Fact Table):**
   * **Grain:** One row per hotel reservation (`booking_id`).
   * **Key Fields:** `booking_id` (PK), `guest_id` (FK), `hotel`, `arrival_date`, `arrival_year_month`, `lead_time`, `total_nights`, `adr`, `expected_revenue`, `realized_revenue`, `is_canceled`, `market_segment`, `distribution_channel`, `deposit_type`.

2. **`guest_profiles` (Dimension Table):**
   * **Grain:** One row per reservation guest profile (`guest_id`).
   * **Key Fields:** `guest_id` (PK), `country`, `customer_type`, `is_repeated_guest`, `adults`, `children`, `babies`, `meal`, `reserved_room_type`, `assigned_room_type`, `previous_cancellations`, `total_of_special_requests`.

## Ethics and Privacy Statement (Section 3.23)
* **Personal & Sensitive Fields:** The published dataset contains **no direct Personally Identifiable Information (PII)**—guest names, email addresses, phone numbers, and payment details were already stripped by the original researchers prior to publication. Potential quasi-identifiers include `country`, travel `agent` IDs, corporate `company` IDs, and exact `reservation_status_date`.
* **De-identification & Removal:** Surrogate sequential integer keys (`booking_id` and `guest_id`) were generated during cleaning. Raw `agent` and `company` IDs and exact status timestamps were excluded from the final analytical tables and dashboard exports.
* **Aggregation in Published Outputs:** All charts, SQL summaries, Excel deliverables (`stakeholder_summary.xlsx`), and dashboard views aggregate bookings by month, hotel type, or market segment, ensuring no individual stay or guest can be re-identified.

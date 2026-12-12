# Hospitality Revenue & Channel Optimization Analysis

## Business Problem
Independent hotels lose substantial revenue to high booking cancellation rates and steep Online Travel Agency (OTA) commissions (15%–20%). Management lacks clear visibility into which booking channels, lead times, and customer segments generate realized revenue versus high-risk bookings.

## Stakeholder & Decision
* **Stakeholder:** Hotel General Manager / Revenue Director
* **Key Decisions Supported:**
  1. Tightening deposit policies for high-cancellation booking windows.
  2. Shifting marketing incentives toward direct bookings vs. third-party OTAs.
  3. Adjusting seasonal Average Daily Rates (ADR) based on demand patterns.

## Analytical Questions
1. How much potential revenue is lost to cancellations across City vs. Resort hotels?
2. Which market segments and distribution channels deliver the highest net realized revenue after cancellations?
3. How does booking lead time affect cancellation probability?
4. Do repeat guests generate higher Average Daily Rates (ADR) and lower cancellation rates than first-time guests?
5. How do monthly ADR and occupancy volume fluctuate across the year?

## Success Criteria
* Build a reproducible Python cleaning pipeline and normalized SQLite database.
* Statistically validate key cancellation drivers (\(p < 0.05\)).
* Identify policy changes projected to recover 5%–10% of lost cancellation revenue (\$836K–\$1.67M).

## Key Findings
* **Severe Revenue Leakage:** Across **119,208 valid bookings**, the properties realized **\$25,986,976.03** at a mean ADR of **\$100.17**, but lost **\$16,721,837.10** (39.15% of expected booking value) due to a **37.08% overall cancellation rate**.
* **Channel Mix & Risk:** Distribution channels significantly impact cancellation likelihood (\(\chi^2\) test, \(p < 0.001\)). Online Travel Agencies (Online TA) drive the largest volume but experience high cancellation rates alongside 15%–20% commission fees, whereas Direct and Corporate channels deliver superior revenue retention.
* **Advance Lead Time & Repeat Loyalty:** Canceled stays are booked significantly further in advance than completed stays (Mann-Whitney U test, \(p < 0.001\)), with `90+ day` advance reservations carrying the highest cancellation risk. Repeat guests cancel at a fraction of the rate of first-time OTA guests and experience fewer room reassignments.

## Tools Used
* **Python:** `pandas`, `numpy`, `scipy`, `matplotlib`, `seaborn`, `openpyxl`
* **Database:** SQLite (`data/hotel_revenue.db`)
* **BI & Reporting:** Google Looker Studio, Microsoft Excel, Markdown/PDF

## Repository Structure
```text
├── data/               # Raw CSV, SQLite database, and data documentation
├── notebooks/          # Cleaning audit, EDA, and statistical analysis notebooks
├── reports/            # Executive summary, dashboard screenshot, slides, and Excel summary
├── sql/                # Commented SQL queries (JOIN, HAVING, Window functions)
├── src/                # Reusable Python cleaning functions
├── README.md           # Project overview and setup instructions
└── requirements.txt    # Python dependencies
```

## How to Run
1. Clone this repository:
   ```bash
   git clone https://github.com/kosioakuro-Nick/plp-capstone-hospitality-kosioakuro-Nick.git
   cd https://github.com/kosioakuro-Nick/plp-capstone-hospitality-kosioakuro-Nick.git
   ```
2. Install required libraries:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the Jupyter notebooks in order:
   * `notebooks/01_cleaning.ipynb` (Audits raw data across 6 dimensions, cleans anomalies, and builds `data/hotel_revenue.db`)
   * `notebooks/02_eda.ipynb` (Generates univariate, bivariate, and segmentation charts)
   * `notebooks/03_analysis.ipynb` (Executes SQL queries via `pd.read_sql`, calculates KPIs, runs statistical tests, and exports `reports/stakeholder_summary.xlsx`)

## Dashboard Link
* **Live Looker Studio Dashboard:** https://datastudio.google.com/s/u0IkiMdJR-0
* **Static Preview:** See `reports/dashboard.png`

## Author
* **Name:** Nick Akuro
* **Track:** Custom Hospitality
* **GitHub:** https://github.com/kosioakuro-Nick/plp-capstone-hospitality-kosioakuro-Nick.git

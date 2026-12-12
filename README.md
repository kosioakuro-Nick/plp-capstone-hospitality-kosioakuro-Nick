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
* Statistically validate key cancellation drivers (p < 0.05).
* Identify policy changes projected to recover 5%–10% of lost cancellation revenue.

## Key Findings
*(Update these bullet points after running `notebooks/03_analysis.ipynb`)*
* **Finding 1:** [Insert overall cancellation rate % and total lost revenue]
* **Finding 2:** [Insert top performing channel vs. highest cancellation channel]
* **Finding 3:** [Insert lead time impact and Chi-Square / Mann-Whitney p-value]

## Tools Used
* **Python:** `pandas`, `numpy`, `scipy`, `matplotlib`, `seaborn`, `openpyxl`
* **Database:** SQLite (`data/hotel_revenue.db`)
* **BI & Reporting:** Google Looker Studio, Excel, Markdown/PDF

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
   git clone <your-repo-url>
   cd plp-capstone-<track>-<firstname>-<lastname>
   ```
2. Install required libraries:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the Jupyter notebooks in order:
   * `notebooks/01_cleaning.ipynb` (Audits raw data, cleans it, and builds `data/hotel_revenue.db`)
   * `notebooks/02_eda.ipynb` (Generates univariate, bivariate, and segmentation charts)
   * `notebooks/03_analysis.ipynb` (Runs SQL queries, statistical tests, and exports `reports/stakeholder_summary.xlsx`)

## Dashboard Link
* **Live Looker Studio Dashboard:** [Paste your Looker Studio link here once built]

## Author
* **Name:** [Your Full Name]
* **Track:** [Your Track / Custom Hospitality]
* **GitHub:** [Your GitHub Profile Link]

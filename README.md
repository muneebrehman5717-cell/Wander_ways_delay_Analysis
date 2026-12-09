# WanderWays Booking Operations: Delay Bottleneck Analysis

**Client:** WanderWays Travel  
**Project:** Delay Bottleneck Analysis (Task 1)  
**Intern:** Muneeb ur Rehman (Data Science)

## ⚠️ Data Disclaimer
**All records in this repository are generated sample data.** 
This data does not represent real people, real bookings, or actual client data. It was generated using a Python script for the purpose of this analysis. 

## Project Structure
- `generate_data.py`: Python script to generate the raw sample dataset.
- `wanderways_raw_data.csv`: The generated raw dataset (612 rows).
- `README.md`: Project documentation and data dictionary.

## How to Regenerate the Data
If you want to regenerate the CSV file from scratch, simply run the generator script:
python generate_data.py
## Data Quality Summary (Before & After Cleaning)

Before cleaning, the raw dataset had the following deliberate issues:
- **Total Rows:** 612
- **Duplicate Rows:** 12
- **Rows with Missing Timestamps:** 30
- **Rows with Negative Durations:** 19

After running the cleaning script (`clean_data.py`), the dataset was cleaned as follows:
- **Total Clean Rows:** 552
- **Rows Removed:** 60 (duplicates + missing + negative durations)

The cleaned dataset is saved as `wanderways_cleaned_data.csv` and is ready for the bottleneck analysis charts.
## Key Findings

Based on the cleaned data and charts, the operations team should focus on these areas:
- **Slowest Stage:** The follow-up stage has the highest average delay (~95+ hours), followed by the supplier reply stage (~65 hours). This means closing the loop with customers and waiting for supplier responses is where most time is lost.
- **Slowest Supplier:** All suppliers show a similar total delay of around 200 hours. There is no single problematic supplier; the delay is a systemic process issue.
## Key Findings

Based on the cleaned data and charts, the operations team should focus on these areas:
- **Slowest Stage:** The follow-up stage has the highest average delay (~95+ hours), followed by the supplier reply stage (~65 hours). This means closing the loop with customers and waiting for supplier responses is where most time is lost.
- **Slowest Supplier:** The average delay per supplier is similar across the board (around 33 hours per stage). There is no single problematic supplier; the delay is a systemic process issue.

## Charts

All charts (Delay by Stage, Supplier, and Booking Type) are available in a single PDF file for easy viewing:
[Click here to view the charts (PDF)](charts/task%202%20.pdf)

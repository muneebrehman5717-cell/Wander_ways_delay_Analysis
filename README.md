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

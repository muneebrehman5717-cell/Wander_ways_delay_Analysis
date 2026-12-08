import pandas as pd

# Load raw data
df = pd.read_csv('wanderways_raw_data.csv')

# Print counts before cleaning
print("--- BEFORE CLEANING ---")
print(f"Total Rows: {len(df)}")
print(f"Duplicate Rows: {df.duplicated().sum()}")

# Clean data
df_cleaned = df.drop_duplicates()
df_cleaned = df_cleaned.dropna(subset=['supplier_contacted', 'supplier_replied', 'confirmation_sent'])

# Fix dates
for col in ['supplier_contacted', 'supplier_replied', 'confirmation_sent']:
    df_cleaned[col] = pd.to_datetime(df_cleaned[col])
    
df_cleaned = df_cleaned[df_cleaned['supplier_replied'] >= df_cleaned['supplier_contacted']]

print("--- AFTER CLEANING ---")
print(f"Total Clean Rows: {len(df_cleaned)}")

df_cleaned.to_csv('wanderways_cleaned_data.csv', index=False)
print("Saved cleaned data!")

from google.colab import files
files.download('clean_data.py')

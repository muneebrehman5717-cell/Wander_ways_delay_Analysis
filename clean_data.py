import pandas as pd

# 1. Load Data
raw_file = 'wanderways_raw_data.csv' 
df = pd.read_csv(raw_file)

# 2. Print Counts BEFORE Cleaning
print("\n--- BEFORE CLEANING ---")
print(f"Total Rows: {len(df)}")

# Duplicate count
dups = df.duplicated().sum()
print(f"Duplicate Rows: {dups}")

# Missing timestamps count (alag alag stages ke)
missing_contact = df['supplier_contacted'].isnull().sum()
missing_reply = df['supplier_replied'].isnull().sum()
missing_conf = df['confirmation_sent'].isnull().sum()
print(f"Missing Supplier Contacted: {missing_contact}")
print(f"Missing Supplier Replied: {missing_reply}")
print(f"Missing Confirmation Sent: {missing_conf}")

# Negative durations count
df['supplier_contacted'] = pd.to_datetime(df['supplier_contacted'])
df['supplier_replied'] = pd.to_datetime(df['supplier_replied'])
neg_durations = (df['supplier_replied'] < df['supplier_contacted']).sum()
print(f"Negative Durations: {neg_durations}")

# 3. Cleaning Data
df_cleaned = df.drop_duplicates()
df_cleaned = df_cleaned.dropna(subset=['supplier_contacted', 'supplier_replied', 'confirmation_sent'])

df_cleaned['supplier_contacted'] = pd.to_datetime(df_cleaned['supplier_contacted'])
df_cleaned['supplier_replied'] = pd.to_datetime(df_cleaned['supplier_replied'])
df_cleaned = df_cleaned[df_cleaned['supplier_replied'] >= df_cleaned['supplier_contacted']]

# 4. Print Counts AFTER Cleaning
print("\n--- AFTER CLEANING ---")
print(f"Total Clean Rows: {len(df_cleaned)}")
print(f"Rows Removed: {len(df) - len(df_cleaned)}")

# 5. Save Cleaned Data
df_cleaned.to_csv('wanderways_cleaned_data.csv', index=False)
print("\nCleaned data saved as 'wanderways_cleaned_data.csv'")

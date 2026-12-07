import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
import os

# 1. Basic Setup
num_bookings = 600
suppliers = ['SkyLink Travels', 'HotelHub', 'VisaPro', 'TourMasters', 'GlobalWings', 'EasyBook']
booking_types = ['flight', 'hotel', 'visa', 'tour']
data = []

# 2. Data Generate karna
for i in range(num_bookings):
    booking_id = f"WW-{i+1:04d}"
    supplier = random.choice(suppliers)
    b_type = random.choice(booking_types)
    
    start_date = datetime(2026, 1, 1) + timedelta(days=random.randint(0, 180), hours=random.randint(9, 18))
    
    t1 = start_date
    t2 = t1 + timedelta(hours=random.randint(2, 48))
    t3 = t2 + timedelta(hours=random.randint(12, 120))
    t4 = t3 + timedelta(hours=random.randint(1, 24))
    t5 = t4 + timedelta(hours=random.randint(24, 168))
    
    data.append({
        'booking_id': booking_id,
        'supplier': supplier,
        'booking_type': b_type,
        'request_received': t1,
        'supplier_contacted': t2,
        'supplier_replied': t3,
        'confirmation_sent': t4,
        'followup_closed': t5
    })

# DataFrame banana
df = pd.DataFrame(data)

# 3. DELIBERATE PROBLEMS
missing_indices = np.random.choice(df.index, size=int(0.05 * num_bookings), replace=False)
for idx in missing_indices:
    stage_to_drop = random.choice(['supplier_contacted', 'supplier_replied', 'confirmation_sent'])
    df.loc[idx, stage_to_drop] = pd.NaT

neg_indices = np.random.choice(df.index, size=int(0.03 * num_bookings), replace=False)
for idx in neg_indices:
    df.loc[idx, 'supplier_replied'], df.loc[idx, 'supplier_contacted'] = df.loc[idx, 'supplier_contacted'], df.loc[idx, 'supplier_replied']

dup_indices = np.random.choice(df.index, size=int(0.02 * num_bookings), replace=False)
duplicates = df.loc[dup_indices].copy()
df = pd.concat([df, duplicates], ignore_index=True)

# 4. Save to CSV
os.makedirs('data', exist_ok=True)
csv_path = 'data/wanderways_raw_data.csv'
df.to_csv(csv_path, index=False)

print("Data generation complete! Total rows:", len(df))
print(f"File saved at: {csv_path}")

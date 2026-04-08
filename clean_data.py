import pandas as pd
import sqlite3

print("Connecting to database...")
conn = sqlite3.connect('esg_data.db')

# 1. Load the raw data
df = pd.read_sql('SELECT * FROM esg_metrics', conn)
print(f"Loaded {len(df)} rows. Finding missing values...")

# 2. Check for missing values
missing_count = df['metric_value'].isna().sum()
print(f"Found {missing_count} missing values in 'metric_value'.")

# 3. Clean the Data
# We will impute the missing 'metric_value' with the median for the specific 'sector' and 'metric_name'
df['metric_value'] = df.groupby(['sector', 'metric_name'])['metric_value'].transform(lambda x: x.fillna(x.median()))

# Check again just in case some groups were entirely null (unlikely but good practice)
remaining_missing = df['metric_value'].isna().sum()
if remaining_missing > 0:
    # Fallback to general median for the metric if sector median is also null
    df['metric_value'] = df.groupby('metric_name')['metric_value'].transform(lambda x: x.fillna(x.median()))

print(f"Missing values after cleaning: {df['metric_value'].isna().sum()}")

# 4. Save the cleaned DataFrame to a new table
print("Saving cleaned data to 'esg_metrics_clean' table...")
df.to_sql('esg_metrics_clean', conn, index=False, if_exists='replace')

conn.close()
print("Data cleaning complete!")

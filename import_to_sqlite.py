import pandas as pd
import sqlite3

# Read the generated CSV
df = pd.read_csv('esg_dataset.csv')

# Create a connection to a new SQLite database
conn = sqlite3.connect('esg_data.db')

# Write the data to a new table called 'esg_metrics'
df.to_sql('esg_metrics', conn, index=False, if_exists='replace')

conn.close()

print("Successfully imported data to esg_data.db")

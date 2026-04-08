import pandas as pd
import sqlite3

# Connect to the database
conn = sqlite3.connect('esg_data.db')

print("Exporting data for Power BI Desktop...")

# 1. Export the main fact table
df_fact = pd.read_sql('SELECT * FROM esg_metrics_clean', conn)
df_fact.to_csv('esg_metrics_clean.csv', index=False)
print("- Exported esg_metrics_clean.csv")

# 2. Export the Company Scores Dimension view
df_dim = pd.read_sql('SELECT * FROM v_company_scores', conn)
df_dim.to_csv('v_company_scores.csv', index=False)
print("- Exported v_company_scores.csv")

# 3. Export the Sector YoY Summary view
df_summary = pd.read_sql('SELECT * FROM v_sector_yoy_summary', conn)
df_summary.to_csv('v_sector_yoy_summary.csv', index=False)
print("- Exported v_sector_yoy_summary.csv")

conn.close()
print("\nAll files are ready in your project folder!")

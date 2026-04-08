import pandas as pd
import sqlite3
import datetime

def generate_quality_report():
    print("Generating Data Quality Report...")
    conn = sqlite3.connect('esg_data.db')
    
    # Load data
    df = pd.read_sql('SELECT * FROM esg_metrics_clean', conn)
    
    report = f"# Data Quality Assessment Report\n"
    report += f"**Generated on:** {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
    
    # 1. Row Counts
    report += "## 📈 Data Volume\n"
    report += f"- **Total Rows:** {len(df)}\n"
    report += f"- **Unique Companies:** {df['company_name'].nunique()}\n"
    report += f"- **Date Range:** {df['year'].min()} - {df['year'].max()}\n\n"
    
    # 2. Null Checks
    report += "## 🔍 Data Integrity\n"
    null_counts = df.isnull().sum()
    if null_counts.sum() == 0:
        report += "OK: No missing values found. (Cleaning process successful)\n\n"
    else:
        report += "Warning: Residual Missing Values:\n"
        for col, count in null_counts.items():
            if count > 0:
                report += f"- `{col}`: {count} missing rows\n"
        report += "\n"
        
    # 3. Duplicate Checks
    dupes = df.duplicated().sum()
    if dupes == 0:
        report += "OK: No duplicate rows detected.\n\n"
    else:
        report += f"Error: Duplicates Found: {dupes} rows\n\n"
        
    # 4. Outlier Detection (CO2)
    q1 = df[df['metric_name'] == 'co2_emissions']['metric_value'].quantile(0.25)
    q3 = df[df['metric_name'] == 'co2_emissions']['metric_value'].quantile(0.75)
    iqr = q3 - q1
    outliers = df[(df['metric_name'] == 'co2_emissions') & 
                  ((df['metric_value'] < (q1 - 1.5 * iqr)) | (df['metric_value'] > (q3 + 1.5 * iqr)))]
    
    report += "## Statistical Anomalies (CO2 Emissions)\n"
    report += f"- **Outliers Detected (IQR Method):** {len(outliers)} rows\n"
    if len(outliers) > 0:
        report += "- *Note: These are handled in the `v_anomaly_detection` view for further analysis.*\n"
    
    report += f"\n---\n*End of Report*"
    
    with open('data_quality_summary.md', 'w', encoding='utf-8') as f:
        f.write(report)
    
    conn.close()
    print("Report generated: data_quality_summary.md")

if __name__ == "__main__":
    generate_quality_report()

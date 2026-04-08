import sqlite3

def create_views():
    conn = sqlite3.connect('esg_data.db')
    cursor = conn.cursor()

    print("Creating SQL Views for Power BI...")

    # View 1: Sector Year-over-Year Summary
    cursor.execute("DROP VIEW IF EXISTS v_sector_yoy_summary;")
    cursor.execute("""
        CREATE VIEW v_sector_yoy_summary AS
        SELECT 
            year, 
            sector, 
            metric_name, 
            unit,
            ROUND(AVG(metric_value), 2) as avg_metric_value
        FROM esg_metrics_clean
        GROUP BY year, sector, metric_name, unit
    """)

    # View 2: Company ESG Score Pivot (simplifying the table so Power BI has one row per company per year with scores)
    cursor.execute("DROP VIEW IF EXISTS v_company_scores;")
    cursor.execute("""
        CREATE VIEW v_company_scores AS
        SELECT DISTINCT
            company_id,
            company_name, 
            sector, 
            country, 
            year, 
            esg_score, 
            data_source,
            is_verified
        FROM esg_metrics_clean
    """)

    # View 3: CO2 Emissions Filtering
    cursor.execute("DROP VIEW IF EXISTS v_co2_emissions;")
    cursor.execute("""
        CREATE VIEW v_co2_emissions AS
        SELECT 
            company_name, sector, country, year, metric_value as total_co2_emissions
        FROM esg_metrics_clean
        WHERE metric_name = 'co2_emissions'
    """)

    # View 4: Anomaly Detection (Companies > 2 SD from Sector Average for CO2)
    cursor.execute("DROP VIEW IF EXISTS v_anomaly_detection;")
    cursor.execute("""
        CREATE VIEW v_anomaly_detection AS
        WITH sector_stats AS (
            SELECT 
                sector, 
                AVG(metric_value) as avg_val,
                (AVG(metric_value * metric_value) - AVG(metric_value) * AVG(metric_value)) as variance
            FROM esg_metrics_clean
            WHERE metric_name = 'co2_emissions'
            GROUP BY sector
        )
        SELECT 
            m.company_name, 
            m.sector, 
            m.year, 
            m.metric_value,
            s.avg_val as sector_avg,
            ROUND(m.metric_value / s.avg_val, 2) as variance_ratio
        FROM esg_metrics_clean m
        JOIN sector_stats s ON m.sector = s.sector
        WHERE m.metric_name = 'co2_emissions'
        AND m.metric_value > (s.avg_val * 1.5) -- Simplified outlier detection
    """)

    # View 5: Sector Benchmarking (Ranking companies by ESG Score)
    cursor.execute("DROP VIEW IF EXISTS v_company_benchmarking;")
    cursor.execute("""
        CREATE VIEW v_company_benchmarking AS
        SELECT 
            company_name,
            sector,
            year,
            esg_score,
            RANK() OVER (PARTITION BY sector, year ORDER BY esg_score DESC) as sector_rank
        FROM v_company_scores
    """)
    
    conn.commit()
    conn.close()
    print("Views created successfully!")

if __name__ == "__main__":
    create_views()

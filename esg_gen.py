import csv, random, datetime
import pandas as pd

companies = []
sectors = ['Automotive', 'IT', 'Energy', 'Manufacturing', 'FMCG', 'Banking']
countries = ['USA', 'India', 'UK', 'Germany', 'Japan']
sources = ['CDP', 'Annual Report', 'EPA', 'World Bank']

# Create 60 companies to make 60 * 5 * 10 = 3000 rows
for i in range(1, 61):
    sector = random.choice(sectors)
    companies.append({
        'company_id': 100 + i,
        'company_name': f'Company_{i}',
        'sector': sector,
        'country': random.choice(countries),
        'base_emissions': random.uniform(1000, 50000) if sector in ['Energy', 'Manufacturing', 'Automotive'] else random.uniform(100, 5000),
        'base_energy': random.uniform(5000, 100000),
        'base_water': random.uniform(100, 10000),
        'base_waste': random.uniform(50, 5000),
        'base_employees': random.randint(500, 50000)
    })

metrics_info = [
    ('co2_emissions', 'tCO2e'),
    ('energy_consumption', 'MWh'),
    ('water_usage', 'Megalitres'),
    ('waste_generated', 'Tonnes'),
    ('renewable_energy_pct', '%'),
    ('employee_count', 'count'),
    ('women_in_leadership_pct', '%'),
    ('carbon_intensity', 'tCO2e/MUSD'),
    ('water_recycled_pct', '%'),
    ('sustainability_investment_usd', 'USD'),
    ('public_sentiment_score', '0-100')
]

rows = []
for comp in companies:
    # 5 years to hit 3000 rows
    for year in range(2019, 2024):
        # Improving trends
        trend_factor = 1.0 - (year - 2019) * random.uniform(0.01, 0.05)
        pos_trend_factor = 1.0 + (year - 2019) * random.uniform(0.01, 0.05)
        
        m_vals = {
            'co2_emissions': comp['base_emissions'] * trend_factor,
            'energy_consumption': comp['base_energy'] * trend_factor,
            'water_usage': comp['base_water'] * trend_factor,
            'waste_generated': comp['base_waste'] * trend_factor,
            'renewable_energy_pct': min(100.0, random.uniform(10, 40) * pos_trend_factor),
            'employee_count': int(comp['base_employees'] * random.uniform(0.95, 1.05)),
            'women_in_leadership_pct': min(100.0, random.uniform(15, 35) * pos_trend_factor),
            'carbon_intensity': (comp['base_emissions'] * trend_factor) / random.uniform(10, 500),
            'water_recycled_pct': min(100.0, random.uniform(5, 50) * pos_trend_factor),
            'sustainability_investment_usd': random.uniform(100000, 5000000) * pos_trend_factor,
            'public_sentiment_score': random.uniform(50, 85) + (random.uniform(-5, 10)) # Fluctuates by year
        }
        
        esg_score_base = random.uniform(40, 70) + (year - 2019) * random.uniform(1, 5)
        
        start_date = datetime.date(year, 1, 1)
        end_date = datetime.date(year, 12, 31)
        rand_days = random.randint(0, (end_date - start_date).days)
        created_date = (start_date + datetime.timedelta(days=rand_days)).strftime('%Y-%m-%d')
        
        for m_name, m_unit in metrics_info:
            val = round(m_vals[m_name], 2) if m_name != 'employee_count' else m_vals[m_name]
            
            rows.append({
                'company_id': comp['company_id'],
                'company_name': comp['company_name'],
                'sector': comp['sector'],
                'country': comp['country'],
                'year': year,
                'metric_name': m_name,
                'metric_value': val,
                'unit': m_unit,
                'esg_score': round(min(100.0, esg_score_base), 2),
                'data_source': random.choice(sources),
                'is_verified': random.choice([0, 1]),
                'created_date': created_date
            })

df = pd.DataFrame(rows)

# 5% null values in metric_value
num_nulls = int(len(df) * 0.05)
null_indices = random.sample(range(len(df)), num_nulls)
df.loc[null_indices, 'metric_value'] = None

df.to_csv('esg_dataset.csv', index=False)

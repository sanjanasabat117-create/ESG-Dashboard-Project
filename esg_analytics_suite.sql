/*
================================================================================
ESG DATA INTELLIGENCE - ANALYTICAL QUERY SUITE
================================================================================
Focus: Environmental, Social, and Governance (ESG) Portfolio Analytics

Scenario:
The following queries represent a baseline of high-value business questions 
frequently asked by ESG analysts and risk managers. They demonstrate 
proficiency in translating business needs into optimized SQL logic.
================================================================================
*/

-- 🔍 INSIGHT 1: THE "GREEN LEADERS" (LATEST FISCAL YEAR)
-- Business Question: Identify our top 5 capital allocators for sustainability.
-- Rationale: We need to see which companies are putting their money where their mouth is.

SELECT 
    company_name, 
    sector, 
    country,
    ROUND(metric_value, 2) AS investment_usd
FROM esg_metrics_clean
WHERE metric_name = 'sustainability_investment_usd' 
  AND year = 2023
ORDER BY investment_usd DESC
LIMIT 5;


-- 🔍 INSIGHT 2: PUBLIC SENTIMENT VS. CORPORATE SCORES
-- Business Question: Is there a gap between verified ESG performance and public perception?
-- Rationale: High ESG scores with low public sentiment may indicate a PR or product-market fit issue.

WITH latest_sentiment AS (
    SELECT company_name, sector, AVG(metric_value) as avg_sentiment
    FROM esg_metrics_clean
    WHERE metric_name = 'public_sentiment_score' AND year = 2023
    GROUP BY 1, 2
),
latest_scores AS (
    SELECT company_name, esg_score
    FROM v_company_scores
    WHERE year = 2023
)
SELECT 
    ls.company_name,
    ls.sector,
    ROUND(ls.avg_sentiment, 2) as sentiment_score,
    lc.esg_score,
    ROUND(lc.esg_score - ls.avg_sentiment, 2) as perception_gap
FROM latest_sentiment ls
JOIN latest_scores lc ON ls.company_name = lc.company_name
ORDER BY perception_gap DESC
LIMIT 10;


-- 🔍 INSIGHT 3: SECTOR-WIDE DECARBONIZATION EFFICIENCY
-- Business Question: Which industries are the most carbon-intensive relative to their operations?
-- Rationale: Critical for sector-weighting in an ESG-indexed portfolio.

SELECT 
    sector, 
    ROUND(AVG(metric_value), 2) AS avg_carbon_intensity,
    COUNT(DISTINCT company_id) AS monitored_companies
FROM esg_metrics_clean
WHERE metric_name = 'carbon_intensity'
GROUP BY sector
ORDER BY avg_carbon_intensity DESC;


-- 🔍 INSIGHT 4: DATA INTEGRITY & GREENWASHING RISK
-- Business Question: Flag companies with high scores that have NOT been verified by a third-party auditor.
-- Rationale: High risk for asset managers. We categorize these as "Audit Required" entities.

SELECT 
    company_name, 
    sector, 
    esg_score, 
    data_source,
    'Audit Required' as risk_status
FROM v_company_scores
WHERE esg_score > 75 
  AND is_verified = 0
ORDER BY esg_score DESC;


-- 🔍 INSIGHT 5: GENDER EQUITY BENCHMARKING (INTRA-SECTOR)
-- Business Question: Rank companies within their own sector for Women in Leadership.
-- Rationale: Investors use this to pick the "best-in-class" for Social (S) criteria.

SELECT 
    company_name, 
    sector, 
    ROUND(metric_value, 2) AS leadership_pct,
    RANK() OVER (PARTITION BY sector ORDER BY metric_value DESC) as industry_rank
FROM esg_metrics_clean
WHERE metric_name = 'women_in_leadership_pct' 
  AND year = 2023;

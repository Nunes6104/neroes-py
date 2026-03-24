# Prompt Diary

## AI Tools Used
- **Primary Tool**: GitHub Copilot, used in the Visual Studio Code
- **Purpose**: Generating, helping, and fixing pandas code for data cleaning and RFM calculations

---

## AI Mistakes & Corrections Made

### Issue 1: Initial Recency Calculation Error
The initial AI response calculated Recency in hours instead of days, it was the only error that AI showed.


## Thresholds Defined

### Champions Definition
- **Selection Criteria**: Top 50 customers (fixed count)
- **Sorting Priority**:
  1. **Monetary** (descending) - Highest spenders first
  2. **Frequency** (descending) - Most frequent buyers second
  3. **Recency** (ascending) - Most recent activity third
- **Logic**: These are the engaged, high-value customers generating the most revenue right now.

**Quantitative Threshold**: No specific percentile; hard-coded to top 50 records.

### At-Risk High Spenders Definition
- **Selection Criteria**: Top 10% by Monetary value
- **Quantile Threshold**: `rfm["Monetary"].quantile(0.90)`
  - This captures customers whose spending puts them in the top 10%
  - Implementation: `rfm[rfm["Monetary"] >= high_spender_threshold]`
  
- **Secondary Filter**: Top 50 of these high-spenders (if more than 50 exist in top 10%)
- **Sorting Priority**:
  1. **Recency** (descending) - Most inactive first (highest days since purchase)
  2. **Monetary** (descending) - Among inactive, highlight biggest spenders
  3. **Frequency** (descending) - Secondary: how often they used to buy

- **Logic**: These customers represent the highest churn risk—they were major revenue drivers but haven't purchased recently. This group requires immediate retention efforts.

**Quantitative Threshold**: 90th percentile in Monetary value (top 10% spenders by definition).
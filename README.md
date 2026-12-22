# 📦 APL Logistics – Supply Chain Analytics & Business Intelligence

## Project Overview

This project focuses on analyzing supply chain and commercial performance using Python, Pandas, Plotly, and Streamlit.

The objective is to transform raw operational data into meaningful business insights through data cleaning, exploratory data analysis, profitability analysis, customer analysis, geographic analysis, discount analysis, and delivery performance evaluation.

An interactive Streamlit dashboard presents the findings and supports data-driven business decision-making.

## Business Objectives

- Analyze overall sales and profitability.
- Identify high-performing and loss-making products.
- Evaluate customer and customer-segment performance.
- Compare sales and profit across markets and regions.
- Understand the relationship between discount levels and profitability.
- Evaluate shipping modes and delivery performance.
- Develop actionable business recommendations.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data analysis |
| Pandas | Data manipulation and cleaning |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Plotly | Interactive charts |
| Streamlit | Interactive dashboard |
| Git & GitHub | Version control |

## Project Structure

```text
APL_Logistics_Analytics/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── src/
│   ├── 01_data_inspection.py
│   ├── 02_data_quality_audit.py
│   ├── 03_data_cleaning.py
│   ├── 04_financial_validation.py
│   ├── 05_delivery_validation.py
│   ├── 06_eda_analysis.py
│   ├── 07_eda_visualizations.py
│   ├── 08_profitability_analysis.py
│   ├── 09_discount_impact_analysis.py
│   ├── 10_customer_analysis.py
│   ├── 11_geographic_analysis.py
│   ├── 12_shipping_delivery_analysis.py
│   └── 13_business_recommendations.py
│
├── outputs/
│   ├── figures/
│   └── reports/
│
├── dashboard/
│   └── app.py
│
├── documentation/
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Key Analytical Findings

### Financial Performance
- Total Sales: 36.78 million
- Total Profit: 3.97 million
- Overall Profit Margin: 10.78%
- Loss-making records: 18.71%

### Product Performance
- Analyzed 118 unique products.
- Identified three products with negative aggregate profit.

### Customer Analysis
- Analyzed 20,652 unique customers.
- Compared Consumer, Corporate, and Home Office segments.

### Geographic Analysis
- Compared five major markets.
- Europe recorded the highest total sales.
- USCA recorded the highest profit margin.

### Discount Analysis
- Compared five discount bands.
- The 0–5% discount band recorded the highest profit margin at 11.74%.
- The 20–25% discount band recorded the lowest profit margin at 9.39%.

### Shipping & Delivery
- Evaluated 172,765 non-cancelled records.
- Recorded late-delivery rate: 57.29%.
- Investigated actual versus scheduled shipping durations.

## Interactive Dashboard

The Streamlit dashboard includes:

1. Executive Overview
2. Sales & Profitability
3. Product Analysis
4. Customer Analysis
5. Geographic Analysis
6. Discount Analysis
7. Shipping & Delivery
8. Business Recommendations

Features include interactive filters, KPI cards, Plotly visualizations, and detailed analytical tables.

## How to Run the Project

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd APL_Logistics_Analytics
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
```

### 3. Activate the environment

Mac/Linux:

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Add the dataset

Place the authorized dataset files in:

```text
data/raw/APL_Logistics.csv
```

The cleaned dataset is generated at:

```text
data/processed/apl_cleaned.csv
```

### 6. Run the dashboard

```bash
streamlit run dashboard/app.py
```

## Data Limitations

- The dataset does not contain an order-date column, so time-series trends cannot be established.
- Shipping costs and factory capacity information are unavailable.
- Customer-level data should be handled carefully and not published in a public repository.
- Delivery findings are descriptive and require operational validation.
- Discount analysis identifies associations, not causal effects.
- Financial values are presented in dataset units because the currency is not independently verified.

## Conclusion

This project demonstrates how data analytics and business intelligence techniques can transform supply chain data into meaningful insights.

By combining data cleaning, exploratory analysis, profitability evaluation, customer segmentation, geographic analysis, and delivery performance analysis, the project provides a structured foundation for better business decision-making.

---

**Developed using Python, Pandas, Plotly, and Streamlit.**
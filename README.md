# 📦 APL Logistics – Supply Chain Analytics & Business Intelligence

An end-to-end data analytics project focused on evaluating commercial performance, profitability, customer segments, geographic trends, discounts, and delivery operations through Python and an interactive Streamlit dashboard.

## 🚀 Project Links

- **Live Dashboard:** https://apllogisticssupplychainanalytics-olygnyvxqh7jurwxpyyem8.streamlit.app/
- **GitHub Repository:** https://github.com/manaswireddy1747/APL_Logistics_Supply_Chain_Analytics

## 📌 Project Overview

This project transforms supply chain and commercial operational data into meaningful business insights using Python, Pandas, NumPy, Plotly, and Streamlit.

It covers data inspection, data quality validation, data cleaning, exploratory data analysis, financial validation, profitability analysis, customer segmentation, geographic analysis, discount impact analysis, and delivery performance evaluation.

An interactive eight-page Streamlit dashboard presents key performance indicators, visualizations, analytical tables, and business recommendations.

## 🎯 Business Objectives

- Analyze overall sales and profitability.
- Identify high-performing and loss-making products.
- Evaluate customer segment performance.
- Compare sales and profitability across markets and regions.
- Examine discount patterns and their relationship with profitability.
- Evaluate shipping modes and delivery performance.
- Develop data-driven business recommendations.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data analysis and automation |
| Pandas | Data cleaning and manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Plotly | Interactive charts |
| Streamlit | Interactive dashboard |
| Git & GitHub | Version control |

## 📂 Project Structure

```text
APL_Logistics_Analytics/
│
├── data/
│   └── deployment/
│       └── apl_dashboard_demo.csv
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
│   ├── 13_business_recommendations.py
│   └── 14_create_deployment_data.py
│
├── outputs/
│   ├── figures/
│   └── reports/
│
├── dashboard/
│   └── app.py
│
├── documentation/
├── requirements.txt
├── .gitignore
└── README.md
```

**Note:** Raw and processed datasets are excluded from the public repository. The deployment dataset contains aggregated analytical data without direct personal identifiers.

## 📊 Key Analytical Findings

### Financial Performance

- Total Sales: 36.78 million
- Total Profit: 3.97 million
- Overall Profit Margin: 10.78%
- Loss-making records: 18.71%

### Product Performance

- Analyzed 118 unique products.
- Identified three products with negative aggregate profit.
- Compared product-level sales and profitability.

### Customer Analysis

- Analyzed 20,652 unique customers in the original analytical dataset.
- Compared Consumer, Corporate, and Home Office segments.
- Consumer segment recorded the highest total profit.
- Public dashboard presents aggregated customer-segment performance rather than individual customer records.

### Geographic Analysis

- Compared five major markets and 23 regions.
- Europe recorded the highest total sales.
- USCA recorded the highest profit margin.
- Pacific Asia recorded the lowest market profit margin.

### Discount Analysis

- Compared five discount bands.
- The 0–5% discount band recorded the highest profit margin at 11.74%.
- The 20–25% discount band recorded the lowest profit margin at 9.39%.
- Discount relationships are observational and do not establish causation.

### Shipping & Delivery

- Evaluated 172,765 non-cancelled records.
- Overall late-delivery rate: approximately 57.29%.
- Compared actual and scheduled shipping durations.
- Identified an unusually high recorded late-delivery rate for First Class shipments, requiring further operational validation.

## 📈 Interactive Dashboard

The deployed Streamlit dashboard contains eight analytical sections:

1. **Executive Overview** – Business KPIs and overall performance.
2. **Sales & Profitability** – Sales, profit, and category-level analysis.
3. **Product Analysis** – Product sales and profitability comparisons.
4. **Customer Analysis** – Customer-segment performance.
5. **Geographic Analysis** – Market and regional performance.
6. **Discount Analysis** – Discount bands and profitability.
7. **Shipping & Delivery** – Shipping mode and delivery performance.
8. **Business Recommendations** – Key findings and management recommendations.

### Dashboard Features

- Interactive market, customer-segment, and shipping-mode filters.
- KPI cards for business performance.
- Interactive Plotly visualizations.
- Analytical tables.
- Business recommendations based on descriptive findings.

## ⚙️ How to Run the Dashboard

### 1. Clone the repository

```bash
git clone https://github.com/manaswireddygade/APL_Logistics_Supply_Chain_Analytics.git
cd APL_Logistics_Supply_Chain_Analytics
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate the environment

Mac/Linux:

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the dashboard

The aggregated deployment dataset is already included in the repository.

```bash
python -m streamlit run dashboard/app.py
```

The dashboard will open locally in your browser.

## 🧹 Data Processing Workflow

The complete analytical workflow includes:

1. Data inspection and quality auditing.
2. Data cleaning and preprocessing.
3. Financial and delivery validation.
4. Exploratory data analysis.
5. Profitability and discount analysis.
6. Customer and geographic analysis.
7. Shipping and delivery analysis.
8. Business recommendation development.
9. Aggregated deployment dataset creation.
10. Interactive dashboard development.

**To regenerate the deployment dataset:** An authorized copy of the original dataset is required at `data/raw/APL_Logistics.csv`. The raw dataset is intentionally not included in this public repository.

Run:

```bash
python src/14_create_deployment_data.py
```

## ⚠️ Data Limitations

- The dataset does not contain an order-date column; therefore, reliable time-series trends cannot be established.
- Shipping costs and factory capacity information are unavailable.
- Currency is not independently verified; financial values are presented in dataset units.
- Customer-level information is excluded from the public deployment dataset.
- Aggregated data is used for the public dashboard; aggregation does not guarantee complete anonymity.
- Delivery findings are descriptive and require operational validation.
- Discount analysis identifies associations, not causal effects.
- Business recommendations should be validated against additional operational and financial information before implementation.

## 🏁 Conclusion

This project demonstrates the practical application of data analytics and business intelligence techniques to supply chain and commercial performance analysis.

By combining data cleaning, exploratory data analysis, financial validation, profitability analysis, customer segmentation, geographic analysis, and delivery performance evaluation, the project provides meaningful insights into business operations.

The interactive Streamlit dashboard makes these insights accessible through visualizations, performance indicators, and actionable recommendations.

---

**Developed using Python, Pandas, NumPy, Plotly, and Streamlit.**
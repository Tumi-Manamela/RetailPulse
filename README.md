# RetailPulse – Retail Sales Intelligence Platform

![RetailPulse Executive Overview](screenshots/executive-overview.png)

## Project Overview

RetailPulse is an interactive retail analytics platform developed using Python, SQL and Streamlit. It analyses retail sales transactions and inventory data to uncover patterns in sales performance, product demand, customer returns, stock levels and supplier performance.

The project demonstrates practical data analytics skills, including data cleaning, exploratory data analysis, SQL querying, data visualisation and interactive dashboard development.

## Project Objectives

- Analyse retail sales performance over time.
- Identify top-performing products, categories and stores.
- Examine sales returns and return patterns.
- Evaluate inventory distribution and stock-related risks.
- Analyse supplier performance and inventory contribution.
- Present insights through an interactive dashboard.

## Key Features

### Executive Overview
- Overall sales and inventory performance indicators.
- Key business metrics presented through KPI cards.

### Sales Analysis
- Monthly sales performance.
- Sales by product division and category.
- Top-performing stores.
- Sales performance by pricing type.

### Returns Analysis
- Return values and return rates.
- Returns by product division and category.
- Identification of categories with higher return rates.

### Inventory Analysis
- Inventory distribution by stock status.
- Inventory value by product division and category.
- Store-level inventory analysis.
- Negative and zero-stock identification.
- Clearance inventory analysis.

### Supplier Analysis
- Supplier sales performance.
- Supplier inventory valuation.
- Comparison of supplier inventory values and sales performance.

### Interactive Explorers
- Product exploration by division.
- Sales exploration using a date-range filter.
- Inventory exploration by stock status.

## Technologies Used

- **Python** – Data analysis and application development.
- **Pandas** – Data manipulation and cleaning.
- **NumPy** – Numerical operations.
- **Matplotlib** – Data visualisation.
- **Seaborn** – Statistical visualisation.
- **SQL (SQLite)** – Database management and analytical queries.
- **Streamlit** – Interactive dashboard development.
- **Jupyter Notebook** – Exploratory analysis and documentation.

## Dataset

The project uses the **Retail Transactions and Stocks Data** dataset, sourced from Mendeley Data.

Dataset: https://data.mendeley.com/datasets/27x8mjm8k4/1

The dataset contains retail sales transaction and inventory records covering multiple products, stores and suppliers.

**Dataset licence:** Creative Commons Attribution 4.0 International (CC BY 4.0).

## Project Structure

```text
retailpulse/
│
├── data/
│   ├── raw/
│   │   └── Retail Transactions and Stocks Data/
│   └── processed/
│       ├── cleaned_sales.csv
│       └── cleaned_inventory.csv
│
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_sales_eda.ipynb
│   ├── 04_inventory_eda.ipynb
│   └── 05_sql_analysis.ipynb
│
├── src/
│
├── app.py
├── retailpulse.db
├── requirements.txt
├── README.md
└── .gitignore
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Tumi-Manamela/RetailPulse.git
cd RetailPulse
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate the virtual environment

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the dashboard

```bash
streamlit run app.py
```

The dashboard will open in your browser, usually at:

```text
http://localhost:8501
```

**Dataset setup:** Download the dataset from the Mendeley Data source and place the original CSV files in the corresponding `data/raw/` directory if they are not included in the repository.

## Key Analytical Findings

The analysis produced several notable findings:

- **Net sales:** 10,482,110.25 across the analysed sales records.
- **Gross profit margin:** 44.21%, calculated using net sales and net cost of goods sold.
- **Sales performance:** December 2025 recorded the highest monthly net sales.
- **Product division:** Scholar Footwear contributed approximately 70% of total net sales.
- **Returns:** Femme Footwear recorded the highest value-based return rate among the three product divisions.
- **Supplier concentration:** The top three suppliers contributed approximately 78.21% of net sales.
- **Inventory:** The dataset contains 284,755 inventory records covering 2,326 products across 40 stores.

## Important Notes and Limitations

- The dataset's geographical origin and currency are not established in this project. Monetary values are therefore presented without assuming a specific currency.
- April 2026 contains partial-month sales data.
- The reported gross profit margin is an analytical calculation and should not be interpreted as audited accounting profit.
- Inventory margin calculations represent potential margins based on recorded stock values, not realised sales profits.
- Inventory-to-sales comparisons are exploratory and should not be interpreted as formal inventory turnover calculations.
- The dataset contains only one sales channel and one store type, limiting comparisons across channels and store formats.

## Project Status

The data exploration, cleaning, exploratory analysis, SQL analysis and interactive Streamlit dashboard have been completed.

Further improvements may include dashboard deployment, additional analytical features and expanded business insights.

---

**RetailPulse | Retail Sales Intelligence Platform**
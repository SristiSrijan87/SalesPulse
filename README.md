# SalesPulse – Sales Analysis and Business Intelligence Dashboard

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue.svg?logo=python&logoColor=white)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-2.0%2B-150458.svg?logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28%2B-FF4B4B.svg?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Plotly](https://img.shields.io/badge/Plotly-5.18%2B-3F4F75.svg?logo=plotly&logoColor=white)](https://plotly.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-purple.svg)](LICENSE)

> An interactive Business Intelligence (BI) dashboard built to analyze retail sales performance, calculate net profit margins, identify regional drivers, and present data-driven executive insights.

---

## 📸 Dashboard Preview

> **Tip:** Replace the placeholder below with a screenshot of your running app saved to `screenshots/dashboard_preview.png`.

![SalesPulse Dashboard Preview](screenshots/dashboard_preview.png)

*Figure 1: SalesPulse Executive Overview showing real-time KPIs, monthly sales trajectory, category breakdown, regional distribution, and top product revenue.*

---

## 📖 Project Overview & Problem Statement

### The Problem
Modern retail and e-commerce organizations generate large volumes of transactional records daily. However, raw CSV files and spreadsheets present major challenges:
- **Data Quality Issues:** Datasets often contain missing values, inconsistent types, and duplicate transaction IDs.
- **Lack of Actionable Visibility:** Without dynamic aggregation, business decision-makers cannot quickly identify top-selling products, underperforming regions, or seasonal sales fluctuations.
- **Static Reports:** Traditional static reports fail to provide interactive drill-downs across specific date ranges or product categories.

### The Solution: SalesPulse
**SalesPulse** is an end-to-end data analytics and business intelligence solution designed to bridge this gap:
1. **Automated Data Pipeline:** Cleans, validates, and deduplicates 750+ multi-year retail transactions (2023–2025).
2. **Financial Logic Engine:** Accurately models Gross Revenue, Cost of Goods Sold (COGS), Net Profit, Profit Margin (%), and Average Order Value (AOV).
3. **Interactive BI Application:** Delivers real-time, reactive visualizations that update dynamically whenever users adjust date, region, or category filters.

---

## 🛠️ Tech Stack

| Technology | Role | Why Chosen |
| :--- | :--- | :--- |
| **Python** | Core Language | Industry standard for data science and analytics workflows. |
| **Pandas** | Data Processing | Vectorized data cleaning, handling nulls, and time-series aggregation. |
| **Streamlit** | Dashboard Framework | Pure-Python reactive web framework enabling rapid BI development without frontend overhead. |
| **Plotly** | Data Visualization | Interactive, responsive charts with tooltips and customizable themes. |

---

## ✨ Key Features

- **Automated Data Cleaning Pipeline:**
  - Handles missing values (imputes missing discounts with `0.0`).
  - Removes duplicate records using `Order_ID`.
  - Enforces numeric casting on prices, quantities, and discounts.
  - Extracts temporal features (`Year`, `Month_Year`, `Month_Name`).

- **Executive KPI Metric Cards:**
  - **Total Revenue:** Gross sales generated across the selected filter scope.
  - **Total Profit:** Net profit calculated after Cost of Goods Sold (COGS).
  - **Total Orders:** Count of unique completed transactions.
  - **Average Order Value (AOV):** Revenue per completed customer transaction.

- **Dynamic Multi-Criteria Filters:**
  - **Date Range Selector:** Flexible date bounds for analyzing specific quarters, years, or promotion weeks.
  - **Region Multiselect:** Multi-territory filtering across North, South, East, West, and Central markets.
  - **Category Multiselect:** Filter across Electronics, Furniture, Office Supplies, and Accessories.
  - **One-Click Reset:** Instantly restore default filters.

- **Interactive Plotly Visualizations:**
  1. **Monthly Sales & Profit Trajectory:** Area and line chart showing revenue growth and profit trends over time.
  2. **Sales by Category:** Donut chart illustrating category market share percentages.
  3. **Sales by Region:** Color-scaled horizontal bar chart benchmarking regional sales volume.
  4. **Top 5 Products by Revenue:** Horizontal ranking of leading revenue-generating products.

- **Automated Business Insights:**
  - Dynamically computes and highlights the **Top Category**, **Top Region**, **Best-Selling Product**, and **Peak Sales Month**.
  - Provides a concise executive summary with actionable business takeaways.

- **Data Exploration & Export:**
  - Collapsible data table displaying the underlying cleaned and filtered transactions.
  - **Download CSV** button allowing stakeholders to export filtered results.

---

## 💡 Key Business Insights Discovered

Based on analyzing the 2023–2025 retail dataset:

1. **Category Dominance:**
   - **Electronics** accounts for the largest share of total revenue (~60%), driven by high-ticket items like *MacBook Pro 14"* and *Smartphone Pro*.
2. **Top Regional Market:**
   - The **East** and **West** regions lead overall revenue generation, indicating strong regional customer demand and higher average order values.
3. **Hero Products:**
   - *Smartphone Pro* and *Ultra-Wide Monitor* consistently generate the highest cumulative revenue, demonstrating high product-market fit.
4. **Seasonality Trends:**
   - Q4 (October through December) shows a marked surge in transaction volume and revenue, reflecting holiday shopping seasonality.

---

## 📂 Project Structure

```text
SalesPulse/
│
├── data/
│   └── sales_data.csv        # Realistic dataset with 750+ records (2023–2025)
│
├── screenshots/
│   ├── README.md             # Guide for adding dashboard preview images
│   └── dashboard_preview.png # (Optional) Screenshot of the running dashboard
│
├── app.py                    # Main Streamlit dashboard application
├── requirements.txt          # Python dependencies
├── .gitignore                # Git ignore rules for clean repo commits
└── README.md                 # Complete project documentation
```

---

## 🚀 Installation & Local Execution

### 1. Clone the Repository
```bash
git clone https://github.com/SristiSrijan87/SalesPulse.git
cd SalesPulse
```

### 2. Create and Activate a Virtual Environment
```bash
# macOS / Linux:
python3 -m venv venv
source venv/bin/activate

# Windows:
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Dashboard
```bash
streamlit run app.py
```

The app will start and automatically open in your default browser at:
```
http://localhost:8501
```

---

## 🧮 Mathematical & Financial Formulas

The dashboard's calculations are implemented as follows:

$$\text{Revenue} = \text{Quantity} \times \text{Unit Price} \times (1 - \text{Discount})$$

$$\text{Cost of Goods Sold (COGS)} = \text{Quantity} \times (\text{Unit Price} \times 0.65)$$

$$\text{Net Profit} = \text{Revenue} - \text{Cost}$$

$$\text{Average Order Value (AOV)} = \frac{\text{Total Revenue}}{\text{Total Orders}}$$

$$\text{Profit Margin (\%)} = \left(\frac{\text{Total Profit}}{\text{Total Revenue}}\right) \times 100$$

---

## 🎓 Placement & Interview Discussion Points

As a first-year Computer Science student, here is how you can discuss this project in technical interviews:

- **Data Wrangling:** *"I designed a vectorized data cleaning workflow using Pandas in `app.py`. Instead of manual loops, I used Pandas' native methods (`fillna`, `drop_duplicates`, and `to_datetime`) to ensure clean ingestion of 750+ records with $O(N)$ efficiency."*
- **State Management & Reactivity:** *"Streamlit runs on a top-to-bottom execution cycle. When a user selects a filter widget, the script re-evaluates `filtered_df`. Because data loading is decorated with `@st.cache_data`, the CSV is not re-read from disk, keeping re-renders instantaneous."*
- **Business Orientation:** *"Beyond coding, this project demonstrates my ability to translate raw numbers into business value—calculating Gross Margin, identifying seasonal peaks for inventory planning, and categorizing performance by geography."*

---

## 📄 License
This project is open-source and available under the [MIT License](LICENSE).

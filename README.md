# 📊 Sales Performance Analytics Dashboard

> **An Interactive Business Intelligence Dashboard for Sales Analysis and Decision Support**

![Dashboard Banner](https://img.shields.io/badge/Streamlit-1.40+-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-5.0+-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2.0+-150458?style=for-the-badge&logo=pandas&logoColor=white)

---

## 📌 Executive Summary

Modern retail businesses handle thousands of transactions stored across spreadsheets and CSV files. Without interactive visualization, tracking regional growth, category margins, top-selling products, and customer trends becomes slow, error-prone, and inefficient.

The **Sales Performance Analytics Dashboard** is an enterprise-grade Business Intelligence solution built with Python, Streamlit, and Plotly. It transforms raw transactional dataset (`data/sales.csv`) into dynamic visual metrics, interactive cross-filters, anomaly detection scatter plots, and dynamic executive summaries to accelerate data-driven business decisions.

---

## 🎯 Key Objectives

1. **Transactional Data Engineering**: Generate and process realistic sales transaction records (3,000 orders spanning 2023–2026).
2. **Real-time KPI Tracking**: Display instant metric cards for *Total Sales*, *Total Profit*, *Total Orders*, *Average Order Value (AOV)*, and *Average Discount %*.
3. **Multi-Dimensional Analytics**:
   - **Monthly Sales & Profit Trend**: Line chart analyzing timeline momentum.
   - **Sales & Profit by Category**: Grouped bar chart identifying high-margin product lines.
   - **Regional Performance**: Breakdown across North, South, East, and West territories.
   - **Top 10 Best-Selling Products**: Ranking top revenue generators.
   - **Profit vs. Sales Anomaly Analysis**: Scatter plot pinpointing high-sales but low-margin products.
   - **Customer Segment & Payment Mode Distributions**: Pie & donut charts for market demographic insights.
4. **Interactive Dynamic Filtering**: Sidebar filters supporting multi-select by Year, Month, Region, State, Category, Sub-Category, Segment, and Payment Mode.
5. **Data Export & Reporting**: One-click filtered CSV export, formal executive DOCX report, and PPTX presentation slides.

---

## 📁 Repository Structure

```
Sales Dashboard/
│
├── data/
│   └── sales.csv                # Synthesized sales transaction dataset (3,000 rows)
│
├── dashboard/
│   └── app.py                   # Streamlit + Plotly interactive dashboard application
│
├── scripts/
│   ├── generate_data.py         # Synthetic transactional dataset generator script
│   ├── generate_report.py       # DOCX executive report creation script
│   └── generate_presentation.py # PPTX executive presentation creation script
│
├── report/
│   ├── report.md                # Markdown business intelligence report
│   └── report.docx              # Formatted Microsoft Word executive report
│
├── presentation/
│   └── presentation.pptx        # Microsoft PowerPoint executive slide deck
│
├── images/                      # Dashboard screenshot visuals & figures
│
└── README.md                    # Project documentation
```

---

## 📊 Dataset Schema (`data/sales.csv`)

| Column Name | Type | Description | Sample Values |
| :--- | :--- | :--- | :--- |
| `Order_ID` | Text | Unique transaction identifier | `ORD-2024-10042` |
| `Order_Date` | Date | Date of transaction (`YYYY-MM-DD`) | `2024-03-15` |
| `Customer_ID` | Text | Unique customer ID | `CUST-1124` |
| `Customer_Name` | Text | Customer full name | `Alice Smith` |
| `Segment` | Text | Customer segment | `Consumer`, `Corporate`, `Home Office` |
| `Region` | Text | Geographical region | `North`, `South`, `East`, `West` |
| `State` | Text | State location | `California`, `New York`, `Texas` |
| `City` | Text | City location | `Los Angeles`, `Chicago`, `Austin` |
| `Category` | Text | Product category | `Furniture`, `Technology`, `Office Supplies` |
| `Sub_Category` | Text | Product sub-category | `Laptop`, `Chairs`, `Phones`, `Paper` |
| `Product_Name` | Text | Item description | `ProBook 15.6 Inch Core i7` |
| `Quantity` | Integer | Units purchased (1–10) | `4` |
| `Sales` | Decimal | Total order revenue ($) | `$1,200.00` |
| `Profit` | Decimal | Profit earned ($) | `$240.00` |
| `Discount` | Decimal | Applied discount percentage | `0.10` (10%) |
| `Payment_Mode` | Text | Method of payment | `Cash`, `Card`, `UPI`, `Online` |

---

## ⚡ Quick Start & Installation

### 1. Prerequisites
Ensure Python 3.10+ is installed on your system.

### 2. Install Dependencies
```bash
pip install pandas numpy streamlit plotly python-docx python-pptx
```

### 3. Generate Dataset (Optional)
The project comes with `data/sales.csv` pre-generated. To re-synthesize or customize the dataset:
```bash
python scripts/generate_data.py
```

### 4. Run the Streamlit Dashboard
```bash
streamlit run dashboard/app.py
```
*The dashboard will automatically launch in your browser at `http://localhost:8501`.*

---

## 💡 Key Business Insights

- **Technology** generates the highest average order value and overall profit margin (~22–25%).
- **Corporate & Consumer** segments account for ~80% of total revenue.
- High discounts (>20%) on specific **Furniture** sub-categories (e.g. Conference Tables) result in negative net profit margins.
- **Card & Online** payment methods represent over 60% of transaction volume.

---

## 🛠️ Tech Stack & Libraries

- **Frontend & Application Framework**: Streamlit
- **Visualization Engine**: Plotly Express & Plotly Graph Objects
- **Data Manipulation**: Pandas & NumPy
- **Report & Presentation Automation**: `python-docx`, `python-pptx`

---

## 📜 License
This project is open-source and built for educational and business intelligence demonstration purposes.

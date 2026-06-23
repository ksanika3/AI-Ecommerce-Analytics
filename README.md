# 🤖 AI-Powered E-Commerce Analytics Platform

> **Turn raw e-commerce data into actionable business insights** — Upload, analyze, forecast, and chat with your data in plain English. A complete end-to-end analytics pipeline with 6 integrated modules.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.31%2B-red)
![Pandas](https://img.shields.io/badge/Pandas-2.1%2B-orange)
![SQLite](https://img.shields.io/badge/SQLite-3-green)
![Plotly](https://img.shields.io/badge/Plotly-5.18%2B-blueviolet)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## 📌 Why This Project?

Most data analytics projects stop at a single Jupyter notebook or a static dashboard. This project goes further — combining **Data Engineering + SQL Analytics + Business Intelligence + Web Development + Time-Series Forecasting + Generative AI** into one unified platform.

| Skill Area | What You'll Demonstrate |
|------------|------------------------|
| **Data Engineering** | Automated cleaning pipeline, feature engineering |
| **SQL** | 15 analytical queries with views, CTEs, window functions |
| **Business Intelligence** | Interactive KPIs, filters, dynamic chart builder |
| **Full-Stack** | Streamlit web app with 5 modules and navigation |
| **Machine Learning** | Sales forecasting with Prophet + moving average models |
| **Generative AI** | Natural language chatbot answering business questions |
| **BI Tools** | Power BI 4-page executive dashboard guide |

---

## 🎯 Business Questions This Platform Answers

| Question | Module |
|----------|--------|
| "Which product generated the highest profit?" | 🤖 AI Chatbot |
| "What was our best sales month last year?" | 📊 Dashboard |
| "Which region has the lowest profit margin?" | 🗄️ SQL Analytics |
| "What will our sales look like next month?" | 🔮 Forecasting |
| "Show me the top 10 customers by revenue" | 🤖 AI Chatbot |
| "Which category is losing money?" | 📊 Dashboard |
| "How do discounts affect our profitability?" | 🗄️ SQL Analytics |

---

## 🚀 Features

| Module | What It Does | Try It |
|--------|-------------|--------|
| 📊 **Dynamic Dashboard** | Upload any CSV → auto-detect columns → 10 chart types → interactive KPIs | ✅ |
| 🗄️ **SQL Analytics Engine** | Write real-time SQL queries, sample queries included, CSV export | ✅ |
| 🔮 **Sales Forecasting** | 7–90 day predictions with confidence intervals, trend analysis | ✅ |
| 🤖 **AI Business Chatbot** | Ask 15+ business questions in plain English, no API key needed | ✅ |
| 📦 **Data Pipeline** | Generate → Clean → Feature Engineer → SQLite Database (one command) | ✅ |
| 📈 **Power BI Guide** | Step-by-step instructions for a 4-page executive dashboard | ✅ |

---

## 🖥️ Live Demo

```bash
# Clone
git clone https://github.com/ksanika3/AI-Ecommerce-Analytics.git
cd AI-Ecommerce-Analytics

# Install & Run
pip install -r requirements.txt
python data/run_pipeline.py
streamlit run app/main.py
```

---

## 📊 Dataset

The platform comes with a synthetic e-commerce dataset (inspired by Tableau's Superstore):

| Metric | Value |
|--------|-------|
| **Orders** | 5,000+ (2022–2024) |
| **Customers** | 500 across 4 regions |
| **Products** | 40 across 5 categories |
| **Total Revenue** | ~$18M |
| **Profit Margin** | ~27.5% |

> 💡 **Or upload your own CSV** — the dashboard auto-detects numeric, categorical, and date columns.

---

## 🧠 AI Chatbot (No API Key Required)

Ask business questions in plain English and get instant answers:

```
❓ "Which product generated the highest profit?"
💡 Top profit product: Laptops ($285,432.18)

❓ "Which region has the lowest profit margin?"
💡 South: 24.5% | Central: 26.1% | East: 28.3% | West: 30.2%

❓ "Give me a business overview"
💡 Revenue: $18.1M | Profit: $4.96M | Margin: 27.5%
   Orders: 5,000 | Customers: 500 | AOV: $3,611
```

---

## 📁 Project Structure

```
AI-Ecommerce-Analytics/
│
├── app/                          # 🖥️ Streamlit Web Application
│   ├── main.py                   # Entry point with 5-page navigation
│   ├── dashboard.py              # Dynamic chart builder + KPIs
│   ├── database.py               # SQLite + real-time SQL queries
│   ├── forecast.py               # Sales forecasting engine
│   └── chatbot.py                # AI rule-based NLP chatbot
│
├── data/
│   ├── raw/                      # Raw CSV datasets
│   ├── processed/                # Cleaned data + SQLite DB
│   ├── generate_superstore_data.py
│   └── run_pipeline.py           # One-command pipeline
│
├── notebooks/                    # 📓 Jupyter Notebooks
│   ├── 01_cleaning.ipynb         # Data cleaning + feature engineering
│   ├── 02_eda.ipynb              # Exploratory analysis with Plotly
│   ├── 03_forecasting.ipynb      # Prophet time-series model
│   └── 04_chatbot.ipynb          # PandasAI chatbot (OpenAI)
│
├── sql/queries.sql               # 15 analytical queries
├── powerbi/power_bi_dashboard_guide.md  # Power BI setup
├── requirements.txt
└── .gitignore
```

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| **Frontend** | Streamlit 1.31 |
| **Backend** | Python 3.12 |
| **Database** | SQLite 3 |
| **Analysis** | Pandas 2.1, NumPy 1.26 |
| **Visualization** | Plotly 5.18, Matplotlib, Seaborn |
| **Forecasting** | Prophet, Seasonal Moving Average |
| **AI/NLP** | Rule-based + PandasAI (optional) |
| **BI** | Power BI Desktop |

---

## 🚀 Quick Start

```bash
# 1. Clone
git clone https://github.com/ksanika3/AI-Ecommerce-Analytics.git
cd AI-Ecommerce-Analytics

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the full pipeline (generate → clean → database)
python data/run_pipeline.py

# 4. Launch the app
streamlit run app/main.py
```

---

## 🔮 Sales Forecasting

- **Built-in model**: Seasonal Moving Average with day-of-week patterns
- **Advanced model**: Prophet (run `notebooks/03_forecasting.ipynb`)
- **Configurable**: Predict 7, 30, 60, or 90 days ahead
- **Confidence**: 95% prediction intervals
- **Export**: Download forecasts as CSV

---

## 🗄️ SQL Analytics (15 Queries Included)

Sample queries ready to run in the SQL engine:

| Query | Purpose |
|-------|---------|
| `Top 10 Products by Sales` | Revenue ranking |
| `Category Performance` | Profit margin by category |
| `Regional Analysis` | Sales & profit by region/state |
| `Discount Impact` | How discounts erode margins |
| `YoY Growth` | Year-over-year sales growth % |
| `Repeat Customers` | One-time vs multi-purchase analysis |
| `Loss-Making Products` | Products with negative profit |

---

## 📈 Power BI Dashboard (4 Pages)

Follow the guide in `powerbi/power_bi_dashboard_guide.md` to build:

1. **Executive Dashboard** — KPIs, revenue, profit, orders, customers
2. **Sales Analysis** — Trends, regional breakdown, state performance
4. **Customer Value**: Top customers and segment analysis
5. **Discount Impact**: How discounts affect profitability
6. **Sales Trends**: Monthly, quarterly, yearly patterns
7. **Forecast**: Predict future sales with confidence intervals

---

## 🔧 Development

### Running Tests
```bash
# Verify data pipeline
python -c "import pandas as pd; df = pd.read_csv('data/processed/cleaned_data.csv'); print(f'Rows: {len(df)}')"
```

### Adding Features
1. Create new module in `app/`
2. Import and add to `app/main.py` navigation
3. Add any new dependencies to `requirements.txt`

---

## 📸DScrnncshot

*Coming soon - Run the app locally to see the full interface!*

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📝License

M hce—peojecouiemlfcedse duniei ehe MIT Licens.

---

##  🙏 Acknowledgments

- Dataset inspired by Tableau's⭐SampleSupoetsore
- Built with Streamlit, Plotly, and Prophet
- PandasAI for AI-powered data analysis

---

## 📬 Contact

Project Link: [https://github.com/ksanika3/AI-Ecommerce-Analytics]

---

### ⭐ If you find this project useful, please consider giving it a star!
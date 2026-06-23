"""
AI-Powered E-Commerce Analytics Platform
Data Pipeline: Generate Data → Clean → Create Database
"""

import pandas as pd
import numpy as np
from datetime import datetime
import sqlite3
import os
import sys

print("=" * 60)
print("🤖 AI E-Commerce Analytics - Data Pipeline")
print("=" * 60)

# Step 1: Generate Raw Data
print("\n📦 Step 1: Generating raw data...")
exec(open(os.path.join(os.path.dirname(__file__), "generate_superstore_data.py")).read())

# Step 2: Load and Clean Data
print("\n🧹 Step 2: Loading and cleaning data...")
RAW_PATH = os.path.join(os.path.dirname(__file__), "raw", "superstore_full.csv")
PROCESSED_DIR = os.path.join(os.path.dirname(__file__), "processed")
CLEANED_PATH = os.path.join(PROCESSED_DIR, "cleaned_data.csv")

df = pd.read_csv(RAW_PATH)
print(f"Loaded {len(df)} rows from raw data")

# Remove duplicates
df.drop_duplicates(inplace=True)
print(f"After removing duplicates: {len(df)} rows")

# Handle missing values
for col in df.columns:
    if df[col].dtype in ['float64', 'int64']:
        df[col].fillna(0, inplace=True)
    else:
        df[col].fillna(df[col].mode()[0] if not df[col].mode().empty else 'Unknown', inplace=True)

# Convert dates
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])

# Create new features
df['Year'] = df['Order Date'].dt.year
df['Month'] = df['Order Date'].dt.month_name()
df['Month_Num'] = df['Order Date'].dt.month
df['Day_of_Week'] = df['Order Date'].dt.day_name()
df['Quarter'] = df['Order Date'].dt.quarter
df['Profit Margin (%)'] = (df['Profit'] / df['Sales']) * 100
df['Shipping Days'] = (df['Ship Date'] - df['Order Date']).dt.days
df['Profit Margin (%)'] = df['Profit Margin (%)'].replace([np.inf, -np.inf], 0)

# Save cleaned data
os.makedirs(PROCESSED_DIR, exist_ok=True)
df.to_csv(CLEANED_PATH, index=False)
print(f"✅ Cleaned data saved: {len(df)} rows, {len(df.columns)} columns")

# Step 3: Calculate KPIs
print("\n📊 Step 3: Calculating KPIs...")
total_sales = df['Sales'].sum()
total_profit = df['Profit'].sum()
total_orders = df['Order ID'].nunique()
total_customers = df['Customer ID'].nunique()
avg_order_value = total_sales / total_orders
profit_margin = (total_profit / total_sales) * 100 if total_sales > 0 else 0

print(f"💰 Total Revenue:    ${total_sales:,.2f}")
print(f"📈 Total Profit:     ${total_profit:,.2f}")
print(f"📦 Total Orders:     {total_orders:,}")
print(f"👥 Total Customers:  {total_customers:,}")
print(f"🛒 Avg Order Value:  ${avg_order_value:.2f}")
print(f"🎯 Profit Margin:    {profit_margin:.2f}%")

# Step 4: Create SQLite Database
print("\n🗄️ Step 4: Creating SQLite database...")
DB_PATH = os.path.join(PROCESSED_DIR, "ecommerce.db")
conn = sqlite3.connect(DB_PATH)
df.to_sql("orders", conn, if_exists="replace", index=False)

# Create views
conn.execute("""
    CREATE VIEW IF NOT EXISTS v_category_sales AS
    SELECT Category, SUM(Sales) as TotalSales, SUM(Profit) as TotalProfit,
           COUNT(DISTINCT "Order ID") as OrderCount,
           ROUND((SUM(Profit) / SUM(Sales)) * 100, 2) as ProfitMargin
    FROM orders GROUP BY Category ORDER BY TotalSales DESC
""")
conn.execute("""
    CREATE VIEW IF NOT EXISTS v_regional_sales AS
    SELECT Region, SUM(Sales) as TotalSales, SUM(Profit) as TotalProfit,
           COUNT(DISTINCT "Order ID") as OrderCount,
           ROUND((SUM(Profit) / SUM(Sales)) * 100, 2) as ProfitMargin
    FROM orders GROUP BY Region ORDER BY TotalSales DESC
""")
conn.execute("""
    CREATE VIEW IF NOT EXISTS v_monthly_sales AS
    SELECT Year, Month, Month_Num, SUM(Sales) as TotalSales, SUM(Profit) as TotalProfit,
           COUNT(DISTINCT "Order ID") as OrderCount
    FROM orders GROUP BY Year, Month, Month_Num ORDER BY Year, Month_Num
""")
conn.commit()
conn.close()
print(f"✅ Database created: {DB_PATH}")

print("\n" + "=" * 60)
print("🎉 Pipeline Complete! Ready to launch the app!")
print("=" * 60)
print("\n🚀 Start the app with:")
print("   streamlit run AI-Ecommerce-Analytics/app/main.py")
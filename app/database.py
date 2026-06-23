import sqlite3
import pandas as pd
import streamlit as st
import os

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "processed", "ecommerce.db")
CLEANED_DATA_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "processed", "cleaned_data.csv")

def init_database():
    """Initialize SQLite database with cleaned data."""
    if not os.path.exists(CLEANED_DATA_PATH):
        st.error("❌ Cleaned data not found. Please run the data cleaning notebook first.")
        return None
    
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_csv(CLEANED_DATA_PATH)
    df.to_sql("orders", conn, if_exists="replace", index=False)
    
    conn.execute("""
        CREATE VIEW IF NOT EXISTS v_category_sales AS
        SELECT Category, SUM(Sales) as TotalSales, SUM(Profit) as TotalProfit,
               COUNT(DISTINCT "Order ID") as OrderCount,
               ROUND((SUM(Profit) / SUM(Sales)) * 100, 2) as ProfitMargin
        FROM orders
        GROUP BY Category
        ORDER BY TotalSales DESC
    """)
    
    conn.execute("""
        CREATE VIEW IF NOT EXISTS v_regional_sales AS
        SELECT Region, State, SUM(Sales) as TotalSales, SUM(Profit) as TotalProfit,
               COUNT(DISTINCT "Order ID") as OrderCount,
               ROUND((SUM(Profit) / SUM(Sales)) * 100, 2) as ProfitMargin
        FROM orders
        GROUP BY Region, State
        ORDER BY TotalSales DESC
    """)
    
    conn.execute("""
        CREATE VIEW IF NOT EXISTS v_monthly_sales AS
        SELECT Year, Month, Month_Num, SUM(Sales) as TotalSales, SUM(Profit) as TotalProfit,
               COUNT(DISTINCT "Order ID") as OrderCount
        FROM orders
        GROUP BY Year, Month, Month_Num
        ORDER BY Year, Month_Num
    """)
    
    conn.commit()
    return conn

def load_data(query):
    """Execute SQL query and return results as DataFrame."""
    conn = sqlite3.connect(DB_PATH)
    try:
        df = pd.read_sql_query(query, conn)
        return df
    except Exception as e:
        st.error(f"SQL Error: {e}")
        return None
    finally:
        conn.close()

def show_database_ui():
    """Display the SQL Analytics module UI."""
    st.markdown("""
        <h1 style='text-align: center; color: #FF4B4B;'>🗄️ SQL Analytics Engine</h1>
        <p style='text-align: center;'>Run SQL queries directly on your e-commerce data</p>
        <hr>
    """, unsafe_allow_html=True)
    
    if not os.path.exists(DB_PATH):
        with st.spinner("🔄 Initializing database..."):
            conn = init_database()
            if conn:
                st.success("✅ Database initialized successfully!")
    else:
        conn = sqlite3.connect(DB_PATH)
    
    with st.expander("📋 Sample Queries (Click to expand)", expanded=False):
        st.markdown("""
        **Try these queries:**
        
        ```sql
        SELECT "Product Name", SUM(Sales) as TotalSales, SUM(Profit) as TotalProfit
        FROM orders GROUP BY "Product Name" ORDER BY TotalSales DESC LIMIT 10;
        ```
        
        ```sql
        SELECT Year, Month, SUM(Sales) as TotalSales
        FROM orders GROUP BY Year, Month ORDER BY Year, Month_Num;
        ```
        
        ```sql
        SELECT Category, Region, SUM(Sales) as TotalSales, SUM(Profit) as TotalProfit
        FROM orders GROUP BY Category, Region ORDER BY TotalSales DESC;
        ```
        
        ```sql
        SELECT "Customer Name", SUM(Sales) as TotalSales, COUNT(DISTINCT "Order ID") as Orders
        FROM orders GROUP BY "Customer Name" ORDER BY TotalSales DESC LIMIT 10;
        ```
        """)
    
    st.markdown("### ✍️ Write Your SQL Query")
    query = st.text_area(
        "Enter SQL query below:",
        value='SELECT Category, SUM(Sales) as TotalSales, SUM(Profit) as TotalProfit\nFROM orders\nGROUP BY Category\nORDER BY TotalSales DESC\nLIMIT 10;',
        height=150
    )
    
    col1, col2 = st.columns([1, 5])
    with col1:
        run_btn = st.button("▶️ Run Query", type="primary", use_container_width=True)
    with col2:
        if st.button("🗑️ Clear", use_container_width=True):
            st.rerun()
    
    if run_btn and query.strip():
        with st.spinner("🔄 Executing query..."):
            result = load_data(query)
            if result is not None and not result.empty:
                st.success(f"✅ Query returned {len(result)} rows")
                st.dataframe(result, use_container_width=True, height=min(400, 50 * len(result)))
                csv = result.to_csv(index=False).encode('utf-8')
                st.download_button(
                    label="📥 Download Results as CSV",
                    data=csv,
                    file_name="query_results.csv",
                    mime="text/csv",
                )
            elif result is not None and result.empty:
                st.info("ℹ️ Query executed successfully but returned no results.")
    
    with st.expander("📖 Table Schema", expanded=False):
        schema_df = load_data("PRAGMA table_info(orders);")
        if schema_df is not None:
            st.dataframe(schema_df, use_container_width=True)
    
    if conn:
        conn.close()
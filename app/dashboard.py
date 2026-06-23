"""
AI-Powered E-Commerce Analytics - Dynamic Dashboard Module
Allows CSV upload, auto-detects columns, dynamic chart selection
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import os
from io import StringIO

DEFAULT_DATA_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "processed", "cleaned_data.csv")

@st.cache_data
def load_default_data():
    if not os.path.exists(DEFAULT_DATA_PATH):
        return None
    df = pd.read_csv(DEFAULT_DATA_PATH)
    # Try to parse date columns automatically
    for col in df.columns:
        if 'date' in col.lower() or 'time' in col.lower():
            try:
                df[col] = pd.to_datetime(df[col])
            except:
                pass
    return df

def auto_detect_column_types(df):
    """Auto-detect numeric, categorical, and date columns."""
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    categorical_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()
    date_cols = []
    
    for col in df.columns:
        if 'date' in col.lower() or 'time' in col.lower():
            try:
                pd.to_datetime(df[col])
                date_cols.append(col)
                if col in categorical_cols:
                    categorical_cols.remove(col)
            except:
                pass
    
    # Also detect low-cardinality numeric as categorical
    for col in numeric_cols.copy():
        if df[col].nunique() <= 10:
            categorical_cols.append(col)
            numeric_cols.remove(col)
    
    return numeric_cols, categorical_cols, date_cols

def create_kpi_card(label, value, prefix="", suffix="", color_gradient="blue"):
    """Create a styled KPI card."""
    gradients = {
        "blue": "linear-gradient(135deg, #667eea 0%, #764ba2 100%)",
        "pink": "linear-gradient(135deg, #f093fb 0%, #f5576c 100%)",
        "cyan": "linear-gradient(135deg, #4facfe 0%, #00f2fe 100%)",
        "green": "linear-gradient(135deg, #43e97b 0%, #38f9d7 100%)",
        "orange": "linear-gradient(135deg, #fa709a 0%, #fee140 100%)",
        "purple": "linear-gradient(135deg, #a18cd1 0%, #fbc2eb 100%)"
    }
    grad = gradients.get(color_gradient, gradients["blue"])
    
    return f"""
        <div style='background: {grad}; padding: 15px; border-radius: 10px; text-align: center;'>
            <p style='color: white; margin: 0; font-size: 12px;'>{label}</p>
            <h2 style='color: white; margin: 5px 0;'>{prefix}{value}{suffix}</h2>
        </div>
    """

def show_dashboard():
    st.markdown("""
        <h1 style='text-align: center; color: #FF4B4B;'>📊 Analytics Dashboard</h1>
        <hr>
    """, unsafe_allow_html=True)
    
    # ====== DATA SOURCE SELECTION ======
    data_source = st.radio(
        "Select Data Source",
        ["📁 Upload CSV", "📂 Use Default Dataset"],
        horizontal=True
    )
    
    df = None
    
    if data_source == "📁 Upload CSV":
        uploaded_file = st.file_uploader("Choose a CSV file", type="csv", key="dashboard_upload")
        if uploaded_file is not None:
            try:
                df = pd.read_csv(uploaded_file)
                st.success(f"✅ Loaded {len(df)} rows with {len(df.columns)} columns")
            except Exception as e:
                st.error(f"Error loading file: {e}")
                return
        else:
            st.info("👆 Upload a CSV file to get started, or switch to 'Use Default Dataset'")
            # Show preview of expected format
            if os.path.exists(DEFAULT_DATA_PATH):
                sample = pd.read_csv(DEFAULT_DATA_PATH).head(3)
                st.markdown("### 📋 Expected Format (Sample)")
                st.dataframe(sample, use_container_width=True)
            return
    else:
        df = load_default_data()
        if df is None:
            st.error("❌ Default dataset not found. Run the data pipeline first.")
            return
        st.info(f"✅ Using default dataset: {len(df)} rows, {len(df.columns)} columns")
    
    # ====== AUTO-DETECT COLUMNS ======
    numeric_cols, categorical_cols, date_cols = auto_detect_column_types(df)
    
    with st.expander("🔍 Detected Column Types", expanded=False):
        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown("**📊 Numeric Columns**")
            for c in numeric_cols:
                st.markdown(f"- {c}")
        with col2:
            st.markdown("**📁 Categorical Columns**")
            for c in categorical_cols:
                st.markdown(f"- {c}")
        with col3:
            st.markdown("**📅 Date Columns**")
            for c in date_cols:
                st.markdown(f"- {c}")
    
    # ====== DYNAMIC CONFIGURATION ======
    st.sidebar.markdown("## 🔧 Dashboard Configuration")
    
    # Let user configure which columns to use
    st.sidebar.markdown("### 📊 KPI Configuration")
    
    # Default selections based on column names
    default_sales = [c for c in numeric_cols if any(w in c.lower() for w in ['sale', 'revenue', 'amount', 'price', 'total']) ]
    default_profit = [c for c in numeric_cols if any(w in c.lower() for w in ['profit', 'margin', 'income'])]
    default_qty = [c for c in numeric_cols if any(w in c.lower() for w in ['qty', 'quantity', 'count', 'units'])]
    default_id = [c for c in categorical_cols if any(w in c.lower() for w in ['id', 'order', 'invoice', 'transaction'])]
    default_cust = [c for c in categorical_cols if any(w in c.lower() for w in ['customer', 'client', 'user', 'name'])]
    
    kpi_sales_col = st.sidebar.selectbox("💰 Sales/Revenue Column", numeric_cols, 
                                         index=numeric_cols.index(default_sales[0]) if default_sales else 0)
    kpi_profit_col = st.sidebar.selectbox("📈 Profit Column", numeric_cols,
                                          index=numeric_cols.index(default_profit[0]) if default_profit else min(1, len(numeric_cols)-1))
    kpi_qty_col = st.sidebar.selectbox("📦 Quantity Column", numeric_cols,
                                       index=numeric_cols.index(default_qty[0]) if default_qty else min(2, len(numeric_cols)-1))
    
    order_id_col = st.sidebar.selectbox("🔑 Order/ID Column", categorical_cols,
                                        index=categorical_cols.index(default_id[0]) if default_id else 0)
    customer_col = st.sidebar.selectbox("👤 Customer Column", categorical_cols,
                                        index=categorical_cols.index(default_cust[0]) if default_cust else min(1, len(categorical_cols)-1))
    
    # Category and date columns for filtering
    st.sidebar.markdown("### 🎯 Filter Configuration")
    cat_filter_col = st.sidebar.selectbox("📁 Category Filter Column", ['None'] + categorical_cols)
    region_filter_col = st.sidebar.selectbox("🌍 Region Filter Column", ['None'] + categorical_cols)
    date_filter_col = st.sidebar.selectbox("📅 Date Filter Column", ['None'] + date_cols)
    
    # ====== DYNAMIC FILTERS ======
    filtered_df = df.copy()
    filter_applied = False
    
    # Date filter
    if date_filter_col != 'None':
        try:
            filtered_df[date_filter_col] = pd.to_datetime(filtered_df[date_filter_col])
            min_date = filtered_df[date_filter_col].min().date()
            max_date = filtered_df[date_filter_col].max().date()
            if min_date != max_date:
                date_range = st.sidebar.date_input(
                    "📅 Date Range",
                    value=(min_date, max_date),
                    min_value=min_date,
                    max_value=max_date
                )
                if len(date_range) == 2:
                    mask = (filtered_df[date_filter_col].dt.date >= date_range[0]) & (filtered_df[date_filter_col].dt.date <= date_range[1])
                    filtered_df = filtered_df[mask]
                    filter_applied = True
        except:
            pass
    
    # Category filter
    if cat_filter_col != 'None':
        cat_values = ['All'] + sorted(filtered_df[cat_filter_col].unique().tolist())
        selected_cat = st.sidebar.selectbox(f"📁 {cat_filter_col}", cat_values)
        if selected_cat != 'All':
            filtered_df = filtered_df[filtered_df[cat_filter_col] == selected_cat]
            filter_applied = True
    
    # Region filter
    if region_filter_col != 'None':
        region_values = ['All'] + sorted(filtered_df[region_filter_col].unique().tolist())
        selected_region = st.sidebar.selectbox(f"🌍 {region_filter_col}", region_values)
        if selected_region != 'All':
            filtered_df = filtered_df[filtered_df[region_filter_col] == selected_region]
            filter_applied = True
    
    if filter_applied:
        st.sidebar.success(f"Filtered: {len(filtered_df)} rows")
    
    if filtered_df.empty:
        st.warning("⚠️ No data matches the selected filters.")
        return
    
    # ====== DYNAMIC KPI CARDS ======
    st.markdown("## 📊 Key Performance Indicators")
    
    total_sales = filtered_df[kpi_sales_col].sum()
    total_profit = filtered_df[kpi_profit_col].sum()
    total_qty = filtered_df[kpi_qty_col].sum()
    total_orders = filtered_df[order_id_col].nunique()
    total_customers = filtered_df[customer_col].nunique() if customer_col in filtered_df.columns else 0
    profit_margin = (total_profit / total_sales * 100) if total_sales > 0 else 0
    avg_order_value = total_sales / total_orders if total_orders > 0 else 0
    
    kpi_cols = st.columns(6)
    metrics = [
        (kpi_cols[0], "💰 Revenue", f"${total_sales:,.0f}", "", "blue"),
        (kpi_cols[1], "📈 Profit", f"${total_profit:,.0f}", "", "pink"),
        (kpi_cols[2], "📦 Orders", f"{total_orders:,}", "", "cyan"),
        (kpi_cols[3], "👥 Customers", f"{total_customers:,}", "", "green"),
        (kpi_cols[4], "🎯 Margin", f"{profit_margin:.1f}", "%", "orange"),
        (kpi_cols[5], "🛒 AOV", f"${avg_order_value:.0f}", "", "purple")
    ]
    
    for col, label, value, suffix, grad in metrics:
        with col:
            st.markdown(create_kpi_card(label, value, suffix=suffix, color_gradient=grad), unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # ====== DYNAMIC CHART BUILDER ======
    st.markdown("## 🎨 Dynamic Chart Builder")
    
    chart_type = st.selectbox(
        "Select Chart Type",
        ["📈 Line Chart", "📊 Bar Chart", "🥧 Pie Chart", "🔵 Scatter Plot", 
         "📦 Box Plot", "🌡️ Heatmap", "📋 Area Chart", "📊 Histogram",
         "🏔️ Line + Bar Combo", "🎯 Treemap"],
        key="chart_type_selector"
    )
    
    col1, col2 = st.columns(2)
    
    with col1:
        if chart_type in ["📈 Line Chart", "📊 Bar Chart", "📋 Area Chart", "🏔️ Line + Bar Combo"]:
            x_axis = st.selectbox("X-Axis (Categories/Dates)", categorical_cols + date_cols + numeric_cols, key="x1")
            y_axis = st.selectbox("Y-Axis (Values)", numeric_cols, key="y1")
            color_by = st.selectbox("Color By (Optional)", ['None'] + categorical_cols, key="c1")
        elif chart_type == "🥧 Pie Chart":
            x_axis = st.selectbox("Category", categorical_cols, key="x2")
            y_axis = st.selectbox("Values", numeric_cols, key="y2")
            color_by = 'None'
        elif chart_type == "🔵 Scatter Plot":
            x_axis = st.selectbox("X-Axis", numeric_cols, key="x3")
            y_axis = st.selectbox("Y-Axis", numeric_cols, key="y3")
            color_by = st.selectbox("Color By", ['None'] + categorical_cols, key="c3")
            size_by = st.selectbox("Size By (Optional)", ['None'] + numeric_cols, key="s3")
        elif chart_type in ["📦 Box Plot", "📊 Histogram"]:
            x_axis = st.selectbox("X-Axis (Category)", ['None'] + categorical_cols, key="x4")
            y_axis = st.selectbox("Y-Axis (Numeric)", numeric_cols, key="y4")
            color_by = st.selectbox("Color By", ['None'] + categorical_cols, key="c4")
        elif chart_type == "🌡️ Heatmap":
            x_axis = st.selectbox("X-Axis (Rows)", categorical_cols[:10] if len(categorical_cols) > 10 else categorical_cols, key="x5")
            y_axis = st.selectbox("Y-Axis (Columns)", categorical_cols[:10] if len(categorical_cols) > 10 else categorical_cols, key="y5")
            color_by = st.selectbox("Values", numeric_cols, key="c5")
        elif chart_type == "🎯 Treemap":
            x_axis = st.selectbox("Hierarchy (Category)", categorical_cols, key="x7")
            y_axis = st.selectbox("Values", numeric_cols, key="y7")
            color_by = st.selectbox("Color By", ['None'] + numeric_cols, key="c7")
    
    with col2:
        aggregation = st.selectbox("Aggregation", ["Sum", "Average", "Count", "Max", "Min"], key="agg")
        top_n = st.slider("Show Top N", 5, 50, 10, key="topn")
        sort_order = st.radio("Sort Order", ["Descending", "Ascending"], horizontal=True, key="sort")
    
    # ====== GENERATE DYNAMIC CHART ======
    if st.button("🔄 Generate Chart", type="primary", use_container_width=True):
        with st.spinner("Generating chart..."):
            try:
                # Prepare data based on chart type
                agg_map = {
                    "Sum": "sum", "Average": "mean", "Count": "count", 
                    "Max": "max", "Min": "min"
                }
                agg_func = agg_map[aggregation]
                
                if chart_type == "📈 Line Chart":
                    if x_axis in date_cols or 'date' in x_axis.lower():
                        data = filtered_df.groupby(filtered_df[x_axis].dt.date).agg({y_axis: agg_func}).reset_index()
                    elif x_axis in categorical_cols:
                        data = filtered_df.groupby(x_axis).agg({y_axis: agg_func}).reset_index()
                    else:
                        data = filtered_df[[x_axis, y_axis]].copy()
                    
                    if sort_order == "Descending":
                        data = data.sort_values(y_axis, ascending=False).head(top_n)
                    else:
                        data = data.sort_values(y_axis, ascending=True).head(top_n)
                    
                    if color_by != 'None':
                        fig = px.line(data, x=x_axis, y=y_axis, color=color_by, 
                                      title=f'{y_axis} by {x_axis} ({aggregation})', markers=True)
                    else:
                        fig = px.line(data, x=x_axis, y=y_axis, 
                                      title=f'{y_axis} by {x_axis} ({aggregation})', markers=True)
                    st.plotly_chart(fig, use_container_width=True)
                
                elif chart_type == "📊 Bar Chart":
                    data = filtered_df.groupby(x_axis).agg({y_axis: agg_func}).reset_index()
                    if sort_order == "Descending":
                        data = data.sort_values(y_axis, ascending=False).head(top_n)
                    else:
                        data = data.sort_values(y_axis, ascending=True).head(top_n)
                    
                    if color_by != 'None':
                        fig = px.bar(data, x=x_axis, y=y_axis, color=color_by,
                                     title=f'{y_axis} by {x_axis} ({aggregation})', text_auto='.2s')
                    else:
                        fig = px.bar(data, x=x_axis, y=y_axis,
                                     title=f'{y_axis} by {x_axis} ({aggregation})', text_auto='.2s',
                                     color_discrete_sequence=['#667eea'])
                    st.plotly_chart(fig, use_container_width=True)
                
                elif chart_type == "🥧 Pie Chart":
                    data = filtered_df.groupby(x_axis).agg({y_axis: agg_func}).reset_index()
                    data = data.sort_values(y_axis, ascending=False).head(top_n)
                    fig = px.pie(data, values=y_axis, names=x_axis,
                                 title=f'{y_axis} Distribution by {x_axis}', hole=0.4)
                    st.plotly_chart(fig, use_container_width=True)
                
                elif chart_type == "🔵 Scatter Plot":
                    data = filtered_df.head(1000)  # Limit for performance
                    if size_by != 'None':
                        fig = px.scatter(data, x=x_axis, y=y_axis, color=color_by if color_by != 'None' else None,
                                         size=size_by, hover_data=[customer_col] if customer_col in data.columns else None,
                                         title=f'{y_axis} vs {x_axis}')
                    else:
                        fig = px.scatter(data, x=x_axis, y=y_axis, color=color_by if color_by != 'None' else None,
                                         hover_data=[customer_col] if customer_col in data.columns else None,
                                         title=f'{y_axis} vs {x_axis}')
                    st.plotly_chart(fig, use_container_width=True)
                
                elif chart_type == "📦 Box Plot":
                    data = filtered_df.head(5000)
                    if x_axis != 'None':
                        fig = px.box(data, x=x_axis, y=y_axis, color=color_by if color_by != 'None' else None,
                                     title=f'{y_axis} Distribution by {x_axis}')
                    else:
                        fig = px.box(data, y=y_axis, title=f'{y_axis} Distribution')
                    st.plotly_chart(fig, use_container_width=True)
                
                elif chart_type == "🌡️ Heatmap":
                    pivot = filtered_df.pivot_table(
                        values=color_by, index=x_axis, columns=y_axis, aggfunc=agg_func
                    ).fillna(0)
                    fig = px.imshow(pivot, text_auto='.0f', aspect='auto',
                                    title=f'{color_by} Heatmap: {x_axis} vs {y_axis}',
                                    color_continuous_scale='Viridis')
                    st.plotly_chart(fig, use_container_width=True)
                
                elif chart_type == "📋 Area Chart":
                    if x_axis in date_cols or 'date' in x_axis.lower():
                        data = filtered_df.groupby(filtered_df[x_axis].dt.date).agg({y_axis: agg_func}).reset_index()
                    else:
                        data = filtered_df.groupby(x_axis).agg({y_axis: agg_func}).reset_index()
                    
                    if color_by != 'None':
                        fig = px.area(data, x=x_axis, y=y_axis, color=color_by,
                                      title=f'{y_axis} by {x_axis} ({aggregation})')
                    else:
                        fig = px.area(data, x=x_axis, y=y_axis,
                                      title=f'{y_axis} by {x_axis} ({aggregation})')
                    st.plotly_chart(fig, use_container_width=True)
                
                elif chart_type == "📊 Histogram":
                    data = filtered_df[y_axis].dropna()
                    fig = px.histogram(data, x=y_axis, nbins=30,
                                       title=f'{y_axis} Distribution (Histogram)')
                    st.plotly_chart(fig, use_container_width=True)
                
                elif chart_type == "🏔️ Line + Bar Combo":
                    data = filtered_df.groupby(x_axis).agg({y_axis: [agg_func, 'count']}).reset_index()
                    data.columns = [x_axis, y_axis, 'Count']
                    if sort_order == "Descending":
                        data = data.sort_values(y_axis, ascending=False).head(top_n)
                    else:
                        data = data.sort_values(y_axis, ascending=True).head(top_n)
                    
                    fig = make_subplots(specs=[[{"secondary_y": True}]])
                    fig.add_trace(go.Bar(name=y_axis, x=data[x_axis], y=data[y_axis], marker_color='#667eea'), secondary_y=False)
                    fig.add_trace(go.Scatter(name='Count', x=data[x_axis], y=data['Count'], mode='lines+markers', marker_color='#f5576c'), secondary_y=True)
                    fig.update_layout(title_text=f'{y_axis} and Count by {x_axis}')
                    st.plotly_chart(fig, use_container_width=True)
                
                elif chart_type == "🎯 Treemap":
                    data = filtered_df.groupby(x_axis).agg({y_axis: agg_func}).reset_index()
                    data = data.sort_values(y_axis, ascending=False).head(top_n)
                    if color_by != 'None':
                        fig = px.treemap(data, path=[x_axis], values=y_axis, color=color_by,
                                         title=f'{y_axis} by {x_axis} (Treemap)')
                    else:
                        fig = px.treemap(data, path=[x_axis], values=y_axis,
                                         title=f'{y_axis} by {x_axis} (Treemap)')
                    st.plotly_chart(fig, use_container_width=True)
            
            except Exception as e:
                st.error(f"❌ Error generating chart: {e}")
                st.info("💡 Try selecting different columns or chart type.")
    
    # ====== DATA TABLE ======
    with st.expander("📋 View Raw Data", expanded=False):
        st.dataframe(filtered_df.head(100), use_container_width=True)
        st.markdown(f"*Showing {min(100, len(filtered_df))} of {len(filtered_df)} rows*")
        
        csv_data = filtered_df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 Download Filtered Data as CSV",
            data=csv_data,
            file_name="filtered_data.csv",
            mime="text/csv",
        )
    
    # ====== QUICK INSIGHTS ======
    st.markdown("---")
    with st.expander("💡 Quick Insights", expanded=False):
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**🏆 Top Performers**")
            if cat_filter_col != 'None' and kpi_sales_col in numeric_cols:
                top_cat = filtered_df.groupby(cat_filter_col)[kpi_sales_col].sum().sort_values(ascending=False).head(5)
                st.markdown(f"Top {cat_filter_col} by {kpi_sales_col}:")
                for i, (name, val) in enumerate(top_cat.items(), 1):
                    st.markdown(f"{i}. **{name}**: ${val:,.2f}")
        
        with col2:
            st.markdown("**📊 Summary Statistics**")
            stats = filtered_df[numeric_cols].describe().T[['mean', 'std', 'min', 'max']]
            stats = stats.round(2)
            st.dataframe(stats, use_container_width=True)
    
    # ====== SESSION STATE ======
    st.markdown("---")
    st.caption(f"🤖 AI E-Commerce Analytics • Data: {len(filtered_df)} rows • Last updated: just now")
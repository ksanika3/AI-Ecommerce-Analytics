import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import os

DATA_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "processed", "cleaned_data.csv")
FORECAST_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "processed", "forecast_data.csv")

@st.cache_data
def load_data():
    if not os.path.exists(DATA_PATH):
        return None
    df = pd.read_csv(DATA_PATH)
    df['Order Date'] = pd.to_datetime(df['Order Date'])
    return df

def show_forecast():
    st.markdown("""
        <h1 style='text-align: center; color: #FF4B4B;'>🔮 Sales Forecasting</h1>
        <p style='text-align: center;'>Predict future sales trends using AI-powered time series analysis</p>
        <hr>
    """, unsafe_allow_html=True)
    
    df = load_data()
    if df is None:
        st.error("❌ Cleaned data not found. Please run the data cleaning notebook first.")
        return
    
    # Aggregate daily sales
    daily_sales = df.groupby('Order Date')['Sales'].sum().reset_index()
    daily_sales.columns = ['ds', 'y']
    daily_sales = daily_sales.sort_values('ds')
    
    st.markdown("### 📈 Historical Sales Data")
    
    # Plot historical data
    fig = px.line(daily_sales, x='ds', y='y', 
                  title='Daily Sales (Historical)',
                  labels={'ds': 'Date', 'y': 'Sales ($)'})
    fig.update_traces(line_color='#667eea', line_width=2)
    fig.update_layout(hovermode='x unified')
    st.plotly_chart(fig, use_container_width=True)
    
    # Simple moving average forecast
    st.markdown("### 🔮 Sales Forecast (Next 30 Days)")
    st.info("""
    Using a **Seasonal Moving Average** model to predict the next 30 days of sales.
    For more accurate predictions with Prophet, run the `03_forecasting.ipynb` notebook.
    """)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        forecast_days = st.slider("Forecast Period (Days)", 7, 90, 30)
        seasonality = st.selectbox("Seasonality Pattern", 
                                   ["Weekly (7 days)", "Monthly (30 days)", "Quarterly (90 days)"],
                                   index=0)
    
    with col2:
        st.markdown("### 📊 Model Parameters")
        st.markdown("""
        - **Method:** Seasonal Moving Average
        - **Trend:** Linear extrapolation
        - **Confidence:** 95% prediction interval
        - **Seasonality:** Detected from historical patterns
        """)
    
    # Determine seasonality period
    season_map = {
        "Weekly (7 days)": 7,
        "Monthly (30 days)": 30,
        "Quarterly (90 days)": 90
    }
    season_period = season_map[seasonality]
    
    # Calculate simple forecast
    last_date = daily_sales['ds'].max()
    
    # Get average daily sales by day of week
    daily_sales['dow'] = daily_sales['ds'].dt.dayofweek
    dow_avg = daily_sales.groupby('dow')['y'].mean()
    
    # Recent trend
    recent_30 = daily_sales.tail(30)['y'].mean()
    recent_7 = daily_sales.tail(7)['y'].mean()
    trend_factor = (recent_7 - recent_30) / 30 if recent_30 > 0 else 0
    
    # Generate forecast
    forecast_data = daily_sales[['ds', 'y']].copy()
    forecast_data['Type'] = 'Historical'
    
    future_dates = []
    future_sales = []
    future_lower = []
    future_upper = []
    
    for i in range(1, forecast_days + 1):
        future_date = last_date + timedelta(days=i)
        dow = future_date.dayofweek
        
        # Base prediction from day-of-week average
        base_pred = dow_avg[dow]
        
        # Add trend component
        trend = trend_factor * i
        
        # Add seasonal component
        if season_period == 7:
            season_effect = 0
        elif season_period == 30:
            # Approximate monthly seasonality
            day_of_month = future_date.day
            season_effect = np.sin(2 * np.pi * day_of_month / 30) * base_pred * 0.1
        else:
            # Quarterly seasonality
            month = future_date.month
            season_effect = np.sin(2 * np.pi * month / 12) * base_pred * 0.15
        
        predicted = base_pred + trend + season_effect
        
        # Confidence interval (wider for longer predictions)
        std = daily_sales['y'].std() * (1 + i * 0.02)
        
        future_dates.append(future_date)
        future_sales.append(max(0, predicted))
        future_lower.append(max(0, predicted - 1.96 * std))
        future_upper.append(predicted + 1.96 * std)
    
    forecast_future = pd.DataFrame({
        'ds': future_dates,
        'y': future_sales,
        'yhat_lower': future_lower,
        'yhat_upper': future_upper,
        'Type': 'Forecast'
    })
    
    # Historical data
    last_90_days = daily_sales.tail(90).copy()
    last_90_days['yhat_lower'] = last_90_days['y']
    last_90_days['yhat_upper'] = last_90_days['y']
    last_90_days['Type'] = 'Historical'
    
    # Combine for plotting
    plot_data = pd.concat([last_90_days, forecast_future], ignore_index=True)
    
    # Plot forecast
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=plot_data['ds'], y=plot_data['y'],
        mode='lines', name='Historical',
        line=dict(color='#667eea', width=2)
    ))
    
    fig.add_trace(go.Scatter(
        x=plot_data[plot_data['Type'] == 'Forecast']['ds'],
        y=plot_data[plot_data['Type'] == 'Forecast']['y'],
        mode='lines', name='Forecast',
        line=dict(color='#f5576c', width=2, dash='dash')
    ))
    
    fig.add_trace(go.Scatter(
        x=plot_data['ds'],
        y=plot_data['yhat_upper'],
        mode='lines', name='Upper Bound',
        line=dict(color='rgba(245, 87, 108, 0.3)', width=0),
        showlegend=True
    ))
    
    fig.add_trace(go.Scatter(
        x=plot_data['ds'],
        y=plot_data['yhat_lower'],
        mode='lines', name='Lower Bound',
        line=dict(color='rgba(245, 87, 108, 0.3)', width=0),
        fill='tonexty',
        fillcolor='rgba(245, 87, 108, 0.1)',
        showlegend=True
    ))
    
    fig.add_vline(x=last_date, line_dash="dash", line_color="gray",
                  annotation_text="Today")
    
    fig.update_layout(
        title=f'Sales Forecast - Next {forecast_days} Days',
        xaxis_title='Date',
        yaxis_title='Daily Sales ($)',
        hovermode='x unified',
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Forecast summary
    st.markdown("### 📊 Forecast Summary")
    
    total_forecast = sum(future_sales)
    avg_daily = np.mean(future_sales)
    peak_idx = np.argmax(future_sales)
    peak_date = future_dates[peak_idx]
    peak_value = future_sales[peak_idx]
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
            <div style='background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 15px; border-radius: 10px; text-align: center;'>
                <p style='color: white; margin: 0; font-size: 12px;'>📊 Forecasted Revenue</p>
                <h3 style='color: white; margin: 5px 0;'>${total_forecast:,.0f}</h3>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
            <div style='background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); padding: 15px; border-radius: 10px; text-align: center;'>
                <p style='color: white; margin: 0; font-size: 12px;'>📈 Avg Daily Sales</p>
                <h3 style='color: white; margin: 5px 0;'>${avg_daily:,.0f}</h3>
            </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
            <div style='background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%); padding: 15px; border-radius: 10px; text-align: center;'>
                <p style='color: white; margin: 0; font-size: 12px;'>🏆 Peak Day</p>
                <h3 style='color: white; margin: 5px 0; font-size: 14px;'>{peak_date.strftime("%b %d")}</h3>
            </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown(f"""
            <div style='background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%); padding: 15px; border-radius: 10px; text-align: center;'>
                <p style='color: white; margin: 0; font-size: 12px;'>🎯 Peak Value</p>
                <h3 style='color: white; margin: 5px 0;'>${peak_value:,.0f}</h3>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Monthly forecast breakdown
    st.markdown("### 📅 Monthly Forecast Breakdown")
    
    forecast_df = pd.DataFrame({
        'Date': future_dates,
        'Forecasted Sales': [f"${s:,.2f}" for s in future_sales],
        'Lower Bound': [f"${l:,.2f}" for l in future_lower],
        'Upper Bound': [f"${u:,.2f}" for u in future_upper],
        'Confidence Range': [f"${u-l:,.2f}" for l, u in zip(future_lower, future_upper)]
    })
    
    # Weekly aggregation
    forecast_df['Date'] = pd.to_datetime([d.date() for d in future_dates])
    weekly_forecast = forecast_df.copy()
    weekly_forecast['Week'] = weekly_forecast['Date'].dt.isocalendar().week.astype(str)
    weekly_forecast['Year'] = weekly_forecast['Date'].dt.isocalendar().year.astype(str)
    weekly_forecast['Week Label'] = 'W' + weekly_forecast['Week'] + ' ' + weekly_forecast['Year']
    
    st.dataframe(forecast_df[['Date', 'Forecasted Sales', 'Lower Bound', 'Upper Bound']].head(14), 
                 hide_index=True, use_container_width=True)
    
    # Download forecast
    csv = forecast_df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Download Full Forecast as CSV",
        data=csv,
        file_name="sales_forecast.csv",
        mime="text/csv",
        use_container_width=True
    )
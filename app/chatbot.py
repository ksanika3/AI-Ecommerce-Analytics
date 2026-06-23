import streamlit as st
import pandas as pd
import numpy as np
import os

DATA_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "processed", "cleaned_data.csv")

@st.cache_data
def load_data():
    if not os.path.exists(DATA_PATH):
        return None
    df = pd.read_csv(DATA_PATH)
    return df

def answer_business_question(question, df):
    """Answer common business questions using data analysis."""
    q = question.lower().strip()
    
    if not q:
        return None
    
    # Product profit questions
    if all(word in q for word in ['product', 'profit']) and any(w in q for w in ['highest', 'most', 'top', 'best', 'max']):
        top = df.groupby('Product Name')['Profit'].sum().sort_values(ascending=False).head(1)
        top5 = df.groupby('Product Name')['Profit'].sum().sort_values(ascending=False).head(5)
        result = f"🏆 **Top profit product:** {top.index[0]} (${top.values[0]:,.2f})\n\n"
        result += "**Top 5 Profitable Products:**\n"
        for i, (name, profit) in enumerate(top5.items(), 1):
            result += f"  {i}. {name}: ${profit:,.2f}\n"
        return result
    
    # Product sales questions
    if all(word in q for word in ['product', 'sale']) and any(w in q for w in ['top', 'highest', 'best', 'most', 'max']):
        top = df.groupby('Product Name')['Sales'].sum().sort_values(ascending=False).head(5)
        result = "🏆 **Top 5 Best Selling Products:**\n"
        for i, (name, sales) in enumerate(top.items(), 1):
            result += f"  {i}. {name}: ${sales:,.2f}\n"
        return result
    
    # Best sales month
    if ('sale' in q or 'revenue' in q) and 'month' in q:
        monthly = df.groupby(['Year', 'Month', 'Month_Num'])['Sales'].sum().reset_index()
        best = monthly.loc[monthly['Sales'].idxmax()]
        worst = monthly.loc[monthly['Sales'].idxmin()]
        avg = monthly['Sales'].mean()
        return (f"📅 **Best Sales Month:** {best['Month']} {best['Year']} (${best['Sales']:,.2f})\n"
                f"📉 **Worst Sales Month:** {worst['Month']} {worst['Year']} (${worst['Sales']:,.2f})\n"
                f"📊 **Average Monthly Sales:** ${avg:,.2f}")
    
    # Region with lowest profit margin
    if all(w in q for w in ['region', 'profit', 'margin']) and any(w in q for w in ['low', 'worst', 'min', 'bad']):
        region_margin = df.groupby('Region').apply(
            lambda x: (x['Profit'].sum() / x['Sales'].sum()) * 100
        ).sort_values()
        result = "📊 **Profit Margin by Region:**\n"
        for region, margin in region_margin.items():
            emoji = "🟢" if margin >= 30 else "🟡" if margin >= 15 else "🔴"
            result += f"  {emoji} {region}: {margin:.2f}%\n"
        return result
    
    # Top region by sales
    if all(w in q for w in ['region', 'sale']) and any(w in q for w in ['best', 'top', 'highest']):
        region = df.groupby('Region')['Sales'].sum().sort_values(ascending=False)
        total = region.sum()
        result = "💰 **Sales by Region:**\n"
        for r, s in region.items():
            pct = (s / total) * 100
            result += f"  • {r}: ${s:,.2f} ({pct:.1f}%)\n"
        return result
    
    # Top customers
    if ('customer' in q or 'client' in q) and ('top' in q or 'best' in q):
        top = df.groupby('Customer Name')['Sales'].sum().sort_values(ascending=False).head(10)
        result = "👑 **Top 10 Customers by Revenue:**\n"
        for i, (name, sales) in enumerate(top.items(), 1):
            result += f"  {i}. {name}: ${sales:,.2f}\n"
        return result
    
    # Category analysis
    if 'category' in q and ('losing' in q or 'money' in q or 'profit' in q or 'loss' in q):
        cat = df.groupby('Category').agg({'Sales': 'sum', 'Profit': 'sum'}).reset_index()
        cat['Margin'] = (cat['Profit'] / cat['Sales'] * 100).round(2)
        cat = cat.sort_values('Profit')
        result = "📦 **Category Profitability Analysis:**\n"
        for _, row in cat.iterrows():
            emoji = "✅" if row['Profit'] >= 0 else "❌"
            result += f"  {emoji} {row['Category']}: Profit=${row['Profit']:,.2f} (Margin: {row['Margin']}%)\n"
        return result
    
    # Order count
    if ('order' in q) and ('how many' in q or 'count' in q or 'total' in q):
        total_orders = df['Order ID'].nunique()
        if 'year' in q:
            for year in [2022, 2023, 2024]:
                if str(year) in q:
                    count = df[df['Year'] == year]['Order ID'].nunique()
                    return f"📦 Total orders in {year}: **{count:,}**"
        return f"📦 Total orders in dataset: **{total_orders:,}**"
    
    # Revenue
    if ('total' in q and 'revenue' in q) or ('total' in q and 'sale' in q):
        return f"💰 **Total Revenue:** ${df['Sales'].sum():,.2f}"
    
    # Profit
    if ('total' in q and 'profit' in q) or ('overall' in q and 'profit' in q):
        return f"📈 **Total Profit:** ${df['Profit'].sum():,.2f}"
    
    # Profit margin
    if 'profit margin' in q or 'margin' in q:
        total_profit = df['Profit'].sum()
        total_sales = df['Sales'].sum()
        margin = (total_profit / total_sales) * 100 if total_sales > 0 else 0
        return (f"🎯 **Overall Profit Margin:** {margin:.2f}%\n"
                f"  • Total Profit: ${total_profit:,.2f}\n"
                f"  • Total Sales: ${total_sales:,.2f}")
    
    # Average order value
    if 'average order' in q or 'avg order' in q or 'aov' in q:
        aov = df['Sales'].sum() / df['Order ID'].nunique()
        return f"🛒 **Average Order Value (AOV):** ${aov:.2f}"
    
    # Discount impact
    if 'discount' in q and ('impact' in q or 'effect' in q or 'affect' in q):
        no_disc = df[df['Discount'] == 0]['Profit Margin (%)'].mean()
        low_disc = df[(df['Discount'] > 0) & (df['Discount'] <= 0.1)]['Profit Margin (%)'].mean()
        high_disc = df[df['Discount'] > 0.1]['Profit Margin (%)'].mean()
        return (f"📉 **Impact of Discounts on Profit Margin:**\n"
                f"  ✅ No discount: {no_disc:.1f}%\n"
                f"  🟡 0-10% discount: {low_disc:.1f}%\n"
                f"  🔴 >10% discount: {high_disc:.1f}%\n\n"
                f"💡 **Insight:** Higher discounts significantly reduce profit margins!")
    
    # Number of customers
    if 'customer' in q and ('how many' in q or 'total' in q or 'count' in q):
        return f"👥 **Total Customers:** {df['Customer ID'].nunique():,}"
    
    # Best selling category
    if 'best' in q and 'category' in q:
        cat = df.groupby('Category')['Sales'].sum().sort_values(ascending=False)
        return f"📦 **Best Selling Category:** {cat.index[0]} (${cat.values[0]:,.2f})"
    
    # General stats
    if 'summary' in q or 'overview' in q or 'kpi' in q or 'stat' in q:
        total_sales = df['Sales'].sum()
        total_profit = df['Profit'].sum()
        total_orders = df['Order ID'].nunique()
        total_customers = df['Customer ID'].nunique()
        margin = (total_profit / total_sales) * 100 if total_sales > 0 else 0
        aov = total_sales / total_orders if total_orders > 0 else 0
        
        return (f"📊 **Business Overview**\n\n"
                f"💰 Revenue: ${total_sales:,.2f}\n"
                f"📈 Profit: ${total_profit:,.2f}\n"
                f"🎯 Profit Margin: {margin:.2f}%\n"
                f"📦 Total Orders: {total_orders:,}\n"
                f"👥 Total Customers: {total_customers:,}\n"
                f"🛒 Avg Order Value: ${aov:.2f}")
    
    # If no specific pattern matches
    return ("🤖 I can help answer business questions like:\n\n"
            "• 'Which product generated the highest profit?'\n"
            "• 'What was the best sales month?'\n"
            "• 'Which region has the lowest profit margin?'\n"
            "• 'Show the top customers by revenue'\n"
            "• 'Which category is losing money?'\n"
            "• 'What is the profit margin?'\n"
            "• 'How does discount affect profit?'\n"
            "• 'Give me a business overview'\n\n"
            "💡 Try asking any of these in plain English!")


def show_chatbot():
    st.markdown("""
        <h1 style='text-align: center; color: #FF4B4B;'>🤖 AI Business Intelligence Chatbot</h1>
        <p style='text-align: center;'>Ask business questions in plain English and get instant insights from your data</p>
        <hr>
    """, unsafe_allow_html=True)
    
    df = load_data()
    if df is None:
        st.error("❌ Cleaned data not found. Please run the data cleaning notebook first.")
        return
    
    # Initialize chat history
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []
    
    # Check if an example was just clicked (stored in session state)
    if 'pending_question' in st.session_state and st.session_state.pending_question:
        question = st.session_state.pending_question
        st.session_state.pending_question = None  # Clear it
        
        # Process the question immediately
        st.session_state.chat_history.append({'role': 'user', 'content': question})
        response = answer_business_question(question, df)
        if response:
            st.session_state.chat_history.append({'role': 'ai', 'content': response})
    
    # Display chat history with proper white font color
    st.markdown("### 💬 Chat")
    
    chat_container = st.container()
    with chat_container:
        for message in st.session_state.chat_history:
            if message['role'] == 'user':
                st.markdown(f"""
                    <div style='background-color: #2D2D2D; padding: 10px 15px; border-radius: 15px 15px 5px 15px; margin: 8px 0; text-align: right; border: 1px solid #FF4B4B;'>
                        <span style='color: #FF6B6B; font-weight: bold;'>🙋 You:</span>
                        <span style='color: #FFFFFF;'> {message['content']}</span>
                    </div>
                """, unsafe_allow_html=True)
            else:
                # Convert \n to <br> for HTML display
                content_html = message['content'].replace('\n', '<br>')
                st.markdown(f"""
                    <div style='background-color: #2D2D2D; padding: 10px 15px; border-radius: 15px 15px 15px 5px; margin: 8px 0; border: 1px solid #667eea;'>
                        <span style='color: #667eea; font-weight: bold;'>🤖 AI:</span>
                        <span style='color: #FFFFFF; line-height: 1.6;'> {content_html}</span>
                    </div>
                """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Input area
    st.markdown("### ✍️ Ask a Question")
    
    col1, col2 = st.columns([5, 1])
    
    with col1:
        user_input = st.text_input(
            "Type your business question here...",
            placeholder="e.g., Which product generated the highest profit?",
            label_visibility="collapsed",
            key="chat_input"
        )
    
    with col2:
        send_clicked = st.button("📤 Send", type="primary", use_container_width=True)
    
    # Process manual input
    if send_clicked and user_input and user_input.strip():
        st.session_state.chat_history.append({'role': 'user', 'content': user_input.strip()})
        with st.spinner("🤔 Analyzing your data..."):
            response = answer_business_question(user_input.strip(), df)
        if response:
            st.session_state.chat_history.append({'role': 'ai', 'content': response})
        st.rerun()
    
    # Example questions - use session state callback to avoid infinite loop
    st.markdown("### 💡 Try an Example Question")
    
    # Define example questions in rows for a cleaner layout
    example_questions = [
        "Which product generated the highest profit?",
        "What was the best sales month?",
        "Which region has the lowest profit margin?",
        "Show the top 10 customers by revenue",
        "Which category is losing money?",
        "What is the overall profit margin?",
        "How does discount impact profit?",
        "Give me a business overview"
    ]
    
    cols = st.columns(4)
    for i, q in enumerate(example_questions):
        with cols[i % 4]:
            if st.button(f"💬 {q}", use_container_width=True, key=f"exmpl_{i}"):
                st.session_state.pending_question = q
                st.rerun()
    
    # Clear chat button
    if st.session_state.chat_history:
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("🗑️ Clear Chat", use_container_width=True):
            st.session_state.chat_history = []
            st.rerun()
    
    # Quick stats sidebar
    st.sidebar.markdown("## 📊 Quick Stats")
    total_sales = df['Sales'].sum()
    total_profit = df['Profit'].sum()
    total_orders = df['Order ID'].nunique()
    total_customers = df['Customer ID'].nunique()
    
    st.sidebar.markdown(f"💰 **Revenue:** ${total_sales:,.0f}")
    st.sidebar.markdown(f"📈 **Profit:** ${total_profit:,.0f}")
    st.sidebar.markdown(f"📦 **Orders:** {total_orders:,}")
    st.sidebar.markdown(f"👥 **Customers:** {total_customers:,}")
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("""
    ### 🤖 How it works
    
    This AI chatbot uses **rule-based natural language processing** to understand your questions and query the database in real-time.
    
    **For OpenAI-powered version:**
    ```bash
    pip install pandasai openai
    ```
    Then update the code to use PandasAI with your API key.
    """)
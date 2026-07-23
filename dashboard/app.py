import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import os

# Page configuration
st.set_page_config(
    page_title="Sales Performance Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for glassmorphic styling, modern typography, and metric cards
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    html, body, [class*="css"]  {
        font-family: 'Inter', sans-serif;
    }
    
    /* Main Background */
    .stApp {
        background-color: #0e1117;
        color: #e0e6ed;
    }
    
    /* Metric Cards Styling */
    .metric-card {
        background: linear-gradient(135deg, rgba(255,255,255,0.05) 0%, rgba(255,255,255,0.01) 100%);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 12px;
        padding: 20px 15px;
        text-align: center;
        box-shadow: 0 4px 20px 0 rgba(0,0,0,0.37);
        backdrop-filter: blur(10px);
        transition: transform 0.3s ease, border-color 0.3s ease;
    }
    .metric-card:hover {
        transform: translateY(-4px);
        border-color: #00d2ff;
    }
    .metric-title {
        font-size: 0.85rem;
        font-weight: 500;
        color: #8b9bb4;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-bottom: 8px;
    }
    .metric-value {
        font-size: 1.8rem;
        font-weight: 700;
        color: #ffffff;
        margin-bottom: 4px;
    }
    .metric-sub {
        font-size: 0.78rem;
        font-weight: 500;
    }
    .positive { color: #00e676; }
    .negative { color: #ff5252; }
    .neutral  { color: #00e5ff; }
    
    /* Section Container Cards */
    .content-box {
        background: rgba(22, 27, 34, 0.7);
        border: 1px solid rgba(48, 54, 61, 0.8);
        border-radius: 12px;
        padding: 20px;
        margin-bottom: 20px;
    }
    
    /* Header Container */
    .header-container {
        background: linear-gradient(90deg, #1e293b 0%, #0f172a 100%);
        border-bottom: 2px solid #3b82f6;
        padding: 24px 30px;
        border-radius: 12px;
        margin-bottom: 25px;
    }
    .header-title {
        font-size: 2.2rem;
        font-weight: 800;
        background: linear-gradient(90deg, #38bdf8, #818cf8, #c084fc);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 0;
    }
    .header-subtitle {
        color: #94a3b8;
        font-size: 1.05rem;
        margin-top: 6px;
    }
</style>
""", unsafe_allow_html=True)

# Function to load dataset
@st.cache_data
def load_data():
    data_path = os.path.join("data", "sales.csv")
    if not os.path.exists(data_path):
        # Fallback to root or script path if nested
        data_path = os.path.join("..", "data", "sales.csv")
    
    df = pd.read_csv(data_path)
    df['Order_Date'] = pd.to_datetime(df['Order_Date'])
    df['Year'] = df['Order_Date'].dt.year
    df['Month'] = df['Order_Date'].dt.strftime('%b')
    df['Month_Num'] = df['Order_Date'].dt.month
    df['YearMonth'] = df['Order_Date'].dt.to_period('M').astype(str)
    return df

df = load_data()

# Header Banner
st.markdown("""
<div class="header-container">
    <div class="header-title">Sales Performance Analytics Dashboard</div>
    <div class="header-subtitle">An Interactive Business Intelligence Dashboard for Sales Analysis and Decision Support</div>
</div>
""", unsafe_allow_html=True)

# Sidebar Filters
st.sidebar.image("https://img.icons8.com/isometric-line/100/38bdf8/analytics.png", width=64)
st.sidebar.title("🔍 Dynamic Filters")

# Year Filter
years = sorted(df['Year'].unique())
selected_years = st.sidebar.multiselect("Year", years, default=years)

# Region Filter
regions = sorted(df['Region'].unique())
selected_regions = st.sidebar.multiselect("Region", regions, default=regions)

# State Filter (Filtered based on Region)
available_states = sorted(df[df['Region'].isin(selected_regions)]['State'].unique())
selected_states = st.sidebar.multiselect("State", available_states, default=available_states)

# Category Filter
categories = sorted(df['Category'].unique())
selected_categories = st.sidebar.multiselect("Category", categories, default=categories)

# Sub-Category Filter (Filtered based on Category)
available_subcats = sorted(df[df['Category'].isin(selected_categories)]['Sub_Category'].unique())
selected_subcats = st.sidebar.multiselect("Sub-Category", available_subcats, default=available_subcats)

# Segment Filter
segments = sorted(df['Segment'].unique())
selected_segments = st.sidebar.multiselect("Customer Segment", segments, default=segments)

# Payment Mode Filter
payment_modes = sorted(df['Payment_Mode'].unique())
selected_payments = st.sidebar.multiselect("Payment Mode", payment_modes, default=payment_modes)

# Apply Filters
filtered_df = df[
    (df['Year'].isin(selected_years)) &
    (df['Region'].isin(selected_regions)) &
    (df['State'].isin(selected_states)) &
    (df['Category'].isin(selected_categories)) &
    (df['Sub_Category'].isin(selected_subcats)) &
    (df['Segment'].isin(selected_segments)) &
    (df['Payment_Mode'].isin(selected_payments))
]

if filtered_df.empty:
    st.warning("⚠️ No data available matching the selected filter criteria. Please adjust your filters.")
    st.stop()

# Key Performance Indicators (Top Cards)
total_sales = filtered_df['Sales'].sum()
total_profit = filtered_df['Profit'].sum()
total_orders = filtered_df['Order_ID'].nunique()
avg_order_value = total_sales / total_orders if total_orders > 0 else 0
profit_margin = (total_profit / total_sales * 100) if total_sales > 0 else 0
avg_discount = filtered_df['Discount'].mean() * 100

c1, c2, c3, c4, c5 = st.columns(5)

with c1:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-title">Total Sales</div>
        <div class="metric-value">${total_sales:,.2f}</div>
        <div class="metric-sub neutral">💼 Revenue Generated</div>
    </div>
    """, unsafe_allow_html=True)

with c2:
    profit_class = "positive" if total_profit >= 0 else "negative"
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-title">Total Profit</div>
        <div class="metric-value">${total_profit:,.2f}</div>
        <div class="metric-sub {profit_class}">📈 Margin: {profit_margin:.1f}%</div>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-title">Total Orders</div>
        <div class="metric-value">{total_orders:,}</div>
        <div class="metric-sub neutral">📦 Transactions</div>
    </div>
    """, unsafe_allow_html=True)

with c4:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-title">Avg Order Value</div>
        <div class="metric-value">${avg_order_value:,.2f}</div>
        <div class="metric-sub neutral">🛒 Per Basket</div>
    </div>
    """, unsafe_allow_html=True)

with c5:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-title">Avg Discount</div>
        <div class="metric-value">{avg_discount:.1f}%</div>
        <div class="metric-sub positive">🏷️ Promotion Rate</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# 1. Monthly Sales & Profit Trend (Line & Area Chart)
st.markdown("### 📈 Monthly Sales & Profit Trend")
monthly_df = filtered_df.groupby('YearMonth').agg({
    'Sales': 'sum',
    'Profit': 'sum',
    'Order_ID': 'nunique'
}).reset_index()

fig_trend = go.Figure()
fig_trend.add_trace(go.Scatter(
    x=monthly_df['YearMonth'], y=monthly_df['Sales'],
    mode='lines+markers', name='Sales ($)',
    line=dict(color='#38bdf8', width=3),
    fill='tozeroy', fillcolor='rgba(56, 189, 248, 0.1)'
))
fig_trend.add_trace(go.Scatter(
    x=monthly_df['YearMonth'], y=monthly_df['Profit'],
    mode='lines+markers', name='Profit ($)',
    line=dict(color='#4ade80', width=3),
    fill='tozeroy', fillcolor='rgba(74, 222, 128, 0.1)'
))
fig_trend.update_layout(
    template='plotly_dark',
    plot_bgcolor='rgba(0,0,0,0)',
    paper_bgcolor='rgba(0,0,0,0)',
    height=380,
    margin=dict(l=20, r=20, t=30, b=30),
    hovermode='x unified',
    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
)
st.plotly_chart(fig_trend, use_container_width=True)

# 2. Sales vs Profit by Category & Sales by Region
col_cat, col_reg = st.columns(2)

with col_cat:
    st.markdown("### 📊 Performance by Category")
    cat_df = filtered_df.groupby('Category').agg({'Sales': 'sum', 'Profit': 'sum'}).reset_index()
    fig_cat = go.Figure()
    fig_cat.add_trace(go.Bar(
        x=cat_df['Category'], y=cat_df['Sales'], name='Sales ($)',
        marker_color='#818cf8', text=[f"${v:,.0f}" for v in cat_df['Sales']], textposition='auto'
    ))
    fig_cat.add_trace(go.Bar(
        x=cat_df['Category'], y=cat_df['Profit'], name='Profit ($)',
        marker_color='#34d399', text=[f"${v:,.0f}" for v in cat_df['Profit']], textposition='auto'
    ))
    fig_cat.update_layout(
        barmode='group', template='plotly_dark',
        plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)',
        height=350, margin=dict(l=20, r=20, t=30, b=30),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    st.plotly_chart(fig_cat, use_container_width=True)

with col_reg:
    st.markdown("### 🗺️ Regional Performance")
    reg_df = filtered_df.groupby('Region').agg({'Sales': 'sum', 'Profit': 'sum'}).reset_index()
    reg_df = reg_df.sort_values(by='Sales', ascending=True)
    fig_reg = go.Figure()
    fig_reg.add_trace(go.Bar(
        y=reg_df['Region'], x=reg_df['Sales'], name='Sales ($)',
        orientation='h', marker_color='#38bdf8',
        text=[f"${v:,.0f}" for v in reg_df['Sales']], textposition='auto'
    ))
    fig_reg.add_trace(go.Bar(
        y=reg_df['Region'], x=reg_df['Profit'], name='Profit ($)',
        orientation='h', marker_color='#a78bfa',
        text=[f"${v:,.0f}" for v in reg_df['Profit']], textposition='auto'
    ))
    fig_reg.update_layout(
        barmode='group', template='plotly_dark',
        plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)',
        height=350, margin=dict(l=20, r=20, t=30, b=30),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    st.plotly_chart(fig_reg, use_container_width=True)

# 3. Top 10 Products & Scatter Plot (Profit vs Sales)
col_top, col_scatter = st.columns(2)

with col_top:
    st.markdown("### 🏆 Top 10 Products by Sales")
    top_prod = filtered_df.groupby('Product_Name').agg({'Sales': 'sum', 'Profit': 'sum', 'Quantity': 'sum'}).reset_index()
    top_prod = top_prod.sort_values(by='Sales', ascending=False).head(10).sort_values(by='Sales', ascending=True)
    
    fig_top = px.bar(
        top_prod, y='Product_Name', x='Sales', orientation='h',
        color='Profit', color_continuous_scale='Viridis',
        labels={'Sales': 'Sales ($)', 'Product_Name': 'Product', 'Profit': 'Profit ($)'},
        text=[f"${v:,.0f}" for v in top_prod['Sales']]
    )
    fig_top.update_layout(
        template='plotly_dark', plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)',
        height=380, margin=dict(l=20, r=20, t=30, b=30)
    )
    st.plotly_chart(fig_top, use_container_width=True)

with col_scatter:
    st.markdown("### 🎯 Profit vs. Sales Anomaly Analysis")
    prod_scatter = filtered_df.groupby(['Product_Name', 'Category']).agg({'Sales': 'sum', 'Profit': 'sum', 'Quantity': 'sum'}).reset_index()
    
    fig_scatter = px.scatter(
        prod_scatter, x='Sales', y='Profit', size='Quantity', color='Category',
        hover_name='Product_Name',
        color_discrete_sequence=['#38bdf8', '#fbbf24', '#f43f5e'],
        labels={'Sales': 'Total Sales ($)', 'Profit': 'Total Profit ($)'}
    )
    fig_scatter.add_hline(y=0, line_dash="dash", line_color="#ef4444", annotation_text="Break-even Profit Line")
    fig_scatter.update_layout(
        template='plotly_dark', plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)',
        height=380, margin=dict(l=20, r=20, t=30, b=30)
    )
    st.plotly_chart(fig_scatter, use_container_width=True)

# 4. Customer Segment & Payment Mode Distribution
col_seg, col_pay = st.columns(2)

with col_seg:
    st.markdown("### 👥 Customer Segment Distribution")
    seg_df = filtered_df.groupby('Segment')['Sales'].sum().reset_index()
    fig_seg = px.pie(
        seg_df, values='Sales', names='Segment', hole=0.4,
        color_discrete_sequence=['#38bdf8', '#818cf8', '#f472b6']
    )
    fig_seg.update_traces(textinfo='percent+label', marker=dict(line=dict(color='#0e1117', width=2)))
    fig_seg.update_layout(
        template='plotly_dark', plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)',
        height=330, margin=dict(l=20, r=20, t=30, b=30)
    )
    st.plotly_chart(fig_seg, use_container_width=True)

with col_pay:
    st.markdown("### 💳 Payment Mode Breakdown")
    pay_df = filtered_df.groupby('Payment_Mode')['Sales'].sum().reset_index()
    fig_pay = px.pie(
        pay_df, values='Sales', names='Payment_Mode', hole=0.5,
        color_discrete_sequence=['#34d399', '#fbbf24', '#a78bfa', '#60a5fa']
    )
    fig_pay.update_traces(textinfo='percent+label', marker=dict(line=dict(color='#0e1117', width=2)))
    fig_pay.update_layout(
        template='plotly_dark', plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)',
        height=330, margin=dict(l=20, r=20, t=30, b=30)
    )
    st.plotly_chart(fig_pay, use_container_width=True)

# 5. Automated Executive Insights Section
st.markdown("<br>", unsafe_allow_html=True)
st.markdown("### 💡 Executive Insights & Strategic Recommendations")

# Compute dynamic insight values
top_region = filtered_df.groupby('Region')['Sales'].sum().idxmax()
top_region_sales = filtered_df.groupby('Region')['Sales'].sum().max()

top_profit_cat = filtered_df.groupby('Category')['Profit'].sum().idxmax()
top_profit_cat_val = filtered_df.groupby('Category')['Profit'].sum().max()

most_sold_prod = filtered_df.groupby('Product_Name')['Quantity'].sum().idxmax()
most_sold_qty = filtered_df.groupby('Product_Name')['Quantity'].sum().max()

best_segment = filtered_df.groupby('Segment')['Sales'].sum().idxmax()
best_segment_pct = (filtered_df.groupby('Segment')['Sales'].sum().max() / total_sales) * 100

lowest_cat = filtered_df.groupby('Category')['Profit'].sum().idxmin()
lowest_cat_val = filtered_df.groupby('Category')['Profit'].sum().min()

st.markdown(f"""
<div class="content-box">
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 16px;">
        <div style="background: rgba(56, 189, 248, 0.08); padding: 14px; border-radius: 8px; border-left: 4px solid #38bdf8;">
            <strong>🌐 Top Performing Region:</strong> {top_region} (${top_region_sales:,.2f} total sales)
        </div>
        <div style="background: rgba(52, 211, 153, 0.08); padding: 14px; border-radius: 8px; border-left: 4px solid #34d399;">
            <strong>💎 Highest Profit Category:</strong> {top_profit_cat} (${top_profit_cat_val:,.2f} net profit)
        </div>
        <div style="background: rgba(251, 191, 36, 0.08); padding: 14px; border-radius: 8px; border-left: 4px solid #fbbf24;">
            <strong>📦 Most Sold Product:</strong> {most_sold_prod} ({most_sold_qty:,} units sold)
        </div>
        <div style="background: rgba(167, 139, 250, 0.08); padding: 14px; border-radius: 8px; border-left: 4px solid #a78bfa;">
            <strong>🎯 Dominant Segment:</strong> {best_segment} ({best_segment_pct:.1f}% share of revenue)
        </div>
        <div style="background: rgba(244, 114, 182, 0.08); padding: 14px; border-radius: 8px; border-left: 4px solid #f472b6;">
            <strong>🏷️ Average Discount:</strong> {avg_discount:.1f}% across all fulfilled orders
        </div>
        <div style="background: rgba(248, 113, 113, 0.08); padding: 14px; border-radius: 8px; border-left: 4px solid #f87171;">
            <strong>⚠️ Lowest Profit Category:</strong> {lowest_cat} (${lowest_cat_val:,.2f} net profit)
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# 6. Filtered Data Table & Export
with st.expander("📄 Filtered Data Explorer & CSV Export"):
    st.dataframe(filtered_df, use_container_width=True)
    csv_data = filtered_df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Download Filtered Sales Data (CSV)",
        data=csv_data,
        file_name="filtered_sales_data.csv",
        mime="text/csv"
    )

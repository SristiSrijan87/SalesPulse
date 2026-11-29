"""
=============================================================================
SalesPulse – Sales Analysis and Business Intelligence Dashboard
=============================================================================
A beginner-friendly data analytics and business intelligence dashboard built
for placement resumes using Python, Pandas, Streamlit, and Plotly.

Author: First-Year CSE Student
Tech Stack: Python, Pandas, Streamlit, Plotly
=============================================================================
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime


# -----------------------------------------------------------------------------
# 1. PAGE CONFIGURATION & PROFESSIONAL WHITE & PURPLE THEME
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="SalesPulse | Business Intelligence Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for modern white & purple design aesthetic
st.markdown("""
<style>
    /* Main Application Background */
    .stApp {
        background-color: #F8F9FE;
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    }

    /* Top Executive Header Banner */
    .header-banner {
        background: linear-gradient(135deg, #4F46E5 0%, #7C3AED 50%, #9333EA 100%);
        padding: 26px 32px;
        border-radius: 16px;
        color: #FFFFFF;
        margin-bottom: 24px;
        box-shadow: 0 10px 25px rgba(124, 58, 237, 0.22);
    }
    .header-tag {
        display: inline-block;
        background: rgba(255, 255, 255, 0.2);
        color: #FFFFFF;
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 0.8px;
        text-transform: uppercase;
        padding: 4px 10px;
        border-radius: 20px;
        margin-bottom: 8px;
        backdrop-filter: blur(4px);
    }
    .header-title {
        font-size: 32px;
        font-weight: 800;
        margin: 0 0 6px 0;
        letter-spacing: -0.5px;
    }
    .header-subtitle {
        font-size: 15px;
        opacity: 0.92;
        font-weight: 400;
        margin: 0;
    }

    /* KPI Cards Styling */
    .kpi-card {
        background: #FFFFFF;
        border-radius: 14px;
        padding: 20px 22px;
        border: 1px solid #ECEBFA;
        border-left: 5px solid #7C3AED;
        box-shadow: 0 4px 16px rgba(124, 58, 237, 0.07);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
        height: 100%;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
    }
    .kpi-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 8px 24px rgba(124, 58, 237, 0.14);
    }
    .kpi-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 6px;
    }
    .kpi-title {
        color: #6B7280;
        font-size: 12px;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.6px;
    }
    .kpi-icon {
        font-size: 20px;
    }
    .kpi-value {
        color: #1F2937;
        font-size: 28px;
        font-weight: 800;
        margin: 2px 0 6px 0;
    }
    .kpi-badge {
        display: inline-block;
        font-size: 11px;
        font-weight: 600;
        padding: 3px 9px;
        border-radius: 20px;
        background: #EDE9FE;
        color: #6D28D9;
        width: fit-content;
    }

    /* Section Subheadings */
    .section-header {
        font-size: 19px;
        font-weight: 700;
        color: #1F2937;
        margin: 28px 0 16px 0;
        display: flex;
        align-items: center;
        gap: 8px;
    }

    /* Business Insights Cards */
    .insight-box {
        background: #FFFFFF;
        border-radius: 12px;
        padding: 18px 20px;
        border-top: 4px solid #7C3AED;
        border-left: 1px solid #ECEBFA;
        border-right: 1px solid #ECEBFA;
        border-bottom: 1px solid #ECEBFA;
        box-shadow: 0 4px 14px rgba(124, 58, 237, 0.06);
        height: 100%;
    }
    .insight-box-title {
        font-size: 12px;
        color: #6B7280;
        text-transform: uppercase;
        font-weight: 600;
        letter-spacing: 0.5px;
    }
    .insight-box-value {
        font-size: 20px;
        font-weight: 800;
        color: #4F46E5;
        margin: 6px 0 4px 0;
    }
    .insight-box-detail {
        font-size: 13px;
        color: #4B5563;
        line-height: 1.4;
    }

    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background-color: #FFFFFF;
        border-right: 1px solid #ECEBFA;
    }
</style>
""", unsafe_allow_html=True)


# -----------------------------------------------------------------------------
# 2. DATA INGESTION & DATA CLEANING (PANDAS)
# -----------------------------------------------------------------------------
@st.cache_data
def load_and_clean_data(file_path: str = "data/sales_data.csv") -> pd.DataFrame:
    """
    Loads raw sales dataset, handles missing values, removes duplicates,
    and calculates financial metrics (Revenue, Cost, Profit).
    """
    # Step 1: Load raw CSV
    df = pd.read_csv(file_path)

    # Step 2: Handle missing values gracefully
    # If Discount is missing, impute with 0.0 (no discount applied)
    df["Discount"] = df["Discount"].fillna(0.0)
    # Ensure mandatory fields have no missing rows
    df = df.dropna(subset=["Order_ID", "Order_Date", "Product", "Quantity", "Unit_Price"])

    # Step 3: Remove duplicate transactions based on Order_ID
    df = df.drop_duplicates(subset=["Order_ID"], keep="first")

    # Step 4: Standardize data types
    df["Order_Date"] = pd.to_datetime(df["Order_Date"])
    df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce").fillna(1).astype(int)
    df["Unit_Price"] = pd.to_numeric(df["Unit_Price"], errors="coerce").fillna(0.0)
    df["Discount"] = pd.to_numeric(df["Discount"], errors="coerce").fillna(0.0)

    # Step 5: Core Financial Calculations
    # 1. Gross Revenue = Quantity * Unit_Price * (1 - Discount)
    df["Revenue"] = df["Quantity"] * df["Unit_Price"] * (1 - df["Discount"])

    # 2. Cost of Goods Sold (COGS): Standard 65% base unit cost factor
    df["Cost"] = df["Quantity"] * (df["Unit_Price"] * 0.65)

    # 3. Net Profit = Revenue - Cost
    df["Profit"] = df["Revenue"] - df["Cost"]

    # Step 6: Create time period dimensions for trend analysis
    df["Year"] = df["Order_Date"].dt.year
    df["Month_Year"] = df["Order_Date"].dt.strftime("%Y-%m")
    df["Month_Name"] = df["Order_Date"].dt.strftime("%b %Y")

    return df


# Load the cleaned dataset
df_raw = load_and_clean_data()


# -----------------------------------------------------------------------------
# 3. SIDEBAR CONTROLS & DYNAMIC FILTERS
# -----------------------------------------------------------------------------
st.sidebar.markdown("## 🔍 SalesPulse Filters")
st.sidebar.caption("Filter records dynamically to refresh metrics and charts.")

# Extract default date bounds
min_date = df_raw["Order_Date"].min().date()
max_date = df_raw["Order_Date"].max().date()

# Filter 1: Date Range Filter
date_selection = st.sidebar.date_input(
    "📅 Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

# Filter 2: Region Filter
all_regions = sorted(df_raw["Region"].unique().tolist())
selected_regions = st.sidebar.multiselect(
    "🌍 Select Region(s)",
    options=all_regions,
    default=all_regions
)

# Filter 3: Category Filter
all_categories = sorted(df_raw["Category"].unique().tolist())
selected_categories = st.sidebar.multiselect(
    "🏷️ Select Category(s)",
    options=all_categories,
    default=all_categories
)

# Apply filters dynamically to create filtered_df
filtered_df = df_raw.copy()

# 1. Date Filter Logic
if isinstance(date_selection, (tuple, list)):
    if len(date_selection) == 2:
        start_date, end_date = date_selection
        filtered_df = filtered_df[
            (filtered_df["Order_Date"].dt.date >= start_date) &
            (filtered_df["Order_Date"].dt.date <= end_date)
        ]
    elif len(date_selection) == 1:
        # Handles single date selection or user midway through selecting a range
        selected_single = date_selection[0]
        filtered_df = filtered_df[filtered_df["Order_Date"].dt.date == selected_single]

# 2. Region Filter Logic
if selected_regions:
    filtered_df = filtered_df[filtered_df["Region"].isin(selected_regions)]
else:
    filtered_df = filtered_df.iloc[0:0]

# 3. Category Filter Logic
if selected_categories:
    filtered_df = filtered_df[filtered_df["Category"].isin(selected_categories)]
else:
    filtered_df = filtered_df.iloc[0:0]

# Sidebar metadata status
st.sidebar.markdown("---")
st.sidebar.markdown(f"**Records Displayed:** `{len(filtered_df):,}` / `{len(df_raw):,}`")

# Quick Reset Instructions
if st.sidebar.button("🔄 Reset All Filters", use_container_width=True):
    st.rerun()


# -----------------------------------------------------------------------------
# 4. MAIN DASHBOARD CONTENT
# -----------------------------------------------------------------------------

# Top Header Banner
st.markdown("""
<div class="header-banner">
    <div class="header-tag">Executive BI Dashboard</div>
    <div class="header-title">SalesPulse – Sales & Business Intelligence</div>
    <div class="header-subtitle">
        Performance Analytics, Profit Margins, and Actionable Business Insights (2023 – 2025)
    </div>
</div>
""", unsafe_allow_html=True)

# Guard against empty filtered dataset
if filtered_df.empty:
    st.warning("⚠️ No records match the selected filter criteria. Please broaden your selection in the sidebar.")
    st.stop()


# -----------------------------------------------------------------------------
# 5. KEY PERFORMANCE INDICATOR (KPI) CARDS
# -----------------------------------------------------------------------------
total_revenue = filtered_df["Revenue"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = filtered_df["Order_ID"].nunique()
avg_order_value = total_revenue / total_orders if total_orders > 0 else 0.0
profit_margin = (total_profit / total_revenue * 100) if total_revenue > 0 else 0.0

st.markdown('<div class="section-header">📈 Key Performance Indicators</div>', unsafe_allow_html=True)

kpi1, kpi2, kpi3, kpi4 = st.columns(4)

with kpi1:
    st.markdown(f"""
    <div class="kpi-card" style="border-left-color: #7C3AED;">
        <div class="kpi-header">
            <span class="kpi-title">Total Revenue</span>
            <span class="kpi-icon">💵</span>
        </div>
        <div class="kpi-value">${total_revenue:,.2f}</div>
        <div class="kpi-badge">Gross Sales</div>
    </div>
    """, unsafe_allow_html=True)

with kpi2:
    st.markdown(f"""
    <div class="kpi-card" style="border-left-color: #10B981;">
        <div class="kpi-header">
            <span class="kpi-title">Total Profit</span>
            <span class="kpi-icon">📈</span>
        </div>
        <div class="kpi-value" style="color: #059669;">${total_profit:,.2f}</div>
        <div class="kpi-badge" style="background:#D1FAE5; color:#047857;">Margin: {profit_margin:.1f}%</div>
    </div>
    """, unsafe_allow_html=True)

with kpi3:
    st.markdown(f"""
    <div class="kpi-card" style="border-left-color: #6366F1;">
        <div class="kpi-header">
            <span class="kpi-title">Total Orders</span>
            <span class="kpi-icon">🛍️</span>
        </div>
        <div class="kpi-value">{total_orders:,}</div>
        <div class="kpi-badge" style="background:#E0E7FF; color:#4338CA;">Completed Orders</div>
    </div>
    """, unsafe_allow_html=True)

with kpi4:
    st.markdown(f"""
    <div class="kpi-card" style="border-left-color: #EC4899;">
        <div class="kpi-header">
            <span class="kpi-title">Avg Order Value (AOV)</span>
            <span class="kpi-icon">🎯</span>
        </div>
        <div class="kpi-value">${avg_order_value:,.2f}</div>
        <div class="kpi-badge" style="background:#FCE7F3; color:#BE185D;">Per Transaction</div>
    </div>
    """, unsafe_allow_html=True)


# -----------------------------------------------------------------------------
# 6. INTERACTIVE PLOTLY VISUALIZATIONS
# -----------------------------------------------------------------------------
# Cohesive Purple Color Sequence
PURPLE_PRIMARY = "#7C3AED"
PURPLE_DARK = "#4F46E5"
PURPLE_LIGHT = "#A78BFA"
PURPLE_PALETTE = ["#4F46E5", "#7C3AED", "#9333EA", "#A855F7", "#C084FC"]

# Reusable Plotly styling configuration
chart_layout = dict(
    plot_bgcolor="#FFFFFF",
    paper_bgcolor="#FFFFFF",
    font=dict(family="Segoe UI, sans-serif", size=12, color="#1F2937"),
    margin=dict(l=20, r=20, t=45, b=25),
    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
)

st.markdown('<div class="section-header">📊 Sales Trends & Visual Analytics</div>', unsafe_allow_html=True)

chart_col1, chart_col2 = st.columns([3, 2])

# Chart 1: Monthly Sales Trend (Line/Area Chart)
with chart_col1:
    monthly_data = (
        filtered_df.groupby("Month_Year")
        .agg(Revenue=("Revenue", "sum"), Profit=("Profit", "sum"))
        .reset_index()
        .sort_values("Month_Year")
    )

    fig_trend = go.Figure()

    # Revenue trace
    fig_trend.add_trace(go.Scatter(
        x=monthly_data["Month_Year"],
        y=monthly_data["Revenue"],
        mode="lines+markers",
        name="Revenue ($)",
        line=dict(color=PURPLE_PRIMARY, width=3),
        marker=dict(size=6, color=PURPLE_DARK),
        fill="tozeroy",
        fillcolor="rgba(124, 58, 237, 0.12)",
        hovertemplate="<b>%{x}</b><br>Revenue: $%{y:,.2f}<extra></extra>"
    ))

    # Profit trace
    fig_trend.add_trace(go.Scatter(
        x=monthly_data["Month_Year"],
        y=monthly_data["Profit"],
        mode="lines+markers",
        name="Profit ($)",
        line=dict(color="#10B981", width=2.5, dash="dot"),
        marker=dict(size=5, color="#059669"),
        hovertemplate="<b>%{x}</b><br>Profit: $%{y:,.2f}<extra></extra>"
    ))

    fig_trend.update_layout(
        title="<b>Monthly Sales & Profit Trajectory</b>",
        xaxis=dict(title="", tickangle=-45, showgrid=False),
        yaxis=dict(title="USD ($)", showgrid=True, gridcolor="#F3F4F6"),
        **chart_layout
    )
    st.plotly_chart(fig_trend, use_container_width=True)

# Chart 2: Sales by Category (Donut Chart)
with chart_col2:
    category_data = (
        filtered_df.groupby("Category")["Revenue"]
        .sum()
        .reset_index()
        .sort_values("Revenue", ascending=False)
    )

    fig_donut = px.pie(
        category_data,
        names="Category",
        values="Revenue",
        title="<b>Revenue by Category</b>",
        hole=0.48,
        color_discrete_sequence=PURPLE_PALETTE
    )
    fig_donut.update_traces(
        textposition="inside",
        textinfo="percent+label",
        hovertemplate="<b>%{label}</b><br>Revenue: $%{value:,.2f}<br>Share: %{percent}<extra></extra>"
    )
    fig_donut.update_layout(**chart_layout)
    st.plotly_chart(fig_donut, use_container_width=True)


chart_col3, chart_col4 = st.columns([2, 3])

# Chart 3: Sales by Region (Horizontal Bar Chart)
with chart_col3:
    region_data = (
        filtered_df.groupby("Region")["Revenue"]
        .sum()
        .reset_index()
        .sort_values("Revenue", ascending=True)
    )

    # Dynamic text formatting for numbers
    region_labels = [
        f"${v/1000:.1f}k" if v >= 1000 else f"${v:,.0f}"
        for v in region_data["Revenue"]
    ]

    fig_region = px.bar(
        region_data,
        x="Revenue",
        y="Region",
        orientation="h",
        title="<b>Sales by Region</b>",
        text=region_labels,
        color="Revenue",
        color_continuous_scale=["#C4B5FD", "#8B5CF6", "#6D28D9"]
    )
    fig_region.update_traces(
        textposition="outside",
        hovertemplate="<b>%{y}</b><br>Revenue: $%{x:,.2f}<extra></extra>"
    )
    fig_region.update_layout(
        coloraxis_showscale=False,
        xaxis=dict(title="Revenue ($)", showgrid=True, gridcolor="#F3F4F6"),
        yaxis=dict(title=""),
        **chart_layout
    )
    st.plotly_chart(fig_region, use_container_width=True)

# Chart 4: Top 5 Products by Revenue (Horizontal Bar Chart)
with chart_col4:
    product_data = (
        filtered_df.groupby("Product")["Revenue"]
        .sum()
        .reset_index()
        .sort_values("Revenue", ascending=False)
        .head(5)
        .sort_values("Revenue", ascending=True)
    )

    num_prods = len(product_data)
    prod_labels = [
        f"${v/1000:.1f}k" if v >= 1000 else f"${v:,.0f}"
        for v in product_data["Revenue"]
    ]

    fig_top_prod = px.bar(
        product_data,
        x="Revenue",
        y="Product",
        orientation="h",
        title=f"<b>Top {num_prods} Products by Revenue</b>",
        text=prod_labels,
        color="Revenue",
        color_continuous_scale=["#DDD6FE", "#7C3AED", "#4C1D95"]
    )
    fig_top_prod.update_traces(
        textposition="outside",
        hovertemplate="<b>%{y}</b><br>Revenue: $%{x:,.2f}<extra></extra>"
    )
    fig_top_prod.update_layout(
        coloraxis_showscale=False,
        xaxis=dict(title="Revenue ($)", showgrid=True, gridcolor="#F3F4F6"),
        yaxis=dict(title=""),
        **chart_layout
    )
    st.plotly_chart(fig_top_prod, use_container_width=True)


# -----------------------------------------------------------------------------
# 7. BUSINESS INSIGHTS SECTION
# -----------------------------------------------------------------------------
st.markdown('<div class="section-header">💡 Executive Business Insights</div>', unsafe_allow_html=True)

# 1. Best Performing Category
cat_revenue = filtered_df.groupby("Category")["Revenue"].sum()
best_cat = cat_revenue.idxmax()
best_cat_rev = cat_revenue.max()
best_cat_share = (best_cat_rev / total_revenue * 100) if total_revenue > 0 else 0.0

# 2. Best Performing Region
reg_revenue = filtered_df.groupby("Region")["Revenue"].sum()
best_reg = reg_revenue.idxmax()
best_reg_rev = reg_revenue.max()
best_reg_share = (best_reg_rev / total_revenue * 100) if total_revenue > 0 else 0.0

# 3. Top Product
prod_revenue = filtered_df.groupby("Product")["Revenue"].sum()
top_prod = prod_revenue.idxmax()
top_prod_rev = prod_revenue.max()
top_prod_units = filtered_df[filtered_df["Product"] == top_prod]["Quantity"].sum()

# 4. Best Sales Month
monthly_rev = filtered_df.groupby("Month_Year")["Revenue"].sum()
best_mo_key = monthly_rev.idxmax()
best_mo_rev = monthly_rev.max()
best_mo_label = datetime.strptime(best_mo_key, "%Y-%m").strftime("%B %Y")

insight1, insight2, insight3, insight4 = st.columns(4)

with insight1:
    st.markdown(f"""
    <div class="insight-box">
        <div class="insight-box-title">🏆 Top Category</div>
        <div class="insight-box-value">{best_cat}</div>
        <div class="insight-box-detail">
            Generated <b>${best_cat_rev:,.2f}</b> ({best_cat_share:.1f}% of total sales).
        </div>
    </div>
    """, unsafe_allow_html=True)

with insight2:
    st.markdown(f"""
    <div class="insight-box">
        <div class="insight-box-title">🌐 Top Region</div>
        <div class="insight-box-value">{best_reg}</div>
        <div class="insight-box-detail">
            Leads with <b>${best_reg_rev:,.2f}</b> ({best_reg_share:.1f}% market share).
        </div>
    </div>
    """, unsafe_allow_html=True)

with insight3:
    st.markdown(f"""
    <div class="insight-box">
        <div class="insight-box-title">⭐ Best-Selling Product</div>
        <div class="insight-box-value">{top_prod}</div>
        <div class="insight-box-detail">
            Produced <b>${top_prod_rev:,.2f}</b> across <b>{top_prod_units:,}</b> units sold.
        </div>
    </div>
    """, unsafe_allow_html=True)

with insight4:
    st.markdown(f"""
    <div class="insight-box">
        <div class="insight-box-title">📅 Peak Sales Month</div>
        <div class="insight-box-value">{best_mo_label}</div>
        <div class="insight-box-detail">
            Recorded highest revenue at <b>${best_mo_rev:,.2f}</b>.
        </div>
    </div>
    """, unsafe_allow_html=True)

# Strategic Takeaway Summary Box
st.info(f"""
📋 **Strategic Takeaways:**
- **Product Strategy:** **{best_cat}** represents the primary revenue engine ({best_cat_share:.1f}% share). Prioritize inventory allocation and vendor procurement for this vertical.
- **Geographic Focus:** **{best_reg}** is the top-performing territory (${best_reg_rev:,.2f}). Implement targeted promotional campaigns in lower-performing regions to balance regional growth.
- **Hero Item:** **{top_prod}** dominates individual product gross sales, demonstrating strong customer affinity.
- **Seasonality:** Peak sales in **{best_mo_label}** provide a valuable forecasting benchmark for future inventory and promotional planning.
""")


# -----------------------------------------------------------------------------
# 8. DATA EXPLORATION & CSV EXPORT
# -----------------------------------------------------------------------------
with st.expander("🔍 View Raw & Filtered Data"):
    st.markdown("Inspect or export the filtered transactional data:")
    display_cols = [
        "Order_ID", "Order_Date", "Product", "Category",
        "Region", "Quantity", "Unit_Price", "Discount",
        "Revenue", "Cost", "Profit"
    ]
    st.dataframe(
        filtered_df[display_cols].sort_values("Order_Date", ascending=False),
        use_container_width=True,
        hide_index=True
    )

    csv_export = filtered_df[display_cols].to_csv(index=False).encode("utf-8")
    st.download_button(
        label="📥 Download Filtered Dataset as CSV",
        data=csv_export,
        file_name="salespulse_filtered_sales.csv",
        mime="text/csv"
    )

# Footer
st.markdown("---")
st.markdown(
    "<center><small style='color: #8C7AE6;'>SalesPulse Dashboard • Built with Python, Pandas, Streamlit & Plotly</small></center>",
    unsafe_allow_html=True
)


import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="APL Logistics Analytics",
    page_icon="📦",
    layout="wide",
    initial_sidebar_state="expanded"
)


# Professional dashboard styling
st.markdown("""
<style>
    .stApp {
        background-color: #F3F6FA;
        color: #1F2937;
    }

    /* KPI cards */
    [data-testid="stMetric"] {
        background-color: #FFFFFF !important;
        padding: 20px !important;
        border-radius: 12px !important;
        border: 1px solid #CBD5E1 !important;
    }

    [data-testid="stMetricLabel"],
    [data-testid="stMetricLabel"] p {
        color: #475569 !important;
        font-size: 15px !important;
    }

    [data-testid="stMetricValue"],
    [data-testid="stMetricValue"] div {
        color: #17365D !important;
        font-size: 28px !important;
        font-weight: 700 !important;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #E2EAF3 !important;
    }

    [data-testid="stSidebar"] * {
        color: #17365D !important;
    }

    /* Filter selection boxes */
    [data-baseweb="select"] > div {
        background-color: #FFFFFF !important;
        border: 1px solid #94A3B8 !important;
    }

    [data-baseweb="tag"] {
        background-color: #DCEAFE !important;
    }

    /* Headings */
    h1, h2, h3 {
        color: #17365D !important;
    }

    /* Data tables */
    [data-testid="stDataFrame"] {
        border: 1px solid #CBD5E1;
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)




# ==========================================
# PROJECT PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = BASE_DIR / "data" / "deployment" / "apl_dashboard_demo.csv"
REPORT_DIR = BASE_DIR / "outputs" / "reports"

# ==========================================
# LOAD DATA
# ==========================================

@st.cache_data
def load_data():
    return pd.read_csv(DATA_FILE)

df = load_data()


# Sidebar filters
st.sidebar.divider()
st.sidebar.subheader("Data Filters")

selected_markets = st.sidebar.multiselect(
    "Select Market",
    options=sorted(df["Market"].dropna().unique()),
    default=sorted(df["Market"].dropna().unique())
)

selected_segments = st.sidebar.multiselect(
    "Select Customer Segment",
    options=sorted(df["Customer Segment"].dropna().unique()),
    default=sorted(df["Customer Segment"].dropna().unique())
)

selected_shipping = st.sidebar.multiselect(
    "Select Shipping Mode",
    options=sorted(df["Shipping Mode"].dropna().unique()),
    default=sorted(df["Shipping Mode"].dropna().unique())
)

filtered_df = df[
    df["Market"].isin(selected_markets)
    & df["Customer Segment"].isin(selected_segments)
    & df["Shipping Mode"].isin(selected_shipping)
].copy()
df = filtered_df

# ==========================================
# DASHBOARD TITLE
# ==========================================

# Executive dashboard header
st.markdown("""
# 📦 APL LOGISTICS
## Supply Chain Analytics & Business Intelligence

**Business Performance | Commercial Intelligence | Delivery Operations**

An interactive analytics platform designed to evaluate
sales performance, profitability, customer behaviour,
market performance, discount impact and delivery operations.
""")

st.divider()

header_col1, header_col2, header_col3 = st.columns(3)

header_col1.info("**PROJECT**\n\nSupply Chain Analytics")
header_col2.info("**DATASET**\n\n180,519 records | 40 columns")
header_col3.info("**ANALYTICS**\n\nPython | Pandas | Plotly | Streamlit")

st.divider()




# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

st.sidebar.title("APL Logistics")
st.sidebar.caption("Analytics Dashboard")

page = st.sidebar.radio(
    "Navigate Dashboard",
    [
        "Executive Overview",
        "Sales & Profitability",
        "Product Analysis",
        "Customer Analysis",
        "Geographic Analysis",
        "Discount Analysis",
        "Shipping & Delivery",
        "Business Recommendations"
    ]
)

# ==========================================
# DATASET INFORMATION
# ==========================================


if page == "Executive Overview":

    st.subheader("Executive Overview")

    # Calculate business KPIs from aggregated data
    total_sales = df["Total_Sales"].sum()
    total_profit = df["Total_Profit"].sum()
    total_records = df["Records"].sum()

    profit_margin = (
        total_profit / total_sales * 100
        if total_sales != 0 else 0
    )

    average_profit = (
        total_profit / total_records
        if total_records != 0 else 0
    )

    # Calculate late delivery percentage using record counts
    non_cancelled = df[
        df["Delivery Status"] != "Shipping canceled"
    ]

    non_cancelled_records = non_cancelled["Records"].sum()

    late_records = non_cancelled.loc[
        non_cancelled["Delivery Status"] == "Late delivery",
        "Records"
    ].sum()

    late_percentage = (
        late_records / non_cancelled_records * 100
        if non_cancelled_records != 0 else 0
    )

    # KPI Cards - Row 1
    col1, col2, col3 = st.columns(3)

    col1.metric("Total Sales", f"{total_sales:,.2f}")
    col2.metric("Total Profit", f"{total_profit:,.2f}")
    col3.metric("Profit Margin", f"{profit_margin:.2f}%")

    # KPI Cards - Row 2
    col4, col5, col6 = st.columns(3)

    col4.metric("Average Profit per Record", f"{average_profit:.2f}")
    col5.metric("Total Records", f"{total_records:,.0f}")
    col6.metric("Late Deliveries", f"{late_percentage:.2f}%")

    st.divider()

    # Sales by Market
    st.subheader("Sales Performance by Market")

    market_sales = (
        df.groupby("Market")["Total_Sales"]
        .sum()
        .reset_index()
        .sort_values("Total_Sales", ascending=False)
    )

    fig_market = px.bar(
        market_sales,
        x="Market",
        y="Total_Sales",
        color="Market",
        title="Total Sales by Market",
        text_auto=".2s"
    )

    fig_market.update_layout(
        showlegend=False,
        template="plotly_white"
    )

    st.plotly_chart(fig_market, use_container_width=True)

    st.divider()

    # Profit by Customer Segment
    st.subheader("Profit Contribution by Customer Segment")

    segment_profit = (
        df.groupby("Customer Segment")["Total_Profit"]
        .sum()
        .reset_index()
    )

    fig_segment = px.pie(
        segment_profit,
        names="Customer Segment",
        values="Total_Profit",
        title="Profit Share by Customer Segment",
        hole=0.45
    )

    fig_segment.update_layout(template="plotly_white")

    st.plotly_chart(fig_segment, use_container_width=True)


# ==========================================
# SALES & PROFITABILITY PAGE
# ==========================================

elif page == "Sales & Profitability":

    st.subheader("Sales & Profitability Analysis")

    # Category filter
    categories = sorted(df["Category Name"].dropna().unique())

    selected_categories = st.multiselect(
        "Select Product Categories",
        categories,
        default=categories
    )

    filtered_df = df[
        df["Category Name"].isin(selected_categories)
    ]

   
    # Calculate KPIs using aggregated data
    total_sales = filtered_df["Total_Sales"].sum()
    total_profit = filtered_df["Total_Profit"].sum()
    total_records = filtered_df["Records"].sum()

    profit_margin = (
        total_profit / total_sales * 100
        if total_sales != 0 else 0
    )

    average_profit = (
        total_profit / total_records
        if total_records != 0 else 0
    )

    # KPI cards
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Sales", f"{total_sales:,.2f}")
    col2.metric("Total Profit", f"{total_profit:,.2f}")
    col3.metric("Profit Margin", f"{profit_margin:.2f}%")
    col4.metric("Average Profit per Record", f"{average_profit:.2f}")

    st.divider()

    # Sales by category
    st.subheader("Sales by Product Category")

    category_sales = (
        filtered_df.groupby("Category Name")
        .agg(Total_Sales=("Total_Sales", "sum"))
        .reset_index()
        .sort_values("Total_Sales", ascending=False)
    )

    fig_sales = px.bar(
        category_sales,
        x="Total_Sales",
        y="Category Name",
        orientation="h",
        title="Category-wise Sales",
        color="Total_Sales",
        text_auto=".2s"
    )

    fig_sales.update_layout(
        template="plotly_white",
        yaxis={"categoryorder": "total ascending"}
    )

    st.plotly_chart(fig_sales, use_container_width=True)

    st.divider()

    # Profit by category
    st.subheader("Profit by Product Category")

    category_profit = (
        filtered_df.groupby("Category Name")
        .agg(Total_Profit=("Total_Profit", "sum"))
        .reset_index()
        .sort_values("Total_Profit", ascending=False)
    )

    fig_profit = px.bar(
        category_profit,
        x="Total_Profit",
        y="Category Name",
        orientation="h",
        title="Category-wise Total Profit",
        color="Total_Profit",
        text_auto=".2s"
    )

    fig_profit.update_layout(
        template="plotly_white",
        yaxis={"categoryorder": "total ascending"}
    )

    st.plotly_chart(fig_profit, use_container_width=True)

    st.divider()

    # Sales vs Profit by market
    st.subheader("Market-wise Sales vs Profit")

    market_comparison = (
        filtered_df.groupby("Market")
        .agg(
            Total_Sales=("Total_Sales", "sum"),
            Total_Profit=("Total_Profit", "sum")
        )
        .reset_index()
    )

    market_comparison_long = market_comparison.melt(
        id_vars="Market",
        value_vars=["Total_Sales", "Total_Profit"],
        var_name="Metric",
        value_name="Amount"
    )

    fig_market = px.bar(
        market_comparison_long,
        x="Market",
        y="Amount",
        color="Metric",
        barmode="group",
        title="Sales and Profit Comparison by Market"
    )

    fig_market.update_layout(template="plotly_white")

    st.plotly_chart(fig_market, use_container_width=True)

    # Detailed table
    st.subheader("Category Performance Details")

    category_details = category_sales.merge(
        category_profit,
        on="Category Name"
    )

    st.dataframe(
        category_details.round(2),
        use_container_width=True,
        hide_index=True
    )


elif page == "Product Analysis":
    
    st.subheader("Product Performance Analysis")

    # Product-wise sales and profit
    product_performance = (
        df.groupby("Product Name")
        .agg(
            Total_Sales=("Total_Sales", "sum"),
            Total_Profit=("Total_Profit", "sum"),
            Records=("Records", "sum")
        )
        .reset_index()
    )

    # Sort products by sales
    top_products = product_performance.sort_values(
        "Total_Sales", ascending=False
    ).head(10)

    st.subheader("Top 10 Products by Sales")

    fig_products = px.bar(
        top_products,
        x="Total_Sales",
        y="Product Name",
        orientation="h",
        title="Top 10 Products by Total Sales",
        text_auto=".3s"
    )

    fig_products.update_layout(
        template="plotly_white",
        yaxis={"categoryorder": "total ascending"}
    )

    st.plotly_chart(fig_products, use_container_width=True)

    st.divider()

    # Products with negative total profit
    loss_products = product_performance[
        product_performance["Total_Profit"] < 0
    ].sort_values("Total_Profit")

    st.subheader("Products with Overall Loss")

    if not loss_products.empty:
        st.dataframe(
            loss_products.round(2),
            use_container_width=True,
            hide_index=True
        )
    else:
        st.success("No products with an overall loss were found.")

    st.divider()

    # Product performance table
    st.subheader("Complete Product Performance")

    st.dataframe(
        product_performance.sort_values(
            "Total_Sales", ascending=False
        ).round(2),
        use_container_width=True,
        hide_index=True
    )


elif page == "Customer Analysis":
    
    st.subheader("Customer Segment Performance Analysis")

    # Segment-wise sales and profit
    segment_performance = (
        df.groupby("Customer Segment")
        .agg(
            Total_Sales=("Total_Sales", "sum"),
            Total_Profit=("Total_Profit", "sum"),
            Records=("Records", "sum")
        )
        .reset_index()
    )

    # Calculate profit margin
    segment_performance["Profit_Margin"] = (
        segment_performance["Total_Profit"]
        / segment_performance["Total_Sales"] * 100
    )

    st.subheader("Profit by Customer Segment")

    fig_segment = px.bar(
        segment_performance,
        x="Customer Segment",
        y="Total_Profit",
        color="Customer Segment",
        title="Profit Contribution by Customer Segment",
        text_auto=".3s"
    )

    fig_segment.update_layout(
        template="plotly_white",
        showlegend=False
    )

    st.plotly_chart(fig_segment, use_container_width=True)

    st.divider()

    # Sales by customer segment
    st.subheader("Sales by Customer Segment")

    fig_sales_segment = px.pie(
        segment_performance,
        names="Customer Segment",
        values="Total_Sales",
        title="Sales Contribution by Customer Segment",
        hole=0.45
    )

    fig_sales_segment.update_layout(template="plotly_white")

    st.plotly_chart(fig_sales_segment, use_container_width=True)

    # Detailed segment performance
    st.subheader("Customer Segment Performance Details")

    st.dataframe(
        segment_performance.round(2),
        use_container_width=True,
        hide_index=True
    )


elif page == "Geographic Analysis":
    

    st.subheader("Geographic Performance Analysis")

    # Market-wise performance
    market_performance = (
        df.groupby("Market")
        .agg(
            Total_Sales=("Total_Sales", "sum"),
            Total_Profit=("Total_Profit", "sum"),
            Records=("Records", "sum")
        )
        .reset_index()
    )

    market_performance["Profit_Margin"] = (
        market_performance["Total_Profit"]
        / market_performance["Total_Sales"] * 100
    )

    st.subheader("Market-wise Sales")

    fig_market_sales = px.bar(
        market_performance,
        x="Market",
        y="Total_Sales",
        color="Market",
        title="Total Sales by Market",
        text_auto=".3s"
    )

    fig_market_sales.update_layout(
        template="plotly_white",
        showlegend=False
    )

    st.plotly_chart(fig_market_sales, use_container_width=True)

    st.divider()

    st.subheader("Market-wise Profit Margin")

    fig_market_margin = px.bar(
        market_performance,
        x="Market",
        y="Profit_Margin",
        color="Market",
        title="Profit Margin by Market",
        text_auto=".2f"
    )

    fig_market_margin.update_layout(
        template="plotly_white",
        showlegend=False,
        yaxis_title="Profit Margin (%)"
    )

    st.plotly_chart(fig_market_margin, use_container_width=True)

    st.divider()

    # Region-wise performance
    region_performance = (
        df.groupby("Order Region")
        .agg(
            Total_Sales=("Total_Sales", "sum"),
            Total_Profit=("Total_Profit", "sum"),
            Records=("Records", "sum")
        )
        .reset_index()
        .sort_values("Total_Sales", ascending=False)
    )

    st.subheader("Top 10 Regions by Sales")

    top_regions = region_performance.head(10)

    fig_regions = px.bar(
        top_regions,
        x="Total_Sales",
        y="Order Region",
        orientation="h",
        title="Top 10 Regions by Sales",
        text_auto=".3s"
    )

    fig_regions.update_layout(
        template="plotly_white",
        yaxis={"categoryorder": "total ascending"}
    )

    st.plotly_chart(fig_regions, use_container_width=True)

    st.divider()

    st.subheader("Complete Market Performance")

    st.dataframe(
        market_performance.sort_values(
            "Total_Sales", ascending=False
        ).round(2),
        use_container_width=True,
        hide_index=True
    )

elif page == "Discount Analysis":
    
    st.subheader("Discount Impact Analysis")

    # Use existing discount bands from deployment dataset
    discount_performance = (
        df.groupby("Discount_Band", observed=False)
        .agg(
            Records=("Records", "sum"),
            Total_Profit=("Total_Profit", "sum"),
            Total_Sales=("Total_Sales", "sum")
        )
        .reset_index()
    )

    # Calculate average sales and profit per original record
    discount_performance["Average_Sales"] = (
        discount_performance["Total_Sales"]
        / discount_performance["Records"]
    )

    discount_performance["Average_Profit"] = (
        discount_performance["Total_Profit"]
        / discount_performance["Records"]
    )

    # Calculate profit margin
    discount_performance["Profit_Margin"] = (
        discount_performance["Total_Profit"]
        / discount_performance["Total_Sales"] * 100
    )

    st.subheader("Total Profit by Discount Band")

    fig_discount_profit = px.bar(
        discount_performance,
        x="Discount_Band",
        y="Total_Profit",
        color="Discount_Band",
        title="Total Profit Across Discount Bands",
        text_auto=".3s"
    )

    fig_discount_profit.update_layout(
        template="plotly_white",
        showlegend=False
    )

    st.plotly_chart(fig_discount_profit, use_container_width=True)

    st.divider()

    st.subheader("Profit Margin by Discount Band")

    fig_discount_margin = px.line(
        discount_performance,
        x="Discount_Band",
        y="Profit_Margin",
        markers=True,
        title="Profit Margin Across Discount Bands"
    )

    fig_discount_margin.update_layout(
        template="plotly_white",
        yaxis_title="Profit Margin (%)"
    )

    st.plotly_chart(fig_discount_margin, use_container_width=True)

    st.divider()

    st.subheader("Average Profit by Discount Band")

    fig_average_profit = px.bar(
        discount_performance,
        x="Discount_Band",
        y="Average_Profit",
        color="Discount_Band",
        title="Average Profit per Record by Discount Band",
        text_auto=".2f"
    )

    fig_average_profit.update_layout(
        template="plotly_white",
        showlegend=False
    )

    st.plotly_chart(fig_average_profit, use_container_width=True)

    st.divider()

    st.subheader("Detailed Discount Performance")

    st.dataframe(
        discount_performance.round(2),
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Discount bands are observational groupings. "
        "The results show association, not proof that discounts caused "
        "changes in profitability."
    )


elif page == "Shipping & Delivery":
   
    st.subheader("Shipping & Delivery Performance")

    # Exclude cancelled deliveries
    delivery_df = df[
        df["Delivery Status"] != "Shipping canceled"
    ].copy()

    # Calculate shipping-mode performance using weighted averages
    delivery_df["Actual_Days_Total"] = (
        delivery_df["Average_Actual_Days"] * delivery_df["Records"]
    )

    delivery_df["Scheduled_Days_Total"] = (
        delivery_df["Average_Scheduled_Days"] * delivery_df["Records"]
    )

    delivery_performance = (
        delivery_df.groupby("Shipping Mode")
        .agg(
            Records=("Records", "sum"),
            Actual_Days_Total=("Actual_Days_Total", "sum"),
            Scheduled_Days_Total=("Scheduled_Days_Total", "sum"),
            Late_Records=(
                "Records",
                lambda x: x[
                    delivery_df.loc[x.index, "Delivery Status"]
                    == "Late delivery"
                ].sum()
            )
        )
        .reset_index()
    )

    delivery_performance["Average_Actual_Days"] = (
        delivery_performance["Actual_Days_Total"]
        / delivery_performance["Records"]
    )

    delivery_performance["Average_Scheduled_Days"] = (
        delivery_performance["Scheduled_Days_Total"]
        / delivery_performance["Records"]
    )

    delivery_performance["Late_Percentage"] = (
        delivery_performance["Late_Records"]
        / delivery_performance["Records"] * 100
    )

    delivery_performance["Average_Delay"] = (
        delivery_performance["Average_Actual_Days"]
        - delivery_performance["Average_Scheduled_Days"]
    )

    st.subheader("Delivery Performance KPIs")

    total_records = delivery_df["Records"].sum()

    late_records = delivery_df.loc[
        delivery_df["Delivery Status"] == "Late delivery",
        "Records"
    ].sum()

    late_percentage = (
        late_records / total_records * 100
        if total_records != 0 else 0
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Non-cancelled Records", f"{total_records:,.0f}")
    col2.metric("Late Deliveries", f"{late_records:,.0f}")
    col3.metric("Late Delivery Rate", f"{late_percentage:.2f}%")

    st.divider()

    st.subheader("Late Delivery Rate by Shipping Mode")

    fig_shipping_late = px.bar(
        delivery_performance,
        x="Shipping Mode",
        y="Late_Percentage",
        color="Shipping Mode",
        title="Late Delivery Percentage by Shipping Mode",
        text_auto=".2f"
    )

    fig_shipping_late.update_layout(
        template="plotly_white",
        showlegend=False,
        yaxis_title="Late Deliveries (%)"
    )

    st.plotly_chart(fig_shipping_late, use_container_width=True)

    st.divider()

    st.subheader("Average Actual vs Scheduled Shipping Days")

    shipping_long = delivery_performance.melt(
        id_vars="Shipping Mode",
        value_vars=[
            "Average_Actual_Days",
            "Average_Scheduled_Days"
        ],
        var_name="Shipping_Type",
        value_name="Days"
    )

    fig_shipping_days = px.bar(
        shipping_long,
        x="Shipping Mode",
        y="Days",
        color="Shipping_Type",
        barmode="group",
        title="Actual vs Scheduled Shipping Days",
        text_auto=".2f"
    )

    fig_shipping_days.update_layout(template="plotly_white")

    st.plotly_chart(fig_shipping_days, use_container_width=True)

    st.divider()

    st.subheader("Market-wise Late Delivery Performance")

    market_delivery = (
        delivery_df.groupby("Market")
        .agg(
            Total_Records=("Records", "sum"),
            Late_Records=(
                "Records",
                lambda x: x[
                    delivery_df.loc[x.index, "Delivery Status"]
                    == "Late delivery"
                ].sum()
            )
        )
        .reset_index()
    )

    market_delivery["Late_Percentage"] = (
        market_delivery["Late_Records"]
        / market_delivery["Total_Records"] * 100
    )

    fig_market_delivery = px.bar(
        market_delivery,
        x="Market",
        y="Late_Percentage",
        color="Market",
        title="Late Delivery Rate by Market",
        text_auto=".2f"
    )

    fig_market_delivery.update_layout(
        template="plotly_white",
        showlegend=False,
        yaxis_title="Late Deliveries (%)"
    )

    st.plotly_chart(fig_market_delivery, use_container_width=True)

    st.divider()

    st.subheader("Shipping Mode Performance Details")

    st.dataframe(
        delivery_performance.round(2),
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Cancelled deliveries are excluded from delivery-rate calculations. "
        "Average shipping days are weighted by record counts. "
        "Results are descriptive, not proof of causation."
    )


elif page == "Business Recommendations":
    

    st.subheader("Business Intelligence & Recommendations")

    # Calculate business KPIs from aggregated data
    total_sales = df["Total_Sales"].sum()
    total_profit = df["Total_Profit"].sum()
    total_records = df["Records"].sum()
    total_products = df["Product Name"].nunique()

    profit_margin = (
        total_profit / total_sales * 100
        if total_sales != 0 else 0
    )

    # Calculate late delivery percentage
    non_cancelled = df[
        df["Delivery Status"] != "Shipping canceled"
    ]

    non_cancelled_records = non_cancelled["Records"].sum()

    late_records = non_cancelled.loc[
        non_cancelled["Delivery Status"] == "Late delivery",
        "Records"
    ].sum()

    late_percentage = (
        late_records / non_cancelled_records * 100
        if non_cancelled_records != 0 else 0
    )

    st.subheader("Key Business Indicators")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Sales", f"{total_sales:,.2f}")
    col2.metric("Total Profit", f"{total_profit:,.2f}")
    col3.metric("Profit Margin", f"{profit_margin:.2f}%")

    col4, col5, col6 = st.columns(3)

    col4.metric("Total Records", f"{total_records:,.0f}")
    col5.metric("Late Deliveries", f"{late_percentage:.2f}%")
    col6.metric("Total Products", f"{total_products:,}")

    st.divider()

    st.subheader("Major Business Findings")

    st.markdown("""
    **1. Market Performance**

    - Europe generates the highest total sales.
    - USCA has the highest profit margin.
    - Pacific Asia has the lowest market profit margin.

    **2. Product Performance**

    - Three products have negative aggregate profit.
    - Review pricing, costs and discount strategies for these products.

    **3. Customer Performance**

    - Consumer is the most profitable customer segment.
    - Customer segment profitability should be considered alongside sales.

    **4. Discount Performance**

    - The 20–25% discount band has the lowest profit margin.
    - Review high-discount campaigns to understand their profitability.

    **5. Shipping and Delivery**

    - Late deliveries account for approximately 57.29% of
      non-cancelled records.
    - First Class has an unusually high recorded late-delivery rate.
    - Review delivery schedules and operational definitions.
    """)

    st.divider()

    st.subheader("Recommended Management Actions")

    recommendations = [
        {
            "Area": "Market Strategy",
            "Finding": "Pacific Asia has the lowest market margin.",
            "Recommendation": "Investigate regional product mix, pricing and discounts."
        },
        {
            "Area": "Product Profitability",
            "Finding": "Three products have negative total profit.",
            "Recommendation": "Review pricing, discounts and product-level costs."
        },
        {
            "Area": "Discount Strategy",
            "Finding": "The highest discount band has the lowest margin.",
            "Recommendation": "Evaluate high-discount campaigns before expanding them."
        },
        {
            "Area": "Delivery Operations",
            "Finding": "Late deliveries account for approximately 57.29%.",
            "Recommendation": "Investigate scheduling rules and delivery delays."
        },
        {
            "Area": "Customer Strategy",
            "Finding": "Consumer segment contributes the highest total profit.",
            "Recommendation": "Study profitable customer behaviour and retention opportunities."
        }
    ]

    recommendation_df = pd.DataFrame(recommendations)

    st.dataframe(
        recommendation_df,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    st.info(
        "These recommendations are based on descriptive analysis of the "
        "available dataset. They should be validated with operational, "
        "cost and business information before implementation."
    )

# Dashboard Footer
st.divider()

st.markdown("""
<div style="text-align:center; padding:15px;">

    <h4 style="color:#17365D;">
        APL Logistics | Supply Chain Analytics
    </h4>

    <p>
        Developed using Python, Pandas, Plotly and Streamlit
    </p>

    <p style="color:grey; font-size:13px;">
        Data Analytics Project | Business Intelligence Dashboard
    </p>

</div>
""", unsafe_allow_html=True)

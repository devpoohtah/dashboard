import streamlit as st
import pandas as pd

# Page Config
st.set_page_config(
    page_title="Interactive Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

# Load Data
df = pd.read_csv("sales_data.csv")

# KPIs
total_sales = df["Total Sales"].sum()
total_orders = len(df)
average_order_value = total_sales / total_orders

# Title
st.title("📊 Interactive Sales Dashboard")

# KPI Section
col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", f"${total_sales:,.2f}")
col2.metric("Total Orders", total_orders)
col3.metric("Average Order Value", f"${average_order_value:,.2f}")

st.divider()

# Charts
chart_col1, chart_col2 = st.columns(2)

# Sales by Product
sales_by_product = df.groupby("Product")["Total Sales"].sum()

chart_col1.subheader("Sales by Product")
chart_col1.bar_chart(sales_by_product)

# Sales by Region
sales_by_region = df.groupby("Region")["Total Sales"].sum()

chart_col2.subheader("Sales by Region")
chart_col2.bar_chart(sales_by_region)

st.divider()

# Raw Data Table
st.subheader("Sales Data")
st.dataframe(df, use_container_width=True)
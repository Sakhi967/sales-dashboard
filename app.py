import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv('sales.csv')  # use the correct file name

# Dashboard title
st.title("Sales Data Dashboard")

# Show raw data
if st.checkbox("Show raw data"):
    st.write(df)

# Summary
st.subheader("Summary Statistics")
st.write(df.describe())

# Sales by Category (change as per your dataset)
if 'Category' in df.columns:
    st.subheader("Sales by Category")
    category_sales = df.groupby('Category')['Sales'].sum()
    st.bar_chart(category_sales)

# Monthly sales trend (if Date column is present)
if 'Date' in df.columns:
    df['Date'] = pd.to_datetime(df['Date'])
    df['Month'] = df['Date'].dt.to_period('M').astype(str)
    monthly_sales = df.groupby('Month')['Sales'].sum()
    st.subheader("Monthly Sales Trend")
    st.line_chart(monthly_sales)

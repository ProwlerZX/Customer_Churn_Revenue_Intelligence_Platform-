import streamlit as st
import pandas as pd

# The app uses streamlit to deploy the analytical results as an interactive web application, allowing stakeholders to explore churn metrics without needing BI tools.

st.set_page_config(page_title="Customer Churn Dashboard", layout="wide")

df = pd.read_csv("../data/cleaned_churn_data.csv")

st.title("📊 Customer Churn & Revenue Intelligence")

col1, col2, col3 = st.columns(3)

col1.metric("Total Customers", df.shape[0]) 
col2.metric("Churn Rate (%)", round(df['churn'].mean() * 100, 2))
col3.metric("Avg Monthly Charge", round(df['monthlycharges'].mean(), 2))

st.subheader("Churn by Contract Type")
st.bar_chart(df.groupby("contract")['churn'].mean())

st.subheader("Tenure vs Monthly Charges")
st.scatter_chart(df[['tenure', 'monthlycharges']])
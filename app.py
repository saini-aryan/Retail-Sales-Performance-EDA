
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Retail Sales EDA", layout="wide")
st.title("Retail Sales Performance & Customer Insights (EDA)")

df = pd.read_csv("retail_sales.csv")
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

st.subheader("Dataset Preview")
st.dataframe(df.head())

st.subheader("Key Metrics")
c1,c2,c3=st.columns(3)
c1.metric("Total Sales", f"{df['Sales'].sum():,.2f}")
c2.metric("Total Profit", f"{df['Profit'].sum():,.2f}")
c3.metric("Customers", df["Customer_ID"].nunique())

st.subheader("Monthly Sales")
monthly=df.groupby(df["Order_Date"].dt.month_name())["Sales"].sum()
fig,ax=plt.subplots(figsize=(8,4))
monthly.plot(marker="o",ax=ax)
ax.set_ylabel("Sales")
st.pyplot(fig)

st.subheader("Sales by Product Category")
fig,ax=plt.subplots(figsize=(8,4))
sns.barplot(data=df,x="Product_Category",y="Sales",estimator=sum,ax=ax)
plt.xticks(rotation=20)
st.pyplot(fig)

st.subheader("Correlation Heatmap")
fig,ax=plt.subplots(figsize=(8,5))
sns.heatmap(df.corr(numeric_only=True),annot=True,cmap="coolwarm",ax=ax)
st.pyplot(fig)

st.success("Retail Sales EDA completed successfully.")

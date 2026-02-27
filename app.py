import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page settings
st.set_page_config(page_title="Medical Dataset Dashboard", layout="wide")

st.title("🩺 Medical Dataset Analysis Dashboard")

# Load dataset
try:
    df = pd.read_csv("Training.csv")
except FileNotFoundError:
    st.error("❌ Training.csv not found. Make sure it is inside samsungai folder.")
    st.stop()

# Clean column names
df.columns = df.columns.str.strip()

st.subheader("📄 Dataset Preview")
st.dataframe(df.head())

st.write("Total Rows:", df.shape[0])
st.write("Total Columns:", df.shape[1])

# Automatically detect last column as disease column
disease_column = df.columns[-1]

st.subheader("📊 Top 10 Diseases")

disease_counts = df[disease_column].value_counts().head(10)

fig, ax = plt.subplots()
disease_counts.plot(kind='bar', ax=ax)
plt.xticks(rotation=45)
plt.xlabel("Disease")
plt.ylabel("Count")
st.pyplot(fig)

# Pie chart
st.subheader("🥧 Disease Distribution (Top 5)")

top5 = df[disease_column].value_counts().head(5)

fig2, ax2 = plt.subplots()
top5.plot(kind='pie', autopct='%1.1f%%', ax=ax2)
ax2.set_ylabel("")
st.pyplot(fig2)

st.success("✅ Analysis Completed Successfully!")
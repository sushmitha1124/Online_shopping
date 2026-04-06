import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Title
st.title("Online Shoppers Data Analysis")

# Load dataset
try:
    df = pd.read_csv("C:/Users/HP/Desktop/python/online_shoppers_intention.csv")
    st.success("File loaded successfully ")
except:
    st.error("File not found  Please keep CSV in same folder")
    st.stop()

# Show data
st.subheader("Dataset Preview")
st.write(df.head())

# Show columns
st.subheader("Columns in Dataset")
st.write(df.columns)

# Select column
column = st.selectbox("Select column to visualize", df.columns)

# Plot graph
st.subheader("Visualization")

fig, ax = plt.subplots()

if df[column].dtype == "object":
    df[column].value_counts().plot(kind="bar", ax=ax)
    plt.xticks(rotation=45)
else:
    df[column].plot(kind="hist", ax=ax)

st.pyplot(fig)

# Optional filter
st.subheader("Filter Data")

if df[column].dtype == "object":
    option = st.selectbox("Choose value", df[column].unique())
    filtered_df = df[df[column] == option]
    st.write(filtered_df)
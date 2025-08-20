import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from src import eda, competitor, model

st.set_page_config(page_title="Retail Price Optimization", layout="wide")
st.title("🛒 Retail Price Optimization Dashboard")

# --- Upload / Load Data ---
uploaded_file = st.file_uploader("Upload Retail Price CSV", type=["csv"])
if uploaded_file:
    data = pd.read_csv(uploaded_file)
else:
    data = pd.read_csv("data/retail_price.csv")
    st.info("Using sample dataset (retail_price.csv)")

st.write("### Data Preview", data.head())

# Sidebar Navigation
page = st.sidebar.radio("Go to", ["EDA", "Competitor Analysis", "ML Model"])

# --- Exploratory Data Analysis ---
if page == "EDA":
    st.subheader("Exploratory Data Analysis")
    eda.show_summary(data)
    eda.show_distributions(data)
    eda.show_relationships(data)

# --- Competitor Pricing Analysis ---
elif page == "Competitor Analysis":
    st.subheader("Competitor Pricing Analysis")
    competitor.show_analysis(data)

# --- ML Model ---
elif page == "ML Model":
    st.subheader("Retail Price Prediction")
    model.run_model(data)

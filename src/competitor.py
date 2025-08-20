import plotly.express as px
import streamlit as st

def show_analysis(data):
    data['comp_price_diff'] = data['unit_price'] - data['comp_1']
    avg_price_diff = data.groupby('product_category_name')['comp_price_diff'].mean().reset_index()

    fig = px.bar(avg_price_diff, 
                 x='product_category_name', 
                 y='comp_price_diff', 
                 title='Avg Competitor Price Difference by Category')
    st.plotly_chart(fig)

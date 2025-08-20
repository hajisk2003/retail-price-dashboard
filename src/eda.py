import plotly.express as px
import streamlit as st

def show_summary(data):
    st.write("#### Descriptive Statistics")
    st.write(data.describe())

def show_distributions(data):
    fig = px.histogram(data, x='total_price', nbins=20, title='Distribution of Total Price')
    st.plotly_chart(fig)

    fig = px.box(data, y='unit_price', title='Box Plot of Unit Price')
    st.plotly_chart(fig)

def show_relationships(data):
    fig = px.scatter(data, x='qty', y='total_price', title='Quantity vs Total Price')
    st.plotly_chart(fig)

    fig = px.bar(data, x='product_category_name', y='total_price', title='Average Total Price by Product Category')
    st.plotly_chart(fig)

    fig = px.box(data, x='weekday', y='total_price', title='Total Price by Weekday')
    st.plotly_chart(fig)

    fig = px.box(data, x='holiday', y='total_price', title='Total Price by Holiday')
    st.plotly_chart(fig)

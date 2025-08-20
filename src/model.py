import streamlit as st
import plotly.graph_objects as go
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeRegressor

def run_model(data):
    # ✅ Ensure comp_price_diff exists
    if "comp_price_diff" not in data.columns:
        if "comp_1" in data.columns and "unit_price" in data.columns:
            data["comp_price_diff"] = data["unit_price"] - data["comp_1"]
        else:
            st.error("Dataset missing 'comp_1' or 'unit_price' column. Cannot compute comp_price_diff.")
            return

    # Select features (only those that exist in dataset)
    features = [col for col in ['qty', 'unit_price', 'comp_1', 'product_score', 'comp_price_diff'] if col in data.columns]
    
    X = data[features]
    y = data['total_price']

    # Train/test split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Train model
    model = DecisionTreeRegressor()
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)

    # Plot predicted vs actual
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=y_test, y=y_pred, mode='markers', marker=dict(color='blue'), name='Pred vs Actual'))
    fig.add_trace(go.Scatter(x=[min(y_test), max(y_test)], y=[min(y_test), max(y_test)],
                             mode='lines', marker=dict(color='red'), name='Ideal'))
    fig.update_layout(title='Predicted vs Actual Retail Price',
                      xaxis_title='Actual', yaxis_title='Predicted')
    st.plotly_chart(fig)

    st.success("Model trained successfully!")

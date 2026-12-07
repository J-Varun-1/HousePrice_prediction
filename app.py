import streamlit as st
import pandas as pd
import joblib

model = joblib.load("model.pkl")

title = st.title("House Price Prediction Model")
st.markdown("Enter the details properly to get approximate prediction!")

latitude     = st.number_input("Enter your latitude", value=34.26)
longitude    = st.number_input("Enter your longitude", value=-118.49)
median_age   = st.number_input("Enter your house age:", value=29)
total_rooms  = st.number_input("Enter the no of rooms:", value=2127)
bedrooms     = st.number_input("Enter the no of bedrooms", value=435)
households   = st.number_input("Enter the no of households", value=409)
income       = st.number_input("Enter your income (in $10,000s)", value=3.53)
population   = st.number_input("Enter your population", value=1166)
ocean        = st.selectbox("Ocean Proximity", options=["<1H OCEAN", "INLAND", "NEAR OCEAN", "NEAR BAY", "ISLAND"])

if st.button("Predict"):
    row = pd.DataFrame([
    {'longitude': longitude,
      'latitude': latitude,
        'housing_median_age': median_age,
        'total_rooms': total_rooms,
       'total_bedrooms':bedrooms,
        'population': population,
        'households':households,
        'median_income':income,
        'ocean_proximity': ocean}
    ])
    prediction = model.predict(row)[0]
    st.markdown("The price of the house is")
    st.success(f"{int(prediction):,}")
    
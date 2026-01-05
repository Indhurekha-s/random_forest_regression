import streamlit as st
import joblib
import pandas as pd

model = joblib.load( "random_forest_regression_model.pkl")
st.title("🏠 House Price Prediction")

location = st.text_input("Location")
sqft = st.number_input("Sqft", 500, 10000)
bed = st.number_input("Bedrooms", 1, 10)
bath = st.number_input("Bathrooms", 1, 10)
age = st.number_input("House Age", 0, 100)

has_basement = st.selectbox("Basement", [0, 1])
garage = st.selectbox("Garage", [0, 1])
lot_size = st.number_input("Lot Size", 500, 10000)
school_rating = st.slider("School Rating", 1, 10)
house_type = st.selectbox("House Type", ["Apartment", "Villa", "Independent"])
has_pool = st.selectbox("Swimming Pool", [0, 1])
year_built = st.number_input("Year Built", 1900, 2025)
has_fireplace = st.selectbox("Fireplace", [0, 1])

if st.button("Predict Price"):
    input_df = pd.DataFrame([{
        "location": location,
        "sqft": sqft,
        "bedrooms": bed,
        "bathrooms": bath,
        "age": age,
        "has_basement": has_basement,
        "garage": garage,
        "lot_size": lot_size,
        "school_rating": school_rating,
        "house_type": house_type,
        "has_pool": has_pool,
        "year_built": year_built,
        "has_fireplace": has_fireplace,
    
    }])

    price = model.predict(input_df)[0]
    st.success(f"Estimated Price: ₹ {price:,.0f}")


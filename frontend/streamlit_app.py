import streamlit as st
import requests
import os

st.set_page_config(
    page_title="California Housing Prediction",
    page_icon="🏠",
    layout="centered"
)

# Backend API URL from Render environment variable
API_URL = os.getenv("API_URL", "").rstrip("/")

st.title("🏠 California Housing Price Prediction")

st.write("Enter the housing details to estimate the median house value.")

with st.form("prediction_form"):

    col1, col2 = st.columns(2)

    with col1:
        medinc = st.number_input(
            "Median Income",
            min_value=0.0,
            value=4.5
        )

        houseage = st.number_input(
            "Median House Age",
            min_value=0.0,
            value=25.0
        )

        averooms = st.number_input(
            "Average Rooms",
            min_value=0.0,
            value=5.5
        )

        avebedrms = st.number_input(
            "Average Bedrooms",
            min_value=0.0,
            value=1.0
        )

    with col2:
        population = st.number_input(
            "Population",
            min_value=1.0,
            value=1000.0
        )

        aveoccup = st.number_input(
            "Average Occupancy",
            min_value=0.0,
            value=3.0
        )

        latitude = st.number_input(
            "Latitude",
            value=34.05,
            format="%.2f"
        )

        longitude = st.number_input(
            "Longitude",
            value=-118.25,
            format="%.2f"
        )

    submitted = st.form_submit_button(
        "Predict House Price"
    )

if submitted:

    payload = {
        "MedInc": medinc,
        "HouseAge": houseage,
        "AveRooms": averooms,
        "AveBedrms": avebedrms,
        "Population": population,
        "AveOccup": aveoccup,
        "Latitude": latitude,
        "Longitude": longitude
    }

    if not API_URL:
        st.error("Backend API URL is not configured.")

    else:
        try:
            with st.spinner("Predicting house price..."):

                response = requests.post(
                    f"{API_URL}/predict",
                    json=payload,
                    timeout=90
                )

                response.raise_for_status()

                result = response.json()

                price = result["predicted_price_usd"]

                st.success("Prediction successful!")

                st.metric(
                    "Estimated House Price",
                    f"${price:,.2f}"
                )

                st.caption(
                    f"Model Version: {result['model_version']}"
                )

        except requests.exceptions.RequestException as e:
            st.error(f"Unable to connect to prediction API: {e}")

        except (KeyError, ValueError):
            st.error("Unexpected response from prediction API.")

st.caption(
    "Educational prediction based on historical California housing data."
)

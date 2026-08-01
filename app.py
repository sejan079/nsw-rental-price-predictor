from pathlib import Path

import pandas as pd
import streamlit as st
from catboost import CatBoostRegressor


# -----------------------------
# Page configuration
# -----------------------------
st.set_page_config(
    page_title="NSW Rental Price Predictor",
    page_icon="🏠",
    layout="centered",
)


# -----------------------------
# Load the trained model
# -----------------------------
@st.cache_resource
def load_model() -> CatBoostRegressor:
    model_path = (
        Path(__file__).parent
        / "models"
        / "nsw_rental_catboost_model.cbm"
    )

    if not model_path.exists():
        raise FileNotFoundError(
            f"Model file was not found at: {model_path}"
        )

    model = CatBoostRegressor()
    model.load_model(model_path)

    return model


try:
    model = load_model()
except FileNotFoundError as error:
    st.error(str(error))
    st.stop()


# -----------------------------
# Application interface
# -----------------------------
st.title("NSW Rental Price Predictor")

st.write(
    "Enter property information to estimate its weekly rent "
    "using the CatBoost model trained on NSW rental bond data."
)

postcode = st.text_input(
    "Postcode",
    placeholder="For example: 2000",
)

dwelling_type = st.selectbox(
    "Dwelling type code",
    options=["F", "H", "T", "O", "U"],
)

bedrooms = st.number_input(
    "Number of bedrooms",
    min_value=0,
    max_value=6,
    value=2,
    step=1,
)

month = st.selectbox(
    "Month",
    options=list(range(1, 13)),
    format_func=lambda month_number: pd.Timestamp(
        year=2025,
        month=month_number,
        day=1,
    ).month_name(),
)


# The model was tested on 2025 records.
prediction_year = 2025


# -----------------------------
# Prediction
# -----------------------------
if st.button("Predict weekly rent"):
    cleaned_postcode = postcode.strip()

    if not cleaned_postcode:
        st.warning("Enter a postcode.")
    elif not cleaned_postcode.isdigit():
        st.warning("The postcode must contain numbers only.")
    elif len(cleaned_postcode) != 4:
        st.warning("Enter a four-digit postcode.")
    else:
        input_data = pd.DataFrame(
            {
                "Postcode": [cleaned_postcode],
                "Dwelling Type": [dwelling_type],
                "Bedrooms": [int(bedrooms)],
                "Year": [prediction_year],
                "Month": [month],
            }
        )

        predicted_rent = model.predict(input_data)[0]

        st.success(
            f"Estimated weekly rent: ${predicted_rent:,.0f}"
        )

        st.caption(
            "This is a statistical estimate, not a property valuation. "
            "The model does not know the exact address, bathrooms, floor "
            "area, parking, condition or furnishing status."
        )
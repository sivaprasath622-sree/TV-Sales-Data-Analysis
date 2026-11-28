import requests
import streamlit as st

st.title("TV Sales Prediction")
st.write("Enter the TV advertising budget below.")

tv = st.number_input("TV", min_value=0.0)

if st.button("Predict TV Sales"):
    data = {"tv": tv}

    try:
        response = requests.post(
            "http://127.0.0.1:5000/predict",
            json=data,
            timeout=10,
        )
        result = response.json()

        if response.ok:
            st.success(f"Predicted TV Sales: {result['predicted_sales']:.2f}")
        else:
            st.error(result.get("error", "Prediction request failed."))

    except requests.exceptions.RequestException as exc:
        st.error(f"Could not connect to the prediction service: {exc}")
    except (ValueError, KeyError, TypeError):
        st.error("The prediction service returned an invalid response.")
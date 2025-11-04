import streamlit as st
import requests


st.title("Mushroom Classifier 🍄")
st.write("Enter the features of the mushroom to predict if it's edible or poisonous.")

odor = st.selectbox("Odor", ['n', 'f', 'y', 'a', 'l', 's', 'm', 'p', 'c'])
gill_size = st.selectbox("Gill Size", ["b", "n"])
stalk_surface_above_ring = st.selectbox("Stalk Surface Above Ring", ['s', 'k', 'y', 'f'])
stalk_surface_below_ring = st.selectbox("Stalk Surface Below Ring", ['s', 'k', 'y', 'f'])

if st.button("Predict"):
    input_data = {
        "odor": odor,
        "gillsize": gill_size,
        "stalksurfaceabovering": stalk_surface_above_ring,
        "stalksurfacebelowring": stalk_surface_below_ring
    }

    base = "https://mushroom-classifier-tuesday-459825881583.europe-west1.run.app"
    URL = f"{base}/predict"

    response = requests.get(URL, params=input_data)

    if response.status_code == 200:
        prediction = response.json().get("prediction")
        st.success(f"This is a {prediction}!!")
    else:
        st.error("Error in prediction. Please try again.")

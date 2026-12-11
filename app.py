import pandas as pd
import streamlit as st
from PIL import Image

from main import load_class_names, load_model, predict

st.set_page_config(
    page_title="Flower Classification",
    page_icon="\U0001F33C",
    layout="centered",
)


@st.cache_resource
def get_model():
    return load_model()


@st.cache_data
def get_class_names():
    return load_class_names()


st.title("\U0001F33C Flower Image Classification")
st.caption("Upload a flower photo and the trained CNN will predict the flower variety.")

model = get_model()
class_names = get_class_names()

uploaded_file = st.file_uploader(
    "Choose a flower image",
    type=["jpg", "jpeg", "png", "bmp", "webp"],
)

if uploaded_file is None:
    st.info("Upload an image to get a prediction.")
else:
    image = Image.open(uploaded_file).convert("RGB")

    left, right = st.columns([1, 1])
    with left:
        st.image(image, caption="Uploaded image")

    with right:
        with st.spinner("Predicting..."):
            predicted_class, confidence, probabilities = predict(image, model, class_names)

        st.success(f"Prediction: **{predicted_class}**")
        st.metric("Confidence", f"{confidence:.2%}")

    st.subheader("Class probabilities")
    chart_data = pd.DataFrame(
        {"probability": [probabilities[name] for name in class_names]},
        index=class_names,
    )
    st.dataframe(
        chart_data.assign(probability=lambda df: (df["probability"] * 100).round(2))
        .rename(columns={"probability": "probability (%)"})
    )

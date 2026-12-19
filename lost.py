
import streamlit as st
import google.generativeai as genai
from PIL import Image

genai.configure(api_key='AIzaSyDUGIMk73RFUxPIq8juFlEDnvT9ix1mR2E')

default = Image.open(
    r"C:\Users\MAXIN.J\OneDrive\Desktop\max\image1.jpg"
)

model = genai.GenerativeModel("gemini-2.5-flash")

st.title("Chatbot")

b = st.file_uploader(
    "Upload an image",
    type=["png", "jpg", "jpeg"]
)

a = st.text_input("Enter the lost item")

if st.button("Submit"):

    if b is None:
        st.warning("Please upload an image.")
    elif not a.strip():
        st.warning("Please enter the lost item.")
    else:
        img = Image.open(b)

        text = (
            f"You are an object detection assistant. "
            f"Compare the uploaded image with the default image. "
            f"Look for the lost item: {a}. "
            f"Identify whether it appears in the default image "
            f"and describe its approximate position."
        )

        res = model.generate_content([a + text, default, img])

        st.write(res.text)
        st.image(img, caption="Uploaded Image")

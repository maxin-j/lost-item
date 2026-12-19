import streamlit as st
import google.generativeai as genai
from PIL import Image
genai.configure(api_key='AIzaSyDUGIMk73RFUxPIq8juFlEDnvT9ix1mR2E')
default = Image.open(r"C:\Users\MAXIN.J\OneDrive\Desktop\max\image1.jpg")
model =genai.GenerativeModel("gemini-2.5-flash")
st.title("Chatbot")
b=st.file_uploader("upload a file",type=['png','jpg'])
a=st.text_input("enter the item lost")
if st.button("submit"):
    text="you are a person who detect object which is lost and provide the position of 'a'you should the default picture with the a and tell me which one is"
    img=Image.open(b)
    res=model.generate_content([a+text,default,img])
    st.write(res.text)
    st.image(img)       
import streamlit as st
import pandas as pd

st.title("Streamlit text input")

name = st.text_input("Enter your name")

age = st.slider("Select your age", 0, 100, 25)

st.write(f"You are {age} years old.")

options = ["python", "java", "c++", "javascript"]
choice = st.selectbox("Select your favorite programming language", options)
st.write(f"Your favorite programming language is {choice}.")

if name:
    st.write(f"Hello, {name}!")

uploaded_file = st.file_uploader("Choose a csv file", type="csv")
if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.write("Here is the content of the uploaded file:")
    st.dataframe(df)
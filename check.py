import streamlit as st

st.title("Hello ")
st.write("Streamlit is running inside Docker")

name = st.text_input("Enter your name")

if name:
    st.success(f"Hello {name} ")

import streamlit as st

st.title("Lecture to Revision Notes")
link = st.text_input("Paste a YouTube link")
if st.button("Generate notes"):
    st.write("Processing will go here...")
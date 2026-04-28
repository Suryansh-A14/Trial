import streamlit as st

st.title("Fenmo Assignment 🚀")

text = st.text_input("Enter something")

if st.button("Submit"):
    if text:
        st.success(f"You entered: {text}")
    else:
        st.error("Please enter something")

#Adding comment to check Commit
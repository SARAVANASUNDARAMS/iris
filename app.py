import streamlit as st

# ------------------------------------------------------
# SIMPLE STREAMLIT DEMO APP
# ------------------------------------------------------

# Title and header
st.title("🎈 Streamlit Deployment Test App")
st.header("Welcome to your first Streamlit application!")

# Text and description
st.write("""
This is a simple Streamlit web app created to test your deployment setup.  
If you see this page running in your browser — congratulations, Streamlit is working perfectly!
""")

# User input section
st.subheader("User Input Section")
name = st.text_input("Enter your name:")
age = st.number_input("Enter your age:", min_value=1, max_value=100)

# Button for action
if st.button("Submit"):
    st.success(f"Hello {name}! You are {age} years old.")
    st.balloons()

# Display a sample dataframe
import pandas as pd
st.subheader("Sample DataFrame Example")
data = {
    "Name": ["Alice", "Bob", "Charlie"],
    "Age": [24, 30, 29],
    "City": ["Chennai", "Coimbatore", "Erode"]
}
df = pd.DataFrame(data)
st.dataframe(df)

# Footer
st.markdown("---")
st.caption("✅ Developed by Saravana Sundaram S — Streamlit Demo")

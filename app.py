import streamlit as st
from src.predict import predict_complexity

st.title("Code Complexity Analyzer")

code = st.text_area("Paste your Python code here:")

if st.button("Analyze"):
    try:
        result = predict_complexity(code)
        st.success(f"Predicted Complexity: {result}")
    except Exception as e:
        st.error(f"Error: {e}")
        
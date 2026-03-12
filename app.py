import streamlit as st
import sys
import os

# Add src folder to path
sys.path.append(os.path.join(os.path.dirname(__file__), "src"))

from generator import generate_summary

st.title("Healthcare Content Generator")

topic = st.text_input("Enter Healthcare Topic")

if st.button("Generate Summary"):

    if topic:
        result = generate_summary(topic)

        st.subheader("Generated Patient Summary")
        st.write(result)

    else:
        st.warning("Please enter a topic.")
import streamlit as st

st.title("Loyalty Token System Demo")

st.write("Interactive Loyalty Token Dashboard")

st.components.v1.html(
open("loyalty_token_dashboard.html").read(),
height=800,
scrolling=True
)

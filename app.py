import streamlit as st

st.set_page_config(page_title="Our Cafe", layout="wide")

if "cart" not in st.session_state:
    st.session_state.cart = []

st.title("WELCOME TO OUR CAFE")
st.write("FEEL FREE TO EXPLORE OUR WEBSITE")
st.info("Use the sidebar on the left to open the Menu, view your Cart, or read About us.")
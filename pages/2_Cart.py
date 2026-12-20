import streamlit as st

st.set_page_config(page_title="Your Cart", layout="wide")

if "cart" not in st.session_state:
    st.session_state.cart = []

st.title("Your Cart")

if len(st.session_state.cart) == 0:
    st.warning("Your Cart is empty")
else:
    total = 0
    for item in st.session_state.cart:
        subtotal = item["Price"] * item["Quantity"]
        total = total + subtotal
        st.write(f"**{item['Name']}** × {item['Quantity']} = Rs.{subtotal}")

    st.divider()
    st.subheader(f"Total Bill is: Rs.{total}")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("Place Order"):
            st.success("Order Placed!!! THANKS FOR ORDERING !!!! HOPE TO SEE U SOONN !!!")
            st.session_state.cart.clear()
    with col2:
        if st.button("Clear Cart"):
            st.session_state.cart.clear()
            st.info("Your Cart is Empty Now")

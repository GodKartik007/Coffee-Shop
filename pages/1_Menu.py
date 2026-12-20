import streamlit as st

st.set_page_config(page_title="Menu", layout="wide")

if "cart" not in st.session_state:
    st.session_state.cart = []

menu = {
    "Bold Origin Espresso": 100,
    "Silk & Pour Latte": 150,
    "Golden Foam Cappuccino": 120,
    "Ice Chilled Cold Coffee": 110,
    "Dark Cocoa Moacha": 180
}

st.title("!!! WE WOULD LIKE TO SERVE YOU !!!")

cols = st.columns(3)

for index, (coffee, price) in enumerate(menu.items()):
    with cols[index % 3]:
        st.subheader(coffee)
        st.write(f"Price: **Rs.{price}**")
        qty = st.number_input("HOW MANY CUPS?", min_value=1, value=1, key=f"qty_{coffee}")

        if st.button("Add to Cart", key=f"btn_{coffee}"):
            st.session_state.cart.append({
                "Name": coffee,
                "Price": price,
                "Quantity": qty
            })
            st.success(f"Added {qty} x {coffee} to cart!")

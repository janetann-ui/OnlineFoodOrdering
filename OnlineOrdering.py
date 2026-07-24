import streamlit as st


st.title("🍔 Online Food Ordering System")


# Customer Name
customer_name = st.text_input("Enter Customer Name")


# Restaurant Selection
restaurant = st.selectbox(
    "Select Restaurant",
    ["Domino's", "McDonald's", "KFC", "Pizza Hut", "Subway"]
)


# Food Items
food_items = st.multiselect(
    "Choose Food Items",
    ["Burger", "Pizza", "French Fries", "Sandwich", "Cold Drink", "Ice Cream"]
)


# Quantity
quantity = st.slider(
    "Select Quantity",
    min_value=1,
    max_value=10,
    value=1
)


# Delivery Instructions
instructions = st.text_area(
    "Delivery Instructions",
    placeholder="Enter any special instructions..."
)


# Payment Method
payment = st.radio(
    "Choose Payment Method",
    ["Cash on Delivery", "UPI", "Credit/Debit Card", "Net Banking"]
)


# Confirm Order
confirm = st.checkbox("I confirm my order")


# Place Order Button
if st.button("Place Order"):
    if confirm:
        st.success("🎉 Order Placed Successfully!")


        order = {
            "Customer Name": customer_name,
            "Restaurant": restaurant,
            "Food Items": food_items,
            "Quantity": quantity,
            "Delivery Instructions": instructions,
            "Payment Method": payment,
            "Order Confirmed": confirm
        }


        st.subheader("Order Details")
        st.json(order)
    else:
        st.warning("Please confirm your order before placing it.")

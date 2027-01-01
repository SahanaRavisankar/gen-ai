# Task 3: Product Form (app_product_form.py)
# Create a simple form UI:
# 1. Use Streamlit sidebar to enter:
# o Product Name
# o Category (selectbox with 3-5 options)
# o Price
# 2. When user clicks "Add Product", show:
# o A success message
# o The product details in a clean format
# Use components:
# st.sidebar.text_input
# st.sidebar.selectbox
# st.sidebar.number_input
# sidebar.b

import streamlit as st

st.title("Product Form")

with st.sidebar:
    st.header("Add a Product")
    name = st.text_input("Product Name")
    category = st.selectbox(
        "Category",
        ["Electronics", "Clothing", "Books", "Home & Kitchen", "Accessories"],
    )
    price = st.number_input("Price", min_value=0.0, value=0.0, step=10.0)
    submitted = st.button("Add Product")

if submitted:
    clean_name = name.strip() or "Unnamed Product"
    st.success(f"Added {clean_name} to the catalog.")

    st.table(
        [
            ["Field", "Value"],
            ["Name", clean_name],
            ["Category", category],
            ["Price", f"{price:,.2f}"],
        ]
    )
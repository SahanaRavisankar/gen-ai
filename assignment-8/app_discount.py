# Task 2: Price Calculator (app_discount.py)
# Build a simple price calculator app that:
# 1. Takes product price (number input)
# 2. Takes discount percentage (slider from 0 to 50%)
# 3. On button click, calculates discounted price
# 4. Shows result using st.success()
# Example:
# Original Price: 1000
# Discount: 10%
# Final Price: 900
# Extra (optional): Show comparison in a small table:
# Before | After
# (Use st.table() with a simple list of lists.)

import streamlit as st

st.title("Price Calculator")

price = st.number_input("Product Price", min_value=0.0, value=1000.0, step=10.0)
discount = st.slider("Discount Percentage (%)", min_value=0, max_value=50, value=10)

if st.button("Calculate Final Price"):
    final_price = price - (price * discount / 100)
    st.success(f"Original Price: {price:g} | Discount: {discount}% | Final Price: {final_price:g}")

    comparison = [
        ["Before", f"{price:g}"],
        ["After", f"{final_price:g}"],
    ]
    st.table(comparison)
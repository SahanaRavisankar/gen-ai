# Task 4: Mini Dashboard (app_dashboard.py)
# Create a small dashboard with:
# 1. Title + Description
# "Simple Sales Dashboard"
# 2. A selectbox with months:
# months = ["January", "February", "March", "April"]
# 3. A static dictionary of monthly sales:
# sales = {
# "January": 1200, "February": 1500,
# }
# "March": 900,
# "April": 2000
# 4. Display selected month's sales using: st.metric() OR st.write()
# 5. Display a bar chart using: st.bar_chart(list(sales.values()))
# (No pandas required - simple list is allowed.)

import streamlit as st

st.title("Simple Sales Dashboard")
st.write("Select a month to inspect sales and view the overall monthly trend.")

months = ["January", "February", "March", "April"]
sales = {
    "January": 1200,
    "February": 1500,
    "March": 900,
    "April": 2000,
}

selected_month = st.selectbox("Select Month", months)
selected_sales = sales[selected_month]

idx = months.index(selected_month)
delta = f"{selected_sales - sales[months[idx - 1]]:+d} vs {months[idx - 1]}" if idx > 0 else None

st.metric(label=f"{selected_month} Sales", value=selected_sales, delta=delta)

st.subheader("Monthly Sales Overview")
st.bar_chart(list(sales.values()))
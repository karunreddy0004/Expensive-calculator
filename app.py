from file import *

import streamlit as st

# Title
st.title("💰 Personal Expense Tracker")

# Use of app
st.write("""
### Use of This App

This application is used to:
- Track daily income
- Track expenses
- Calculate balance
- View all transactions
- Understand where money is spent
""")

# Menu
menu = st.sidebar.selectbox(
    "Menu",
    ["Add Data", "View Data", "Summary"]
)

# Add Data Page
if menu == "Add Data":

    st.header("Add Transaction")

    t_type = st.selectbox(
        "Select Type",
        ["Income", "Expense"]
    )

    category = st.text_input("Enter Category")

    amount = st.number_input("Enter Amount")

    date = st.text_input("Enter Date")

    description = st.text_input("Enter Description")

    if st.button("Add"):

        add_data(
            t_type,
            category,
            amount,
            date,
            description
        )

        st.success("Data Added Successfully")

# View Data Page
elif menu == "View Data":

    st.header("Transaction History")

    df = show_data()

    st.dataframe(df)

# Summary Page
elif menu == "Summary":

    st.header("Summary")

    st.write("Total Income =", income_total())

    st.write("Total Expense =", expense_total())

    st.write("Balance =", balance())
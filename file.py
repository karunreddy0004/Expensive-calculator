import pandas as pd

# Empty list to store data
transactions = []

# Function to add transaction
def add_data(t_type, category, amount, date, description):

    data = {
        "Type": t_type,
        "Category": category,
        "Amount": amount,
        "Date": date,
        "Description": description
    }

    transactions.append(data)

# Function to show dataframe
def show_data():

    df = pd.DataFrame(transactions)

    return df

# Function for total income
def income_total():

    total = 0

    for i in transactions:

        if i["Type"] == "Income":

            total = total + i["Amount"]

    return total

# Function for total expense
def expense_total():

    total = 0

    for i in transactions:

        if i["Type"] == "Expense":

            total = total + i["Amount"]

    return total

# Function for balance
def balance():

    return income_total() - expense_total()
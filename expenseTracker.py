import csv
import pandas as pd
from pathlib import Path
from pandas.errors import EmptyDataError



if Path('expense.csv').exists():
    try:
        load_data = pd.read_csv('expense.csv', header=None)
    except EmptyDataError:
        load_data = pd.DataFrame()

    if load_data.empty:
        total = float(input("Enter the total amount of money you have: "))
    else:
        total = load_data.iat[0, 0]

    expense = float(input("Enter the expense amount: "))
    expenseName = input("Enter the expense name: ")

    with open ('expense.csv', 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([total, expenseName, "$" + str(expense)])

else:
    total = float(input("Enter the total amount of money you have: "))
    expense = float(input("Enter the expense amount: "))
    expenseName = input("Enter the expense name: ")

    with open ('expense.csv', 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([total, expenseName, "$" + str(expense)])

    
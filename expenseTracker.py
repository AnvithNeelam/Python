import csv

expense = float(input("Enter the expense amount: "))
expenseName = input("Enter the expense name: ")

with open ('expense.csv', 'a', newline='') as file:
    writer = csv.writer(file)
    writer.writerow([expenseName, "$" + str(expense)])


    
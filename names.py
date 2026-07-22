import csv

name = input("Enter a name: ")
home = input("Enter a home: ")

with open('names.csv', 'a', newline='') as file:
    writer = csv.DictWriter(file, fieldnames=["name", "home"])
    writer.writerow({"name": name, "home": home})
import csv

# Read employees.csv into a list of lists
employees = []

with open("../csv/employees.csv", newline="") as csv_file:
    reader = csv.reader(csv_file)

    for row in reader:
        employees.append(row)

# Create list of employee names (skip header row)
employee_names = [
    row[1] + " " + row[2]
    for row in employees[1:]
]

print(employee_names)

# Create list containing only names with the letter "e"
names_with_e = [
    name
    for name in employee_names
    if "e" in name.lower()
]

print(names_with_e)
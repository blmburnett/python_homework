# Task 2
import os
import csv
import traceback
import custom_module
from datetime import datetime

def read_employees():
    employee_dict = {}
    rows = []

    try:
        with open("../csv/employees.csv", newline="") as csv_file:
            reader = csv.reader(csv_file)

            for index, row in enumerate(reader):
                if index == 0:
                    employee_dict["fields"] = row
                else:
                    rows.append(row)

        employee_dict["rows"] = rows
        return employee_dict

    except Exception as e:
        print("An exception occurred.")
        print(type(e).__name__)
        traceback.print_exc()
        raise


employees = read_employees()
print(employees)

# Task 3
def column_index(column_name):
    return employees["fields"].index(column_name)

employees = read_employees()
print(employees)

employee_id_column = column_index("employee_id")
print(employee_id_column)

# Task 4
def first_name(row_number):
    first_name_col = column_index("first_name")
    return employees["rows"][row_number][first_name_col]

# Task 5
def employee_find(employee_id):

    def employee_match(row):
        return int(row[employee_id_column]) == employee_id

    matches = list(filter(employee_match, employees["rows"]))
    return matches

# Task 6
def employee_find_2(employee_id):
    matches = list(
        filter(
            lambda row: int(row[employee_id_column]) == employee_id,
            employees["rows"]
        )
    )
    return matches

# Task 7
def sort_by_last_name():
    last_name_col = column_index("last_name")

    employees["rows"].sort(
        key=lambda row: row[last_name_col]
    )

    return employees["rows"]

# Task 8
def employee_dict(row):
    employee = {}

    for index, field in enumerate(employees["fields"]):
        if field != "employee_id":
            employee[field] = row[index]

    return employee

# Task 9
def all_employees_dict():
    employees_dict = {}

    for row in employees["rows"]:
        employee_id = row[employee_id_column]
        employees_dict[employee_id] = employee_dict(row)

    return employees_dict

# Task 10
def get_this_value():
    return os.getenv("THISVALUE")

# Task 11
def set_that_secret(new_secret):
    custom_module.set_secret(new_secret)


set_that_secret("surprise")
print(custom_module.secret)

# Task 12
def read_csv_file(filename):
    data = {
        "fields": [],
        "rows": []
    }

    try:
        with open(filename, newline="") as csv_file:
            reader = csv.reader(csv_file)

            for index, row in enumerate(reader):
                if index == 0:
                    data["fields"] = row
                else:
                    data["rows"].append(tuple(row))

        return data

    except Exception as e:
        print("An exception occurred.")
        print(type(e).__name__)
        traceback.print_exc()
        raise


def read_minutes():
    minutes1 = read_csv_file("../csv/minutes1.csv")
    minutes2 = read_csv_file("../csv/minutes2.csv")

    return minutes1, minutes2

minutes1, minutes2 = read_minutes()

print(minutes1)
print(minutes2)

# Task 13
def create_minutes_set():
    set1 = set(minutes1["rows"])
    set2 = set(minutes2["rows"])

    return set1.union(set2)

minutes_set = create_minutes_set()

print(minutes_set)

# Task 14
def create_minutes_list():
    minutes_list = list(minutes_set)

    converted_list = list(
        map(
            lambda x: (x[0], datetime.strptime(x[1], "%B %d, %Y")),
            minutes_list
        )
    )

    return converted_list

minutes_list = create_minutes_list()

print(minutes_list)

# Task 15
def write_sorted_list():
    # Sort by datetime (second item in each tuple)
    minutes_list.sort(key=lambda x: x[1])

    # Convert datetime objects back to strings
    converted_list = list(
        map(
            lambda x: (x[0], datetime.strftime(x[1], "%B %d, %Y")),
            minutes_list
        )
    )

    try:
        with open("./minutes.csv", "w", newline="") as csv_file:
            writer = csv.writer(csv_file)

            # Write column headers
            writer.writerow(minutes1["fields"])

            # Write sorted rows
            writer.writerows(converted_list)

        return converted_list

    except Exception as e:
        print("An exception occurred.")
        print(type(e).__name__)
        traceback.print_exc()
        raise

minutes_written = write_sorted_list()

print(minutes_written)

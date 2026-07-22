# Task 1
import logging
from functools import wraps

# One-time logging setup
logger = logging.getLogger(__name__ + "_parameter_log")
logger.setLevel(logging.INFO)
logger.addHandler(logging.FileHandler("./decorator.log", "a"))


def logger_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)

        logger.info(f"function: {func.__name__}")

        if args:
            logger.info(f"positional parameters: {list(args)}")
        else:
            logger.info("positional parameters: none")

        if kwargs:
            logger.info(f"keyword parameters: {kwargs}")
        else:
            logger.info("keyword parameters: none")

        logger.info(f"return: {result}")

        return result

    return wrapper


@logger_decorator
def hello_world():
    print("Hello, World!")


@logger_decorator
def positional_function(*args):
    return True


@logger_decorator
def keyword_function(**kwargs):
    return logger_decorator


# Mainline code
hello_world()

positional_function(1, 2, 3, "test")

keyword_function(name="Brittany", course="Python")

# Task 2 
from functools import wraps


def type_converter(type_of_output):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            x = func(*args, **kwargs)
            return type_of_output(x)

        return wrapper

    return decorator


@type_converter(str)
def return_int():
    return 5


@type_converter(int)
def return_string():
    return "not a number"


# Mainline code
y = return_int()
print(type(y).__name__)  # Should print: str

try:
    y = return_string()
    print("shouldn't get here!")
except ValueError:
    print("can't convert that string to an integer!")

# Task 3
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
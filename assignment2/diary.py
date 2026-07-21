# Task 1
import traceback

try:
    first_prompt = True

    with open("diary.txt", "a") as diary_file:
        while True:

            if first_prompt:
                entry = input("What happened today? ")
                first_prompt = False
            else:
                entry = input("What else? ")

            diary_file.write(entry + "\n")

            if entry == "done for now":
                break

except Exception as e:
    print("An exception occurred.")
    print(type(e).__name__)
    traceback.print_exc()
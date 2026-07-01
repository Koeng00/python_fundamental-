age_input = input("Enter your age: ").strip()

try:
    age = int(age_input)
    if age < 0:
        print("Category: Invalid input")
    elif age <= 12:
        print("Category: Child")
    elif age <= 19:
        print("Category: Teen")
    elif age <= 64:
        print("Category: Adult")
    else:
        print("Category: Senior")
except ValueError:
    print("Category: Invalid input")
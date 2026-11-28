try:
    age = int(input("Enter age: "))

    if age < 0:
        raise ValueError("Age cannot be negative")

    print("Value age:", age)

except ValueError as a:
    print("Error:", a)
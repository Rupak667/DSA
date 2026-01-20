total = 0.0

while True:
    value = input()
    try:
        number = float(value)
        if number == 0:
            break
        total += number
        print(f"The total is now {total}")
    except ValueError:
        print("That wasn’t a number.")

print(f"The grand total is {total}")

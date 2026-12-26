total = 0

with open("numbers.txt", "r") as file:
    for line in file:
        try:
            number = int(line)
            total += number

        except ValueError:
            continue

print("Sum =", total)
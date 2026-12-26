sales = []

with open("sales.txt", "r") as file:
    for line in file:
        try:
            number = int(line)
            sales.append(number)

        except ValueError:
            continue

total = sum(sales)

print("Valid sales:", sales)
print("Total sales:", total)
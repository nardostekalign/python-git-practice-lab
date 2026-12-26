try:
    with open("message.txt", "r") as file:
        text = file.read()

    print(text.upper())

except FileNotFoundError:
    print("File not found!")
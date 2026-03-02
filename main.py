while True:
    name = input("Enter your name: ")
    if name.strip() != "":
        print(f"Hello, {name}!")
        break
    else:
        print("Name cannot be empty. Please try again.")

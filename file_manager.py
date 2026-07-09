import os

def create_file():
    name = input("Enter file name: ")
    with open(name, "w") as file:
        print("File created successfully.")

def write_file():
    name = input("Enter file name: ")
    text = input("Enter text: ")
    with open(name, "w") as file:
        file.write(text)
    print("Data written successfully.")

def read_file():
    name = input("Enter file name: ")
    if os.path.exists(name):
        with open(name, "r") as file:
            print("\nFile Content:")
            print(file.read())
    else:
        print("File not found.")

def append_file():
    name = input("Enter file name: ")
    text = input("Enter text to append: ")
    if os.path.exists(name):
        with open(name, "a") as file:
            file.write("\n" + text)
        print("Data appended successfully.")
    else:
        print("File not found.")

def delete_file():
    name = input("Enter file name: ")
    if os.path.exists(name):
        os.remove(name)
        print("File deleted successfully.")
    else:
        print("File not found.")

def list_files():
    print("\nFiles:")
    for file in os.listdir():
        if os.path.isfile(file):
            print(file)

while True:
    print("\n===== File Management System =====")
    print("1. Create File")
    print("2. Write File")
    print("3. Read File")
    print("4. Append File")
    print("5. Delete File")
    print("6. List Files")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        create_file()
    elif choice == "2":
        write_file()
    elif choice == "3":
        read_file()
    elif choice == "4":
        append_file()
    elif choice == "5":
        delete_file()
    elif choice == "6":
        list_files()
    elif choice == "7":
        print("Thank you!")
        break
    else:
        print("Invalid choice. Try again.")
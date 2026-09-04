SIZE = 10

hashTable = [-1] * SIZE


def hash_function(key):
    return key % SIZE


def insert(key):
    index = hash_function(key)

    if hashTable[index] == -1:
        hashTable[index] = key
        print("Element inserted successfully.")
    else:
        print("Collision occurred. Cannot insert.")


def delete_element(key):
    index = hash_function(key)

    if hashTable[index] == key:
        hashTable[index] = -1
        print("Element deleted successfully.")
    else:
        print("Element not found.")


def display():
    print("\nHash Table:")

    for i in range(SIZE):
        if hashTable[i] == -1:
            print("Index", i, ": Empty")
        else:
            print("Index", i, ":", hashTable[i])


while True:
    print("\n----- HASH TABLE -----")
    print("1. Insert")
    print("2. Delete")
    print("3. Display")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        key = int(input("Enter key: "))
        insert(key)

    elif choice == 2:
        key = int(input("Enter key: "))
        delete_element(key)

    elif choice == 3:
        display()

    elif choice == 4:
        print("Program terminated.")
        break

    else:
        print("Invalid choice.")

import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def get_users():
    response = requests.get(f"{BASE_URL}/users", timeout=10)

    if response.status_code == 200:
        for user in response.json():
            print(user["id"], user["name"], user["email"])
    else:
        print("Error:", response.status_code)


def create_user():
    name = input("Enter name: ")
    email = input("Enter email: ")

    data = {
        "name": name,
        "email": email
    }

    response = requests.post(
        f"{BASE_URL}/users",
        json=data,
        timeout=10
    )

    if response.status_code == 201:
        print("User created successfully!")
        print(response.json())
    else:
        print("Error:", response.status_code)


def update_user():
    user_id = input("Enter user ID: ")
    name = input("Enter new name: ")
    email = input("Enter new email: ")

    data = {
        "name": name,
        "email": email
    }

    response = requests.put(
        f"{BASE_URL}/users/{user_id}",
        json=data,
        timeout=10
    )

    if response.status_code == 200:
        print("User updated successfully!")
        print(response.json())
    else:
        print("Error:", response.status_code)


def delete_user():
    user_id = input("Enter user ID to delete: ")

    response = requests.delete(
        f"{BASE_URL}/users/{user_id}",
        timeout=10
    )

    if response.status_code == 200:
        print("User deleted successfully!")
    else:
        print("Error:", response.status_code)


def main():
    while True:
        print("\n--- REST API Menu ---")
        print("1. Get users")
        print("2. Create user")
        print("3. Update user")
        print("4. Delete user")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            get_users()
        elif choice == "2":
            create_user()
        elif choice == "3":
            update_user()
        elif choice == "4":
            delete_user()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    main()

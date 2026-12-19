import requests
from urllib.parse import urlsplit
from demo_api import start_demo

BASE_URL = "https://jsonplaceholder.typicode.com"
ENDPOINT = "users"

def get_users():
    response = requests.get(f"{BASE_URL}/{ENDPOINT}", timeout=10)

    if response.status_code == 200:
        for user in response.json():
            print(user["id"], user["name"], user["email"])
    else:
        print("Error:", response.status_code)


def create_user():
    name = input("Enter name: ").strip()
    email = input("Enter email: ").strip()

    if not name or not email:
        print("Name and email are required.")
        return

    data = {
        "name": name,
        "email": email
    }

    response = requests.post(
        f"{BASE_URL}/{ENDPOINT}",
        json=data,
        timeout=10
    )

    if response.status_code == 201:
        print("User created successfully!")
        print(response.json())
    else:
        print("Error:", response.status_code)


def update_user():
    user_id = input("Enter user ID: ").strip()

    if not user_id.isascii() or not user_id.isdecimal() or int(user_id) <= 0:
        print("Invalid user ID. Enter a positive number.")
        return

    name = input("Enter new name: ").strip()
    email = input("Enter new email: ").strip()

    if not name or not email:
        print("Name and email are required.")
        return

    data = {
        "name": name,
        "email": email
    }

    response = requests.put(
        f"{BASE_URL}/{ENDPOINT}/{user_id}",
        json=data,
        timeout=10
    )

    if response.status_code == 200:
        print("User updated successfully!")
        print(response.json())
    else:
        print("Error:", response.status_code)


def delete_user():
    user_id = input("Enter user ID to delete: ").strip()

    if not user_id.isascii() or not user_id.isdecimal() or int(user_id) <= 0:
        print("Invalid user ID. Enter a positive number.")
        return

    response = requests.delete(
        f"{BASE_URL}/{ENDPOINT}/{user_id}",
        timeout=10
    )

    if response.status_code == 200:
        print("User deleted successfully!")
    else:
        print("Error:", response.status_code)


def configure_api():
    global BASE_URL, ENDPOINT

    url = input("Enter API URL or IP: ").strip()

    if not url:
        print("API URL is required.")
        return

    if "://" not in url:
        url = "http://" + url

    parsed = urlsplit(url)

    if parsed.scheme not in ("http", "https") or not parsed.hostname:
        print("Invalid API URL.")
        return

    endpoint = input("Enter endpoint: ").strip().strip("/")

    if not endpoint:
        print("Endpoint is required.")
        return

    BASE_URL = url.rstrip("/")
    ENDPOINT = endpoint

    print("API configured successfully!")
    print(f"{BASE_URL}/{ENDPOINT}")
    
def get_flag():
    server = start_demo()

    try:
        base_url = f"http://127.0.0.1:{server.server_port}"

        # First request
        response = requests.get(
            f"{base_url}/start",
            timeout=10
        )

        response.raise_for_status()
        print("Status code:", response.status_code)

        reference = response.json()["reference"]

        # Second request
        response = requests.get(
            f"{base_url}/finish",
            params={"reference": reference},
            timeout=10
        )

        response.raise_for_status()
        print("Status code:", response.status_code)

        flag = response.json()["flag"]
        print("Demo flag:", flag)

    finally:
        server.shutdown()
        server.server_close()
        
def main():
    while True:
        print("\n--- REST API Menu ---")
        print("1. Get users")
        print("2. Create user")
        print("3. Update user")
        print("4. Delete user")
        print("5. Exit")
        print("6. Configure API")
        print("7. Get demo flag")

        choice = input("Choose an option: ").strip()

        try:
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
            elif choice == "6":
                configure_api()
            elif choice == "7":
                get_flag()
            else:
                print("Invalid option. Try again.")

        except requests.exceptions.RequestException as error:
            print("API connection error:", error)
        except (ValueError, KeyError) as error:
            print("Error:", error)


if __name__ == "__main__":
    main()

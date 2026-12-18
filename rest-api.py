import requests


def get_users():
    url = "https://jsonplaceholder.typicode.com/users"

    response = requests.get(url, timeout=10)

    if response.status_code == 200:
        print(response.json())
    else:
        print("Error:", response.status_code)


if __name__ == "__main__":
    get_users()

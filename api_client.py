import requests


def fetch_and_display_users(num_users):
    url = "https://jsonplaceholder.typicode.com/users"

    try:
        response = requests.get(url)

        # Check for HTTP errors
        if response.status_code != 200:
            print(f"Error: Received HTTP {response.status_code}")
            return None

        # Parse JSON response
        users = response.json()

        # Display the requested number of users
        for user in users[:num_users]:
            try:
                name = user["name"]
                email = user["email"]
                city = user["address"]["city"]

                print(f"Name: {name}")
                print(f"Email: {email}")
                print(f"City: {city}")
                print("-" * 30)

            except (KeyError, TypeError):
                print("Error: Unexpected JSON structure or missing keys.")
                return None

    except requests.exceptions.RequestException as e:
        print(f"Network error: {e}")
        return None


# Example calls
fetch_and_display_users(3)
print()
fetch_and_display_users(5)

from datetime import datetime
import requests


def generate_log(data):
    # Validate input
    if not isinstance(data, list):
        raise ValueError("Input must be a list")

    # Generate today's filename
    today = datetime.now().strftime("%Y%m%d")
    filename = f"log_{today}.txt"

    # Write data to the file
    with open(filename, "w") as file:
        for entry in data:
            file.write(f"{entry}\n")

    print(f"Log file created successfully: {filename}")

    return filename


def fetch_data():
    # Fetch data from an external API
    try:
        response = requests.get(
            "https://jsonplaceholder.typicode.com/posts/1",
            timeout=10
        )
        response.raise_for_status()
        return response.json()

    except requests.RequestException as error:
        print(f"Error fetching data: {error}")
        return {}


def main():
    post = fetch_data()

    if post:
        print("Fetched Post Title:", post.get("title", "No title found"))

        log_data = [
            f"Post ID: {post.get('id')}",
            f"Post Title: {post.get('title')}",
            f"Post Body: {post.get('body')}"
        ]

        generate_log(log_data)


if __name__ == "__main__":
    main()

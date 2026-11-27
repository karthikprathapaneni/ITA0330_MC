import requests

URL = "https://jsonplaceholder.typicode.com/posts"

def main():
    try:
        response = requests.get(URL, timeout=10)
        response.raise_for_status()
        posts = response.json()
        for post in posts[:5]:
            print(f'{post["id"]}. {post["title"]}')
    except requests.RequestException as exc:
        print("API request failed:", exc)

if __name__ == "__main__":
    main()

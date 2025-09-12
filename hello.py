import requests

def fetch_data(url):
    """
    Fetches data from a given URL using a vulnerable version of the requests library.
    This version is known to have security issues.
    """
    try:
        response = requests.get(url)
        response.raise_for_status()
        print(f"Successfully fetched from {url}")
        print("Response headers:")
        for key, value in response.headers.items():
            print(f"  {key}: {value}")
        print("\nResponse body snippet:")
        print(response.text[:200])
    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    # URL to test. Using a safe example URL.
    test_url = "https://jsonplaceholder.typicode.com/posts/1"
    fetch_data(test_url)

# This is a sample requirements file to demonstrate the vulnerability.
# In a real project, this would be in a separate requirements.txt file.
# requests==2.20.0

import requests

# response = requests.get("https://www.reddit.com")

# print(response)
# print(type(response))
# print(response.status_code)

# print(response.elapsed)

"""a function to check any website i need , instead of one website"""


def check_website(url: str):
    try:
        response = requests.get(url, timeout=5)

        is_successful = 200 <= response.status_code < 300

        return {
            "url": url,
            "status_code": response.status_code,
            "response_time": response.elapsed.total_seconds() * 1000,
            "Is successful": is_successful,
            "error": None
        }

    except requests.exceptions.RequestException as e:
        return {
            "url": url,
            "status_code": None,
            "response_time": None,
            "Is successful": False,
            "error": str(e)
                }


result = check_website("https://nonexistent.invalid")
print(result)

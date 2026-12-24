import requests
import time


"""a function to check any website i need , instead of one website"""


def check_website(url: str):
    try:
        response = requests.get(url, timeout=5)

        is_successful = 200 <= response.status_code < 300

        return {
            "url": url,
            "status_code": response.status_code,
            "response_time": response.elapsed.total_seconds() * 1000,
            "is_successful": is_successful,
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


websites = [
    "https://reddit.com",
    "https://youtube.com",
    "https://github.com",
    "https://nonexistent.invalid"
]


def check_websites(websites: list):
    results = []

    for url in websites:
        result = check_website(url)
        results.append(result)

    return results


def start_monitoring(websites: list, interval: int = 60):
    while True:
        results = check_websites(websites)

        for result in results:
            print(result)

        time.sleep(interval)


start_monitoring(websites, 15)

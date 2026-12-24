import requests
import time
from datetime import datetime, timezone
from crud import get_websites, save_check


def check_website(url: str):
    """a function to check a website"""
    try:
        response = requests.get(url, timeout=5)

        is_successful = 200 <= response.status_code < 300

        return {
            "url": url,
            "status_code": response.status_code,
            "response_time": response.elapsed.total_seconds() * 1000,
            "is_successful": is_successful,
            "error": None,
            "checked_at": datetime.now(timezone.utc)
        }

    except requests.exceptions.RequestException as e:
        return {
            "url": url,
            "status_code": None,
            "response_time": None,
            "Is successful": False,
            "error": str(e),
            "checked_at": datetime.now(timezone.utc)
        }


def check_websites(websites: list):
    """check multiple websites"""
    results = []

    for url in websites:
        result = check_website(url)
        results.append(result)

    return results


def start_monitoring(interval: int = 60):
    """automate checking websites"""
    while True:
        # results = check_websites(websites)

        # for result in results:
        #     print(result)

        # time.sleep(interval)
        websites = get_websites()

        for website in websites:
            result = check_website(website.url)
            save_check(website.id, result)
            print(result)
        time.sleep(interval)


"""the solution for the issue with keyboard interrupting"""
if __name__ == "__main__":
    try:
        start_monitoring(15)
    except KeyboardInterrupt:
        print("\nMonitoring stopped.")

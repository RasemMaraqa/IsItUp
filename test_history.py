from crud import get_check_history

checks = get_check_history(website_id=1, limit=5)

for check in checks:
    print(check.status_code)
    print(check.response_time)
    print(check.checked_at)
    print("----------------")
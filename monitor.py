import requests

response = requests.get("https://www.reddit.com")

print(response)
print(type(response))
print(response.status_code)

print(response.elapsed)

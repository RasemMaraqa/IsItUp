from crud import add_website, save_check
from monitor import check_website

website_id = add_website(
    "github",
    "https://github.com"
)

result = check_website("https://github.com")

save_check(website_id, result)

print("Result Saved Successfully")
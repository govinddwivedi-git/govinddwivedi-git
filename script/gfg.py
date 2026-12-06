import requests

# URL for fetching data
url = "https://authapi.geeksforgeeks.org/api-get/user-profile-info/?handle=govinddwivedi&article_count=false"

try:
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    total_problems_solved = int(response.json()["data"]["total_problems_solved"])
except (requests.RequestException, ValueError, KeyError, TypeError) as error:
    raise SystemExit(f"Failed to retrieve GeeksforGeeks stats: {error}") from error

print(f"Total problems solved: {total_problems_solved}")

with open("README.md", "r", encoding="utf8") as file:
    readme_content = file.read()

start_marker = "<!-- GFG_DATA_START -->"
end_marker = "<!-- GFG_DATA_END -->"
start_pos = readme_content.find(start_marker)
end_pos = readme_content.find(end_marker)

if start_pos == -1 or end_pos == -1 or end_pos < start_pos:
    raise SystemExit("GeeksforGeeks data markers not found in README.md.")

content_before = readme_content[:start_pos + len(start_marker)]
content_after = readme_content[end_pos:]
updated_content = (
    f'{content_before}\n <img src="https://img.shields.io/badge/GeeksforGeeks-'
    f'{total_problems_solved}-298D46?style=for-the-badge&logo=geeksforgeeks&logoColor=white" /> \n'
    f"{content_after}"
)

with open("README.md", "w", encoding="utf-8") as file:
    file.write(updated_content)

print("README.md updated successfully.")

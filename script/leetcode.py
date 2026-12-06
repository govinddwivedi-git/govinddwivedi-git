import requests

username = "govinddwivedi"
url = f"https://alfa-leetcode-api.onrender.com/{username}/solved"

try:
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    total_problems_solved = int(response.json()["solvedProblem"])
except (requests.RequestException, ValueError, KeyError, TypeError) as error:
    raise SystemExit(f"Failed to retrieve LeetCode stats: {error}") from error

print(f"[LeetCode] Total problems solved: {total_problems_solved}")

with open("README.md", "r", encoding="utf8") as file:
    readme_content = file.read()

start_marker = "<!-- LEETCODE_DATA_START -->"
end_marker = "<!-- LEETCODE_DATA_END -->"
start_pos = readme_content.find(start_marker)
end_pos = readme_content.find(end_marker)

if start_pos == -1 or end_pos == -1 or end_pos < start_pos:
    raise SystemExit("LeetCode data markers not found in README.md.")

content_before = readme_content[:start_pos + len(start_marker)]
content_after = readme_content[end_pos:]
updated_content = (
    f'{content_before}\n <img src="https://img.shields.io/badge/LeetCode-'
    f'{total_problems_solved}-FFA116?style=for-the-badge&logo=leetcode&logoColor=white" /> \n'
    f"{content_after}"
)

with open("README.md", "w", encoding="utf-8") as file:
    file.write(updated_content)

print("README.md updated successfully.")

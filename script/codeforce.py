import requests


def get_solved_problem_count(handle):
    url = f'https://codeforces.com/api/user.status?handle={handle}'

    response = requests.get(url, timeout=30)
    response.raise_for_status()
    data = response.json()

    if data.get('status') != 'OK':
        raise RuntimeError(f"Codeforces API error: {data.get('comment', 'unknown error')}")

    solved_problems = {
        (submission['problem'].get('contestId'), submission['problem'].get('index'))
        for submission in data['result']
        if submission.get('verdict') == 'OK'
        and submission.get('problem', {}).get('contestId') is not None
        and submission.get('problem', {}).get('index') is not None
    }
    return len(solved_problems)


def updateReadme(solved_count):
    # Read README.md file
    with open('README.md', 'r', encoding="utf8") as file:
        readme_content = file.read()

    # Define start and end markers
    start_marker = '<!-- CODEFORCE_DATA_START -->'
    end_marker = '<!-- CODEFORCE_DATA_END -->'

    # Find the position of start and end markers
    start_pos = readme_content.find(start_marker)
    end_pos = readme_content.find(end_marker)

    if start_pos != -1 and end_pos != -1 and end_pos >= start_pos:
        # Calculate the content between markers
        content_before = readme_content[:start_pos + len(start_marker)]
        content_after = readme_content[end_pos:]

        # Generate updated content
        updated_content = f"{content_before}\n<img src=\"https://img.shields.io/badge/Codeforces-{solved_count}-445f9d?style=for-the-badge&logo=Codeforces&logoColor=white\" />\n{content_after}"

        # Write updated content back to README.md
        with open('README.md', 'w', encoding='utf-8') as file:
            file.write(updated_content)

        print("README.md updated successfully.")
    else:
        raise SystemExit("Codeforces data markers not found in README.md.")



if __name__ == "__main__":

    username = "govinddwivedi"
    try:
        solved_count = get_solved_problem_count(username)
    except (requests.RequestException, ValueError, KeyError, TypeError, RuntimeError) as error:
        raise SystemExit(f"Failed to retrieve Codeforces stats: {error}") from error

    print(f"[Codeforces] Total solved problems for {username}: {solved_count}")
    updateReadme(solved_count)

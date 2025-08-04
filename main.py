import os
from dotenv import load_dotenv
import requests

# Load environment variables from .env
load_dotenv()
TOKEN = os.getenv("TOKEN")
USERNAME = os.getenv("USERNAME")

if not TOKEN or not USERNAME:
    print("Missing TOKEN or USERNAME in .env file")
    exit()

headers = {
    "Authorization": f"token {TOKEN}",
    "Accept": "application/vnd.github.v3+json"
}

# Manually list the repos you want to delete
REPOS_TO_DELETE = [
    "python-p4-v2-flask-sqlalchemy-lab-2"
]

def delete_repo(repo):
    url = f"https://api.github.com/repos/{USERNAME}/{repo}"
    response = requests.delete(url, headers=headers)

    if response.status_code == 204:
        print(f"Deleted: {repo}")
    else:
        print(f"Failed to delete {repo}: {response.status_code} - {response.text}")

if __name__ == "__main__":
    for repo in REPOS_TO_DELETE:
        delete_repo(repo)

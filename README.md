
# GitHub Bulk Repository Deletion Tool

This is a simple Python script that allows you to delete specific repositories from your GitHub account using the GitHub REST API.

## Features

- Deletes multiple repositories listed manually in the script
- Uses environment variables to securely handle authentication
- Easy to configure and run locally

## Prerequisites

- Python 3.6 or higher
- A GitHub [Personal Access Token (PAT)](https://github.com/settings/tokens) with the `repo` and `delete_repo` scopes
- `python-dotenv` for loading environment variables

## Installation

1. **Clone the repository**

```bash
git clone https://github.com/your-username/Github-Bulk-Delete.git
cd Github-Bulk-Delete
````

2. **Create a virtual environment and activate it**

```bash
python -m venv venv
source venv/bin/activate  # On Windows use: venv\Scripts\activate
```

3. **Install dependencies**

```bash
pip install -r requirements.txt
```

4. **Create a `.env` file in the project root**

```env
TOKEN=your_github_pat_here
USERNAME=your_github_username
```

Make sure you replace the values with your actual GitHub token and username.

## Configuration

Open `main.py` and edit the `REPOS_TO_DELETE` list to include the exact names of the repositories you want to delete.

```python
REPOS_TO_DELETE = [
    "repo-one",
    "repo-two",
    "repo-three"
]
```

## Usage

Run the script using Python:

```bash
python main.py
```

The script will attempt to delete each repository listed in the `REPOS_TO_DELETE` array. You will see a message for each repository indicating whether the deletion was successful or failed.

## Important Notes

* This operation is irreversible. Once a repository is deleted, it cannot be recovered.
* Double-check the list of repository names before running the script.
* Ensure your token has the correct scopes.

## License

This project is open source and available 

```

---

Let me know if you want to expand it with optional features (e.g., delete repos from a file, confirm before deleting, dry-run mode, etc.).
```

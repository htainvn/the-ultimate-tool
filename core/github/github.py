import requests
from py_singleton import singleton

@singleton
class GithubAgent:
    def __init__(self, token: str):
        self.token = token
        self.owner = "ATMEGA"
    
    def get_lastest_commit(self, repo: str, branch: str) -> str:
        url = f"https://api.github.com/repos/{self.owner}/{repo}/commits/{branch}"
        headers = {
            "Authorization": f"token {self.token}",
            "Accept": "application/vnd.github.v3+json"
        }
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            data = response.json()
            return data['sha']
        else:
            raise Exception(f"Failed to fetch commits: {response.status_code} - {response.text}")

    def get_commit_owner(self, repo: str, commit_sha: str) -> str:
        url = f"https://api.github.com/repos/{self.owner}/{repo}/commits/{commit_sha}"
        headers = {
            "Authorization": f"token {self.token}",
            "Accept": "application/vnd.github.v3+json",
        }
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            data = response.json()
            return data['commit']['author']['name']
        else:
            raise Exception(f"Failed to fetch commit details: {response.status_code} - {response.text}")

    def set_owner(self, owner: str):
        self.owner = owner

    def get_owner(self) -> str:
        return self.owner

    def create_pr(self, repo: str, title: str, body: str, head: str, base: str) -> dict:
        url = f"https://api.github.com/repos/{self.owner}/{repo}/pulls"
        headers = {
            "Authorization": f"token {self.token}",
            "Accept": "application/vnd.github.v3+json"
        }
        payload = {
            "title": title,
            "body": body,
            "head": head,
            "base": base
        }
        response = requests.post(url, json=payload, headers=headers)
        if response.status_code == 201:
            return response.json()
        else:
            raise Exception(f"Failed to create pull request: {response.status_code} - {response.text}")

    def rename_pr(self, repo: str, pr_number: int, new_title: str) -> dict:
        url = f"https://api.github.com/repos/{self.owner}/{repo}/pulls/{pr_number}"
        headers = {
            "Authorization": f"token {self.token}",
            "Accept": "application/vnd.github.v3+json"
        }
        payload = {
            "title": new_title
        }
        response = requests.patch(url, json=payload, headers=headers)
        if response.status_code == 200:
            return response.json()
        else:
            raise Exception(f"Failed to rename pull request: {response.status_code} - {response.text}")
    
    def create_dummy_commit(self, repo: str, branch: str, commit_message: str) -> dict:
        url = f"https://api.github.com/repos/{self.owner}/{repo}/git/commits"
        headers = {
            "Authorization": f"token {self.token}",
            "Accept": "application/vnd.github.v3+json"
        }
        payload = {
            "message": commit_message,
            "tree": branch,
            "parents": []
        }
        response = requests.post(url, json=payload, headers=headers)
        if response.status_code == 201:
            return response.json()
        else:
            raise Exception(f"Failed to create dummy commit: {response.status_code} - {response.text}")

    def get_pr_status(self, repo: str, pr_number: int) -> str:
        url = f"https://api.github.com/repos/{self.owner}/{repo}/pulls/{pr_number}"
        headers = {
            "Authorization": f"token {self.token}",
            "Accept": "application/vnd.github.v3+json"
        }
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            data = response.json()
            return data['state']
        else:
            raise Exception(f"Failed to fetch pull request status: {response.status_code} - {response.text}")

    def get_helm_version(self, repo: str) -> str:
        pass
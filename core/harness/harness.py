from py_singleton import singleton
import requests
import BuildEntity
from typing import List, Type

@singleton
class HarnessAgent:
    def __init__(self, token: str):
        self.token = token
        self.owner = "ATMEGA"
        self.builds: List = []

    def ci_trigger_build(self, repo: str, branch: str = "develop"):
        """Trigger a CI build for the specified repository and branch using Harness API."""
        # curl -X POST -H 'content-type: application/json' -H 'X-Api-Key: sample_api_key' --url 'https://app.harness.io/gateway/pipeline/api/webhook/custom/{customWebhookToken}/v3?accountIdentifier=H5W8iol5TNWc4G9h5A2MXg&orgIdentifier=default&projectIdentifier=CD_Docs&pipelineIdentifier=Custom&triggerIdentifier=Custom' -d '{"sample_key": "sample_value"}'
        url = f"https://app.harness.io/gateway/pipeline/api/webhook/custom/{self.token}/v3"
        params = {
            "accountIdentifier": "H5W8iol5TNWc4G9h5A2MXg",
            "orgIdentifier": "default",
            "projectIdentifier": "CD_Docs",
            "pipelineIdentifier": "Custom",
            "triggerIdentifier": "Custom"
        }
        headers = {
            "Content-Type": "application/json",
            "X-Api-Key": self.token
        }
        payload = {
            "repository": repo,
            "branch": branch
        }
        response = requests.post(url, json=payload, headers=headers, params=params)
        if response.status_code == 200:
            return response.json()
        else:
            raise Exception(f"Failed to trigger build: {response.status_code} - {response.text}")

    def cd_trigger_build(self, repo: str, commit_id: str, env: str = "sit5"):
        """Trigger a CD build for the specified repository and commit ID using Harness API."""

        if env == "prod":
            raise ValueError("CD deployment to production is not allowed via this method.")

        url = f"https://app.harness.io/gateway/pipeline/api/webhook/custom/{self.token}/v3"
        params = {
            "accountIdentifier": "H5W8iol5TNWc4G9h5A2MXg",
            "orgIdentifier": "default",
            "projectIdentifier": "CD_Docs",
            "pipelineIdentifier": "Custom",
            "triggerIdentifier": "Custom"
        }
        headers = {
            "Content-Type": "application/json",
            "X-Api-Key": self.token
        }
        payload = {
            "repository": repo,
            "commitId": commit_id
        }
        response = requests.post(url, json=payload, headers=headers, params=params)
        if response.status_code == 200:
            return response.json()
        else:
            raise Exception(f"Failed to trigger build: {response.status_code} - {response.text}")

    def check_build_status(self, build_id: str) -> str:
        """Check the status of a build using Harness API."""
        url = f"https://app.harness.io/gateway/pipeline/api/builds/{build_id}"
        headers = {
            "X-Api-Key": self.token
        }
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            data = response.json()
            return data['status']
        else:
            raise Exception(f"Failed to fetch build status: {response.status_code} - {response.text}")

    def list_builds(self, type: str = "all"):
        """List builds using Harness API."""
        url = "https://app.harness.io/gateway/pipeline/api/builds"
        headers = {
            "X-Api-Key": self.token
        }
        response = requests.get(url, headers=headers)
        builds_list = []
        if response.status_code == 200:
            data = response.json()
            for build in data['builds']:
                if type == "all" or build['type'] == type:
                    build_entity = BuildEntity(
                        id=build['id'],
                        status=build['status'],
                        url=build['url'],
                        type=build['type']
                    )
                    builds_list.append(build_entity)
            return builds_list
        else:
            raise Exception(f"Failed to fetch builds: {response.status_code} - {response.text}")
        
    def find_lastest_build(self, service: str, type: str = "ci") -> BuildEntity:
        """Find the latest build for a specific service and type."""
        builds = self.list_builds(type=type)
        filtered_builds = [build for build in builds if service in build.url]
        if not filtered_builds:
            raise ValueError(f"No builds found for service: {service} and type: {type}")
        # Assuming builds are sorted by time, return the latest one
        latest_build = max(filtered_builds, key=lambda b: b.id)  # or any other attribute that indicates recency
        return latest_build
    
    def get_build_stage_status(self, build_id: str):
        pass
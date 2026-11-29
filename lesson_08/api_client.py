import requests


class ProjectsAPI:

    def __init__(self, base_url, headers):
        self.base_url = base_url
        self.headers = headers
        self.endpoint = f"{base_url}/projects"

    def create_project(self, payload):
        return requests.post(self.endpoint, json=payload, headers=self.headers)

    def update_project(self, project_id, payload):
        return requests.put(
            f"{self.endpoint}/{project_id}",
            json=payload,
            headers=self.headers,
        )

    def get_project(self, project_id):
        return requests.get(
            f"{self.endpoint}/{project_id}",
            headers=self.headers,
        )

import os
import uuid
import pytest
import requests

BASE_URL = "https://ru.yougile.com/api-v2"


@pytest.fixture(scope="session")
def api_key():
    key = os.environ.get("YOUGILE_API_KEY")
    if not key:
        pytest.fail(
            "Не задана переменная окружения YOUGILE_API_KEY. "
            "Установите её перед запуском тестов."
        )
    return key


@pytest.fixture(scope="session")
def auth_headers(api_key):
    return {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }


@pytest.fixture
def created_project(auth_headers):
    unique_title = f"autotest-{uuid.uuid4()}"
    response = requests.post(
        f"{BASE_URL}/projects",
        json={"title": unique_title},
        headers=auth_headers,
    )
    assert response.status_code == 201, f"Не удалось создать проект: {
        response.text}"
    project_id = response.json()["id"]

    yield {"id": project_id, "title": unique_title}
    requests.put(
        f"{BASE_URL}/projects/{project_id}",
        json={"deleted": True},
        headers=auth_headers,
    )

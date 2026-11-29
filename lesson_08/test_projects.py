import uuid
from api_client import ProjectsAPI

BASE_URL = "https://ru.yougile.com/api-v2"
NON_EXISTENT_ID = "00000000-0000-0000-0000-000000000000"


class TestProjectsPost:

    def test_create_project_positive(self, auth_headers):
        api = ProjectsAPI(BASE_URL, auth_headers)
        unique_title = f"autotest-{uuid.uuid4()}"

        response = api.create_project({"title": unique_title})

        assert response.status_code == 201, response.text
        data = response.json()
        assert "id" in data and isinstance(data["id"], str) and data["id"]

        api.update_project(data["id"], {"deleted": True})

    def test_create_project_negative_empty_title(self, auth_headers):
        api = ProjectsAPI(BASE_URL, auth_headers)

        response = api.create_project({"title": ""})

        assert response.status_code in (400, 422), (
            f"Ожидалась ошибка валидации, получено "
            f"{response.status_code}: {response.text}"
        )

    def test_create_project_negative_no_body(self, auth_headers):
        api = ProjectsAPI(BASE_URL, auth_headers)

        response = api.create_project({})

        assert response.status_code in (400, 422), (
            f"Ожидалась ошибка валидации, получено "
            f"{response.status_code}: {response.text}"
        )


class TestProjectsPut:

    def test_update_project_positive(self, auth_headers, created_project):
        api = ProjectsAPI(BASE_URL, auth_headers)
        new_title = f"updated-{uuid.uuid4()}"

        response = api.update_project(
            created_project["id"], {"title": new_title}
        )

        assert response.status_code == 200, response.text
        assert response.json().get("id") == created_project["id"]

        check = api.get_project(created_project["id"])
        assert check.status_code == 200
        assert check.json()["title"] == new_title

    def test_update_project_soft_delete_positive(
            self, auth_headers, created_project):
        api = ProjectsAPI(BASE_URL, auth_headers)

        response = api.update_project(created_project["id"], {"deleted": True})

        assert response.status_code == 200, response.text

        check = api.get_project(created_project["id"])
        assert check.status_code == 200
        assert check.json()["deleted"] is True

    def test_update_project_negative_invalid_id(self, auth_headers):
        api = ProjectsAPI(BASE_URL, auth_headers)

        response = api.update_project(
            NON_EXISTENT_ID, {"title": "should fail"})

        assert response.status_code == 404, (
            f"Ожидался 404, получено "
            f"{response.status_code}: {response.text}"
        )


class TestProjectsGet:

    def test_get_project_positive(self, auth_headers, created_project):
        api = ProjectsAPI(BASE_URL, auth_headers)

        response = api.get_project(created_project["id"])

        assert response.status_code == 200, response.text
        data = response.json()
        assert data["id"] == created_project["id"]
        assert data["title"] == created_project["title"]
        assert "timestamp" in data

    def test_get_project_negative_invalid_id(self, auth_headers):
        api = ProjectsAPI(BASE_URL, auth_headers)

        response = api.get_project(NON_EXISTENT_ID)

        assert response.status_code == 404, (
            f"Ожидался 404, получено "
            f"{response.status_code}: {response.text}"
        )

    def test_get_project_negative_bad_id_format(self, auth_headers):
        api = ProjectsAPI(BASE_URL, auth_headers)

        response = api.get_project("not-a-uuid")

        assert response.status_code in (400, 404, 422), (
            f"Ожидалась ошибка, получено "
            f"{response.status_code}: {response.text}"
        )

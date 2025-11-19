from typing import Optional

import requests
import os
from locust import HttpUser, between, task

API_BASE_URL = "http://localhost:8000"
API_IMAGE_PATH = os.path.join(os.path.dirname(__file__), "..", "tests", "dog.jpeg")

def login(username: str, password: str) -> Optional[str]:
    """This function calls the login endpoint of the API to authenticate the user and get a token.

    Args:
        username (str): email of the user
        password (str): password of the user

    Returns:
        Optional[str]: token if login is successful, None otherwise
    """
    # TODO: Implement the login function
    # 1 - make a request to the login endpoint
    # 2 - check if the response status code is 200
    # 3 - if it is, return the access_token
    # 4 - if it is not, return None
    url = f"{API_BASE_URL}/login"
    headers = {
        "accept": "application/json",
        "Content-Type": "application/x-www-form-urlencoded",
    }
    data = {
        "grant_type": "",
        "username": username,
        "password": password,
        "scope": "",
        "client_id": "",
        "client_secret": "",
    }
    response = requests.post(url, headers=headers, data=data)
    if response.status_code == 200:
        return response.json()["access_token"]
    else:
        return None


class APIUser(HttpUser):
    wait_time = between(1, 5)

    # Put your stress tests here.
    # See https://docs.locust.io/en/stable/writing-a-locustfile.html for help.
    def on_start(self):
        resp = self.client.post(
            "/login",
            headers={
                "accept": "application/json",
                "Content-Type": "application/x-www-form-urlencoded",
            },
            data={
                "grant_type": "",
                "username": "admin@example.com",
                "password": "admin",
                "scope": "",
                "client_id": "",
                "client_secert": "",
            },
        )
        self.token = resp.json().get("access_token") if resp.status_code == 200 else None
        with open("tests/dog.jpeg", "rb") as img_file:
            self.image_data = img_file.read()

    # TODO
    # raise NotImplementedError

    @task(1)
    def predict(self):
        token = login("admin@example.com", "admin")
        files = [("file", ("dog.jpeg", open("dog.jpeg", "rb"), "image/jpeg"))]
        headers = {"Authorization": f"Bearer {token}"}
        payload = {}
        self.client.post(
            "http://0.0.0.0:8000/model/predict",
            headers=headers,
            data=payload,
            files=files,
        )

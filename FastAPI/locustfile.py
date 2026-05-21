from locust import HttpUser, task, between
import random

class WebsiteUser(HttpUser):

    wait_time = between(1, 2)

    @task
    def register(self):

        random_id = random.randint(1, 100000)

        self.client.post(
            "/register",
            json={
                "username": f"user{random_id}",
                "password": "123456"
            }
        )
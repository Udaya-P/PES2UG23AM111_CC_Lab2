from locust import FastHttpUser, task, between

class MyEventsUser(FastHttpUser):
    wait_time = between(1, 2)

    def on_start(self):
        self.user = "locust_user"

    @task
    def view_my_events(self):
        with self.client.get(
            "/my-events",
            headers={"X-User": self.user},
            name="/my-events",
            catch_response=True
        ) as response:
            if response.status_code != 200:
                response.failure("Failed to fetch my events")

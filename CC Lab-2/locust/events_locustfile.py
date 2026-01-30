from locust import FastHttpUser, task, between

class EventsUser(FastHttpUser):
    wait_time = between(1, 2)

    def on_start(self):
        self.user = "locust_user"

    @task(3)
    def view_events(self):
        with self.client.get(
            "/events",
            headers={"X-User": self.user},
            name="/events",
            catch_response=True
        ) as response:
            if response.status_code != 200:
                response.failure("Non-200 response")


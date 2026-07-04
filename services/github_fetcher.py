import requests
import time


class GitHubFetcher:

    def __init__(self):
        self.url = "https://api.github.com/events"
        self.seen_events = set()

    def fetch_events(self):

        logs = []

        try:

            response = requests.get(
                self.url,
                headers={
                    "Accept": "application/vnd.github+json"
                },
                timeout=10
            )

            if response.status_code != 200:
                print("GitHub Error:", response.status_code)
                return []

            events = response.json()

            for event in events:

                event_id = event["id"]

                if event_id in self.seen_events:
                    continue

                self.seen_events.add(event_id)

                actor = event["actor"]["login"]
                repo = event["repo"]["name"]
                event_type = event["type"]

                log = {
                    "id": event_id,
                    "actor": actor,
                    "repo": repo,
                    "event": event_type,
                    "message": f"{actor} performed {event_type} on {repo}"
                }

                logs.append(log)

            return logs

        except Exception as e:
            print(e)
            return []


if __name__ == "__main__":

    fetcher = GitHubFetcher()

    while True:

        events = fetcher.fetch_events()

        for event in events:
            print(event)

        time.sleep(15)
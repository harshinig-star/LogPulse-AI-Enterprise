from datetime import datetime


class FeatureEngine:

    def extract(self, event):

        actor = event["actor"]
        repo = event["repo"]
        event_type = event["event"]

        features = {}

        # Event Type
        features["event_type"] = event_type

        # User Type
        features["is_bot"] = "bot" in actor.lower()

        # Repository Owner
        features["repo_owner"] = repo.split("/")[0]

        # Repository Name Length
        features["repo_length"] = len(repo)

        # Actor Length
        features["actor_length"] = len(actor)

        # Hour
        features["hour"] = datetime.now().hour

        # Weekend
        features["weekend"] = datetime.now().weekday() >= 5

        return features
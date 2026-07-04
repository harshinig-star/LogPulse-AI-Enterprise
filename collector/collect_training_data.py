import time

from services.github_fetcher import GitHubFetcher
from preprocessing.log_cleaner import LogCleaner

fetcher = GitHubFetcher()
cleaner = LogCleaner()

logs = set()

TARGET = 500

print("=" * 60)
print("Collecting Training Data...")
print("=" * 60)

while len(logs) < TARGET:

    events = fetcher.fetch_events()

    for event in events:

        cleaned = cleaner.clean(event["message"])

        logs.add(cleaned)

    print(f"Collected: {len(logs)}/{TARGET}")

    time.sleep(10)

with open("data/training_logs.txt", "w", encoding="utf-8") as f:

    for log in sorted(logs):
        f.write(log + "\n")

print("\nTraining dataset created successfully!")
print("Saved to data/training_logs.txt")
from datetime import datetime
import time

from services.github_fetcher import GitHubFetcher
from preprocessing.log_cleaner import LogCleaner
from ml.predictor import LogPulsePredictor
from database.database import Database
from utils.severity_engine import SeverityEngine
from utils.timer import Timer
from config.config import POLL_INTERVAL


fetcher = GitHubFetcher()
cleaner = LogCleaner()
predictor = LogPulsePredictor()
database = Database()
severity_engine = SeverityEngine()
timer = Timer()


print("=" * 80)
print("🚀 LOGPULSE AI ENTERPRISE")
print("=" * 80)


while True:

    events = fetcher.fetch_events()

    if not events:
        print("No new events...")
        time.sleep(POLL_INTERVAL)
        continue

    for event in events:

        timer.start_timer()

        clean_log = cleaner.clean(event["message"])

        prediction, score = predictor.predict(clean_log)

        severity = severity_engine.get_severity(
            prediction,
            score
        )

        processing_ms = timer.stop_timer()

        event_id = database.insert_event(
            timestamp=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            actor=event["actor"],
            repository=event["repo"],
            event=event["event"],
            clean_log=clean_log
        )

        database.insert_prediction(
            event_id,
            prediction,
            float(score),
            severity,
            processing_ms
        )

        print("-" * 80)
        print(f"Time        : {datetime.now()}")
        print(f"Event       : {event['event']}")
        print(f"Repository  : {event['repo']}")
        print(f"Actor       : {event['actor']}")
        print(f"Prediction  : {prediction}")
        print(f"Score       : {score:.4f}")
        print(f"Severity    : {severity}")
        print(f"Latency     : {processing_ms} ms")

    time.sleep(POLL_INTERVAL)